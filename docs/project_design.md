# 项目设计文档 - 旅游景点推荐系统

## 1. 系统架构

```mermaid
flowchart TD
    subgraph Frontend["前端层"]
        UA[用户端 Vue3]
        AA[管理端 Vue3]
    end
    
    subgraph Backend["后端层"]
        API[Flask API Server]
        CRAWLER[景点数据爬虫]
        RECOMMEND[推荐算法引擎]
    end
    
    subgraph Database["数据层"]
        MySQL[(MySQL Database)]
    end
    
    UA --> |HTTP/REST| API
    AA --> |HTTP/REST| API
    API --> MySQL
    CRAWLER --> |数据写入| MySQL
    API --> RECOMMEND
    RECOMMEND --> MySQL
```

## 2. 数据模型

```mermaid
erDiagram
    USER ||--o{ USER_BEHAVIOR : has
    USER ||--o{ COLLECTION : has
    ATTRACTION ||--o{ USER_BEHAVIOR : receives
    ATTRACTION ||--o{ COLLECTION : in
    ATTRACTION }o--|| CATEGORY : belongs_to
    
    USER {
        int id PK
        varchar username UK
        varchar password
        varchar email
        varchar avatar
        varchar phone
        int role
        datetime created_at
        datetime updated_at
    }
    
    ATTRACTION {
        int id PK
        varchar name
        varchar province
        varchar city
        varchar address
        text description
        varchar cover_image
        text images
        decimal rating
        decimal price
        varchar open_time
        text tags
        int view_count
        int category_id FK
        datetime created_at
        datetime updated_at
    }
    
    CATEGORY {
        int id PK
        varchar name
        varchar icon
        int sort_order
        datetime created_at
    }
    
    USER_BEHAVIOR {
        int id PK
        int user_id FK
        int attraction_id FK
        varchar behavior_type
        datetime created_at
    }
    
    COLLECTION {
        int id PK
        int user_id FK
        int attraction_id FK
        datetime created_at
    }
```

## 3. 接口清单

### 认证模块 (Auth)
| Method | Path | 描述 |
|--------|------|------|
| POST | /api/auth/register | 用户注册 |
| POST | /api/auth/login | 用户登录 |
| GET | /api/auth/profile | 获取当前用户信息 |
| PUT | /api/auth/profile | 更新用户信息 |
| PUT | /api/auth/password | 修改密码 |

### 景点模块 (Attraction)
| Method | Path | 描述 |
|--------|------|------|
| GET | /api/attractions | 景点列表（分页、筛选） |
| GET | /api/attractions/:id | 景点详情 |
| GET | /api/attractions/hot | 热门景点 |
| GET | /api/attractions/recommend | 个性化推荐 |
| GET | /api/attractions/search | 搜索景点 |
| POST | /api/attractions | 创建景点（管理员） |
| PUT | /api/attractions/:id | 更新景点（管理员） |
| DELETE | /api/attractions/:id | 删除景点（管理员） |

### 分类模块 (Category)
| Method | Path | 描述 |
|--------|------|------|
| GET | /api/categories | 分类列表 |
| POST | /api/categories | 创建分类（管理员） |
| PUT | /api/categories/:id | 更新分类（管理员） |
| DELETE | /api/categories/:id | 删除分类（管理员） |

### 收藏模块 (Collection)
| Method | Path | 描述 |
|--------|------|------|
| GET | /api/collections | 我的收藏列表 |
| POST | /api/collections | 添加收藏 |
| DELETE | /api/collections/:id | 取消收藏 |

### 用户行为模块 (Behavior)
| Method | Path | 描述 |
|--------|------|------|
| POST | /api/behaviors | 记录用户行为（浏览、点击等） |

### 数据爬取模块 (Crawler) - 管理端
| Method | Path | 描述 |
|--------|------|------|
| POST | /api/admin/crawler/start | 启动爬虫任务 |
| GET | /api/admin/crawler/status | 获取爬虫状态 |
| GET | /api/admin/crawler/logs | 获取爬虫日志 |

### 统计模块 (Statistics) - 管理端
| Method | Path | 描述 |
|--------|------|------|
| GET | /api/admin/statistics/overview | 数据概览 |
| GET | /api/admin/statistics/attractions | 景点统计 |
| GET | /api/admin/statistics/users | 用户统计 |

## 4. 页面清单

### 用户端页面
| 页面 | 路由 | 功能描述 |
|------|------|----------|
| 首页 | / | Banner轮播、热门推荐、分类入口、搜索 |
| 旅游推荐 | /recommend | 基于用户行为的个性化推荐列表 |
| 热门景点 | /hot | 热门景点排行榜、筛选 |
| 景点详情 | /attraction/:id | 景点图片、介绍、评分、收藏 |
| 个人中心 | /profile | 用户信息、我的收藏、浏览历史 |
| 登录 | /login | 用户登录 |
| 注册 | /register | 用户注册 |

### 管理端页面
| 页面 | 路由 | 功能描述 |
|------|------|----------|
| 登录 | /login | 管理员登录 |
| 数据概览 | /dashboard | 统计数据、图表展示 |
| 景点管理 | /attractions | 景点CRUD、搜索筛选 |
| 分类管理 | /categories | 分类CRUD |
| 用户管理 | /users | 用户列表、状态管理 |
| 数据爬取 | /crawler | 启动爬虫、查看日志 |

## 5. 示例数据规划

### 核心业务实体示例数据
| 实体 | 数量 | 说明 |
|------|------|------|
| 用户 (User) | 5 条 | 含1个管理员、4个普通用户 |
| 分类 (Category) | 6 条 | 自然风光、历史古迹、主题乐园、海滨度假、名山大川、古镇古村 |
| 景点 (Attraction) | 12 条 | 每个分类2个热门景点 |
| 收藏 (Collection) | 8 条 | 模拟用户收藏行为 |
| 用户行为 (UserBehavior) | 20 条 | 模拟浏览、收藏行为 |

### 统计数据维度覆盖
- 时间维度：最近7天的用户行为数据
- 分类维度：每个分类有2-3个景点
- 地区维度：覆盖5个以上省份

## 6. 前端设计规范

### 6.1 设计方向
- **美学风格**: 清新自然 + 现代简约
- **设计关键词**: 旅行、探索、自然、清新、信任
- **情绪参考**: 让用户感受到旅行的轻松愉悦，界面如同翻阅精美的旅行杂志

### 6.2 色彩体系
- **主色 (Primary)**: `#10B981` (翡翠绿) — 自然、生机、旅行
- **辅色 (Secondary)**: `#3B82F6` (天空蓝) — 开阔、信任
- **强调色 (Accent)**: `#F59E0B` (日落橙) — 热情、温暖、推荐标记
- **中性色阶梯**:
  - 50: `#F9FAFB`
  - 100: `#F3F4F6`
  - 200: `#E5E7EB`
  - 300: `#D1D5DB`
  - 400: `#9CA3AF`
  - 500: `#6B7280`
  - 600: `#4B5563`
  - 700: `#374151`
  - 800: `#1F2937`
  - 900: `#111827`
  - 950: `#030712`
- **语义色**:
  - Success: `#22C55E`
  - Warning: `#F59E0B`
  - Error: `#EF4444`
  - Info: `#3B82F6`
- **60-30-10 法则**: 60% 浅灰白背景 / 30% 主色绿系 / 10% 强调橙

### 6.3 字体体系
- **标题字体**: `Noto Sans SC` (思源黑体) — Google Fonts
- **正文字体**: `Noto Sans SC` — 保持一致性
- **英文标题**: `Poppins` — Google Fonts，现代几何感
- **字号阶梯**:
  - xs: 12px
  - sm: 14px
  - base: 16px
  - lg: 18px
  - xl: 20px
  - 2xl: 24px
  - 3xl: 30px
  - 4xl: 36px
- **行高**: 正文 1.6 / 标题 1.3
- **字重**: Regular(400) / Medium(500) / Semibold(600) / Bold(700)

### 6.4 间距与布局
- **基准单位**: 4px
- **间距阶梯**: 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64 px
- **栅格系统**: 12列，间距 24px，最大宽度 1280px
- **断点**:
  - sm: 640px
  - md: 768px
  - lg: 1024px
  - xl: 1280px
  - 2xl: 1536px

### 6.5 组件规范
- **圆角**: sm(4px) / md(8px) / lg(12px) / xl(16px) / full(9999px)
- **阴影层级**:
  - sm: `0 1px 2px rgba(0,0,0,0.05)`
  - md: `0 4px 6px rgba(0,0,0,0.07)`
  - lg: `0 10px 15px rgba(0,0,0,0.1)`
  - xl: `0 20px 25px rgba(0,0,0,0.15)`
- **边框**: `#E5E7EB` 1px，hover 时使用主色
- **卡片样式**: 白底 + lg圆角 + md阴影 + hover放大1.02

### 6.6 动效规范
- **过渡时长**: 快(150ms) / 中(250ms) / 慢(400ms)
- **缓动函数**: `cubic-bezier(0.4, 0, 0.2, 1)`
- **页面转场**: 淡入淡出 + 轻微上移
- **滚动动画**: 元素入场时从下方淡入
- **微交互**:
  - Hover: 颜色加深 + 轻微上移
  - Focus: 边框高亮 + 阴影扩散
  - Active: 轻微缩小 0.98

### 6.7 平台适配说明
- **目标平台**: Web 浏览器
- **响应式**: 优先移动端适配（Mobile First）
- **支持浏览器**: Chrome 90+, Firefox 88+, Safari 14+, Edge 90+

### 6.8 图片与媒体资源清单
| 位置 | 类型 | 数量 | 关键词 |
|------|------|------|--------|
| 首页 Banner | 轮播图 | 3张 | 旅游 风景 山水 |
| 景点封面 | 景点图片 | 12张 | 各景点名称 |
| 分类图标 | SVG图标 | 6个 | Lucide Icons |
| 用户默认头像 | 头像 | 1张 | 抽象用户头像 |
| 空状态插图 | 插画 | 3张 | 空收藏 空搜索 |
