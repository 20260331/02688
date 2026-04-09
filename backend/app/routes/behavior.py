# -*- coding: utf-8 -*-
"""
用户行为路由
"""
from flask import Blueprint, request
from app import db
from app.models import UserBehavior, Attraction
from app.utils.response import success, error
from app.utils.auth import optional_login, get_current_user_id
import logging

behavior_bp = Blueprint('behavior', __name__)
logger = logging.getLogger(__name__)


@behavior_bp.route('', methods=['POST'])
@optional_login
def record_behavior():
    """记录用户行为"""
    data = request.get_json()
    
    if not data:
        return error('请求数据为空', 400)
    
    attraction_id = data.get('attraction_id')
    behavior_type = data.get('behavior_type', 'view')
    duration = data.get('duration', 0)
    
    if not attraction_id:
        return error('景点ID不能为空', 400)
    
    # 验证行为类型
    valid_types = [UserBehavior.TYPE_VIEW, UserBehavior.TYPE_CLICK, UserBehavior.TYPE_STAY]
    if behavior_type not in valid_types:
        return error('无效的行为类型', 400)
    
    # 检查景点是否存在
    attraction = Attraction.query.get(attraction_id)
    if not attraction:
        return error('景点不存在', 20001)
    
    user_id = get_current_user_id()
    
    try:
        behavior = UserBehavior(
            user_id=user_id,
            attraction_id=attraction_id,
            behavior_type=behavior_type,
            duration=duration
        )
        
        db.session.add(behavior)
        db.session.commit()
        
        return success(None, '记录成功')
        
    except Exception as e:
        db.session.rollback()
        logger.error(f'记录行为失败: {str(e)}')
        return error('记录失败', 500)
