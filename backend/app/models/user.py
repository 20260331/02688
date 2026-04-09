# -*- coding: utf-8 -*-
"""
用户模型
"""
from datetime import datetime
from app import db
import bcrypt


class User(db.Model):
    """用户模型"""
    __tablename__ = 'user'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    username = db.Column(db.String(50), unique=True, nullable=False, comment='用户名')
    password = db.Column(db.String(255), nullable=False, comment='密码')
    email = db.Column(db.String(100), unique=True, comment='邮箱')
    avatar = db.Column(db.String(500), comment='头像URL')
    phone = db.Column(db.String(20), comment='手机号')
    role = db.Column(db.SmallInteger, default=0, comment='角色: 0-普通用户, 1-管理员')
    status = db.Column(db.SmallInteger, default=1, comment='状态: 0-禁用, 1-正常')
    created_at = db.Column(db.DateTime, default=datetime.now, comment='创建时间')
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now, comment='更新时间')
    
    # 关联
    collections = db.relationship('Collection', back_populates='user', lazy='dynamic')
    behaviors = db.relationship('UserBehavior', back_populates='user', lazy='dynamic')
    
    def set_password(self, password: str):
        """设置密码（BCrypt加密）"""
        self.password = bcrypt.hashpw(
            password.encode('utf-8'),
            bcrypt.gensalt()
        ).decode('utf-8')
    
    def check_password(self, password: str) -> bool:
        """验证密码"""
        return bcrypt.checkpw(
            password.encode('utf-8'),
            self.password.encode('utf-8')
        )
    
    def is_admin(self) -> bool:
        """是否是管理员"""
        return self.role == 1
    
    def to_dict(self, include_email=True):
        """转换为字典"""
        data = {
            'id': self.id,
            'username': self.username,
            'avatar': self.avatar,
            'phone': self.phone,
            'role': self.role,
            'status': self.status,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }
        if include_email:
            data['email'] = self.email
        return data
    
    def __repr__(self):
        return f'<User {self.username}>'
