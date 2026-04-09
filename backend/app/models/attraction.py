# -*- coding: utf-8 -*-
"""
景点模型
"""
from datetime import datetime
from app import db
import json


class Attraction(db.Model):
    """景点模型"""
    __tablename__ = 'attraction'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False, comment='景点名称')
    province = db.Column(db.String(50), comment='省份')
    city = db.Column(db.String(50), comment='城市')
    address = db.Column(db.String(200), comment='详细地址')
    description = db.Column(db.Text, comment='景点描述')
    cover_image = db.Column(db.String(500), comment='封面图片')
    images = db.Column(db.JSON, comment='图片集')
    rating = db.Column(db.Numeric(2, 1), default=0.0, comment='评分')
    price = db.Column(db.Numeric(10, 2), default=0.00, comment='门票价格')
    open_time = db.Column(db.String(100), comment='开放时间')
    tags = db.Column(db.JSON, comment='标签')
    view_count = db.Column(db.Integer, default=0, comment='浏览次数')
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), comment='分类ID')
    status = db.Column(db.SmallInteger, default=1, comment='状态: 0-下架, 1-正常')
    created_at = db.Column(db.DateTime, default=datetime.now, comment='创建时间')
    updated_at = db.Column(db.DateTime, default=datetime.now, onupdate=datetime.now, comment='更新时间')
    
    # 关联
    category = db.relationship('Category', back_populates='attractions')
    collections = db.relationship('Collection', back_populates='attraction', lazy='dynamic')
    behaviors = db.relationship('UserBehavior', back_populates='attraction', lazy='dynamic')
    
    def increment_view(self):
        """增加浏览次数"""
        self.view_count = (self.view_count or 0) + 1
    
    def to_dict(self, include_detail=False, user_id=None):
        """转换为字典"""
        data = {
            'id': self.id,
            'name': self.name,
            'province': self.province,
            'city': self.city,
            'cover_image': self.cover_image,
            'rating': float(self.rating) if self.rating else 0.0,
            'price': float(self.price) if self.price else 0.0,
            'view_count': self.view_count or 0,
            'category_id': self.category_id,
            'category': self.category.to_dict() if self.category else None,
            'status': int(self.status) if self.status is not None else 1
        }
        
        if include_detail:
            data.update({
                'address': self.address,
                'description': self.description,
                'images': self.images or [],
                'open_time': self.open_time,
                'tags': self.tags or [],
                'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
            })
            
            # 是否已收藏
            if user_id:
                from app.models.collection import Collection
                is_collected = Collection.query.filter_by(
                    user_id=user_id,
                    attraction_id=self.id
                ).first() is not None
                data['is_collected'] = is_collected
            else:
                data['is_collected'] = False
        
        return data
    
    def __repr__(self):
        return f'<Attraction {self.name}>'
