# -*- coding: utf-8 -*-
"""用户行为 API 测试"""
import pytest


def test_record_behavior_no_login(client):
    """测试未登录时记录用户行为"""
    # 获取景点id
    list_resp = client.get('/api/attractions?page=1&per_page=1')
    items = list_resp.get_json()['data']['items']
    if not items:
        pytest.skip('无景点数据')
    attraction_id = items[0]['id']
    
    resp = client.post('/api/behaviors', 
                       json={'attraction_id': attraction_id, 'behavior_type': 'view'})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_record_behavior_login(client, auth_headers):
    """测试登录后记录用户行为"""
    # 获取景点id
    list_resp = client.get('/api/attractions?page=1&per_page=1')
    items = list_resp.get_json()['data']['items']
    if not items:
        pytest.skip('无景点数据')
    attraction_id = items[0]['id']
    
    resp = client.post('/api/behaviors', 
                       json={'attraction_id': attraction_id, 'behavior_type': 'click', 'duration': 10},
                       headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_record_behavior_no_attraction_id(client):
    """测试记录行为时无景点ID"""
    resp = client.post('/api/behaviors', 
                       json={'behavior_type': 'view'})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_record_behavior_invalid_type(client):
    """测试记录行为时使用无效类型"""
    # 获取景点id
    list_resp = client.get('/api/attractions?page=1&per_page=1')
    items = list_resp.get_json()['data']['items']
    if not items:
        pytest.skip('无景点数据')
    attraction_id = items[0]['id']
    
    resp = client.post('/api/behaviors', 
                       json={'attraction_id': attraction_id, 'behavior_type': 'invalid_type'})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_record_behavior_attraction_not_found(client):
    """测试记录不存在景点的行为"""
    resp = client.post('/api/behaviors', 
                       json={'attraction_id': 99999, 'behavior_type': 'view'})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200
