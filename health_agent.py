"""
健康服务监控咨询智能体
核心逻辑模块
"""

class HealthMonitorAgent:
    def __init__(self):
        self.user_profiles = {}
        self.health_metrics = {}
        self.alert_rules = {}
        self.knowledge_base = self._initialize_knowledge_base()
        
    def _initialize_knowledge_base(self):
        """初始化健康知识库"""
        return {
            "normal_ranges": {
                "heart_rate": {"adult": (60, 100), "elderly": (50, 90)},
                "blood_pressure": {"systolic": (90, 140), "diastolic": (60, 90)},
                "blood_oxygen": (95, 100),
                "temperature": (36.1, 37.2),
                "glucose_fasting": (70, 100),
                "bmi": (18.5, 24.9)
            },
            "risk_factors": {
                "cardiovascular": ["high_blood_pressure", "high_cholesterol", "smoking", "diabetes"],
                "diabetes": ["family_history", "obesity", "sedentary_lifestyle"],
                "osteoporosis": ["age", "gender", "low_calcium", "smoking"]
            },
            "health_tips": {
                "cardiovascular": [
                    "保持规律运动",
                    "均衡饮食，减少盐分摄入",
                    "戒烟限酒",
                    "定期体检"
                ],
                "diabetes": [
                    "控制碳水化合物摄入",
                    "定期监测血糖",
                    "适量运动",
                    "按时服药"
                ],
                "general_wellness": [
                    "保证充足睡眠",
                    "保持心理健康",
                    "适量饮水",
                    "均衡营养"
                ]
            }
        }
    
    def register_user(self, user_id, profile_data):
        """注册用户并建立健康档案"""
        self.user_profiles[user_id] = {
            "age": profile_data.get("age"),
            "gender": profile_data.get("gender"),
            "weight": profile_data.get("weight"),
            "height": profile_data.get("height"),
            "medical_history": profile_data.get("medical_history", []),
            "medications": profile_data.get("medications", []),
            "allergies": profile_data.get("allergies", [])
        }
        self.health_metrics[user_id] = {"history": []}
        return f"用户 {user_id} 已成功注册"
    
    def monitor_vital_signs(self, user_id, vital_data):
        """监控生命体征"""
        if user_id not in self.user_profiles:
            return "错误：用户未注册"
        
        alerts = []
        recommendations = []
        
        # 检查各项生命体征
        if "heart_rate" in vital_data:
            hr = vital_data["heart_rate"]
            normal_range = self.knowledge_base["normal_ranges"]["heart_rate"]["elderly"] if \
                self.user_profiles[user_id]["age"] and self.user_profiles[user_id]["age"] > 65 else \
                self.knowledge_base["normal_ranges"]["heart_rate"]["adult"]
            
            if hr < normal_range[0] or hr > normal_range[1]:
                severity = "警告" if abs(hr - sum(normal_range)/2) < 20 else "紧急"
                alerts.append(f"{severity}: 心率异常 ({hr} bpm)，正常范围 {normal_range}")
        
        if "blood_pressure" in vital_data:
            bp_sys, bp_dia = vital_data["blood_pressure"]
            sys_range = self.knowledge_base["normal_ranges"]["blood_pressure"]["systolic"]
            dia_range = self.knowledge_base["normal_ranges"]["blood_pressure"]["diastolic"]
            
            if bp_sys < sys_range[0] or bp_sys > sys_range[1] or bp_dia < dia_range[0] or bp_dia > dia_range[1]:
                severity = "高血压" if bp_sys > sys_range[1] or bp_dia > dia_range[1] else "低血压"
                alerts.append(f"{severity}: 血压异常 ({bp_sys}/{bp_dia} mmHg)")
        
        if "blood_oxygen" in vital_data:
            bo = vital_data["blood_oxygen"]
            normal_range = self.knowledge_base["normal_ranges"]["blood_oxygen"]
            if bo < normal_range[0]:
                alerts.append(f"警告: 血氧饱和度偏低 ({bo}%)")
        
        if "temperature" in vital_data:
            temp = vital_data["temperature"]
            normal_range = self.knowledge_base["normal_ranges"]["temperature"]
            if temp < normal_range[0] or temp > normal_range[1]:
                severity = "发热" if temp > normal_range[1] else "体温过低"
                alerts.append(f"{severity}: 体温异常 ({temp}°C)")
        
        # 保存健康数据
        self.health_metrics[user_id]["history"].append({
            "timestamp": vital_data.get("timestamp"),
            "metrics": vital_data
        })
        
        # 生成健康建议
        if not alerts:
            recommendations.extend(self.knowledge_base["health_tips"]["general_wellness"])
        else:
            recommendations.extend(["请密切关注身体状况", "如有不适请及时就医"])
        
        return {
            "alerts": alerts,
            "recommendations": recommendations[:3],  # 最多返回3条建议
            "status": "normal" if not alerts else "attention_needed"
        }
    
    def assess_health_risk(self, user_id, additional_factors=None):
        """评估健康风险"""
        if user_id not in self.user_profiles:
            return "错误：用户未注册"
        
        user_profile = self.user_profiles[user_id]
        risks = {}
        
        # 心血管疾病风险
        cardiovascular_risk = 0
        if user_profile["age"] and user_profile["age"] > 45:
            cardiovascular_risk += 1
        if user_profile["gender"] == "male":
            cardiovascular_risk += 1
        if "hypertension" in user_profile["medical_history"]:
            cardiovascular_risk += 2
        if "diabetes" in user_profile["medical_history"]:
            cardiovascular_risk += 2
        if "smoking" in user_profile.get("lifestyle_factors", []):
            cardiovascular_risk += 2
        
        risks["cardiovascular"] = {
            "risk_level": self._calculate_risk_level(cardiovascular_risk, 6),
            "factors": ["年龄", "性别", "高血压病史", "糖尿病病史", "吸烟"][:cardiovascular_risk]
        }
        
        return risks
    
    def _calculate_risk_level(self, score, max_score):
        """计算风险等级"""
        percentage = (score / max_score) * 100
        if percentage >= 70:
            return "高风险"
        elif percentage >= 40:
            return "中风险"
        else:
            return "低风险"
    
    def generate_health_report(self, user_id, period="weekly"):
        """生成健康报告"""
        if user_id not in self.user_profiles:
            return "错误：用户未注册"
        
        # 这里可以集成更复杂的报告生成逻辑
        report = {
            "user_id": user_id,
            "period": period,
            "summary": "健康数据概览",
            "recommendations": self.knowledge_base["health_tips"]["general_wellness"][:2]
        }
        
        return report

# 示例用法
if __name__ == "__main__":
    agent = HealthMonitorAgent()
    
    # 注册用户
    user_data = {
        "age": 45,
        "gender": "male",
        "weight": 75,
        "height": 175,
        "medical_history": ["hypertension"],
        "medications": ["lisinopril"],
        "allergies": ["penicillin"]
    }
    
    print(agent.register_user("user123", user_data))
    
    # 监控生命体征
    vital_data = {
        "heart_rate": 95,
        "blood_pressure": (145, 92),
        "blood_oxygen": 97,
        "temperature": 36.8,
        "timestamp": "2023-10-01T10:00:00Z"
    }
    
    result = agent.monitor_vital_signs("user123", vital_data)
    print(result)