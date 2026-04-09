# -*- coding: utf-8 -*-
"""Pytest 配置与 Fixtures"""
import os
import pytest
from app import create_app, db
from app.models import User, Category, Attraction


@pytest.fixture(scope='module')
def app():
    """创建测试应用"""
    app = create_app('testing')
    return app


@pytest.fixture(scope='module')
def client(app):
    """创建测试客户端"""
    with app.app_context():
        db.create_all()
        _seed_data()
        yield app.test_client()
        db.drop_all()


@pytest.fixture
def auth_headers(client):
    """登录后获取的 Authorization headers"""
    resp = client.post('/api/auth/login', json={
        'username': 'user',
        'password': 'user123'
    })
    assert resp.status_code == 200
    data = resp.get_json()
    token = data['data']['token']
    return {'Authorization': f'Bearer {token}'}


@pytest.fixture
def admin_headers(client):
    """管理员登录后的 headers"""
    resp = client.post('/api/auth/login', json={
        'username': 'admin',
        'password': 'admin123'
    })
    assert resp.status_code == 200
    data = resp.get_json()
    token = data['data']['token']
    return {'Authorization': f'Bearer {token}'}


def _seed_data():
    """填充测试数据"""
    from app.models.user import User
    # 管理员
    admin = User(username='admin', email='admin@test.com', role=1)
    admin.set_password('admin123')
    db.session.add(admin)
    # 普通用户
    user = User(username='user', email='user@test.com', role=0)
    user.set_password('user123')
    db.session.add(user)
    # 分类
    cat = Category(name='自然风光', sort_order=0)
    db.session.add(cat)
    db.session.commit()
    # 景点
    att = Attraction(
        name='西湖',
        province='浙江',
        city='杭州',
        description='测试景点',
        category_id=cat.id,
        rating=4.5,
        price=0
    )
    db.session.add(att)
    db.session.commit()
