# -*- coding: utf-8 -*-
"""收藏 API 测试"""
import pytest


def test_get_collections(client, auth_headers):
    """测试获取收藏列表"""
    resp = client.get('/api/collections?page=1&page_size=10', headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert 'items' in data['data']
    assert 'total' in data['data']


def test_get_collections_unauthorized(client):
    """测试未登录无法获取收藏列表"""
    resp = client.get('/api/collections?page=1&page_size=10')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 401


def test_add_collection(client, auth_headers):
    """测试添加收藏"""
    resp = client.post('/api/collections', 
                       json={'attraction_id': 1},
                       headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_add_collection_duplicate(client, auth_headers):
    """测试重复收藏"""
    client.post('/api/collections', 
                json={'attraction_id': 1},
                headers=auth_headers)
    resp = client.post('/api/collections', 
                       json={'attraction_id': 1},
                       headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_add_collection_invalid_attraction(client, auth_headers):
    """测试收藏不存在的景点"""
    resp = client.post('/api/collections', 
                       json={'attraction_id': 99999},
                       headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_add_collection_missing_id(client, auth_headers):
    """测试添加收藏时缺少景点ID"""
    resp = client.post('/api/collections', 
                       json={},
                       headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_add_collection_unauthorized(client):
    """测试未登录无法添加收藏"""
    resp = client.post('/api/collections', json={'attraction_id': 1})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 401


def test_remove_collection(client, auth_headers):
    """测试取消收藏"""
    client.post('/api/collections', 
                json={'attraction_id': 1},
                headers=auth_headers)
    resp = client.delete('/api/collections/1', headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_remove_collection_not_found(client, auth_headers):
    """测试取消未收藏的景点"""
    resp = client.delete('/api/collections/99999', headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_remove_collection_unauthorized(client):
    """测试未登录无法取消收藏"""
    resp = client.delete('/api/collections/1')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 401
