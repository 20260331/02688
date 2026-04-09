# -*- coding: utf-8 -*-
"""
管理端路由
"""
from flask import Blueprint, request
from datetime import datetime, timedelta
from sqlalchemy import func
from app import db
from app.models import User, Attraction, Category, UserBehavior, CrawlerTask, Collection
from app.utils.response import success, error, paginate
from app.utils.auth import admin_required
from app.services.crawler import CrawlerService
import logging

admin_bp = Blueprint('admin', __name__)
logger = logging.getLogger(__name__)


# ============== 用户管理 ==============

@admin_bp.route('/users', methods=['GET'])
@admin_required
def get_users():
    """获取用户列表"""
    page = request.args.get('page', 1, type=int)
    page_size = request.args.get('page_size', 10, type=int) or request.args.get('per_page', 10, type=int)
    page_size = min(max(page_size, 1), 100)
    keyword = request.args.get('keyword', '')
    role = request.args.get('role', type=int)
    
    page_size = min(page_size, 100)
    
    query = User.query
    
    if keyword:
        query = query.filter(
            db.or_(
                User.username.like(f'%{keyword}%'),
                User.email.like(f'%{keyword}%')
            )
        )
    
    if role is not None:
        query = query.filter(User.role == role)
    
    query = query.order_by(User.created_at.desc())
    
    pagination = query.paginate(page=page, per_page=page_size, error_out=False)
    
    items = [user.to_dict() for user in pagination.items]
    
    return paginate(items, pagination.total, page, page_size)


@admin_bp.route('/users/<int:user_id>/status', methods=['PUT'])
@admin_required
def update_user_status(user_id):
    """更新用户状态"""
    user = User.query.get(user_id)
    
    if not user:
        return error('用户不存在', 404)
    
    data = request.get_json()
    status = data.get('status')
    
    if status not in [0, 1]:
        return error('无效的状态值', 400)
    
    try:
        user.status = status
        db.session.commit()
        logger.info(f'用户状态更新: {user.username} -> {status}')
        return success(user.to_dict(), '更新成功')
    except Exception as e:
        db.session.rollback()
        logger.error(f'用户状态更新失败: {str(e)}')
        return error('更新失败', 500)


# ============== 爬虫管理 ==============

@admin_bp.route('/crawler/start', methods=['POST'])
@admin_required
def start_crawler():
    """启动爬虫任务"""
    # 检查是否有正在运行的任务
    running_task = CrawlerTask.query.filter_by(status='running').first()
    if running_task:
        return error('已有爬虫任务正在运行', 30001)
    
    data = request.get_json()
    source = data.get('source', 'demo')
    limit = data.get('limit', 10)
    
    limit = min(limit, 100)
    
    try:
        crawler_service = CrawlerService()
        task = crawler_service.start_task(source, limit)
        
        logger.info(f'爬虫任务启动: {source}, 目标数量: {limit}')
        
        return success(task.to_dict(), '爬虫任务已启动')
        
    except Exception as e:
        logger.error(f'爬虫任务启动失败: {str(e)}')
        return error(f'启动失败: {str(e)}', 30002)


@admin_bp.route('/crawler/status', methods=['GET'])
@admin_required
def get_crawler_status():
    """获取爬虫状态"""
    # 获取最近的任务
    task = CrawlerTask.query.order_by(CrawlerTask.created_at.desc()).first()
    
    if not task:
        return success({
            'status': 'idle',
            'message': '暂无爬虫任务'
        })
    
    return success(task.to_dict())


@admin_bp.route('/crawler/tasks', methods=['GET'])
@admin_required
def get_crawler_tasks():
    """获取爬虫任务列表"""
    page = request.args.get('page', 1, type=int)
    page_size = request.args.get('page_size', 10, type=int) or request.args.get('per_page', 10, type=int)
    page_size = min(max(page_size, 1), 100)
    
    query = CrawlerTask.query.order_by(CrawlerTask.created_at.desc())
    pagination = query.paginate(page=page, per_page=page_size, error_out=False)
    
    items = [task.to_dict() for task in pagination.items]
    
    return paginate(items, pagination.total, page, page_size)


# ============== 统计数据 ==============

@admin_bp.route('/statistics/overview', methods=['GET'])
@admin_required
def get_statistics_overview():
    """获取数据概览"""
    try:
        # 总数统计
        total_users = User.query.count()
        total_attractions = Attraction.query.filter_by(status=1).count()
        sum_val = db.session.query(func.sum(Attraction.view_count)).scalar()
        total_views = int(sum_val or 0)
        total_collections = Collection.query.count()
        
        # 今日数据
        today = datetime.now().date()
        today_start = datetime.combine(today, datetime.min.time())
        
        today_views = UserBehavior.query.filter(
            UserBehavior.behavior_type == 'view',
            UserBehavior.created_at >= today_start
        ).count()
        
        today_users = User.query.filter(
            User.created_at >= today_start
        ).count()
        
        # 最近7天用户增长
        user_growth = []
        for i in range(6, -1, -1):
            date = today - timedelta(days=i)
            date_start = datetime.combine(date, datetime.min.time())
            date_end = datetime.combine(date, datetime.max.time())
            
            count = User.query.filter(
                User.created_at >= date_start,
                User.created_at <= date_end
            ).count()
            
            user_growth.append({
                'date': date.strftime('%Y-%m-%d'),
                'count': count
            })
        
        # 最近7天浏览增长
        view_growth = []
        for i in range(6, -1, -1):
            date = today - timedelta(days=i)
            date_start = datetime.combine(date, datetime.min.time())
            date_end = datetime.combine(date, datetime.max.time())
            
            count = UserBehavior.query.filter(
                UserBehavior.behavior_type == 'view',
                UserBehavior.created_at >= date_start,
                UserBehavior.created_at <= date_end
            ).count()
            
            view_growth.append({
                'date': date.strftime('%Y-%m-%d'),
                'count': count
            })
        
        # 分类分布
        category_distribution = []
        categories = Category.query.all()
        for cat in categories:
            count = Attraction.query.filter_by(category_id=cat.id, status=1).count()
            category_distribution.append({
                'name': cat.name,
                'count': count
            })
        
        return success({
            'total_users': total_users,
            'total_attractions': total_attractions,
            'total_views': total_views,
            'total_collections': total_collections,
            'today_views': today_views,
            'today_users': today_users,
            'user_growth': user_growth,
            'view_growth': view_growth,
            'category_distribution': category_distribution
        })
    except Exception as e:
        logger.exception(f'获取数据概览失败: {e}')
        return error(f'服务器错误: {str(e)}', 500)


@admin_bp.route('/statistics/attractions', methods=['GET'])
@admin_required
def get_attraction_statistics():
    """景点统计"""
    # 热门景点TOP10
    hot_attractions = Attraction.query.filter_by(status=1).order_by(
        Attraction.view_count.desc()
    ).limit(10).all()
    
    # 省份分布
    province_stats = db.session.query(
        Attraction.province,
        func.count(Attraction.id).label('count')
    ).filter(
        Attraction.status == 1
    ).group_by(
        Attraction.province
    ).all()
    
    return success({
        'hot_attractions': [a.to_dict() for a in hot_attractions],
        'province_distribution': [
            {'province': p[0] or '未知', 'count': p[1]}
            for p in province_stats
        ]
    })
