"""
健康监控智能体 - Web API 接口
"""

from flask import Flask, request, jsonify
from health_agent import HealthMonitorAgent
import os

app = Flask(__name__)
agent = HealthMonitorAgent()

@app.route('/register', methods=['POST'])
def register_user():
    """注册用户"""
    data = request.json
    user_id = data.get('user_id')
    profile_data = data.get('profile_data', {})
    
    if not user_id:
        return jsonify({"error": "Missing user_id"}), 400
    
    result = agent.register_user(user_id, profile_data)
    return jsonify({"message": result})

@app.route('/monitor', methods=['POST'])
def monitor_vitals():
    """监控生命体征"""
    data = request.json
    user_id = data.get('user_id')
    vital_data = data.get('vital_data', {})
    
    if not user_id:
        return jsonify({"error": "Missing user_id"}), 400
    
    result = agent.monitor_vital_signs(user_id, vital_data)
    return jsonify(result)

@app.route('/assess_risk/<user_id>', methods=['GET'])
def assess_risk(user_id):
    """评估健康风险"""
    result = agent.assess_health_risk(user_id)
    return jsonify(result)

@app.route('/report/<user_id>', methods=['GET'])
def generate_report(user_id):
    """生成健康报告"""
    period = request.args.get('period', 'weekly')
    result = agent.generate_health_report(user_id, period)
    return jsonify(result)

@app.route('/analyze_sleep/<user_id>', methods=['POST'])
def analyze_sleep(user_id):
    """分析睡眠模式"""
    data = request.json
    sleep_data = data.get('sleep_data', {})
    result = agent.analyze_sleep_patterns(user_id, sleep_data)
    return jsonify(result)

@app.route('/', methods=['GET'])
def health_check():
    """健康检查端点"""
    return jsonify({"status": "healthy", "service": "Health Monitor Agent"})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)