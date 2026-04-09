# -*- coding: utf-8 -*-
"""
推荐算法服务
基于用户行为的协同过滤推荐
"""
from collections import defaultdict
from sqlalchemy import func
from app import db
from app.models import Attraction, UserBehavior, Collection
import logging

logger = logging.getLogger(__name__)


class RecommendService:
    """推荐服务"""
    
    # 行为权重
    BEHAVIOR_WEIGHTS = {
        'view': 1,
        'click': 2,
        'stay': 3,
        'collect': 5
    }
    
    def get_recommendations(self, user_id: int, limit: int = 10) -> list:
        """
        获取个性化推荐
        
        推荐策略:
        1. 如果用户有行为记录，基于用户兴趣推荐
        2. 如果用户无行为记录，返回热门推荐
        
        Args:
            user_id: 用户ID，可能为None（未登录用户）
            limit: 推荐数量
            
        Returns:
            推荐景点列表
        """
        if user_id:
            # 尝试基于用户兴趣推荐
            recommendations = self._get_user_based_recommendations(user_id, limit)
            if recommendations:
                return recommendations
        
        # 兜底：返回热门推荐
        return self._get_popular_recommendations(limit, exclude_ids=[])
    
    def _get_user_based_recommendations(self, user_id: int, limit: int) -> list:
        """基于用户行为的推荐"""
        try:
            # 获取用户的行为记录
            user_behaviors = UserBehavior.query.filter_by(user_id=user_id).all()
            user_collections = Collection.query.filter_by(user_id=user_id).all()
            
            if not user_behaviors and not user_collections:
                return []
            
            # 计算用户对各分类的偏好得分
            category_scores = defaultdict(float)
            viewed_attraction_ids = set()
            
            for behavior in user_behaviors:
                attraction = behavior.attraction
                if attraction and attraction.category_id:
                    weight = self.BEHAVIOR_WEIGHTS.get(behavior.behavior_type, 1)
                    category_scores[attraction.category_id] += weight
                    viewed_attraction_ids.add(attraction.id)
            
            for collection in user_collections:
                if collection.attraction and collection.attraction.category_id:
                    category_scores[collection.attraction.category_id] += self.BEHAVIOR_WEIGHTS['collect']
                    viewed_attraction_ids.add(collection.attraction_id)
            
            if not category_scores:
                return []
            
            # 根据偏好分类获取推荐
            sorted_categories = sorted(
                category_scores.items(),
                key=lambda x: x[1],
                reverse=True
            )
            
            recommendations = []
            for category_id, _ in sorted_categories[:3]:  # 取前3个偏好分类
                # 从该分类中获取用户未浏览过的高评分景点
                attractions = Attraction.query.filter(
                    Attraction.category_id == category_id,
                    Attraction.status == 1,
                    ~Attraction.id.in_(viewed_attraction_ids)
                ).order_by(
                    Attraction.rating.desc(),
                    Attraction.view_count.desc()
                ).limit(limit // 3 + 1).all()
                
                recommendations.extend(attractions)
            
            # 去重并限制数量
            seen_ids = set()
            unique_recommendations = []
            for attraction in recommendations:
                if attraction.id not in seen_ids:
                    seen_ids.add(attraction.id)
                    unique_recommendations.append(attraction)
                    if len(unique_recommendations) >= limit:
                        break
            
            # 如果推荐数量不足，补充热门推荐
            if len(unique_recommendations) < limit:
                exclude_ids = list(viewed_attraction_ids) + [a.id for a in unique_recommendations]
                popular = self._get_popular_recommendations(
                    limit - len(unique_recommendations),
                    exclude_ids
                )
                unique_recommendations.extend(popular)
            
            return unique_recommendations[:limit]
            
        except Exception as e:
            logger.error(f'基于用户的推荐失败: {str(e)}')
            return []
    
    def _get_popular_recommendations(self, limit: int, exclude_ids: list) -> list:
        """获取热门推荐"""
        query = Attraction.query.filter(Attraction.status == 1)
        
        if exclude_ids:
            query = query.filter(~Attraction.id.in_(exclude_ids))
        
        return query.order_by(
            Attraction.view_count.desc(),
            Attraction.rating.desc()
        ).limit(limit).all()
    
    def get_similar_attractions(self, attraction_id: int, limit: int = 6) -> list:
        """
        获取相似景点推荐
        
        Args:
            attraction_id: 景点ID
            limit: 推荐数量
            
        Returns:
            相似景点列表
        """
        attraction = Attraction.query.get(attraction_id)
        if not attraction:
            return []
        
        # 基于同分类 + 同省份推荐
        query = Attraction.query.filter(
            Attraction.id != attraction_id,
            Attraction.status == 1,
            db.or_(
                Attraction.category_id == attraction.category_id,
                Attraction.province == attraction.province
            )
        ).order_by(
            Attraction.rating.desc(),
            Attraction.view_count.desc()
        ).limit(limit)
        
        return query.all()
