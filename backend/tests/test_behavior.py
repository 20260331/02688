# -*- coding: utf-8 -*-
"""用户行为 API 测试"""
import pytest


class TestUserBehavior:
    """用户行为相关测试用例"""

    def _get_attraction_id(self, client):
        """获取一个景点ID"""
        list_resp = client.get('/api/attractions?page=1&per_page=1')
        items = list_resp.get_json()['data']['items']
        if not items:
            pytest.skip('无景点数据')
        return items[0]['id']

    def test_record_behavior_view(self, client):
        """测试记录浏览行为（无需登录）"""
        attraction_id = self._get_attraction_id(client)
        resp = client.post('/api/behaviors', json={
            'attraction_id': attraction_id,
            'behavior_type': 'view',
            'duration': 10
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200

    def test_record_behavior_with_login(self, client, auth_headers):
        """测试登录后记录行为"""
        attraction_id = self._get_attraction_id(client)
        resp = client.post('/api/behaviors', json={
            'attraction_id': attraction_id,
            'behavior_type': 'click',
            'duration': 5
        }, headers=auth_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200

    def test_record_behavior_empty_attraction(self, client):
        """测试记录行为景点ID为空"""
        resp = client.post('/api/behaviors', json={
            'attraction_id': None,
            'behavior_type': 'view',
            'duration': 0
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] != 200

    def test_record_behavior_invalid_type(self, client):
        """测试记录行为类型无效"""
        attraction_id = self._get_attraction_id(client)
        resp = client.post('/api/behaviors', json={
            'attraction_id': attraction_id,
            'behavior_type': 'invalid_type',
            'duration': 0
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] != 200

    def test_record_behavior_attraction_not_found(self, client):
        """测试记录行为时景点不存在"""
        resp = client.post('/api/behaviors', json={
            'attraction_id': 99999,
            'behavior_type': 'view',
            'duration': 0
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] != 200
