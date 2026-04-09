# -*- coding: utf-8 -*-
"""
爬虫任务模型
"""
from datetime import datetime
from app import db


class CrawlerTask(db.Model):
    """爬虫任务模型"""
    __tablename__ = 'crawler_task'
    
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    source = db.Column(db.String(50), nullable=False, comment='数据源')
    status = db.Column(db.String(20), default='pending', comment='状态')
    total_count = db.Column(db.Integer, default=0, comment='总数量')
    success_count = db.Column(db.Integer, default=0, comment='成功数量')
    fail_count = db.Column(db.Integer, default=0, comment='失败数量')
    error_message = db.Column(db.Text, comment='错误信息')
    started_at = db.Column(db.DateTime, comment='开始时间')
    completed_at = db.Column(db.DateTime, comment='完成时间')
    created_at = db.Column(db.DateTime, default=datetime.now, comment='创建时间')
    
    # 状态常量
    STATUS_PENDING = 'pending'
    STATUS_RUNNING = 'running'
    STATUS_COMPLETED = 'completed'
    STATUS_FAILED = 'failed'
    
    def start(self):
        """开始任务"""
        self.status = self.STATUS_RUNNING
        self.started_at = datetime.now()
    
    def complete(self):
        """完成任务"""
        self.status = self.STATUS_COMPLETED
        self.completed_at = datetime.now()
    
    def fail(self, error_message: str):
        """任务失败"""
        self.status = self.STATUS_FAILED
        self.error_message = error_message
        self.completed_at = datetime.now()
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'source': self.source,
            'status': self.status,
            'total_count': self.total_count,
            'success_count': self.success_count,
            'fail_count': self.fail_count,
            'error_message': self.error_message,
            'progress': round(self.success_count / self.total_count * 100) if self.total_count > 0 else 0,
            'started_at': self.started_at.strftime('%Y-%m-%d %H:%M:%S') if self.started_at else None,
            'completed_at': self.completed_at.strftime('%Y-%m-%d %H:%M:%S') if self.completed_at else None,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S') if self.created_at else None
        }
    
    def __repr__(self):
        return f'<CrawlerTask {self.source} {self.status}>'
