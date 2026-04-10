# -*- coding: utf-8 -*-
"""收藏 API 测试"""
import pytest


class TestCollection:
    """收藏相关测试用例"""

    def _get_attraction_id(self, client):
        """获取一个景点ID"""
        list_resp = client.get('/api/attractions?page=1&per_page=1')
        items = list_resp.get_json()['data']['items']
        if not items:
            pytest.skip('无景点数据')
        return items[0]['id']

    def test_get_collections_no_login(self, client):
        """测试未登录无法获取收藏列表"""
        resp = client.get('/api/collections')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] != 200

    def test_get_collections_with_login(self, client, auth_headers):
        """测试登录后获取收藏列表"""
        resp = client.get('/api/collections', headers=auth_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200
        assert 'items' in data['data']
        assert 'total' in data['data']

    def test_add_collection_no_login(self, client):
        """测试未登录无法添加收藏"""
        resp = client.post('/api/collections', json={
            'attraction_id': 1
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] != 200

    def test_add_collection_success(self, client, auth_headers):
        """测试添加收藏成功"""
        attraction_id = self._get_attraction_id(client)
        resp = client.post('/api/collections', json={
            'attraction_id': attraction_id
        }, headers=auth_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200

    def test_add_collection_empty_id(self, client, auth_headers):
        """测试添加收藏景点ID为空"""
        resp = client.post('/api/collections', json={
            'attraction_id': None
        }, headers=auth_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] != 200

    def test_add_collection_duplicate(self, client, auth_headers):
        """测试重复收藏"""
        attraction_id = self._get_attraction_id(client)
        client.post('/api/collections', json={
            'attraction_id': attraction_id
        }, headers=auth_headers)
        resp = client.post('/api/collections', json={
            'attraction_id': attraction_id
        }, headers=auth_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] != 200

    def test_remove_collection_success(self, client, auth_headers):
        """测试取消收藏"""
        attraction_id = self._get_attraction_id(client)
        client.post('/api/collections', json={
            'attraction_id': attraction_id
        }, headers=auth_headers)
        resp = client.delete(f'/api/collections/{attraction_id}', headers=auth_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200

    def test_remove_collection_not_collected(self, client, auth_headers):
        """测试取消未收藏的景点"""
        resp = client.delete('/api/collections/99999', headers=auth_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] != 200
