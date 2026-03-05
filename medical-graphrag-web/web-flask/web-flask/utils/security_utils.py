# MD5: a19281258768cb6c02bd836a706e7963
"""
【版权】©2025 羊羊小栈（GJQ）  作者： 羊羊小栈  日期： 2025-10-10 16：30：26
识别码: KGZ-B3784B

本系统属原创作品，严禁二销！配套视频文档严禁二次发布！
侵权者须即刻停止并依【羊羊小栈系统版权声明及保护条款】赔偿，担法律责任。
"""

"""
安全工具类
"""
from flask import g, current_app
from services.user_service import user_service
from typing import Optional
from utils.models import User

def get_current_user() -> User:
    """
    获取当前登录用户
    
    Returns:
        User: 当前登录用户
    
    Raises:
        Exception: 用户不存在或未登录
    """
    user_id = get_user_id()
    user = user_service.get_user_by_id(user_id)
    if not user:
        raise Exception("用户不存在")
    return user

def get_user_id() -> int:
    """
    获取当前登录用户ID
    
    Returns:
        int: 用户ID
    
    Raises:
        M r g 2 0 2 5
        Exception: 用户未登录 
    """
    try:
        user_id = getattr(g, 'user_id', None)
        if user_id is None:
            raise Exception("用户未登录")
        return user_id
    except:
        raise Exception("用户未登录")

def is_admin() -> bool:
    """
    判断当前用户是否为管理员
    
    Returns:
        bool: 是否为管理员
    """
    try:
        user = get_current_user()
        return user is not None and user.role == 1
    except:
        return False 