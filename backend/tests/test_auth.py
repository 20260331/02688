# -*- coding: utf-8 -*-
"""认证 API 测试"""
import pytest


def test_register(client):
    """测试用户注册"""
    resp = client.post('/api/auth/register', json={
        'username': 'newuser',
        'email': 'new@test.com',
        'password': 'pass123456',
        'confirm_password': 'pass123456'
    })
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert data['data']['username'] == 'newuser'


def test_register_duplicate(client):
    """测试重复用户名注册失败"""
    client.post('/api/auth/register', json={
        'username': 'dupuser',
        'email': 'dup@test.com',
        'password': 'pass123456',
        'confirm_password': 'pass123456'
    })
    resp = client.post('/api/auth/register', json={
        'username': 'dupuser',
        'email': 'dup2@test.com',
        'password': 'pass123456',
        'confirm_password': 'pass123456'
    })
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_login(client):
    """测试登录"""
    resp = client.post('/api/auth/login', json={
        'username': 'user',
        'password': 'user123'
    })
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert 'token' in data['data']
    assert data['data']['user']['username'] == 'user'


def test_login_wrong_password(client):
    """测试错误密码"""
    resp = client.post('/api/auth/login', json={
        'username': 'user',
        'password': 'wrongpass'
    })
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] != 200


def test_get_profile(client, auth_headers):
    """测试获取个人资料"""
    resp = client.get('/api/auth/profile', headers=auth_headers)
    assert resp.status_code == 200
    data = resp.get_json()
    assert data['code'] == 200
    assert data['data']['username'] == 'user'
