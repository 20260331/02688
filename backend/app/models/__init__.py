# -*- coding: utf-8 -*-
"""
数据模型模块
"""
from app.models.user import User
from app.models.category import Category
from app.models.attraction import Attraction
from app.models.collection import Collection
from app.models.user_behavior import UserBehavior
from app.models.crawler_task import CrawlerTask

__all__ = [
    'User',
    'Category',
    'Attraction',
    'Collection',
    'UserBehavior',
    'CrawlerTask'
]
