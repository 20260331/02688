# -*- coding: utf-8 -*-
"""景点 API 测试"""
import pytest


def test_get_attractions(client):
    """测试获取景点列表（无需登录）"""
    resp = client.get('/api/attractions?page=1&per_page=10')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert 'items' in data['data']
    assert 'total' in data['data']


def test_get_attraction_detail(client):
    """测试获取景点详情"""
    # 先获取列表拿到 id
    list_resp = client.get('/api/attractions?page=1&per_page=1')
    assert list_resp.status_code == 200
    items = list_resp.get_json()['data']['items']
    if not items:
        pytest.skip('无景点数据')
    aid = items[0]['id']
    resp = client.get(f'/api/attractions/{aid}')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_get_hot_attractions(client):
    """测试获取热门景点"""
    resp = client.get('/api/attractions/hot?page=1&per_page=10')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_get_categories(client):
    """测试获取分类列表"""
    resp = client.get('/api/categories')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
