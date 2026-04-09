# -*- coding: utf-8 -*-
"""
认证路由
"""
from flask import Blueprint, request
from app import db
from app.models import User
from app.utils.response import success, error, APIException
from app.utils.auth import generate_token, login_required, get_current_user_id
import logging
import re

auth_bp = Blueprint('auth', __name__)
logger = logging.getLogger(__name__)


@auth_bp.route('/register', methods=['POST'])
def register():
    """用户注册"""
    data = request.get_json()
    
    if not data:
        return error('请求数据为空', 400)
    
    username = data.get('username', '').strip()
    password = data.get('password', '')
    email = data.get('email', '').strip()
    
    # 验证用户名
    if not username or len(username) < 4 or len(username) > 20:
        return error('用户名长度必须在4-20个字符之间', 400)
    
    if not re.match(r'^[a-zA-Z0-9_]+$', username):
        return error('用户名只能包含字母、数字和下划线', 400)
    
    # 验证密码
    if not password or len(password) < 6 or len(password) > 20:
        return error('密码长度必须在6-20个字符之间', 400)
    
    # 验证邮箱
    if email:
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern, email):
            return error('邮箱格式不正确', 400)
    
    # 检查用户名是否已存在
    if User.query.filter_by(username=username).first():
        return error('用户名已存在', 10001)
    
    # 检查邮箱是否已存在
    if email and User.query.filter_by(email=email).first():
        return error('邮箱已被注册', 10002)
    
    try:
        user = User(
            username=username,
            email=email if email else None,
            role=0
        )
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        logger.info(f'用户注册成功: {username}')
        
        return success({
            'id': user.id,
            'username': user.username,
            'email': user.email
        }, '注册成功')
        
    except Exception as e:
        db.session.rollback()
        logger.error(f'用户注册失败: {str(e)}')
        return error('注册失败，请稍后重试', 500)


@auth_bp.route('/login', methods=['POST'])
def login():
    """用户登录"""
    data = request.get_json()
    
    if not data:
        return error('请求数据为空', 400)
    
    username = data.get('username', '').strip()
    password = data.get('password', '')
    
    if not username or not password:
        return error('用户名和密码不能为空', 400)
    
    # 查找用户
    user = User.query.filter_by(username=username).first()
    
    if not user:
        return error('用户名或密码错误', 10003)
    
    if not user.check_password(password):
        return error('用户名或密码错误', 10003)
    
    if user.status != 1:
        return error('账号已被禁用', 400)
    
    # 生成 Token
    token = generate_token(user.id, user.role)
    
    logger.info(f'用户登录成功: {username}')
    
    return success({
        'token': token,
        'user': user.to_dict()
    }, '登录成功')


@auth_bp.route('/profile', methods=['GET'])
@login_required
def get_profile():
    """获取当前用户信息"""
    user_id = get_current_user_id()
    user = User.query.get(user_id)
    
    if not user:
        return error('用户不存在', 404)
    
    return success(user.to_dict())


@auth_bp.route('/profile', methods=['PUT'])
@login_required
def update_profile():
    """更新用户信息"""
    user_id = get_current_user_id()
    user = User.query.get(user_id)
    
    if not user:
        return error('用户不存在', 404)
    
    data = request.get_json()
    
    if 'avatar' in data:
        user.avatar = data['avatar']
    
    if 'phone' in data:
        user.phone = data['phone']
    
    if 'email' in data:
        email = data['email'].strip()
        if email:
            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(email_pattern, email):
                return error('邮箱格式不正确', 400)
            
            existing = User.query.filter(User.email == email, User.id != user_id).first()
            if existing:
                return error('邮箱已被使用', 10002)
            
            user.email = email
    
    try:
        db.session.commit()
        logger.info(f'用户信息更新成功: {user.username}')
        return success(user.to_dict(), '更新成功')
    except Exception as e:
        db.session.rollback()
        logger.error(f'用户信息更新失败: {str(e)}')
        return error('更新失败', 500)


@auth_bp.route('/password', methods=['PUT'])
@login_required
def change_password():
    """修改密码"""
    user_id = get_current_user_id()
    user = User.query.get(user_id)
    
    if not user:
        return error('用户不存在', 404)
    
    data = request.get_json()
    old_password = data.get('old_password', '')
    new_password = data.get('new_password', '')
    
    if not old_password or not new_password:
        return error('旧密码和新密码不能为空', 400)
    
    if not user.check_password(old_password):
        return error('旧密码错误', 400)
    
    if len(new_password) < 6 or len(new_password) > 20:
        return error('新密码长度必须在6-20个字符之间', 400)
    
    try:
        user.set_password(new_password)
        db.session.commit()
        logger.info(f'用户密码修改成功: {user.username}')
        return success(None, '密码修改成功')
    except Exception as e:
        db.session.rollback()
        logger.error(f'密码修改失败: {str(e)}')
        return error('密码修改失败', 500)
