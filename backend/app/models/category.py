# -*- coding: utf-8 -*-
"""
景点分类模型
"""
from datetime import datetime
from app import db


class Category(db.Model):
    """景点分类模型"""
    __tablename__ = 'category'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(50), unique=True, nullable=False, comment='分类名称')
    icon = db.Column(db.String(50), comment='图标名称')
    sort_order = db.Column(db.Integer, default=0, comment='排序')
    created_at = db.Column(db.DateTime, default=datetime.now, comment='创建时间')
    
    # 关联
    attractions = db.relationship('Attraction', back_populates='category', lazy='dynamic')
    
    def to_dict(self, include_count=False):
        """转换为字典"""
        data = {
            'id': self.id,
            'name': self.name,
            'icon': self.icon,
            'sort_order': self.sort_order,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }
        if include_count:
            data['attraction_count'] = self.attractions.count()
        return data
    
    def __repr__(self):
        return f'<Category {self.name}>'
