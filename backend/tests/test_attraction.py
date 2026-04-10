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


def test_get_attractions_with_category(client):
    """测试按分类筛选景点"""
    resp = client.get('/api/attractions?category_id=1&page=1&per_page=10')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_get_attractions_with_province(client):
    """测试按省份筛选景点"""
    resp = client.get('/api/attractions?province=浙江&page=1&per_page=10')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_get_attractions_with_keyword(client):
    """测试关键词搜索景点"""
    resp = client.get('/api/attractions?keyword=西湖&page=1&per_page=10')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_get_attractions_with_sort(client):
    """测试排序功能"""
    resp = client.get('/api/attractions?sort_by=rating&sort_order=desc&page=1&per_page=10')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_get_attraction_detail(client):
    """测试获取景点详情"""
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


def test_get_attraction_detail_not_found(client):
    """测试获取不存在的景点详情"""
    resp = client.get('/api/attractions/99999')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_get_hot_attractions(client):
    """测试获取热门景点"""
    resp = client.get('/api/attractions/hot?limit=10')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_search_attractions(client):
    """测试搜索景点"""
    resp = client.get('/api/attractions/search?keyword=西湖&page=1&page_size=10')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert 'items' in data['data']


def test_search_attractions_empty_keyword(client):
    """测试空关键词搜索"""
    resp = client.get('/api/attractions/search?keyword=&page=1&page_size=10')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_create_attraction_admin(client, admin_headers):
    """测试管理员创建景点"""
    resp = client.post('/api/attractions',
                       json={
                           'name': '测试景点',
                           'province': '测试省',
                           'city': '测试市',
                           'description': '这是一个测试景点',
                           'category_id': 1,
                           'rating': 4.5,
                           'price': 100
                       },
                       headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert data['data']['name'] == '测试景点'


def test_create_attraction_empty_name(client, admin_headers):
    """测试创建空名称景点"""
    resp = client.post('/api/attractions',
                       json={'name': '', 'province': '测试省'},
                       headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_create_attraction_invalid_category(client, admin_headers):
    """测试创建景点时指定不存在的分类"""
    resp = client.post('/api/attractions',
                       json={'name': '测试景点', 'category_id': 99999},
                       headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_create_attraction_unauthorized(client, auth_headers):
    """测试普通用户无法创建景点"""
    resp = client.post('/api/attractions',
                       json={'name': '测试景点'},
                       headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 403


def test_update_attraction_admin(client, admin_headers):
    """测试管理员更新景点"""
    resp = client.put('/api/attractions/1',
                      json={'name': '更新后的景点名称', 'price': 150},
                      headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_update_attraction_not_found(client, admin_headers):
    """测试更新不存在的景点"""
    resp = client.put('/api/attractions/99999',
                      json={'name': '测试'},
                      headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_update_attraction_unauthorized(client, auth_headers):
    """测试普通用户无法更新景点"""
    resp = client.put('/api/attractions/1',
                      json={'name': '测试'},
                      headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 403


def test_delete_attraction_admin(client, admin_headers):
    """测试管理员删除景点"""
    resp_create = client.post('/api/attractions',
                              json={'name': '待删除景点', 'province': '测试省'},
                              headers=admin_headers)
    attraction_id = resp_create.get_json()['data']['id']
    resp = client.delete(f'/api/attractions/{attraction_id}', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_delete_attraction_not_found(client, admin_headers):
    """测试删除不存在的景点"""
    resp = client.delete('/api/attractions/99999', headers=admin_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_delete_attraction_unauthorized(client, auth_headers):
    """测试普通用户无法删除景点"""
    resp = client.delete('/api/attractions/1', headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 403


def test_get_categories(client):
    """测试获取分类列表"""
    resp = client.get('/api/categories')
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
