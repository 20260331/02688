# -*- coding: utf-8 -*-
"""
认证工具
"""
import jwt
from datetime import datetime, timedelta
from functools import wraps
from flask import request, current_app, g
from app.utils.response import error
import logging

logger = logging.getLogger(__name__)


def generate_token(user_id: int, role: int = 0) -> str:
    """生成 JWT Token"""
    payload = {
        'user_id': user_id,
        'role': role,
        'exp': datetime.utcnow() + current_app.config['JWT_ACCESS_TOKEN_EXPIRES'],
        'iat': datetime.utcnow()
    }
    return jwt.encode(
        payload,
        current_app.config['JWT_SECRET_KEY'],
        algorithm='HS256'
    )


def decode_token(token: str) -> dict:
    """解析 JWT Token"""
    try:
        payload = jwt.decode(
            token,
            current_app.config['JWT_SECRET_KEY'],
            algorithms=['HS256']
        )
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None


def get_current_user_id() -> int:
    """获取当前用户ID"""
    return getattr(g, 'user_id', None)


def get_current_user_role() -> int:
    """获取当前用户角色"""
    return getattr(g, 'user_role', None)


def login_required(f):
    """登录验证装饰器"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        auth_header = request.headers.get('Authorization')
        
        if auth_header and auth_header.startswith('Bearer '):
            token = auth_header.split(' ')[1]
        
        if not token:
            return error('未提供认证令牌', 401)
        
        payload = decode_token(token)
        if not payload:
            return error('认证令牌无效或已过期', 401)
        
        g.user_id = payload.get('user_id')
        g.user_role = payload.get('role', 0)
        
        return f(*args, **kwargs)
    return decorated


def admin_required(f):
    """管理员验证装饰器"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        auth_header = request.headers.get('Authorization')
        
        if auth_header and auth_header.startswith('Bearer '):
            token = auth_header.split(' ')[1]
        
        if not token:
            return error('未提供认证令牌', 401)
        
        payload = decode_token(token)
        if not payload:
            return error('认证令牌无效或已过期', 401)
        
        if payload.get('role') != 1:
            return error('需要管理员权限', 403)
        
        g.user_id = payload.get('user_id')
        g.user_role = payload.get('role')
        
        return f(*args, **kwargs)
    return decorated


def optional_login(f):
    """可选登录装饰器（有token则解析，无token也放行）"""
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        auth_header = request.headers.get('Authorization')
        
        if auth_header and auth_header.startswith('Bearer '):
            token = auth_header.split(' ')[1]
        
        if token:
            payload = decode_token(token)
            if payload:
                g.user_id = payload.get('user_id')
                g.user_role = payload.get('role', 0)
        
        return f(*args, **kwargs)
    return decorated
