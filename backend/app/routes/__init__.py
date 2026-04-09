# -*- coding: utf-8 -*-
"""
路由注册模块
"""


def register_blueprints(app):
    """注册所有蓝图"""
    from app.routes.auth import auth_bp
    from app.routes.attraction import attraction_bp
    from app.routes.category import category_bp
    from app.routes.collection import collection_bp
    from app.routes.behavior import behavior_bp
    from app.routes.admin import admin_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(attraction_bp, url_prefix='/api/attractions')
    app.register_blueprint(category_bp, url_prefix='/api/categories')
    app.register_blueprint(collection_bp, url_prefix='/api/collections')
    app.register_blueprint(behavior_bp, url_prefix='/api/behaviors')
    app.register_blueprint(admin_bp, url_prefix='/api/admin')
