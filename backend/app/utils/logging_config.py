# -*- coding: utf-8 -*-
"""
日志配置模块
支持控制台输出和文件持久化（带轮转）
"""
import os
import logging
from logging.handlers import RotatingFileHandler


def setup_logging(app=None, log_dir=None):
    """
    配置应用日志
    
    Args:
        app: Flask 应用实例（可选）
        log_dir: 日志目录，默认从 LOG_DIR 环境变量读取
    """
    log_dir = log_dir or os.getenv('LOG_DIR')
    log_level = logging.INFO
    
    # 根日志格式
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # 控制台输出
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    
    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)
    
    # 清除已有处理器，避免重复
    root_logger.handlers.clear()
    root_logger.addHandler(console_handler)
    
    # 文件持久化（可选）
    if log_dir:
        os.makedirs(log_dir, exist_ok=True)
        app_log = os.path.join(log_dir, 'app.log')
        error_log = os.path.join(log_dir, 'error.log')
        
        file_handler = RotatingFileHandler(
            app_log,
            maxBytes=10 * 1024 * 1024,  # 10MB
            backupCount=5,
            encoding='utf-8'
        )
        file_handler.setFormatter(formatter)
        root_logger.addHandler(file_handler)
        
        error_handler = RotatingFileHandler(
            error_log,
            maxBytes=10 * 1024 * 1024,
            backupCount=5,
            encoding='utf-8'
        )
        error_handler.setLevel(logging.ERROR)
        error_handler.setFormatter(formatter)
        root_logger.addHandler(error_handler)
        
        if app:
            app.logger.info(f'日志持久化已启用: {log_dir}')
    
    return root_logger
