# -*- coding: utf-8 -*-
"""用户行为 API 测试"""
import pytest


def test_record_behavior_view(client):
    """测试记录浏览行为"""
    resp = client.post('/api/behaviors', 
                       json={'attraction_id': 1, 'behavior_type': 'view', 'duration': 0})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_record_behavior_click(client):
    """测试记录点击行为"""
    resp = client.post('/api/behaviors', 
                       json={'attraction_id': 1, 'behavior_type': 'click', 'duration': 0})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_record_behavior_stay(client):
    """测试记录停留行为"""
    resp = client.post('/api/behaviors', 
                       json={'attraction_id': 1, 'behavior_type': 'stay', 'duration': 30})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200


def test_record_behavior_invalid_type(client):
    """测试记录无效的行为类型"""
    resp = client.post('/api/behaviors', 
                       json={'attraction_id': 1, 'behavior_type': 'invalid', 'duration': 0})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_record_behavior_missing_attraction_id(client):
    """测试缺少景点ID"""
    resp = client.post('/api/behaviors', 
                       json={'behavior_type': 'view', 'duration': 0})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_record_behavior_invalid_attraction(client):
    """测试记录不存在景点的行为"""
    resp = client.post('/api/behaviors', 
                       json={'attraction_id': 99999, 'behavior_type': 'view', 'duration': 0})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_record_behavior_empty_data(client):
    """测试空数据请求"""
    resp = client.post('/api/behaviors', json={})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_record_behavior_with_auth(client, auth_headers):
    """测试登录用户记录行为"""
    resp = client.post('/api/behaviors', 
                       json={'attraction_id': 1, 'behavior_type': 'view', 'duration': 10},
                       headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
