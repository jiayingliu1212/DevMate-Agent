FROM python:3.11-slim

WORKDIR /app

# 系统依赖
RUN apt-get update && apt-get install -y \
    git \
    curl \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 复制项目
COPY . .

# 安装 uv
RUN pip install uv

# 安装依赖
RUN uv sync

# 设置 Python path
ENV PYTHONPATH=/app/src

CMD ["uv", "run", "python", "-m", "devmate.cli.main"]