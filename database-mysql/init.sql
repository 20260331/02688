-- -*- coding: utf-8 -*-
-- 旅游景点推荐系统 - 数据库初始化脚本
-- 字符集: utf8mb4

-- 创建数据库
CREATE DATABASE IF NOT EXISTS travel_recommend 
    DEFAULT CHARACTER SET utf8mb4 
    COLLATE utf8mb4_unicode_ci;

USE travel_recommend;

-- 用户表
CREATE TABLE IF NOT EXISTS `user` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `username` VARCHAR(50) NOT NULL UNIQUE COMMENT '用户名',
    `password` VARCHAR(255) NOT NULL COMMENT '密码(BCrypt加密)',
    `email` VARCHAR(100) UNIQUE COMMENT '邮箱',
    `avatar` VARCHAR(500) DEFAULT NULL COMMENT '头像URL',
    `phone` VARCHAR(20) DEFAULT NULL COMMENT '手机号',
    `role` TINYINT DEFAULT 0 COMMENT '角色: 0-普通用户, 1-管理员',
    `status` TINYINT DEFAULT 1 COMMENT '状态: 0-禁用, 1-正常',
    `created_at` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    `updated_at` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    INDEX `idx_username` (`username`),
    INDEX `idx_email` (`email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='用户表';

-- 景点分类表
CREATE TABLE IF NOT EXISTS `category` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `name` VARCHAR(50) NOT NULL UNIQUE COMMENT '分类名称',
    `icon` VARCHAR(50) DEFAULT NULL COMMENT '图标名称',
    `sort_order` INT DEFAULT 0 COMMENT '排序',
    `created_at` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='景点分类表';

-- 景点表
CREATE TABLE IF NOT EXISTS `attraction` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `name` VARCHAR(100) NOT NULL COMMENT '景点名称',
    `province` VARCHAR(50) DEFAULT NULL COMMENT '省份',
    `city` VARCHAR(50) DEFAULT NULL COMMENT '城市',
    `address` VARCHAR(200) DEFAULT NULL COMMENT '详细地址',
    `description` TEXT COMMENT '景点描述',
    `cover_image` VARCHAR(500) DEFAULT NULL COMMENT '封面图片',
    `images` JSON DEFAULT NULL COMMENT '图片集(JSON数组)',
    `rating` DECIMAL(2,1) DEFAULT 0.0 COMMENT '评分',
    `price` DECIMAL(10,2) DEFAULT 0.00 COMMENT '门票价格',
    `open_time` VARCHAR(100) DEFAULT NULL COMMENT '开放时间',
    `tags` JSON DEFAULT NULL COMMENT '标签(JSON数组)',
    `view_count` INT DEFAULT 0 COMMENT '浏览次数',
    `category_id` INT DEFAULT NULL COMMENT '分类ID',
    `status` TINYINT DEFAULT 1 COMMENT '状态: 0-下架, 1-正常',
    `created_at` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    `updated_at` DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP COMMENT '更新时间',
    INDEX `idx_category` (`category_id`),
    INDEX `idx_province` (`province`),
    INDEX `idx_rating` (`rating`),
    INDEX `idx_view_count` (`view_count`),
    FULLTEXT INDEX `idx_fulltext` (`name`, `description`),
    FOREIGN KEY (`category_id`) REFERENCES `category`(`id`) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='景点表';

-- 用户行为表
CREATE TABLE IF NOT EXISTS `user_behavior` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT DEFAULT NULL COMMENT '用户ID',
    `attraction_id` INT NOT NULL COMMENT '景点ID',
    `behavior_type` VARCHAR(20) NOT NULL COMMENT '行为类型: view-浏览, click-点击, stay-停留',
    `duration` INT DEFAULT 0 COMMENT '停留时长(秒)',
    `created_at` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    INDEX `idx_user` (`user_id`),
    INDEX `idx_attraction` (`attraction_id`),
    INDEX `idx_type` (`behavior_type`),
    INDEX `idx_created` (`created_at`),
    FOREIGN KEY (`user_id`) REFERENCES `user`(`id`) ON DELETE CASCADE,
    FOREIGN KEY (`attraction_id`) REFERENCES `attraction`(`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='用户行为表';

-- 收藏表
CREATE TABLE IF NOT EXISTS `collection` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `user_id` INT NOT NULL COMMENT '用户ID',
    `attraction_id` INT NOT NULL COMMENT '景点ID',
    `created_at` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
    UNIQUE INDEX `idx_user_attraction` (`user_id`, `attraction_id`),
    FOREIGN KEY (`user_id`) REFERENCES `user`(`id`) ON DELETE CASCADE,
    FOREIGN KEY (`attraction_id`) REFERENCES `attraction`(`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='收藏表';

-- 爬虫任务表
CREATE TABLE IF NOT EXISTS `crawler_task` (
    `id` INT AUTO_INCREMENT PRIMARY KEY,
    `source` VARCHAR(50) NOT NULL COMMENT '数据源',
    `status` VARCHAR(20) DEFAULT 'pending' COMMENT '状态: pending/running/completed/failed',
    `total_count` INT DEFAULT 0 COMMENT '总数量',
    `success_count` INT DEFAULT 0 COMMENT '成功数量',
    `fail_count` INT DEFAULT 0 COMMENT '失败数量',
    `error_message` TEXT COMMENT '错误信息',
    `started_at` DATETIME DEFAULT NULL COMMENT '开始时间',
    `completed_at` DATETIME DEFAULT NULL COMMENT '完成时间',
    `created_at` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci COMMENT='爬虫任务表';

-- =====================================================
-- 初始化示例数据
-- =====================================================

-- 插入测试用户
-- 密码使用BCrypt加密，原始密码见README
INSERT INTO `user` (`username`, `password`, `email`, `avatar`, `role`, `status`) VALUES
('admin', '$2b$12$/FFC5GfvwQRshv5XkuAjjeXBGJE6nJ5pK.V5WpgaKPvAW2RWVZgem', 'admin@travel.com', 'https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=100&h=100&fit=crop', 1, 1),
('user', '$2b$12$GjIxwFu3qoMhezI0mpXRkewrRQOiO8f0MPEtRDRMWkc9i2fgiOKCe', 'user@travel.com', 'https://images.unsplash.com/photo-1438761681033-6461ffad8d80?w=100&h=100&fit=crop', 0, 1),
('zhangsan', '$2b$12$GjIxwFu3qoMhezI0mpXRkewrRQOiO8f0MPEtRDRMWkc9i2fgiOKCe', 'zhangsan@example.com', 'https://images.unsplash.com/photo-1500648767791-00dcc994a43e?w=100&h=100&fit=crop', 0, 1),
('lisi', '$2b$12$GjIxwFu3qoMhezI0mpXRkewrRQOiO8f0MPEtRDRMWkc9i2fgiOKCe', 'lisi@example.com', 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=100&h=100&fit=crop', 0, 1),
('wangwu', '$2b$12$GjIxwFu3qoMhezI0mpXRkewrRQOiO8f0MPEtRDRMWkc9i2fgiOKCe', 'wangwu@example.com', 'https://images.unsplash.com/photo-1494790108377-be9c29b29330?w=100&h=100&fit=crop', 0, 1);

-- 插入景点分类
INSERT INTO `category` (`name`, `icon`, `sort_order`) VALUES
('自然风光', 'mountain', 1),
('历史古迹', 'landmark', 2),
('主题乐园', 'ferris-wheel', 3),
('海滨度假', 'umbrella-beach', 4),
('名山大川', 'mountain-sun', 5),
('古镇古村', 'home', 6);

-- 插入景点数据（12条）
INSERT INTO `attraction` (`name`, `province`, `city`, `address`, `description`, `cover_image`, `images`, `rating`, `price`, `open_time`, `tags`, `view_count`, `category_id`) VALUES
-- 自然风光
('九寨沟', '四川', '阿坝藏族羌族自治州', '九寨沟县漳扎镇', '九寨沟是世界自然遗产、国家重点风景名胜区、国家AAAAA级旅游景区。九寨沟以翠海、叠瀑、彩林、雪峰、藏情、蓝冰六绝著称于世。', 'https://images.unsplash.com/photo-1513415756790-2ac1db1297d0?w=800', '["https://images.unsplash.com/photo-1513415756790-2ac1db1297d0?w=800", "https://images.unsplash.com/photo-1501785888041-af3ef285b470?w=800"]', 4.9, 250.00, '07:00-18:00', '["世界遗产", "自然风光", "国家5A级"]', 15680, 1),
('张家界国家森林公园', '湖南', '张家界市', '武陵源区金鞭路', '张家界国家森林公园是中国第一个国家森林公园，以其独特的石英砂岩峰林地貌著称，被誉为"扩大的盆景，缩小的仙境"。', 'https://images.unsplash.com/photo-1537531383496-f4749a8b7a93?w=800', '["https://images.unsplash.com/photo-1537531383496-f4749a8b7a93?w=800", "https://images.unsplash.com/photo-1469474968028-56623f02e42e?w=800"]', 4.8, 225.00, '07:00-18:00', '["世界遗产", "国家森林公园", "峰林地貌"]', 12450, 1),

-- 历史古迹
('故宫博物院', '北京', '北京市', '东城区景山前街4号', '故宫是中国明清两代的皇家宫殿，旧称紫禁城，是世界上现存规模最大、保存最为完整的木质结构古建筑之一。', 'https://images.unsplash.com/photo-1508804185872-d7badad00f7d?w=800', '["https://images.unsplash.com/photo-1508804185872-d7badad00f7d?w=800", "https://images.unsplash.com/photo-1584467541268-b040f83be3fd?w=800"]', 4.9, 60.00, '08:30-17:00', '["世界遗产", "皇家宫殿", "博物馆"]', 25680, 2),
('兵马俑', '陕西', '西安市', '临潼区秦陵北路', '秦始皇兵马俑博物馆是中国古代辉煌文明的一张金字名片，被誉为"世界第八大奇迹"。', 'https://images.unsplash.com/photo-1591017403286-fd8493524e1e?w=800', '["https://images.unsplash.com/photo-1591017403286-fd8493524e1e?w=800", "https://images.unsplash.com/photo-1602659142379-fbc8b8a3c7c1?w=800"]', 4.8, 150.00, '08:30-18:00', '["世界遗产", "历史文化", "世界第八大奇迹"]', 18920, 2),

-- 主题乐园
('上海迪士尼乐园', '上海', '上海市', '浦东新区川沙镇', '上海迪士尼乐园是中国内地首座迪士尼主题乐园，拥有七大主题园区，是全球最大的迪士尼城堡所在地。', 'https://images.unsplash.com/photo-1597466599360-3b9775841aec?w=800', '["https://images.unsplash.com/photo-1597466599360-3b9775841aec?w=800", "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=800"]', 4.7, 475.00, '08:30-20:30', '["主题乐园", "亲子游", "迪士尼"]', 32150, 3),
('长隆欢乐世界', '广东', '广州市', '番禺区汉溪大道东', '长隆欢乐世界是国内最大的游乐园之一，拥有多项世界级游乐设施，是全家出游的好去处。', 'https://images.unsplash.com/photo-1513889961551-628c1e5e2ee9?w=800', '["https://images.unsplash.com/photo-1513889961551-628c1e5e2ee9?w=800", "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=800"]', 4.6, 350.00, '09:30-18:00', '["主题乐园", "游乐设施", "亲子"]', 15680, 3),

-- 海滨度假
('三亚亚龙湾', '海南', '三亚市', '亚龙湾国家旅游度假区', '亚龙湾是三亚最著名的海滨度假区，拥有7公里长的银白色海滩，被誉为"天下第一湾"。', 'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800', '["https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=800", "https://images.unsplash.com/photo-1519046904884-53103b34b206?w=800"]', 4.8, 0.00, '全天开放', '["海滨度假", "沙滩", "热带风光"]', 28950, 4),
('厦门鼓浪屿', '福建', '厦门市', '思明区鼓浪屿', '鼓浪屿是厦门市的一个小岛，以其独特的建筑风格和悠闲的生活氛围而闻名，被誉为"万国建筑博览"。', 'https://images.unsplash.com/photo-1559628233-100c798642d4?w=800', '["https://images.unsplash.com/photo-1559628233-100c798642d4?w=800", "https://images.unsplash.com/photo-1580086319619-3ed498161c77?w=800"]', 4.7, 0.00, '全天开放', '["世界遗产", "海岛", "文艺"]', 21350, 4),

-- 名山大川
('黄山', '安徽', '黄山市', '黄山区汤口镇', '黄山以奇松、怪石、云海、温泉、冬雪"五绝"著称于世，被誉为"天下第一奇山"。', 'https://images.unsplash.com/photo-1501785888041-af3ef285b470?w=800', '["https://images.unsplash.com/photo-1501785888041-af3ef285b470?w=800", "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=800"]', 4.9, 190.00, '06:00-17:30', '["世界遗产", "名山", "云海"]', 19850, 5),
('泰山', '山东', '泰安市', '泰山区红门路', '泰山是五岳之首，有"天下第一山"之称，是中华民族精神文化的象征。', 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=800', '["https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=800", "https://images.unsplash.com/photo-1486870591958-9b9d0d1dda99?w=800"]', 4.8, 115.00, '全天开放', '["五岳之首", "日出", "文化名山"]', 16780, 5),

-- 古镇古村
('乌镇', '浙江', '嘉兴市', '桐乡市乌镇镇', '乌镇是典型的江南水乡古镇，拥有7000多年文明史和1300年建镇史，素有"鱼米之乡、丝绸之府"之称。', 'https://images.unsplash.com/photo-1528164344705-47542687000d?w=800', '["https://images.unsplash.com/photo-1528164344705-47542687000d?w=800", "https://images.unsplash.com/photo-1545569341-9eb8b30979d9?w=800"]', 4.7, 150.00, '09:00-22:00', '["江南水乡", "古镇", "世界互联网大会"]', 24680, 6),
('丽江古城', '云南', '丽江市', '古城区', '丽江古城是中国保存最完好的四个古城之一，以纳西文化和独特的建筑风格著称。', 'https://images.unsplash.com/photo-1540202404-a2f29016b523?w=800', '["https://images.unsplash.com/photo-1540202404-a2f29016b523?w=800", "https://images.unsplash.com/photo-1518509562904-e7ef99cdcc86?w=800"]', 4.8, 50.00, '全天开放', '["世界遗产", "纳西文化", "古城"]', 27890, 6);

-- 插入用户收藏数据
INSERT INTO `collection` (`user_id`, `attraction_id`) VALUES
(2, 1), (2, 3), (2, 5),
(3, 2), (3, 4), (3, 7),
(4, 1), (4, 6);

-- 插入用户行为数据（模拟最近7天）
INSERT INTO `user_behavior` (`user_id`, `attraction_id`, `behavior_type`, `duration`, `created_at`) VALUES
(2, 1, 'view', 120, DATE_SUB(NOW(), INTERVAL 1 DAY)),
(2, 1, 'stay', 300, DATE_SUB(NOW(), INTERVAL 1 DAY)),
(2, 3, 'view', 90, DATE_SUB(NOW(), INTERVAL 2 DAY)),
(2, 5, 'view', 150, DATE_SUB(NOW(), INTERVAL 2 DAY)),
(2, 7, 'view', 80, DATE_SUB(NOW(), INTERVAL 3 DAY)),
(3, 2, 'view', 200, DATE_SUB(NOW(), INTERVAL 1 DAY)),
(3, 4, 'view', 180, DATE_SUB(NOW(), INTERVAL 2 DAY)),
(3, 4, 'stay', 420, DATE_SUB(NOW(), INTERVAL 2 DAY)),
(3, 9, 'view', 100, DATE_SUB(NOW(), INTERVAL 3 DAY)),
(4, 1, 'view', 250, DATE_SUB(NOW(), INTERVAL 1 DAY)),
(4, 6, 'view', 130, DATE_SUB(NOW(), INTERVAL 2 DAY)),
(4, 8, 'view', 110, DATE_SUB(NOW(), INTERVAL 4 DAY)),
(5, 3, 'view', 160, DATE_SUB(NOW(), INTERVAL 1 DAY)),
(5, 5, 'view', 140, DATE_SUB(NOW(), INTERVAL 3 DAY)),
(5, 10, 'view', 170, DATE_SUB(NOW(), INTERVAL 5 DAY)),
(NULL, 1, 'view', 60, DATE_SUB(NOW(), INTERVAL 1 DAY)),
(NULL, 2, 'view', 45, DATE_SUB(NOW(), INTERVAL 2 DAY)),
(NULL, 3, 'view', 55, DATE_SUB(NOW(), INTERVAL 3 DAY)),
(NULL, 5, 'view', 70, DATE_SUB(NOW(), INTERVAL 4 DAY)),
(NULL, 7, 'view', 50, DATE_SUB(NOW(), INTERVAL 6 DAY));
