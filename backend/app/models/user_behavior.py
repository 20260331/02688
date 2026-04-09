# -*- coding: utf-8 -*-
"""
用户行为模型
"""
from datetime import datetime
from app import db


class UserBehavior(db.Model):
    """用户行为模型"""
    __tablename__ = 'user_behavior'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), comment='用户ID')
    attraction_id = db.Column(db.Integer, db.ForeignKey('attraction.id'), nullable=False, comment='景点ID')
    behavior_type = db.Column(db.String(20), nullable=False, comment='行为类型')
    duration = db.Column(db.Integer, default=0, comment='停留时长(秒)')
    created_at = db.Column(db.DateTime, default=datetime.now, comment='创建时间')
    
    # 关联
    user = db.relationship('User', back_populates='behaviors')
    attraction = db.relationship('Attraction', back_populates='behaviors')
    
    # 行为类型常量
    TYPE_VIEW = 'view'      # 浏览
    TYPE_CLICK = 'click'    # 点击
    TYPE_STAY = 'stay'      # 停留
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'attraction_id': self.attraction_id,
            'behavior_type': self.behavior_type,
            'duration': self.duration,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }
    
    def __repr__(self):
        return f'<UserBehavior {self.behavior_type}>'
