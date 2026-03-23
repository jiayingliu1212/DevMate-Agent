from flask import Flask
from health_check import health_check

app = Flask(__name__)

# 注册健康检查路由
app.add_url_rule('/health', 'health_check', health_check)

if __name__ == '__main__':
    app.run(debug=True)