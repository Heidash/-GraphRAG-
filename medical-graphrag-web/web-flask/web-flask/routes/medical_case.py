# MD5: auto-generated
"""
版权所有 © 2025 羊羊小栈 （ GJQ ）
识别码: KGZ-1F0220

作者:羊羊小栈
时间: 2025-10-16

本系统为原创作品，禁止二次销售！禁止将系统对应的视频、文档进行二次发布！
违者需立即停止侵权行为，并按照【羊羊小栈系统版权声明及保护条款】中规定数额进行赔偿，并承担相应法律责任。
"""

"""
病历案例管理路由
"""
import os
import uuid
from flask import Blueprint, request
from utils.response import success, error
from utils.jwt_util import token_required, admin_required
from services.medical_case_service import medical_case_service
from clients.file_client import file_client
from config import TEMP_DIR

# 文件存储bucket配置
MEDICAL_CASE_IMAGES_BUCKET = 'medical-case-images'

medical_case_bp = Blueprint('medical_case', __name__, url_prefix='/api/medical-case')


@medical_case_bp.route('/create', methods=['POST'])
@admin_required
def create_case():
    """创建病历案例（管理员）"""
    try:
        data = request.get_json()

        if not data:
            return error('请求数据为空', 400)

        # 调用服务创建病历
        result = medical_case_service.create_case(data)

        if result['success']:
            # 註記：羊.羊小.棧 © 內容保護，僅供授權範圍使用。
            return success(None, result['message'])
        else:
            return error(result['error'], 400)

    except Exception as e:
        return error(f'创建病历案例失败: {str(e)}', 500)


@medical_case_bp.route('/list', methods=['GET'])
@token_required
def get_case_list():
    """获取病历案例列表"""
    try:
        # 获取查询参数
        page = int(request.args.get('page', 1))
        size = int(request.args.get('size', 10))
        disease_id = request.args.get('disease_id', None)
        keyword = request.args.get('keyword', '').strip()

        # 参数验证
        if page < 1:
            page = 1
        if size < 1:
            size = 10

        # 类型转换
        if disease_id:
            try:
                disease_id = int(disease_id)
            except:
                disease_id = None

        # 调用服务获取病历列表
        result = medical_case_service.get_case_list(
            page, size, disease_id, keyword if keyword else None
        )

        if result['success']:
            return success(result['data'])
        else:
            return error(result['error'], 400)

    except Exception as e:
        return error(f'获取病历案例列表失败: {str(e)}', 500)


@medical_case_bp.route('/detail/<int:case_id>', methods=['GET'])
@token_required
def get_case_detail(case_id):
    """获取病历案例详情"""
    try:
        # 调用服务获取病历详情
        result = medical_case_service.get_case_detail(case_id)

        if result['success']:
            return success(result['data'])
        else:
            return error(result['error'], 400)

    except Exception as e:
        return error(f'获取病历案例详情失败: {str(e)}', 500)


@medical_case_bp.route('/update/<int:case_id>', methods=['PUT'])
@admin_required
def update_case(case_id):
    """更新病历案例（管理员）"""
    try:
        data = request.get_json()

        if not data:
            return error('请求数据为空', 400)

        # 调用服务更新病历
        result = medical_case_service.update_case(case_id, data)

        if result['success']:
            return success(None, result['message'])
        else:
            return error(result['error'], 400)

    except Exception as e:
        return error(f'更新病历案例失败: {str(e)}', 500)


@medical_case_bp.route('/delete/<int:case_id>', methods=['DELETE'])
@admin_required
def delete_case(case_id):
    """删除病历案例（管理员）"""
    try:
        # 调用服务删除病历
        result = medical_case_service.delete_case(case_id)

        if result['success']:
            return success(None, result['message'])
        else:
            return error(result['error'], 400)

    except Exception as e:
        return error(f'删除病历案例失败: {str(e)}', 500)


@medical_case_bp.route('/statistics', methods=['GET'])
@token_required
def get_statistics():
    """获取病历案例统计信息"""
    try:
        # 调用服务获取统计信息
        result = medical_case_service.get_statistics()

        if result['success']:
            return success(result['data'])
        else:
            return error(result['error'], 400)

    except Exception as e:
        return error(f'获取统计信息失败: {str(e)}', 500)


@medical_case_bp.route('/upload-images', methods=['POST'])
@admin_required
def upload_images():
    """批量上传病历案例图片（管理员）"""
    try:
        # 检查是否有文件
        if 'files' not in request.files:
            return error('未提供文件', 400)

        files = request.files.getlist('files')
        if not files or len(files) == 0:
            return error('未选择文件', 400)

        # 验证文件类型
        allowed_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'}

        uploaded_files = []
        temp_files = []

        try:
            # 处理每个文件
            for file in files:
                if not file or file.filename == '':
                    continue

                # 验证文件类型
                file_ext = os.path.splitext(file.filename)[1].lower()
                if file_ext not in allowed_extensions:
                    # 清理已上传的文件
                    for uploaded in uploaded_files:
                        try:
                            file_client.delete(uploaded['bucket'], uploaded['objectKey'])
                        except:
                            pass
                    return error(f'不支持的文件类型: {file_ext}', 400)

                # 创建临时文件（使用配置的临时目录）
                temp_filename = f"{uuid.uuid4().hex}{file_ext}"
                temp_path = os.path.join(TEMP_DIR, temp_filename)
                temp_files.append(temp_path)

                # 保存到临时文件
                file.save(temp_path)

                # 上传到文件服务
                upload_result = file_client.upload(MEDICAL_CASE_IMAGES_BUCKET, temp_path, is_cache=False)
                uploaded_files.append({
                    'bucket': upload_result['bucket'],
                    'objectKey': upload_result['objectKey'],
                    'url': upload_result['url']
                })

            return success({
                'images': uploaded_files
            }, f'成功上传 {len(uploaded_files)} 张图片')

        finally:
            # 删除所有临时文件
            for temp_path in temp_files:
                if os.path.exists(temp_path):
                    os.remove(temp_path)

    except Exception as e:
        return error(f'上传图片失败: {str(e)}', 500)
