# -*- coding: utf-8 -*-
"""
Flask 应用入口
"""
import os
import sys
import logging

# 设置编码
sys.stdout.reconfigure(encoding='utf-8')

# 基础日志（应用创建后会由 logging_config 增强）
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler(sys.stdout)],
    force=True
)

from app import create_app

app = create_app()

if __name__ == '__main__':
    port = int(os.getenv('PORT', 8080))
    debug = os.getenv('FLASK_ENV', 'development') == 'development'
    
    print(f"""
╔══════════════════════════════════════════════════════════╗
║       旅游景点推荐系统 - 后端服务                           ║
╠══════════════════════════════════════════════════════════╣
║  地址: http://localhost:{port}                             ║
║  API 文档: http://localhost:{port}/api                     ║
║  环境: {'开发模式' if debug else '生产模式'}                              ║
╚══════════════════════════════════════════════════════════╝
    """)
    
    app.run(
        host='0.0.0.0',
        port=port,
        debug=debug
    )
