FROM python:3.9-slim

LABEL maintainer="Your Name <your.email@example.com>"
LABEL description="MD2LaTeX - Convert Markdown to LaTeX with math formula fixes"

# 安装TeX Live（用于PDF生成）和其他依赖
RUN apt-get update && apt-get install -y \
    texlive-xetex \
    texlive-fonts-recommended \
    texlive-plain-generic \
    texlive-lang-chinese \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# 设置工作目录
WORKDIR /app

# 复制项目文件
COPY . /app/

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt

# 设置可执行权限
RUN chmod +x *.py

# 设置环境变量
ENV PYTHONPATH=/app

# 暴露端口（如果GUI有Web界面）
# EXPOSE 8080

# 默认命令
CMD ["python", "run.py"]