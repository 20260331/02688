# -*- coding: utf-8 -*-
"""推荐服务 API 测试"""
import pytest
from app.services.recommend import RecommendService


def test_recommend_api_no_login(client):
    """测试未登录时获取推荐 - 返回热门推荐"""
    resp = client.get('/api/attractions/recommend?limit=5')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert isinstance(data['data'], list)


def test_recommend_api_login(client, auth_headers):
    """测试登录后获取个性化推荐"""
    resp = client.get('/api/attractions/recommend?limit=5', headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert isinstance(data['data'], list)


def test_recommend_api_limit(client):
    """测试推荐数量限制"""
    resp = client.get('/api/attractions/recommend?limit=3')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert len(data['data']) <= 3


def test_recommend_service_instance(app):
    """测试 RecommendService 实例化"""
    with app.app_context():
        service = RecommendService()
        assert service is not None
        assert hasattr(service, 'BEHAVIOR_WEIGHTS')
        assert 'view' in service.BEHAVIOR_WEIGHTS
        assert 'collect' in service.BEHAVIOR_WEIGHTS


def test_get_popular_recommendations(app):
    """测试 _get_popular_recommendations 方法"""
    with app.app_context():
        service = RecommendService()
        result = service._get_popular_recommendations(limit=3, exclude_ids=[])
        assert isinstance(result, list)
        assert len(result) <= 3


def test_get_recommendations_no_user(app):
    """测试 get_recommendations 无用户时 - 返回热门推荐"""
    with app.app_context():
        service = RecommendService()
        result = service.get_recommendations(user_id=None, limit=3)
        assert isinstance(result, list)


def test_get_recommendations_new_user(app, client):
    """测试新用户获取推荐"""
    with app.app_context():
        # 创建一个没有行为的新用户
        from app.models import User
        from app import db
        new_user = User(username='newtestuser', email='newtest@test.com', role=0)
        new_user.set_password('test123456')
        db.session.add(new_user)
        db.session.commit()
        user_id = new_user.id
        
        service = RecommendService()
        result = service.get_recommendations(user_id=user_id, limit=5)
        assert isinstance(result, list)


def test_get_similar_attractions(app):
    """测试 get_similar_attractions 方法"""
    with app.app_context():
        from app.models import Attraction
        # 获取一个存在的景点ID
        attraction = Attraction.query.filter_by(status=1).first()
        if attraction:
            service = RecommendService()
            result = service.get_similar_attractions(attraction_id=attraction.id, limit=3)
            assert isinstance(result, list)
            # 相似景点中不应该包含当前景点自身
            ids = [a.id for a in result]
            assert attraction.id not in ids


def test_get_similar_attractions_not_found(app):
    """测试获取不存在景点的相似景点"""
    with app.app_context():
        service = RecommendService()
        result = service.get_similar_attractions(attraction_id=99999, limit=3)
        assert isinstance(result, list)
        assert len(result) == 0
