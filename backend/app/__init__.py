# -*- coding: utf-8 -*-
"""
Flask 应用工厂
"""
import os
from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy

from config import config

db = SQLAlchemy()


def create_app(config_name=None):
    """创建 Flask 应用实例"""
    if config_name is None:
        config_name = os.getenv('FLASK_ENV', 'development')
    
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # 配置日志（含文件持久化，需设置 LOG_DIR 环境变量）
    from app.utils.logging_config import setup_logging
    setup_logging(app=app)
    
    # 初始化扩展
    db.init_app(app)
    CORS(app, resources={r"/api/*": {"origins": app.config['CORS_ORIGINS']}})
    
    # 注册蓝图
    from app.routes import register_blueprints
    register_blueprints(app)
    
    # 注册错误处理
    from app.utils.response import register_error_handlers
    register_error_handlers(app)
    
    # 配置 JSON 编码
    app.config['JSON_AS_ASCII'] = False
    
    return app
