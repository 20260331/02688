# -*- coding: utf-8 -*-
"""推荐服务测试"""
import pytest
from app.services.recommend import RecommendService
from app import db
from app.models import UserBehavior, Collection, Attraction, Category


def test_get_recommendations_anonymous(client):
    """测试匿名用户获取推荐（应返回热门推荐）"""
    resp = client.get('/api/attractions/recommend?limit=10')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert isinstance(data['data'], list)


def test_get_recommendations_logged_in(client, auth_headers):
    """测试登录用户获取推荐"""
    resp = client.get('/api/attractions/recommend?limit=10', headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert isinstance(data['data'], list)


def test_recommend_service_popular_recommendations(app):
    """测试推荐服务的热门推荐功能"""
    with app.app_context():
        service = RecommendService()
        recommendations = service._get_popular_recommendations(limit=5, exclude_ids=[])
        assert isinstance(recommendations, list)
        assert len(recommendations) <= 5


def test_recommend_service_popular_with_exclude(app):
    """测试热门推荐排除指定ID"""
    with app.app_context():
        service = RecommendService()
        recommendations = service._get_popular_recommendations(limit=5, exclude_ids=[1])
        assert isinstance(recommendations, list)
        for attr in recommendations:
            assert attr.id != 1


def test_recommend_service_user_based_no_behavior(app):
    """测试无行为记录的用户推荐"""
    with app.app_context():
        service = RecommendService()
        result = service._get_user_based_recommendations(user_id=99999, limit=5)
        assert result == []


def test_recommend_service_get_recommendations_no_user(app):
    """测试推荐服务无用户时的推荐"""
    with app.app_context():
        service = RecommendService()
        recommendations = service.get_recommendations(user_id=None, limit=5)
        assert isinstance(recommendations, list)


def test_recommend_service_similar_attractions(app):
    """测试获取相似景点"""
    with app.app_context():
        service = RecommendService()
        similar = service.get_similar_attractions(attraction_id=1, limit=5)
        assert isinstance(similar, list)


def test_recommend_service_similar_attractions_not_found(app):
    """测试获取不存在的景点的相似景点"""
    with app.app_context():
        service = RecommendService()
        similar = service.get_similar_attractions(attraction_id=99999, limit=5)
        assert similar == []


def test_recommend_service_behavior_weights():
    """测试推荐服务行为权重配置"""
    service = RecommendService()
    assert 'view' in service.BEHAVIOR_WEIGHTS
    assert 'click' in service.BEHAVIOR_WEIGHTS
    assert 'stay' in service.BEHAVIOR_WEIGHTS
    assert 'collect' in service.BEHAVIOR_WEIGHTS
    assert service.BEHAVIOR_WEIGHTS['collect'] > service.BEHAVIOR_WEIGHTS['view']
