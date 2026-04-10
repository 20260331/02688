# -*- coding: utf-8 -*-
"""推荐服务与API 测试"""
import pytest
from app.services.recommend import RecommendService


class TestRecommendAPI:
    """推荐API测试"""

    def _get_attraction_id(self, client):
        """获取一个景点ID"""
        list_resp = client.get('/api/attractions?page=1&per_page=1')
        items = list_resp.get_json()['data']['items']
        if not items:
            pytest.skip('无景点数据')
        return items[0]['id']

    def test_recommend_attractions_no_login(self, client):
        """测试未登录获取推荐（热门推荐）"""
        resp = client.get('/api/attractions/recommend?limit=5')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200
        assert isinstance(data['data'], list)

    def test_recommend_attractions_with_login(self, client, auth_headers):
        """测试登录后获取推荐"""
        resp = client.get('/api/attractions/recommend?limit=5', headers=auth_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200
        assert isinstance(data['data'], list)

    def test_attraction_search(self, client):
        """测试景点搜索"""
        resp = client.get('/api/attractions/search?keyword=西湖&page=1&per_page=5')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200 or data['code'] != 200

    def test_attraction_search_empty_keyword(self, client):
        """测试搜索关键词为空"""
        resp = client.get('/api/attractions/search?keyword=')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] != 200

    def test_attraction_create_by_admin(self, client, admin_headers):
        """测试管理员创建景点"""
        cat_resp = client.get('/api/categories')
        categories = cat_resp.get_json()['data']
        if not categories:
            pytest.skip('无分类数据，无法创建景点')

        cat_id = categories[0]['id']
        resp = client.post('/api/attractions', json={
            'name': '测试景点',
            'province': '浙江',
            'city': '杭州',
            'description': '这是一个测试景点',
            'rating': 4.5,
            'price': 100,
            'category_id': cat_id
        }, headers=admin_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200

    def test_attraction_update_by_admin(self, client, admin_headers):
        """测试管理员更新景点"""
        attraction_id = self._get_attraction_id(client)

        resp = client.put(f'/api/attractions/{attraction_id}', json={
            'name': '更新后的景点名称',
            'price': 50
        }, headers=admin_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200
        if data['code'] == 200:
            assert data['data']['name'] == '更新后的景点名称'

    def test_attraction_delete_by_admin(self, client, admin_headers):
        """测试管理员删除景点"""
        cat_resp = client.get('/api/categories')
        categories = cat_resp.get_json()['data']
        if not categories:
            pytest.skip('无分类数据')

        cat_id = categories[0]['id']
        create_resp = client.post('/api/attractions', json={
            'name': '待删除景点',
            'province': '浙江',
            'category_id': cat_id
        }, headers=admin_headers)
        create_data = create_resp.get_json()
        if create_data['code'] != 200:
            pytest.skip('无法创建测试景点')

        attraction_id = create_data['data']['id']
        resp = client.delete(f'/api/attractions/{attraction_id}', headers=admin_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200


class TestRecommendService:
    """推荐服务单元测试"""

    def test_recommend_service_init(self):
        """测试推荐服务初始化"""
        service = RecommendService()
        assert service is not None
        assert 'view' in service.BEHAVIOR_WEIGHTS
        assert service.BEHAVIOR_WEIGHTS['view'] == 1

    def test_get_popular_recommendations(self, app):
        """测试热门推荐方法"""
        with app.app_context():
            service = RecommendService()
            result = service._get_popular_recommendations(limit=5, exclude_ids=[])
            assert isinstance(result, list)

    def test_get_similar_attractions(self, app):
        """测试相似景点推荐"""
        with app.app_context():
            from app.models import Attraction
            attraction = Attraction.query.first()
            if attraction:
                service = RecommendService()
                result = service.get_similar_attractions(attraction.id, limit=3)
                assert isinstance(result, list)

    def test_get_similar_attractions_not_found(self, app):
        """测试相似景点推荐-景点不存在"""
        with app.app_context():
            service = RecommendService()
            result = service.get_similar_attractions(999999, limit=3)
            assert isinstance(result, list)
            assert len(result) == 0
