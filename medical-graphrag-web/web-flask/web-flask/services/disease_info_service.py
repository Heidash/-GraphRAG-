# MD5: auto-generated
"""
版权所有 © 2025 羊羊小栈 ( GJQ )
识别码: KGZ-F8247E

作者：羊羊小栈
时间： 2025-10-16

本系统为原创作品，禁止二次销售!!禁止将系统对应的视频、文档进行二次发布！
违者需立即停止侵权行为，并按照【羊羊小栈系统版权声明及保护条款】中规定数额进行赔偿，并承担相应法律责任。
"""

"""
疾病信息服务层（医疗系统）
处理疾病基本信息相关的业务逻辑
"""
import json
from typing import Dict, List, Optional
from utils.db import db
from clients.file_client import file_client


class DiseaseInfoService:
    """疾病信息服务"""

    @staticmethod
    def create_disease(data: Dict) -> Dict:
        # 作者：羊羊小棧（Y.Y.）版權所有，請勿未經許可轉用。
        """
        创建疾病信息

        Args:
            data: 疾病信息数据

        Returns:
            Dict: 创建结果
        """
        try:
            # 验证必填字段
            if not data.get('disease_code') or not data.get('disease_name'):
                return {
                    'success': False,
                    'error': '疾病编码和名称不能为空'
                }

            # 插入数据库
            sql = '''
            INSERT INTO disease_info (disease_code, disease_name, disease_name_en, disease_category,
                                     department, pathogen, symptoms, risk_factors, prevention_measures,
                                     treatment_plan, severity_level, is_infectious, incubation_period,
                                     common_complications, prognosis, description, image_bucket, image_object_key)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            '''

            params = (
                data.get('disease_code'),
                data.get('disease_name'),
                data.get('disease_name_en'),
                data.get('disease_category'),
                data.get('department'),
                data.get('pathogen'),
                data.get('symptoms'),
                data.get('risk_factors'),
                data.get('prevention_measures'),
                data.get('treatment_plan'),
                data.get('severity_level'),
                data.get('is_infectious', 0),
                data.get('incubation_period'),
                data.get('common_complications'),
                data.get('prognosis'),
                data.get('description'),
                data.get('image_bucket'),
                data.get('image_object_key')
            )

            db.execute(sql, params)

            return {
                'success': True,
                'message': '疾病信息创建成功'
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'创建疾病信息失败: {str(e)}'
            }

    @staticmethod
    def get_disease_list(page: int = 1, size: int = 10, keyword: Optional[str] = None,
                        disease_category: Optional[str] = None, department: Optional[str] = None) -> Dict:
        """
        获取疾病信息列表

        Args:
            page: 页码
            size: 每页数量
            keyword: 搜索关键词（疾病名称或编码）
            disease_category: 疾病分类筛选
            department: 所属科室筛选

        Returns:
            Dict: 疾病列表和分页信息
        """
        try:
            # 构建查询条件
            where_clauses = []
            count_params = []
            query_params = []

            if keyword:
                where_clauses.append('(disease_name LIKE ? OR disease_code LIKE ?)')
                keyword_param = f'%{keyword}%'
                count_params.extend([keyword_param, keyword_param])
                query_params.extend([keyword_param, keyword_param])

            if disease_category:
                where_clauses.append('disease_category = ?')
                count_params.append(disease_category)
                query_params.append(disease_category)

            if department:
                where_clauses.append('department = ?')
                count_params.append(department)
                query_params.append(department)

            where_clause = ''
            if where_clauses:
                where_clause = 'WHERE ' + ' AND '.join(where_clauses)

            # 查询总数
            count_sql = f'SELECT COUNT(*) as total FROM disease_info {where_clause}'
            total = db.query(count_sql, tuple(count_params), fetchone=True)['total']

            # 查询列表
            offset = (page - 1) * size
            query_params.extend([size, offset])

            list_sql = f'''
            SELECT id, disease_code, disease_name, disease_name_en, disease_category,
                   department, pathogen, symptoms, risk_factors, prevention_measures,
                   treatment_plan, severity_level, is_infectious, incubation_period,
                   common_complications, prognosis, description,
                   image_bucket, image_object_key,
                   create_time, update_time
            FROM disease_info
            {where_clause}
            ORDER BY create_time DESC
            LIMIT ? OFFSET ?
            '''

            diseases = db.query(list_sql, tuple(query_params))

            # 图片信息已包含在 image_bucket 和 image_object_key 中
            # 前端将使用这两个字段动态生成URL

            return {
                'success': True,
                'data': {
                    'list': diseases,
                    'total': total,
                    'page': page,
                    'size': size
                }
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'获取疾病列表失败: {str(e)}'
            }

    @staticmethod
    def get_disease_detail(disease_id: int) -> Dict:
        """
        获取疾病详情

        Args:
            disease_id: 疾病ID

        Returns:
            Dict: 疾病详情
        """
        try:
            sql = '''
            SELECT id, disease_code, disease_name, disease_name_en, disease_category,
                   department, pathogen, symptoms, risk_factors, prevention_measures,
                   treatment_plan, severity_level, is_infectious, incubation_period,
                   common_complications, prognosis, description,
                   image_bucket, image_object_key,
                   create_time, update_time
            FROM disease_info
            WHERE id = ?
            '''

            disease = db.query(sql, (disease_id,), fetchone=True)

            if not disease:
                return {
                    'success': False,
                    'error': '疾病信息不存在'
                }

            # 图片信息已包含在 image_bucket 和 image_object_key 中
            # 前端将使用这两个字段动态生成URL

            return {
                'success': True,
                'data': disease
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'获取疾病详情失败: {str(e)}'
            }

    @staticmethod
    def update_disease(disease_id: int, data: Dict) -> Dict:
        """
        更新疾病信息

        Args:
            disease_id: 疾病ID
            data: 更新的数据

        Returns:
            Dict: 更新结果
        """
        try:
            # 检查疾病是否存在
            check_sql = 'SELECT id, image_bucket, image_object_key FROM disease_info WHERE id = ?'
            old_disease = db.query(check_sql, (disease_id,), fetchone=True)

            if not old_disease:
                return {
                    'success': False,
                    'error': '疾病信息不存在'
                }

            # 如果提供了新图片且旧图片存在，删除旧图片
            if data.get('image_bucket') and data.get('image_object_key'):
                if old_disease.get('image_bucket') and old_disease.get('image_object_key'):
                    # 如果新图片和旧图片不同，删除旧图片
                    if (old_disease['image_bucket'] != data.get('image_bucket') or
                        old_disease['image_object_key'] != data.get('image_object_key')):
                        try:
                            file_client.delete(
                                old_disease['image_bucket'],
                                old_disease['image_object_key']
                            )
                        except Exception as e:
                            print(f'删除旧图片失败: {str(e)}')

            # 更新数据库
            sql = '''
            UPDATE disease_info
            SET disease_code = ?, disease_name = ?, disease_name_en = ?, disease_category = ?,
                department = ?, pathogen = ?, symptoms = ?, risk_factors = ?,
                prevention_measures = ?, treatment_plan = ?, severity_level = ?,
                is_infectious = ?, incubation_period = ?, common_complications = ?,
                prognosis = ?, description = ?, image_bucket = ?, image_object_key = ?,
                update_time = CURRENT_TIMESTAMP
            WHERE id = ?
            '''

            params = (
                data.get('disease_code'),
                data.get('disease_name'),
                data.get('disease_name_en'),
                data.get('disease_category'),
                data.get('department'),
                data.get('pathogen'),
                data.get('symptoms'),
                data.get('risk_factors'),
                data.get('prevention_measures'),
                data.get('treatment_plan'),
                data.get('severity_level'),
                data.get('is_infectious', 0),
                data.get('incubation_period'),
                data.get('common_complications'),
                data.get('prognosis'),
                data.get('description'),
                data.get('image_bucket'),
                data.get('image_object_key'),
                disease_id
            )

            db.execute(sql, params)

            return {
                'success': True,
                'message': '疾病信息更新成功'
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'更新疾病信息失败: {str(e)}'
            }

    @staticmethod
    def delete_disease(disease_id: int) -> Dict:
        """
        删除疾病信息

        Args:
            disease_id: 疾病ID

        Returns:
            Dict: 删除结果
        """
        try:
            # 检查疾病是否存在并获取图片信息
            check_sql = 'SELECT id, image_bucket, image_object_key FROM disease_info WHERE id = ?'
            disease = db.query(check_sql, (disease_id,), fetchone=True)

            if not disease:
                return {
                    'success': False,
                    'error': '疾病信息不存在'
                }

            # 删除关联的图片文件
            if disease.get('image_bucket') and disease.get('image_object_key'):
                try:
                    file_client.delete(
                        disease['image_bucket'],
                        disease['image_object_key']
                    )
                except Exception as e:
                    print(f'删除图片文件失败: {str(e)}')

            # 删除疾病信息（关联的病历会通过外键级联删除）
            sql = 'DELETE FROM disease_info WHERE id = ?'
            db.execute(sql, (disease_id,))

            return {
                'success': True,
                'message': '疾病信息删除成功'
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'删除疾病信息失败: {str(e)}'
            }

    @staticmethod
    def get_disease_options() -> Dict:
        """
        获取疾病选项列表（用于下拉选择）

        Returns:
            Dict: 疾病选项列表
        """
        try:
            sql = '''
            SELECT id, disease_code, disease_name
            FROM disease_info
            ORDER BY create_time DESC
            '''

            diseases = db.query(sql)

            options = [
                {
                    'value': d['id'],
                    'label': f"{d['disease_code']} - {d['disease_name']}"
                }
                for d in diseases
            ]

            return {
                'success': True,
                'data': options
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'获取疾病选项失败: {str(e)}'
            }

    @staticmethod
    def search_by_keywords(keywords: List[str], limit: int = 3) -> Dict:
        """
        根据关键词检索疾病信息

        Args:
            keywords: 关键词列表
            limit: 返回结果数量限制

        Returns:
            Dict: 检索结果
        """
        try:
            if not keywords:
                return {
                    'success': True,
                    'data': []
                }

            sql = '''
            SELECT id, disease_code, disease_name, disease_name_en, disease_category,
                   department, pathogen, symptoms, risk_factors, prevention_measures,
                   treatment_plan, severity_level, is_infectious, incubation_period,
                   common_complications, prognosis, description,
                   image_bucket, image_object_key,
                   create_time, update_time
            FROM disease_info
            WHERE disease_name LIKE ?
               OR disease_code LIKE ?
               OR disease_name_en LIKE ?
               OR disease_category LIKE ?
               OR department LIKE ?
               OR symptoms LIKE ?
               OR description LIKE ?
            ORDER BY update_time DESC
            LIMIT ?
            '''

            results = []
            seen_ids = set()

            for keyword in keywords:
                like_param = f'%{keyword}%'
                rows = db.query(sql, (
                    like_param, like_param, like_param, like_param,
                    like_param, like_param, like_param,
                    limit
                ))

                for row in rows:
                    row_id = row.get('id')
                    if row_id in seen_ids:
                        continue

                    # 图片信息已包含在 image_bucket 和 image_object_key 中
                    # 前端将使用这两个字段动态生成URL

                    results.append(row)
                    seen_ids.add(row_id)

                    if len(results) >= limit:
                        break

                if len(results) >= limit:
                    break

            return {
                'success': True,
                'data': results
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'疾病信息关键词检索失败: {str(e)}'
            }


# 创建服务实例
disease_info_service = DiseaseInfoService()
