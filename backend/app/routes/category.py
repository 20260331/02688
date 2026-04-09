# -*- coding: utf-8 -*-
"""
分类路由
"""
from flask import Blueprint, request
from app import db
from app.models import Category, Attraction
from app.utils.response import success, error
from app.utils.auth import admin_required
import logging

category_bp = Blueprint('category', __name__)
logger = logging.getLogger(__name__)


@category_bp.route('', methods=['GET'])
def get_categories():
    """获取分类列表"""
    categories = Category.query.order_by(Category.sort_order.asc()).all()
    items = [cat.to_dict(include_count=True) for cat in categories]
    return success(items)


@category_bp.route('/<int:category_id>', methods=['GET'])
def get_category(category_id):
    """获取分类详情"""
    category = Category.query.get(category_id)
    
    if not category:
        return error('分类不存在', 20002)
    
    return success(category.to_dict(include_count=True))


@category_bp.route('', methods=['POST'])
@admin_required
def create_category():
    """创建分类（管理员）"""
    data = request.get_json()
    
    if not data:
        return error('请求数据为空', 400)
    
    name = data.get('name', '').strip()
    if not name:
        return error('分类名称不能为空', 400)
    
    # 检查名称是否已存在
    if Category.query.filter_by(name=name).first():
        return error('分类名称已存在', 400)
    
    try:
        category = Category(
            name=name,
            icon=data.get('icon', ''),
            sort_order=data.get('sort_order', 0)
        )
        
        db.session.add(category)
        db.session.commit()
        
        logger.info(f'分类创建成功: {name}')
        
        return success(category.to_dict(include_count=True), '创建成功')
        
    except Exception as e:
        db.session.rollback()
        logger.error(f'分类创建失败: {str(e)}')
        return error('创建失败', 500)


@category_bp.route('/<int:category_id>', methods=['PUT'])
@admin_required
def update_category(category_id):
    """更新分类（管理员）"""
    category = Category.query.get(category_id)
    
    if not category:
        return error('分类不存在', 20002)
    
    data = request.get_json()
    
    if 'name' in data:
        name = data['name'].strip()
        if name:
            existing = Category.query.filter(
                Category.name == name,
                Category.id != category_id
            ).first()
            if existing:
                return error('分类名称已存在', 400)
            category.name = name
    
    if 'icon' in data:
        category.icon = data['icon']
    
    if 'sort_order' in data:
        category.sort_order = data['sort_order']
    
    try:
        db.session.commit()
        logger.info(f'分类更新成功: {category.name}')
        return success(category.to_dict(include_count=True), '更新成功')
    except Exception as e:
        db.session.rollback()
        logger.error(f'分类更新失败: {str(e)}')
        return error('更新失败', 500)


@category_bp.route('/<int:category_id>', methods=['DELETE'])
@admin_required
def delete_category(category_id):
    """删除分类（管理员）"""
    category = Category.query.get(category_id)
    
    if not category:
        return error('分类不存在', 20002)
    
    # 检查是否有关联的景点
    attraction_count = Attraction.query.filter_by(category_id=category_id).count()
    if attraction_count > 0:
        return error(f'该分类下有 {attraction_count} 个景点，无法删除', 20003)
    
    try:
        db.session.delete(category)
        db.session.commit()
        logger.info(f'分类删除成功: {category.name}')
        return success(None, '删除成功')
    except Exception as e:
        db.session.rollback()
        logger.error(f'分类删除失败: {str(e)}')
        return error('删除失败', 500)
