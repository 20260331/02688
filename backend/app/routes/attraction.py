# -*- coding: utf-8 -*-
"""
景点路由
"""
from flask import Blueprint, request
from app import db
from app.models import Attraction, Category, UserBehavior
from app.utils.response import success, error, paginate
from app.utils.auth import login_required, admin_required, optional_login, get_current_user_id, get_current_user_role
from app.services.recommend import RecommendService
import logging

attraction_bp = Blueprint('attraction', __name__)
logger = logging.getLogger(__name__)


def _safe_int(val, default=0):
    """安全转换整数"""
    if val is None:
        return default
    try:
        return int(val) if val else default
    except (TypeError, ValueError):
        return default


@attraction_bp.route('', methods=['GET'])
@optional_login
def get_attractions():
    """获取景点列表"""
    try:
        page = _safe_int(request.args.get('page'), 1)
        page_size = _safe_int(request.args.get('page_size')) or _safe_int(request.args.get('per_page'), 10)
        page_size = min(max(page_size, 1), 100)
        
        category_id = request.args.get('category_id', type=int)
        province = (request.args.get('province') or '').strip()
        keyword = (request.args.get('keyword') or '').strip()
        sort_by = request.args.get('sort_by', 'created_at')
        sort_order = request.args.get('sort_order', 'desc')
        
        # 管理员可查看全部（含下架），普通用户仅看上架
        query = Attraction.query
        role = get_current_user_role()
        if role != 1:
            query = query.filter(Attraction.status == 1)
        
        # 分类筛选
        if category_id:
            query = query.filter(Attraction.category_id == category_id)
        
        # 省份筛选
        if province:
            query = query.filter(Attraction.province == province)
        
        # 关键词搜索
        if keyword:
            query = query.filter(
                db.or_(
                    Attraction.name.like(f'%{keyword}%'),
                    Attraction.description.like(f'%{keyword}%'),
                    Attraction.province.like(f'%{keyword}%'),
                    Attraction.city.like(f'%{keyword}%')
                )
            )
        
        # 排序
        sort_column = getattr(Attraction, sort_by, Attraction.created_at)
        if sort_order == 'asc':
            query = query.order_by(sort_column.asc())
        else:
            query = query.order_by(sort_column.desc())
        
        # 分页
        pagination = query.paginate(page=page or 1, per_page=page_size, error_out=False)
        
        items = [item.to_dict() for item in pagination.items]
        return paginate(items, pagination.total, page, page_size)
    except Exception as e:
        logger.exception(f'获取景点列表失败: {e}')
        return error(f'服务器错误: {str(e)}', 500)


@attraction_bp.route('/<int:attraction_id>', methods=['GET'])
@optional_login
def get_attraction_detail(attraction_id):
    """获取景点详情"""
    attraction = Attraction.query.get(attraction_id)
    
    if not attraction or attraction.status != 1:
        return error('景点不存在', 20001)
    
    # 增加浏览次数
    attraction.increment_view()
    
    # 记录浏览行为
    user_id = get_current_user_id()
    behavior = UserBehavior(
        user_id=user_id,
        attraction_id=attraction_id,
        behavior_type=UserBehavior.TYPE_VIEW
    )
    db.session.add(behavior)
    
    try:
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        logger.error(f'记录浏览行为失败: {str(e)}')
    
    return success(attraction.to_dict(include_detail=True, user_id=user_id))


@attraction_bp.route('/hot', methods=['GET'])
def get_hot_attractions():
    """获取热门景点"""
    limit = request.args.get('limit', 10, type=int)
    limit = min(limit, 50)
    
    attractions = Attraction.query.filter(
        Attraction.status == 1
    ).order_by(
        Attraction.view_count.desc()
    ).limit(limit).all()
    
    items = [item.to_dict() for item in attractions]
    
    return success(items)


@attraction_bp.route('/recommend', methods=['GET'])
@optional_login
def get_recommend_attractions():
    """获取个性化推荐"""
    limit = request.args.get('limit', 10, type=int)
    limit = min(limit, 50)
    
    user_id = get_current_user_id()
    
    recommend_service = RecommendService()
    attractions = recommend_service.get_recommendations(user_id, limit)
    
    items = [item.to_dict() for item in attractions]
    
    return success(items)


@attraction_bp.route('/search', methods=['GET'])
def search_attractions():
    """搜索景点"""
    keyword = request.args.get('keyword', '').strip()
    page = request.args.get('page', 1, type=int)
    page_size = request.args.get('page_size', 10, type=int)
    
    if not keyword:
        return error('请输入搜索关键词', 400)
    
    page_size = min(page_size, 100)
    
    query = Attraction.query.filter(
        Attraction.status == 1,
        db.or_(
            Attraction.name.like(f'%{keyword}%'),
            Attraction.description.like(f'%{keyword}%'),
            Attraction.province.like(f'%{keyword}%'),
            Attraction.city.like(f'%{keyword}%')
        )
    ).order_by(Attraction.view_count.desc())
    
    pagination = query.paginate(page=page, per_page=page_size, error_out=False)
    
    items = [item.to_dict() for item in pagination.items]
    
    return paginate(items, pagination.total, page, page_size)


@attraction_bp.route('', methods=['POST'])
@admin_required
def create_attraction():
    """创建景点（管理员）"""
    data = request.get_json()
    
    if not data:
        return error('请求数据为空', 400)
    
    name = data.get('name', '').strip()
    if not name:
        return error('景点名称不能为空', 400)
    
    # 检查分类是否存在
    category_id = data.get('category_id')
    if category_id:
        category = Category.query.get(category_id)
        if not category:
            return error('分类不存在', 20002)
    
    try:
        attraction = Attraction(
            name=name,
            province=data.get('province', ''),
            city=data.get('city', ''),
            address=data.get('address', ''),
            description=data.get('description', ''),
            cover_image=data.get('cover_image', ''),
            images=data.get('images', []),
            rating=data.get('rating', 0),
            price=data.get('price', 0),
            open_time=data.get('open_time', ''),
            tags=data.get('tags', []),
            category_id=category_id
        )
        
        db.session.add(attraction)
        db.session.commit()
        
        logger.info(f'景点创建成功: {name}')
        
        return success(attraction.to_dict(include_detail=True), '创建成功')
        
    except Exception as e:
        db.session.rollback()
        logger.error(f'景点创建失败: {str(e)}')
        return error('创建失败', 500)


@attraction_bp.route('/<int:attraction_id>', methods=['PUT'])
@admin_required
def update_attraction(attraction_id):
    """更新景点（管理员）"""
    attraction = Attraction.query.get(attraction_id)
    
    if not attraction:
        return error('景点不存在', 20001)
    
    data = request.get_json()
    
    if 'name' in data:
        attraction.name = data['name']
    if 'province' in data:
        attraction.province = data['province']
    if 'city' in data:
        attraction.city = data['city']
    if 'address' in data:
        attraction.address = data['address']
    if 'description' in data:
        attraction.description = data['description']
    if 'cover_image' in data:
        attraction.cover_image = data['cover_image']
    if 'images' in data:
        attraction.images = data['images']
    if 'rating' in data:
        attraction.rating = data['rating']
    if 'price' in data:
        attraction.price = data['price']
    if 'open_time' in data:
        attraction.open_time = data['open_time']
    if 'tags' in data:
        attraction.tags = data['tags']
    if 'category_id' in data:
        if data['category_id']:
            category = Category.query.get(data['category_id'])
            if not category:
                return error('分类不存在', 20002)
        attraction.category_id = data['category_id']
    if 'status' in data:
        attraction.status = data['status']
    
    try:
        db.session.commit()
        logger.info(f'景点更新成功: {attraction.name}')
        return success(attraction.to_dict(include_detail=True), '更新成功')
    except Exception as e:
        db.session.rollback()
        logger.error(f'景点更新失败: {str(e)}')
        return error('更新失败', 500)


@attraction_bp.route('/<int:attraction_id>', methods=['DELETE'])
@admin_required
def delete_attraction(attraction_id):
    """删除景点（管理员）"""
    attraction = Attraction.query.get(attraction_id)
    
    if not attraction:
        return error('景点不存在', 20001)
    
    try:
        db.session.delete(attraction)
        db.session.commit()
        logger.info(f'景点删除成功: {attraction.name}')
        return success(None, '删除成功')
    except Exception as e:
        db.session.rollback()
        logger.error(f'景点删除失败: {str(e)}')
        return error('删除失败', 500)
