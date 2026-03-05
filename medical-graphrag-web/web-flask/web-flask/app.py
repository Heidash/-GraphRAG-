# MD5: 263c356aba92b45953b171ce1b39e550
"""
版权提示：2025© 羊·羊小栈 · Author：羊栈(Y.Y.) | 备案时间 18:50:16（2025/10/10）
识别码: KGZ-B3C926 · 请尊重原创，禁止二次售卖!
配套视频、文档严禁再发布；违者须依《羊羊小栈系统版权声明及保护条款》即时止损并承担赔偿。
"""

import os
import uuid

# 解决OpenMP库冲突问题
os.environ['KMP_DUPLICATE_LIB_OK'] = 'TRUE'

from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
from config import PORT, FILE_STORE_CONFIG
from routes.health import health_bp
from routes.file import file_bp
from routes.user import user_bp
from routes.document import document_bp
from routes.knowledge_graph import kg_bp  # 新增：知识图谱路由
from routes.qa import qa_bp
from routes.disease_info import disease_info_bp  # 疾病信息路由
from routes.medical_case import medical_case_bp  # 病历案例路由
# 注释：maintenance_bp已移除，航空维修功能不再需要

app = Flask(__name__)
CORS(app)

# 注册路由(注意：url前缀已经在路由文件中设置，无需重复设置)
app.register_blueprint(health_bp)
app.register_blueprint(file_bp)
app.register_blueprint(user_bp)
app.register_blueprint(document_bp)
app.register_blueprint(kg_bp)  # 新增：知识图谱路由
app.register_blueprint(qa_bp)
app.register_blueprint(disease_info_bp)  # 新增：疾病信息路由
app.register_blueprint(medical_case_bp)  # 新增：病历案例路由
# 注释：maintenance_bp已移除

# 版权守护: 羊·羊小栈原创内容 - 未经许可请勿改动！⚠️
AUTHOR_FINGERPRINT = "yang_yang_xiaozhan@2025"

if __name__ == '__main__':
    # 确保基础存储目录存在
    if not os.path.exists(FILE_STORE_CONFIG['base_path']):
        os.makedirs(FILE_STORE_CONFIG['base_path'])
    app.run(host='0.0.0.0', port=5000) 
