# -*- coding: utf-8 -*-
"""
统一响应格式
"""
from flask import jsonify
import logging

logger = logging.getLogger(__name__)


def success(data=None, message='success', code=200):
    """成功响应"""
    return jsonify({
        'code': code,
        'message': message,
        'data': data
    }), 200


def error(message='error', code=400, data=None):
    """错误响应"""
    return jsonify({
        'code': code,
        'message': message,
        'data': data
    }), 200


def paginate(items, total, page, page_size):
    """分页响应"""
    return success({
        'items': items,
        'list': items,  # 兼容旧版
        'total': total,
        'page': page,
        'page_size': page_size,
        'total_pages': (total + page_size - 1) // page_size if page_size > 0 else 0
    })


class APIException(Exception):
    """API 异常"""
    def __init__(self, message, code=400):
        self.message = message
        self.code = code
        super().__init__(self.message)


def register_error_handlers(app):
    """注册错误处理器"""
    
    @app.errorhandler(APIException)
    def handle_api_exception(e):
        logger.warning(f'API Exception: {e.message}')
        return error(e.message, e.code)
    
    @app.errorhandler(400)
    def handle_bad_request(e):
        return error('请求参数错误', 400)
    
    @app.errorhandler(401)
    def handle_unauthorized(e):
        return error('未授权，请先登录', 401)
    
    @app.errorhandler(403)
    def handle_forbidden(e):
        return error('无权限访问', 403)
    
    @app.errorhandler(404)
    def handle_not_found(e):
        return error('资源不存在', 404)
    
    @app.errorhandler(500)
    def handle_internal_error(e):
        logger.error(f'Internal Server Error: {str(e)}')
        return error('服务器内部错误', 500)
