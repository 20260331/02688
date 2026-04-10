# -*- coding: utf-8 -*-
"""分类 API 测试"""
import pytest


def test_get_categories(client):
    """测试获取分类列表（无需登录）"""
    resp = client.get('/api/categories')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert isinstance(data['data'], list)


def test_get_category_detail(client):
    """测试获取分类详情"""
    # 先获取列表拿到 id
    list_resp = client.get('/api/categories')
    categories = list_resp.get_json()['data']
    if not categories:
        pytest.skip('无分类数据')
    cat_id = categories[0]['id']
    resp = client.get(f'/api/categories/{cat_id}')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert data['data']['id'] == cat_id


def test_get_category_not_found(client):
    """测试获取不存在的分类"""
    resp = client.get('/api/categories/99999')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_create_category_admin(client, admin_headers):
    """测试管理员创建分类"""
    resp = client.post('/api/categories', 
                       json={'name': '测试分类', 'icon': 'test', 'sort_order': 1},
                       headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert data['data']['name'] == '测试分类'


def test_create_category_duplicate(client, admin_headers):
    """测试创建重复分类名称失败"""
    # 先创建一个分类
    client.post('/api/categories', 
                json={'name': '重复分类', 'sort_order': 1},
                headers=admin_headers)
    # 再用相同名称创建
    resp = client.post('/api/categories', 
                       json={'name': '重复分类', 'sort_order': 2},
                       headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_create_category_no_name(client, admin_headers):
    """测试创建分类时名称为空"""
    resp = client.post('/api/categories', 
                       json={'name': '', 'sort_order': 1},
                       headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_create_category_user_forbidden(client, auth_headers):
    """测试普通用户无法创建分类"""
    resp = client.post('/api/categories', 
                       json={'name': '普通用户分类', 'sort_order': 1},
                       headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_update_category_admin(client, admin_headers):
    """测试管理员更新分类"""
    # 先创建
    create_resp = client.post('/api/categories', 
                              json={'name': '待更新分类', 'sort_order': 1},
                              headers=admin_headers)
    cat_id = create_resp.get_json()['data']['id']
    
    # 再更新
    resp = client.put(f'/api/categories/{cat_id}', 
                      json={'name': '更新后的分类', 'sort_order': 5},
                      headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert data['data']['name'] == '更新后的分类'
    assert data['data']['sort_order'] == 5


def test_update_category_not_found(client, admin_headers):
    """测试更新不存在的分类"""
    resp = client.put('/api/categories/99999', 
                      json={'name': '更新'},
                      headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_delete_category_empty(client, admin_headers):
    """测试删除空分类（没有关联景点）"""
    # 创建一个分类
    create_resp = client.post('/api/categories', 
                              json={'name': '待删除分类', 'sort_order': 10},
                              headers=admin_headers)
    cat_id = create_resp.get_json()['data']['id']
    
    # 删除
    resp = client.delete(f'/api/categories/{cat_id}', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_delete_category_not_found(client, admin_headers):
    """测试删除不存在的分类"""
    resp = client.delete('/api/categories/99999', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200
