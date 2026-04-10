# -*- coding: utf-8 -*-
"""收藏 API 测试"""
import pytest


def test_get_collections_no_login(client):
    """测试未登录时获取收藏列表失败"""
    resp = client.get('/api/collections')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_get_collections_login(client, auth_headers):
    """测试登录后获取收藏列表"""
    resp = client.get('/api/collections', headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert 'items' in data['data']
    assert 'total' in data['data']


def test_add_collection(client, auth_headers):
    """测试添加收藏"""
    # 获取景点id
    list_resp = client.get('/api/attractions?page=1&per_page=1')
    items = list_resp.get_json()['data']['items']
    if not items:
        pytest.skip('无景点数据')
    attraction_id = items[0]['id']
    
    resp = client.post('/api/collections', 
                       json={'attraction_id': attraction_id},
                       headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_add_collection_duplicate(client, auth_headers):
    """测试重复收藏"""
    # 获取景点id
    list_resp = client.get('/api/attractions?page=1&per_page=1')
    items = list_resp.get_json()['data']['items']
    if not items:
        pytest.skip('无景点数据')
    attraction_id = items[0]['id']
    
    # 第一次收藏
    client.post('/api/collections', 
                json={'attraction_id': attraction_id},
                headers=auth_headers)
    # 第二次收藏
    resp = client.post('/api/collections', 
                       json={'attraction_id': attraction_id},
                       headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_add_collection_no_attraction_id(client, auth_headers):
    """测试添加收藏时无景点ID"""
    resp = client.post('/api/collections', 
                       json={'attraction_id': None},
                       headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_add_collection_attraction_not_found(client, auth_headers):
    """测试添加不存在的景点收藏"""
    resp = client.post('/api/collections', 
                       json={'attraction_id': 99999},
                       headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_remove_collection(client, auth_headers):
    """测试取消收藏"""
    # 获取景点id
    list_resp = client.get('/api/attractions?page=1&per_page=1')
    items = list_resp.get_json()['data']['items']
    if not items:
        pytest.skip('无景点数据')
    attraction_id = items[0]['id']
    
    # 先添加收藏
    client.post('/api/collections', 
                json={'attraction_id': attraction_id},
                headers=auth_headers)
    
    # 再取消收藏
    resp = client.delete(f'/api/collections/{attraction_id}', headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_remove_collection_not_collected(client, auth_headers):
    """测试取消未收藏的景点"""
    resp = client.delete('/api/collections/99999', headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200
