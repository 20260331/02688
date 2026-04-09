# -*- coding: utf-8 -*-
"""
收藏模型
"""
from datetime import datetime
from app import db


class Collection(db.Model):
    """收藏模型"""
    __tablename__ = 'collection'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False, comment='用户ID')
    attraction_id = db.Column(db.Integer, db.ForeignKey('attraction.id'), nullable=False, comment='景点ID')
    created_at = db.Column(db.DateTime, default=datetime.now, comment='创建时间')
    
    # 关联
    user = db.relationship('User', back_populates='collections')
    attraction = db.relationship('Attraction', back_populates='collections')
    
    # 唯一约束
    __table_args__ = (
        db.UniqueConstraint('user_id', 'attraction_id', name='idx_user_attraction'),
    )
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'attraction': self.attraction.to_dict() if self.attraction else None,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }
    
    def __repr__(self):
        return f'<Collection user={self.user_id} attraction={self.attraction_id}>'
