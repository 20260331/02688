# -*- coding: utf-8 -*-
"""管理员 API 测试"""
import pytest


class TestAdmin:
    """管理员相关测试用例"""

    def test_get_users_no_login(self, client):
        """测试未登录无法获取用户列表"""
        resp = client.get('/api/admin/users')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] != 200

    def test_get_users_by_admin(self, client, admin_headers):
        """测试管理员获取用户列表"""
        resp = client.get('/api/admin/users?page=1&per_page=10', headers=admin_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200
        assert 'items' in data['data']
        assert 'total' in data['data']

    def test_get_users_by_common_user(self, client, auth_headers):
        """测试普通用户无法获取用户列表"""
        resp = client.get('/api/admin/users', headers=auth_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] != 200

    def test_update_user_status_by_admin(self, client, admin_headers):
        """测试管理员更新用户状态"""
        users_resp = client.get('/api/admin/users?role=0&page=1&per_page=1', headers=admin_headers)
        users = users_resp.get_json()['data']['items']
        if not users:
            pytest.skip('无普通用户数据')
        user_id = users[0]['id']

        resp = client.put(f'/api/admin/users/{user_id}/status', json={
            'status': 0
        }, headers=admin_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200

    def test_update_user_status_invalid_status(self, client, admin_headers):
        """测试更新用户状态状态值无效"""
        users_resp = client.get('/api/admin/users?role=0&page=1&per_page=1', headers=admin_headers)
        users = users_resp.get_json()['data']['items']
        if not users:
            pytest.skip('无普通用户数据')
        user_id = users[0]['id']

        resp = client.put(f'/api/admin/users/{user_id}/status', json={
            'status': 999
        }, headers=admin_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] != 200

    def test_update_user_status_not_found(self, client, admin_headers):
        """测试更新不存在用户的状态"""
        resp = client.put('/api/admin/users/99999/status', json={
            'status': 1
        }, headers=admin_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] != 200

    def test_get_crawler_status_by_admin(self, client, admin_headers):
        """测试管理员获取爬虫状态"""
        resp = client.get('/api/admin/crawler/status', headers=admin_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200

    def test_get_crawler_tasks_by_admin(self, client, admin_headers):
        """测试管理员获取爬虫任务列表"""
        resp = client.get('/api/admin/crawler/tasks?page=1&per_page=10', headers=admin_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200
        assert 'items' in data['data']

    def test_get_statistics_overview_by_admin(self, client, admin_headers):
        """测试管理员获取数据概览"""
        resp = client.get('/api/admin/statistics/overview', headers=admin_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200
        assert 'total_users' in data['data']
        assert 'total_attractions' in data['data']
        assert 'total_views' in data['data']
        assert 'user_growth' in data['data']
        assert 'view_growth' in data['data']
        assert 'category_distribution' in data['data']

    def test_get_attraction_statistics_by_admin(self, client, admin_headers):
        """测试管理员获取景点统计数据"""
        resp = client.get('/api/admin/statistics/attractions', headers=admin_headers)
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['code'] == 200
        assert 'hot_attractions' in data['data']
        assert 'province_distribution' in data['data']
