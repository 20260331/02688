# -*- coding: utf-8 -*-
"""管理端 API 测试"""
import pytest


def test_get_users_admin(client, admin_headers):
    """测试管理员获取用户列表"""
    resp = client.get('/api/admin/users?page=1&page_size=10', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert 'items' in data['data']
    assert 'total' in data['data']


def test_get_users_unauthorized(client, auth_headers):
    """测试普通用户无法访问用户列表"""
    resp = client.get('/api/admin/users?page=1&page_size=10', headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 403


def test_get_users_with_keyword(client, admin_headers):
    """测试带关键词搜索用户"""
    resp = client.get('/api/admin/users?keyword=admin&page=1&page_size=10', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_get_users_with_role_filter(client, admin_headers):
    """测试按角色筛选用户"""
    resp = client.get('/api/admin/users?role=1&page=1&page_size=10', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_update_user_status(client, admin_headers):
    """测试更新用户状态"""
    resp = client.put('/api/admin/users/2/status', 
                      json={'status': 0}, 
                      headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_update_user_status_invalid_status(client, admin_headers):
    """测试更新用户状态时传入无效状态值"""
    resp = client.put('/api/admin/users/2/status', 
                      json={'status': 999}, 
                      headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_update_user_status_not_found(client, admin_headers):
    """测试更新不存在的用户状态"""
    resp = client.put('/api/admin/users/99999/status', 
                      json={'status': 0}, 
                      headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_get_crawler_status(client, admin_headers):
    """测试获取爬虫状态"""
    resp = client.get('/api/admin/crawler/status', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_get_crawler_tasks(client, admin_headers):
    """测试获取爬虫任务列表"""
    resp = client.get('/api/admin/crawler/tasks?page=1&page_size=10', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert 'items' in data['data']


def test_get_statistics_overview(client, admin_headers):
    """测试获取统计数据概览"""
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


def test_get_attraction_statistics(client, admin_headers):
    """测试获取景点统计"""
    resp = client.get('/api/admin/statistics/attractions', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert 'hot_attractions' in data['data']
    assert 'province_distribution' in data['data']
