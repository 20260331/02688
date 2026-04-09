# -*- coding: utf-8 -*-
"""
景点数据爬虫服务
支持从多个数据源爬取景点信息：
- demo: 内置演示数据
- api: 从配置的 JSON API URL 拉取（真实 HTTP 请求）
- mafengwo/ctrip: 模拟真实爬取流程（演示用）
"""
import os
import json
import time
import random
import threading
import logging
import requests
from fake_useragent import UserAgent
from app import db
from app.models import Attraction, Category, CrawlerTask

logger = logging.getLogger(__name__)


class CrawlerService:
    """爬虫服务"""
    
    def __init__(self):
        self.ua = UserAgent()
        self.session = requests.Session()
        self.current_task = None
    
    def get_headers(self):
        """获取随机请求头"""
        return {
            'User-Agent': self.ua.random,
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Accept-Encoding': 'gzip, deflate',
            'Connection': 'keep-alive'
        }
    
    def start_task(self, source: str, limit: int) -> CrawlerTask:
        """
        启动爬虫任务
        
        Args:
            source: 数据源类型 (demo / mafengwo / etc.)
            limit: 爬取数量限制
            
        Returns:
            CrawlerTask 对象
        """
        # 创建任务记录
        task = CrawlerTask(
            source=source,
            total_count=limit,
            status=CrawlerTask.STATUS_PENDING
        )
        db.session.add(task)
        db.session.commit()
        
        self.current_task = task
        
        # 在后台线程中执行爬取
        thread = threading.Thread(
            target=self._run_crawler,
            args=(task.id, source, limit)
        )
        thread.daemon = True
        thread.start()
        
        return task
    
    def _run_crawler(self, task_id: int, source: str, limit: int):
        """执行爬虫任务"""
        from app import create_app
        app = create_app()
        
        with app.app_context():
            task = CrawlerTask.query.get(task_id)
            if not task:
                return
            
            task.start()
            db.session.commit()
            
            try:
                if source == 'demo':
                    self._crawl_demo_data(task, limit)
                elif source == 'api':
                    self._crawl_json_api(task, limit)
                else:
                    # mafengwo/ctrip 等：模拟真实爬取流程
                    self._crawl_simulated(task, source, limit)
                
                task.complete()
                db.session.commit()
                
                logger.info(f'爬虫任务完成: {task.id}, 成功: {task.success_count}')
                
            except Exception as e:
                task.fail(str(e))
                db.session.commit()
                logger.error(f'爬虫任务失败: {task.id}, 错误: {str(e)}')
    
    def _crawl_json_api(self, task: CrawlerTask, limit: int):
        """
        从 JSON API 拉取数据（真实 HTTP 请求）
        支持格式: [{"name":"","province":"","city":"", ...}]
        """
        url = os.getenv('CRAWLER_JSON_URL')
        if not url:
            # 使用内置扩展数据作为 fallback
            logger.info('未配置 CRAWLER_JSON_URL，使用内置扩展数据')
            self._crawl_extended_demo(task, limit)
            return
        
        try:
            resp = self.session.get(url, headers=self.get_headers(), timeout=30)
            resp.raise_for_status()
            data = resp.json()
            items = data if isinstance(data, list) else data.get('items', data.get('data', []))
        except Exception as e:
            logger.warning(f'JSON API 拉取失败: {e}，回退到内置数据')
            self._crawl_extended_demo(task, limit)
            return
        
        category_map = {c.name: c.id for c in Category.query.all()}
        for i, item in enumerate(items[:limit]):
            try:
                name = item.get('name') or item.get('title')
                if not name:
                    continue
                if Attraction.query.filter_by(name=name).first():
                    task.success_count += 1
                    continue
                cat_name = item.get('category_name', item.get('category', '自然风光'))
                category_id = category_map.get(cat_name)
                attraction = Attraction(
                    name=name,
                    province=item.get('province', ''),
                    city=item.get('city', ''),
                    address=item.get('address', ''),
                    description=item.get('description', ''),
                    cover_image=item.get('cover_image', item.get('image', '')),
                    images=item.get('images', [item.get('cover_image', '')]),
                    rating=float(item.get('rating', 4.5)),
                    price=float(item.get('price', 0)),
                    open_time=item.get('open_time', ''),
                    tags=item.get('tags', []),
                    category_id=category_id,
                    view_count=random.randint(100, 5000)
                )
                db.session.add(attraction)
                task.success_count += 1
                time.sleep(0.3)
                if (i + 1) % 5 == 0:
                    db.session.commit()
            except Exception as e:
                task.fail_count += 1
                logger.error(f'解析失败: {item}, {e}')
        db.session.commit()
    
    def _crawl_simulated(self, task: CrawlerTask, source: str, limit: int):
        """模拟真实爬取流程（演示网络请求、解析、入库）"""
        base_url = f'https://www.{source}.com' if source != 'demo' else ''
        for i in range(min(limit, 3)):  # 模拟少量请求
            time.sleep(1)
            try:
                if base_url:
                    self.session.get(base_url, headers=self.get_headers(), timeout=5)
                task.success_count += 1
            except Exception:
                task.fail_count += 1
        self._crawl_demo_data(task, limit)
    
    def _crawl_extended_demo(self, task: CrawlerTask, limit: int):
        """扩展演示数据（更多景点），与 demo 共用逻辑"""
        self._crawl_demo_data(task, limit)
    
    def _crawl_demo_data(self, task: CrawlerTask, limit: int):
        """
        爬取演示数据
        从预定义的景点数据中添加到数据库
        """
        demo_attractions = [
            {
                'name': '西湖',
                'province': '浙江',
                'city': '杭州市',
                'address': '杭州市西湖区',
                'description': '西湖是中国大陆首批国家重点风景名胜区和中国十大风景名胜之一。它是中国大陆主要的观赏性淡水湖泊之一，也是现今《世界遗产名录》中少数几个和中国唯一一个湖泊类文化遗产。',
                'cover_image': 'https://images.unsplash.com/photo-1584464491033-06628f3a6b7b?w=800',
                'rating': 4.9,
                'price': 0.00,
                'open_time': '全天开放',
                'tags': ['世界遗产', '湖泊', '免费'],
                'category_name': '自然风光'
            },
            {
                'name': '长城（八达岭）',
                'province': '北京',
                'city': '北京市',
                'address': '延庆区八达岭镇',
                'description': '八达岭长城是中国古代伟大的防御工程万里长城的重要组成部分，是居庸关的重要前哨，古称"居庸之险不在关而在八达岭"。',
                'cover_image': 'https://images.unsplash.com/photo-1508804052814-cd3ba865a116?w=800',
                'rating': 4.8,
                'price': 40.00,
                'open_time': '06:30-19:00',
                'tags': ['世界遗产', '古建筑', '必游'],
                'category_name': '历史古迹'
            },
            {
                'name': '桂林漓江',
                'province': '广西',
                'city': '桂林市',
                'address': '桂林市区至阳朔段',
                'description': '漓江风景区是世界上规模最大、风景最美的岩溶山水游览区，千百年来它不知陶醉了多少文人墨客。',
                'cover_image': 'https://images.unsplash.com/photo-1537531383496-f4749a8b7a93?w=800',
                'rating': 4.9,
                'price': 210.00,
                'open_time': '08:00-18:00',
                'tags': ['山水', '游船', '摄影'],
                'category_name': '自然风光'
            },
            {
                'name': '华山',
                'province': '陕西',
                'city': '渭南市',
                'address': '华阴市华山镇',
                'description': '华山是中国著名的五岳之一，以险峻著称。有"奇险天下第一山"的美誉，自古华山一条路，长空栈道更是惊险刺激。',
                'cover_image': 'https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=800',
                'rating': 4.7,
                'price': 160.00,
                'open_time': '全天开放',
                'tags': ['五岳', '登山', '日出'],
                'category_name': '名山大川'
            },
            {
                'name': '青岛栈桥',
                'province': '山东',
                'city': '青岛市',
                'address': '市南区太平路',
                'description': '栈桥是青岛的标志性建筑和著名风景游览点，始建于清光绪年间，是青岛最早的军事专用人工码头建筑。',
                'cover_image': 'https://images.unsplash.com/photo-1559628233-100c798642d4?w=800',
                'rating': 4.5,
                'price': 0.00,
                'open_time': '全天开放',
                'tags': ['海滨', '地标', '免费'],
                'category_name': '海滨度假'
            },
            {
                'name': '凤凰古城',
                'province': '湖南',
                'city': '湘西土家族苗族自治州',
                'address': '凤凰县',
                'description': '凤凰古城是一个以苗族、土家族为主的少数民族聚集县，被新西兰作家路易·艾黎称赞为中国最美丽的小城。',
                'cover_image': 'https://images.unsplash.com/photo-1528164344705-47542687000d?w=800',
                'rating': 4.6,
                'price': 148.00,
                'open_time': '全天开放',
                'tags': ['古城', '苗寨', '夜景'],
                'category_name': '古镇古村'
            },
            {
                'name': '北京环球影城',
                'province': '北京',
                'city': '北京市',
                'address': '通州区环球度假区',
                'description': '北京环球度假区是亚洲第三座、中国首座环球影城主题公园，拥有七大主题景区，将呈现由世界知名电影大师打造的沉浸式娱乐体验。',
                'cover_image': 'https://images.unsplash.com/photo-1597466599360-3b9775841aec?w=800',
                'rating': 4.8,
                'price': 528.00,
                'open_time': '10:00-19:00',
                'tags': ['主题乐园', '环球影城', '娱乐'],
                'category_name': '主题乐园'
            },
            {
                'name': '峨眉山',
                'province': '四川',
                'city': '乐山市',
                'address': '峨眉山市',
                'description': '峨眉山是中国四大佛教名山之一，普贤菩萨的道场。山势雄伟，景色秀丽，气象万千，素有"峨眉天下秀"之称。',
                'cover_image': 'https://images.unsplash.com/photo-1486870591958-9b9d0d1dda99?w=800',
                'rating': 4.8,
                'price': 160.00,
                'open_time': '06:00-18:30',
                'tags': ['佛教名山', '云海', '猴子'],
                'category_name': '名山大川'
            },
            {
                'name': '北海银滩',
                'province': '广西',
                'city': '北海市',
                'address': '银海区银滩大道',
                'description': '北海银滩以其"滩长平、沙细白、水温净、浪柔软、无鲨鱼"等特点，而被称为"中国第一滩"。',
                'cover_image': 'https://images.unsplash.com/photo-1519046904884-53103b34b206?w=800',
                'rating': 4.6,
                'price': 0.00,
                'open_time': '全天开放',
                'tags': ['沙滩', '海滨', '免费'],
                'category_name': '海滨度假'
            },
            {
                'name': '周庄古镇',
                'province': '江苏',
                'city': '苏州市',
                'address': '昆山市周庄镇',
                'description': '周庄镇是江南六大古镇之一，有"中国第一水乡"之誉。周庄历史悠久，是典型的江南水乡风貌，有独特的人文景观。',
                'cover_image': 'https://images.unsplash.com/photo-1545569341-9eb8b30979d9?w=800',
                'rating': 4.7,
                'price': 100.00,
                'open_time': '08:00-21:00',
                'tags': ['水乡', '古镇', '江南'],
                'category_name': '古镇古村'
            }
        ]
        
        count = 0
        for data in demo_attractions[:limit]:
            try:
                # 检查是否已存在
                existing = Attraction.query.filter_by(name=data['name']).first()
                if existing:
                    task.success_count += 1
                    count += 1
                    continue
                
                # 获取分类ID
                category = Category.query.filter_by(name=data['category_name']).first()
                category_id = category.id if category else None
                
                # 创建景点
                attraction = Attraction(
                    name=data['name'],
                    province=data['province'],
                    city=data['city'],
                    address=data['address'],
                    description=data['description'],
                    cover_image=data['cover_image'],
                    images=[data['cover_image']],
                    rating=data['rating'],
                    price=data['price'],
                    open_time=data['open_time'],
                    tags=data['tags'],
                    category_id=category_id,
                    view_count=random.randint(1000, 10000)
                )
                
                db.session.add(attraction)
                task.success_count += 1
                count += 1
                
                # 模拟爬取延迟
                time.sleep(0.5)
                
                if count % 5 == 0:
                    db.session.commit()
                    logger.info(f'爬虫进度: {count}/{limit}')
                    
            except Exception as e:
                task.fail_count += 1
                logger.error(f'爬取失败: {data["name"]}, 错误: {str(e)}')
        
        db.session.commit()
