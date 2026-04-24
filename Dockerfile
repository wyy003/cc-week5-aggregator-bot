FROM python:3.11-slim

WORKDIR /app

# 安装依赖
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 复制代码
COPY . .

# 创建必要的目录
RUN mkdir -p logs reports

# 设置环境变量
ENV PYTHONUNBUFFERED=1

# 默认启动定时调度模式
CMD ["python", "aggregator.py", "--schedule"]
