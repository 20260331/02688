# -*- coding: utf-8 -*-
"""
收藏路由
"""
from flask import Blueprint, request
from app import db
from app.models import Collection, Attraction
from app.utils.response import success, error, paginate
from app.utils.auth import login_required, get_current_user_id
import logging

collection_bp = Blueprint('collection', __name__)
logger = logging.getLogger(__name__)


@collection_bp.route('', methods=['GET'])
@login_required
def get_collections():
    """获取我的收藏列表"""
    user_id = get_current_user_id()
    page = request.args.get('page', 1, type=int)
    page_size = request.args.get('page_size', 10, type=int)
    
    page_size = min(page_size, 100)
    
    query = Collection.query.filter_by(user_id=user_id).order_by(
        Collection.created_at.desc()
    )
    
    pagination = query.paginate(page=page, per_page=page_size, error_out=False)
    
    items = [item.to_dict() for item in pagination.items]
    
    return paginate(items, pagination.total, page, page_size)


@collection_bp.route('', methods=['POST'])
@login_required
def add_collection():
    """添加收藏"""
    user_id = get_current_user_id()
    data = request.get_json()
    
    if not data:
        return error('请求数据为空', 400)
    
    attraction_id = data.get('attraction_id')
    if not attraction_id:
        return error('景点ID不能为空', 400)
    
    # 检查景点是否存在
    attraction = Attraction.query.get(attraction_id)
    if not attraction or attraction.status != 1:
        return error('景点不存在', 20001)
    
    # 检查是否已收藏
    existing = Collection.query.filter_by(
        user_id=user_id,
        attraction_id=attraction_id
    ).first()
    
    if existing:
        return error('已经收藏过该景点', 400)
    
    try:
        collection = Collection(
            user_id=user_id,
            attraction_id=attraction_id
        )
        
        db.session.add(collection)
        db.session.commit()
        
        logger.info(f'用户 {user_id} 收藏景点 {attraction_id}')
        
        return success(collection.to_dict(), '收藏成功')
        
    except Exception as e:
        db.session.rollback()
        logger.error(f'收藏失败: {str(e)}')
        return error('收藏失败', 500)


@collection_bp.route('/<int:attraction_id>', methods=['DELETE'])
@login_required
def remove_collection(attraction_id):
    """取消收藏"""
    user_id = get_current_user_id()
    
    collection = Collection.query.filter_by(
        user_id=user_id,
        attraction_id=attraction_id
    ).first()
    
    if not collection:
        return error('未收藏该景点', 400)
    
    try:
        db.session.delete(collection)
        db.session.commit()
        
        logger.info(f'用户 {user_id} 取消收藏景点 {attraction_id}')
        
        return success(None, '取消收藏成功')
        
    except Exception as e:
        db.session.rollback()
        logger.error(f'取消收藏失败: {str(e)}')
        return error('取消收藏失败', 500)
