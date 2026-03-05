# MD5: f94a32ea0daf14a671add40e8ef8d59e
"""
Copyright © 2025 · 羊羊小栈 (GJQ)
识别码：KGZ-1E97A4 ｜ Author: 羊羊小栈 ｜ Recorded at 17:24:07 on 2025/10/10

原创作品，严禁二销；配套视频&文档同样不得再次发布。
违者需立刻停止并依据《羊羊小栈系统版权声明及保护条款》承担全部损失。
"""

import sqlite3
import os
import sys
from datetime import datetime, timedelta
from config import DB_PATH

# 添加data目录到路径以导入示例数据
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
try:
    from data.medical_sample_data import DISEASE_DATA, CASE_DATA as MEDICAL_CASE_DATA
except ImportError:
    # 如果导入失败，使用空数据
    DISEASE_DATA = []
    MEDICAL_CASE_DATA = []

class Database:
    # 版权追踪：调整或替换需征得 Y.Y.-XiaoZhan 书面许可。
    def __init__(self):
        # 数据库文件路径
        self.db_path = DB_PATH
        self.initialize_db()

    def initialize_db(self):
        """初始化数据库，创建表结构"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # 创建用户表
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS user (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username VARCHAR(50) NOT NULL UNIQUE,
            password VARCHAR(100) NOT NULL,
            real_name VARCHAR(50),
            phone VARCHAR(20),
            email VARCHAR(100),
            avatar_bucket VARCHAR(50),
            avatar_object_key VARCHAR(255),
            role INTEGER NOT NULL DEFAULT 0,
            status INTEGER NOT NULL DEFAULT 1,
            create_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            update_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        
        # 创建文档表
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS document (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title VARCHAR(255) NOT NULL,
            filename VARCHAR(255) NOT NULL,
            file_type VARCHAR(20) NOT NULL,
            file_size INTEGER NOT NULL,
            content TEXT,
            summary TEXT,
            file_bucket VARCHAR(50),
            file_object_key VARCHAR(255),
            user_id INTEGER NOT NULL,
            user_name VARCHAR(50),
            is_graph_built INTEGER NOT NULL DEFAULT 0,
            create_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            update_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES user (id)
        )
        ''')

        # 创建会话表
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS conversation (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title VARCHAR(255) NOT NULL,
            user_id INTEGER NOT NULL,
            user_name VARCHAR(50),
            create_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            update_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES user (id)
        )
        ''')

        # 创建问答历史表
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS qa_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id INTEGER NOT NULL,
            question TEXT NOT NULL,
            answer TEXT,
            related_entities TEXT,
            graph_context TEXT,
            disease_info_matches TEXT,
            disease_case_matches TEXT,
            keywords TEXT,
            image_bucket VARCHAR(50),
            image_object_key VARCHAR(255),
            image_url VARCHAR(500),
            user_id INTEGER NOT NULL,
            user_name VARCHAR(50),
            create_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (conversation_id) REFERENCES conversation (id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES user (id)
        )
        ''')

        # 检查是否有管理员用户，如果没有则创建
        cursor.execute("SELECT COUNT(*) FROM user WHERE username = 'admin'")
        if cursor.fetchone()[0] == 0:
            # 添加管理员用户(初始密码：123456)
            cursor.execute('''
            INSERT INTO user (username, password, real_name, phone, email, role, status)
            VALUES ('admin', 'e10adc3949ba59abbe56e057f20f883e', '系统管理员', '12345678901', 'admin@example.com', 1, 1)
            ''')

            # 添加测试用户(初始密码：123456)
            cursor.execute('''
            INSERT INTO user (username, password, real_name, phone, email, role, status)
            VALUES ('test', 'e10adc3949ba59abbe56e057f20f883e', '测试用户', '12345678902', 'test@example.com', 0, 1)
            ''')

        # 创建疾病信息表（医疗系统）
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS disease_info (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            disease_code VARCHAR(50) NOT NULL,
            disease_name VARCHAR(100) NOT NULL,
            disease_name_en VARCHAR(100),
            disease_category VARCHAR(50),
            department VARCHAR(50),
            pathogen VARCHAR(100),
            symptoms TEXT,
            risk_factors TEXT,
            prevention_measures TEXT,
            treatment_plan TEXT,
            severity_level VARCHAR(50),
            is_infectious INTEGER DEFAULT 0,
            incubation_period VARCHAR(100),
            common_complications TEXT,
            prognosis VARCHAR(200),
            description TEXT,
            image_bucket VARCHAR(50),
            image_object_key VARCHAR(255),
            create_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            update_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        ''')

        # 创建病历案例表（医疗系统）
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS medical_case (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            disease_id INTEGER NOT NULL,
            case_title VARCHAR(255) NOT NULL,
            visit_date TIMESTAMP,
            hospital VARCHAR(255),
            patient_age INTEGER,
            patient_gender VARCHAR(10),
            affected_area VARCHAR(200),
            severity_level VARCHAR(50),
            chief_complaint TEXT,
            present_illness TEXT,
            past_history TEXT,
            physical_examination TEXT,
            lab_results TEXT,
            imaging_results TEXT,
            symptom_description TEXT,
            diagnosis TEXT,
            treatment_given TEXT,
            treatment_cost REAL,
            treatment_outcome VARCHAR(100),
            followup_notes TEXT,
            images TEXT,
            data_source VARCHAR(255),
            create_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            update_time TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (disease_id) REFERENCES disease_info (id) ON DELETE CASCADE
        )
        ''')

        # 检查疾病信息表是否为空，如果为空则初始化示例数据
        cursor.execute("SELECT COUNT(*) FROM disease_info")
        if cursor.fetchone()[0] == 0 and DISEASE_DATA:
            # 使用导入的医疗疾病数据
            disease_data = DISEASE_DATA

            cursor.executemany('''
            INSERT INTO disease_info (disease_code, disease_name, disease_name_en, disease_category,
                                     department, pathogen, symptoms, risk_factors, prevention_measures,
                                     treatment_plan, severity_level, is_infectious, incubation_period,
                                     common_complications, prognosis, description, image_bucket, image_object_key)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', disease_data)

            # 插入病历案例
            case_data = MEDICAL_CASE_DATA

            cursor.executemany('''
            INSERT INTO medical_case (disease_id, case_title, visit_date, hospital, patient_age,
                                     patient_gender, affected_area, severity_level, chief_complaint,
                                     present_illness, past_history, physical_examination, lab_results,
                                     imaging_results, symptom_description, diagnosis, treatment_given,
                                     treatment_cost, treatment_outcome, followup_notes, images, data_source)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', case_data)


        conn.commit()
        conn.close()

    def get_connection(self):
        """获取数据库连接"""
        return sqlite3.connect(self.db_path)

    def query(self, sql, params=(), fetchone=False):
        """执行查询SQL并返回结果

        数据库查询封装层 - Database Abstraction Layer
        Designed by 羊小栈 © 2025 - Ensures consistent data access patterns
        提供统一的查询接口，自动转换结果为字典格式，简化业务层代码
        """
        conn = self.get_connection()
        # 使用行工厂获取结果为字典
        conn.row_factory = self._dict_factory
        cursor = conn.cursor()
        cursor.execute(sql, params)
        if fetchone:
            result = cursor.fetchone()
        else:
            result = cursor.fetchall()
        conn.close()
        return result

    def execute(self, sql, params=()):
        """执行非查询SQL"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(sql, params)
        # 获取受影响的行数
        rowcount = cursor.rowcount
        conn.commit()
        conn.close()
        return rowcount

    def execute_many(self, sql, params_list):
        """批量执行SQL"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.executemany(sql, params_list)
        conn.commit()
        conn.close()

    def _dict_factory(self, cursor, row):
        """将查询结果转换为字典格式"""
        d = {}
        timestamp_fields = {
            'create_time', 'update_time', 'generate_time', 'dissipate_time', 'case_date'
        }
        for idx, col in enumerate(cursor.description):
            key = col[0]
            value = row[idx]
            if key in timestamp_fields and value:
                converted = self._convert_to_local_time(value)
                d[key] = converted
            else:
                d[key] = value
        return d

    @staticmethod
    def _convert_to_local_time(value):
        """将UTC时间字符串转换为本地时间（+8小时）"""
        if not value:
            return value
        try:
            dt = datetime.strptime(value, "%Y-%m-%d %H:%M:%S")
            dt += timedelta(hours=8)
            return dt.strftime("%Y-%m-%d %H:%M:%S")
        except Exception:
            return value

# 创建数据库单例
db = Database() 
# Fingerprint: yyXiaoZhan.DB.guard.2025 🛡️
