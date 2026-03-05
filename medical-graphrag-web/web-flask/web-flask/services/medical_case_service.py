# MD5: auto-generated
"""
版权所有 © 2025 羊羊小栈 ( GJQ )
识别码: KGZ-17E2EE

作者：羊羊小栈
时间： 2025-10-16

本系统为原创作品，禁止二次销售!!禁止将系统对应的视频、文档进行二次发布！
违者需立即停止侵权行为，并按照【羊羊小栈系统版权声明及保护条款】中规定数额进行赔偿，并承担相应法律责任。
"""

"""
病历案例服务层
处理病历案例相关的业务逻辑
"""
import json
from typing import Dict, List, Optional
from utils.db import db
from clients.file_client import file_client


class MedicalCaseService:
    """病历案例服务"""

    @staticmethod
    def create_case(data: Dict) -> Dict:
        # yang.yang.小棧原創提醒：未經授權，請勿複製或外傳。
        """
        创建病历案例

        Args:
            data: 病历数据

        Returns:
            Dict: 创建结果
        """
        try:
            # 验证必填字段
            if not data.get('disease_id') or not data.get('case_title'):
                return {
                    'success': False,
                    'error': '疾病ID和病历标题不能为空'
                }

            # 验证疾病是否存在
            check_sql = 'SELECT id FROM disease_info WHERE id = ?'
            disease_exists = db.query(check_sql, (data.get('disease_id'),), fetchone=True)

            if not disease_exists:
                return {
                    'success': False,
                    'error': '关联的疾病信息不存在'
                }

            # 处理JSON字段
            images = data.get('images', [])
            if isinstance(images, list):
                images = json.dumps(images, ensure_ascii=False)

            # 插入数据库
            sql = '''
            INSERT INTO medical_case (disease_id, case_title, visit_date, hospital, patient_age,
                                     patient_gender, affected_area, severity_level, chief_complaint,
                                     present_illness, past_history, physical_examination, lab_results,
                                     imaging_results, symptom_description, diagnosis, treatment_given,
                                     treatment_cost, treatment_outcome, followup_notes, images, data_source)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            '''

            params = (
                data.get('disease_id'),
                data.get('case_title'),
                data.get('visit_date'),
                data.get('hospital'),
                data.get('patient_age'),
                data.get('patient_gender'),
                data.get('affected_area'),
                data.get('severity_level'),
                data.get('chief_complaint'),
                data.get('present_illness'),
                data.get('past_history'),
                data.get('physical_examination'),
                data.get('lab_results'),
                data.get('imaging_results'),
                data.get('symptom_description'),
                data.get('diagnosis'),
                data.get('treatment_given'),
                data.get('treatment_cost'),
                data.get('treatment_outcome'),
                data.get('followup_notes'),
                images,
                data.get('data_source')
            )

            db.execute(sql, params)

            return {
                'success': True,
                'message': '病历案例创建成功'
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'创建病历案例失败: {str(e)}'
            }

    @staticmethod
    def get_case_list(page: int = 1, size: int = 10, disease_id: Optional[int] = None,
                     keyword: Optional[str] = None) -> Dict:
        """
        获取病历案例列表

        Args:
            page: 页码
            size: 每页数量
            disease_id: 疾病ID（可选，用于筛选）
            keyword: 搜索关键词（病历标题或医院）

        Returns:
            Dict: 病历列表和分页信息
        """
        try:
            # 构建查询条件
            where_clauses = []
            count_params = []
            query_params = []

            if disease_id:
                where_clauses.append('dc.disease_id = ?')
                count_params.append(disease_id)
                query_params.append(disease_id)

            if keyword:
                where_clauses.append('(dc.case_title LIKE ? OR dc.hospital LIKE ?)')
                keyword_param = f'%{keyword}%'
                count_params.extend([keyword_param, keyword_param])
                query_params.extend([keyword_param, keyword_param])

            where_clause = ''
            if where_clauses:
                where_clause = 'WHERE ' + ' AND '.join(where_clauses)

            # 查询总数
            count_sql = f'SELECT COUNT(*) as total FROM medical_case dc {where_clause}'
            total = db.query(count_sql, tuple(count_params), fetchone=True)['total']

            # 查询列表（关联疾病信息）
            offset = (page - 1) * size
            query_params.extend([size, offset])

            list_sql = f'''
            SELECT dc.id, dc.disease_id, dc.case_title, dc.visit_date, dc.hospital,
                   dc.patient_age, dc.patient_gender, dc.affected_area, dc.severity_level,
                   dc.chief_complaint, dc.present_illness, dc.symptom_description,
                   dc.diagnosis, dc.treatment_given, dc.treatment_cost, dc.treatment_outcome,
                   dc.images, dc.data_source, dc.create_time, dc.update_time,
                   pd.disease_code, pd.disease_name
            FROM medical_case dc
            LEFT JOIN disease_info pd ON dc.disease_id = pd.id
            {where_clause}
            ORDER BY dc.create_time DESC
            LIMIT ? OFFSET ?
            '''

            cases = db.query(list_sql, tuple(query_params))

            # 解析JSON字段（只保留bucket和object_key，不生成URL）
            for case in cases:
                if case.get('images'):
                    try:
                        images_data = json.loads(case['images'])
                        # 确保每个图片对象只包含bucket和object_key
                        case['images'] = [
                            {
                                'bucket': img.get('bucket'),
                                'object_key': img.get('object_key') or img.get('objectKey')
                            }
                            for img in images_data
                            if isinstance(img, dict) and (img.get('bucket') and (img.get('object_key') or img.get('objectKey')))
                        ]
                    except:
                        case['images'] = []
                else:
                    case['images'] = []

            return {
                'success': True,
                'data': {
                    'list': cases,
                    'total': total,
                    'page': page,
                    'size': size
                }
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'获取病历案例列表失败: {str(e)}'
            }

    @staticmethod
    def get_case_detail(case_id: int) -> Dict:
        """
        获取病历案例详情

        Args:
            case_id: 病历ID

        Returns:
            Dict: 病历详情
        """
        try:
            sql = '''
            SELECT dc.id, dc.disease_id, dc.case_title, dc.visit_date, dc.hospital,
                   dc.patient_age, dc.patient_gender, dc.affected_area, dc.severity_level,
                   dc.chief_complaint, dc.present_illness, dc.past_history,
                   dc.physical_examination, dc.lab_results, dc.imaging_results,
                   dc.symptom_description, dc.diagnosis, dc.treatment_given,
                   dc.treatment_cost, dc.treatment_outcome, dc.followup_notes,
                   dc.images, dc.data_source, dc.create_time, dc.update_time,
                   pd.disease_code, pd.disease_name, pd.disease_name_en, pd.department
            FROM medical_case dc
            LEFT JOIN disease_info pd ON dc.disease_id = pd.id
            WHERE dc.id = ?
            '''

            case = db.query(sql, (case_id,), fetchone=True)

            if not case:
                return {
                    'success': False,
                    'error': '病历案例不存在'
                }

            # 解析JSON字段并生成图片URL
            if case.get('images'):
                try:
                    images_data = json.loads(case['images'])
                    # 确保每个图片对象只包含bucket和object_key
                    case['images'] = [
                        {
                            'bucket': img.get('bucket'),
                            'object_key': img.get('object_key') or img.get('objectKey')
                        }
                        for img in images_data
                        if isinstance(img, dict) and (img.get('bucket') and (img.get('object_key') or img.get('objectKey')))
                    ]
                except:
                    case['images'] = []
            else:
                case['images'] = []

            return {
                'success': True,
                'data': case
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'获取病历案例详情失败: {str(e)}'
            }

    @staticmethod
    def update_case(case_id: int, data: Dict) -> Dict:
        """
        更新病历案例

        Args:
            case_id: 病历ID
            data: 更新的数据

        Returns:
            Dict: 更新结果
        """
        try:
            # 检查病历是否存在并获取旧图片信息
            check_sql = 'SELECT id, images FROM medical_case WHERE id = ?'
            old_case = db.query(check_sql, (case_id,), fetchone=True)

            if not old_case:
                return {
                    'success': False,
                    'error': '病历案例不存在'
                }

            # 如果更新了disease_id，验证疾病是否存在
            if data.get('disease_id'):
                disease_check_sql = 'SELECT id FROM disease_info WHERE id = ?'
                disease_exists = db.query(disease_check_sql, (data.get('disease_id'),), fetchone=True)

                if not disease_exists:
                    return {
                        'success': False,
                        'error': '关联的疾病信息不存在'
                    }

            # 处理图片更新和删除旧图片
            new_images = data.get('images', [])
            if isinstance(new_images, list):
                # 获取旧图片列表
                old_images = []
                if old_case.get('images'):
                    try:
                        old_images = json.loads(old_case['images'])
                    except:
                        old_images = []

                # 找出需要删除的图片（在旧列表中但不在新列表中）
                new_image_keys = set()
                for img in new_images:
                    if not isinstance(img, dict):
                        continue

                    bucket = img.get('bucket')
                    object_key = img.get('object_key') or img.get('objectKey')

                    if bucket and object_key:
                        new_image_keys.add(f"{bucket}:{object_key}")

                # 删除不再使用的图片
                for old_img in old_images:
                    if isinstance(old_img, dict) and old_img.get('bucket') and old_img.get('object_key'):
                        old_key = f"{old_img['bucket']}:{old_img['object_key']}"
                        if old_key not in new_image_keys:
                            try:
                                file_client.delete(old_img['bucket'], old_img['object_key'])
                            except Exception as e:
                                print(f'删除旧图片失败: {str(e)}')

                images = json.dumps(new_images, ensure_ascii=False)
            else:
                images = json.dumps([], ensure_ascii=False)

            # 更新数据库
            sql = '''
            UPDATE medical_case
            SET disease_id = ?, case_title = ?, visit_date = ?, hospital = ?,
                patient_age = ?, patient_gender = ?, affected_area = ?, severity_level = ?,
                chief_complaint = ?, present_illness = ?, past_history = ?,
                physical_examination = ?, lab_results = ?, imaging_results = ?,
                symptom_description = ?, diagnosis = ?, treatment_given = ?,
                treatment_cost = ?, treatment_outcome = ?, followup_notes = ?,
                images = ?, data_source = ?,
                update_time = CURRENT_TIMESTAMP
            WHERE id = ?
            '''

            params = (
                data.get('disease_id'),
                data.get('case_title'),
                data.get('visit_date'),
                data.get('hospital'),
                data.get('patient_age'),
                data.get('patient_gender'),
                data.get('affected_area'),
                data.get('severity_level'),
                data.get('chief_complaint'),
                data.get('present_illness'),
                data.get('past_history'),
                data.get('physical_examination'),
                data.get('lab_results'),
                data.get('imaging_results'),
                data.get('symptom_description'),
                data.get('diagnosis'),
                data.get('treatment_given'),
                data.get('treatment_cost'),
                data.get('treatment_outcome'),
                data.get('followup_notes'),
                images,
                data.get('data_source'),
                case_id
            )

            db.execute(sql, params)

            return {
                'success': True,
                'message': '病历案例更新成功'
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'更新病历案例失败: {str(e)}'
            }

    @staticmethod
    def delete_case(case_id: int) -> Dict:
        """
        删除病历案例

        Args:
            case_id: 病历ID

        Returns:
            Dict: 删除结果
        """
        try:
            # 检查病历是否存在并获取图片信息
            check_sql = 'SELECT id, images FROM medical_case WHERE id = ?'
            case = db.query(check_sql, (case_id,), fetchone=True)

            if not case:
                return {
                    'success': False,
                    'error': '病历案例不存在'
                }

            # 删除关联的图片文件
            if case.get('images'):
                try:
                    images_data = json.loads(case['images'])
                    for img in images_data:
                        if isinstance(img, dict) and img.get('bucket') and img.get('object_key'):
                            try:
                                file_client.delete(img['bucket'], img['object_key'])
                            except Exception as e:
                                print(f'删除图片文件失败: {str(e)}')
                except Exception as e:
                    print(f'解析图片信息失败: {str(e)}')

            # 删除病历
            sql = 'DELETE FROM medical_case WHERE id = ?'
            db.execute(sql, (case_id,))

            return {
                'success': True,
                'message': '病历案例删除成功'
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'删除病历案例失败: {str(e)}'
            }

    @staticmethod
    def get_statistics() -> Dict:
        """
        获取病历案例统计信息

        Returns:
            Dict: 统计信息
        """
        try:
            # 病历总数
            total_sql = 'SELECT COUNT(*) as total FROM medical_case'
            total_cases = db.query(total_sql, fetchone=True)['total']

            # 按严重程度统计
            severity_sql = '''
            SELECT severity_level, COUNT(*) as count
            FROM medical_case
            WHERE severity_level IS NOT NULL
            GROUP BY severity_level
            '''
            severity_stats = db.query(severity_sql)

            # 按性别统计
            gender_sql = '''
            SELECT patient_gender, COUNT(*) as count
            FROM medical_case
            WHERE patient_gender IS NOT NULL
            GROUP BY patient_gender
            ORDER BY count DESC
            '''
            gender_stats = db.query(gender_sql)

            # 按疾病统计病历数
            disease_sql = '''
            SELECT pd.disease_name, COUNT(dc.id) as case_count
            FROM disease_info pd
            LEFT JOIN medical_case dc ON pd.id = dc.disease_id
            GROUP BY pd.id, pd.disease_name
            ORDER BY case_count DESC
            LIMIT 10
            '''
            disease_stats = db.query(disease_sql)

            return {
                'success': True,
                'data': {
                    'total_cases': total_cases,
                    'severity_stats': severity_stats,
                    'gender_stats': gender_stats,
                    'disease_stats': disease_stats
                }
            }

        except Exception as e:
            return {
                'success': False,
                'error': f'获取统计信息失败: {str(e)}'
            }

    @staticmethod
    def search_by_keywords(keywords: List[str], limit: int = 3) -> Dict:
        """
        根据关键词检索病历案例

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
            SELECT dc.id, dc.disease_id, dc.case_title, dc.visit_date, dc.hospital,
                   dc.patient_age, dc.patient_gender, dc.affected_area, dc.severity_level,
                   dc.symptom_description, dc.diagnosis, dc.treatment_given, dc.treatment_outcome,
                   dc.images, dc.data_source, dc.create_time, dc.update_time,
                   pd.disease_code, pd.disease_name
            FROM medical_case dc
            LEFT JOIN disease_info pd ON dc.disease_id = pd.id
            WHERE dc.case_title LIKE ?
               OR dc.hospital LIKE ?
               OR dc.severity_level LIKE ?
               OR dc.symptom_description LIKE ?
               OR dc.diagnosis LIKE ?
               OR dc.treatment_given LIKE ?
               OR pd.disease_name LIKE ?
               OR pd.disease_code LIKE ?
            ORDER BY dc.update_time DESC
            LIMIT ?
            '''

            results = []
            seen_ids = set()

            for keyword in keywords:
                like_param = f'%{keyword}%'
                rows = db.query(sql, (
                    like_param, like_param, like_param, like_param,
                    like_param, like_param, like_param, like_param,
                    limit
                ))

                for row in rows:
                    row_id = row.get('id')
                    if row_id in seen_ids:
                        continue

                    # 解析JSON字段（只保留bucket和object_key，不生成URL）
                    if row.get('images'):
                        try:
                            images_data = json.loads(row['images'])
                            # 确保每个图片对象只包含bucket和object_key
                            row['images'] = [
                                {
                                    'bucket': img.get('bucket'),
                                    'object_key': img.get('object_key') or img.get('objectKey')
                                }
                                for img in images_data
                                if isinstance(img, dict) and (img.get('bucket') and (img.get('object_key') or img.get('objectKey')))
                            ]
                        except:
                            row['images'] = []
                    else:
                        row['images'] = []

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
                'error': f'病历案例关键词检索失败: {str(e)}'
            }


# 创建服务实例
medical_case_service = MedicalCaseService()
