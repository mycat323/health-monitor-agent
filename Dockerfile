FROM python:3.9-slim

WORKDIR /app

COPY pyproject.toml .

# 安装依赖
RUN pip install poetry && \
    poetry config virtualenvs.create false && \
    poetry install --only=main

COPY . .

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]