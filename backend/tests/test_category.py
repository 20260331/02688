# -*- coding: utf-8 -*-
"""分类 API 测试"""
import pytest


def test_get_categories(client):
    """测试获取分类列表"""
    resp = client.get('/api/categories')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert isinstance(data['data'], list)


def test_get_category_detail(client):
    """测试获取分类详情"""
    resp = client.get('/api/categories/1')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_get_category_not_found(client):
    """测试获取不存在的分类详情"""
    resp = client.get('/api/categories/99999')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_create_category_admin(client, admin_headers):
    """测试管理员创建分类"""
    resp = client.post('/api/categories', 
                       json={'name': '新分类', 'icon': 'icon-test', 'sort_order': 1},
                       headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert data['data']['name'] == '新分类'


def test_create_category_duplicate_name(client, admin_headers):
    """测试创建重复名称的分类"""
    client.post('/api/categories', 
                json={'name': '重复分类', 'sort_order': 1},
                headers=admin_headers)
    resp = client.post('/api/categories', 
                       json={'name': '重复分类', 'sort_order': 2},
                       headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_create_category_empty_name(client, admin_headers):
    """测试创建空名称分类"""
    resp = client.post('/api/categories', 
                       json={'name': '', 'sort_order': 1},
                       headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_create_category_unauthorized(client, auth_headers):
    """测试普通用户无法创建分类"""
    resp = client.post('/api/categories', 
                       json={'name': '测试分类', 'sort_order': 1},
                       headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 403


def test_update_category_admin(client, admin_headers):
    """测试管理员更新分类"""
    resp = client.put('/api/categories/1', 
                      json={'name': '更新后的分类', 'icon': 'new-icon'},
                      headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_update_category_not_found(client, admin_headers):
    """测试更新不存在的分类"""
    resp = client.put('/api/categories/99999', 
                      json={'name': '测试'},
                      headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_update_category_duplicate_name(client, admin_headers):
    """测试更新分类时使用已存在的名称"""
    client.post('/api/categories', 
                json={'name': '分类A', 'sort_order': 1},
                headers=admin_headers)
    resp_create = client.post('/api/categories', 
                              json={'name': '分类B', 'sort_order': 2},
                              headers=admin_headers)
    cat_b_id = resp_create.get_json()['data']['id']
    resp = client.put(f'/api/categories/{cat_b_id}', 
                      json={'name': '分类A'},
                      headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_delete_category_admin(client, admin_headers):
    """测试管理员删除无关联景点的分类"""
    resp_create = client.post('/api/categories', 
                              json={'name': '待删除分类', 'sort_order': 1},
                              headers=admin_headers)
    cat_id = resp_create.get_json()['data']['id']
    resp = client.delete(f'/api/categories/{cat_id}', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_delete_category_with_attractions(client, admin_headers):
    """测试删除有关联景点的分类"""
    resp = client.delete('/api/categories/1', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_delete_category_not_found(client, admin_headers):
    """测试删除不存在的分类"""
    resp = client.delete('/api/categories/99999', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200
