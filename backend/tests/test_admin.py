# -*- coding: utf-8 -*-
"""Admin API 测试"""
import pytest


def test_get_users_admin(client, admin_headers):
    """测试管理员获取用户列表"""
    resp = client.get('/api/admin/users', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert 'items' in data['data']
    assert 'total' in data['data']


def test_get_users_user_forbidden(client, auth_headers):
    """测试普通用户无法获取用户列表"""
    resp = client.get('/api/admin/users', headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_get_users_no_login(client):
    """测试未登录无法获取用户列表"""
    resp = client.get('/api/admin/users')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_get_users_with_keyword(client, admin_headers):
    """测试带关键词搜索用户"""
    resp = client.get('/api/admin/users?keyword=user', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_update_user_status(client, admin_headers):
    """测试更新用户状态"""
    # 先获取用户ID
    list_resp = client.get('/api/admin/users?keyword=user', headers=admin_headers)
    items = list_resp.get_json()['data']['items']
    if not items:
        pytest.skip('无用户数据')
    user_id = items[0]['id']
    
    resp = client.put(f'/api/admin/users/{user_id}/status', 
                      json={'status': 0},
                      headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert data['data']['status'] == 0


def test_update_user_status_invalid(client, admin_headers):
    """测试更新用户状态使用无效值"""
    # 先获取用户ID
    list_resp = client.get('/api/admin/users?keyword=user', headers=admin_headers)
    items = list_resp.get_json()['data']['items']
    if not items:
        pytest.skip('无用户数据')
    user_id = items[0]['id']
    
    resp = client.put(f'/api/admin/users/{user_id}/status', 
                      json={'status': 999},
                      headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_update_user_status_not_found(client, admin_headers):
    """测试更新不存在用户的状态"""
    resp = client.put('/api/admin/users/99999/status', 
                      json={'status': 1},
                      headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_get_crawler_status_admin(client, admin_headers):
    """测试管理员获取爬虫状态"""
    resp = client.get('/api/admin/crawler/status', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_get_crawler_status_user_forbidden(client, auth_headers):
    """测试普通用户无法获取爬虫状态"""
    resp = client.get('/api/admin/crawler/status', headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_get_crawler_tasks(client, admin_headers):
    """测试管理员获取爬虫任务列表"""
    resp = client.get('/api/admin/crawler/tasks', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_get_statistics_overview(client, admin_headers):
    """测试管理员获取数据概览"""
    resp = client.get('/api/admin/statistics/overview', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert 'total_users' in data['data']
    assert 'total_attractions' in data['data']


def test_get_statistics_attractions(client, admin_headers):
    """测试管理员获取景点统计"""
    resp = client.get('/api/admin/statistics/attractions', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert 'hot_attractions' in data['data']
