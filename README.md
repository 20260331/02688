# 旅游景点推荐系统

基于 Flask + Vue 3 的全栈旅游景点推荐系统，支持用户端和管理端，包含数据爬取、个性化推荐等功能。

---

## 1. How to Run

### 使用 Docker（推荐）

```bash
docker-compose up -d --build
```

**如 MySQL 报 `data files are corrupt` 或 `dependency failed: mysql unhealthy`**，需清空数据卷后重起：

```bash
docker-compose down -v
docker-compose up -d --build
```

### 本地开发

**后端**

```bash
cd backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
cp .env.example .env
# 编辑 .env 配置 DATABASE_URL 等
python run.py
```

**用户端前端**

```bash
cd frontend-user
npm install
npm run dev
```

**管理端前端**

```bash
cd frontend-admin
npm install
npm run dev
```

---

## 2. Services

| 服务 | 地址 | 说明 |
|------|------|------|
| 用户端 | http://localhost:8081 | 用户访问入口 |
| 管理端 | http://localhost:8082 | 管理员后台 |
| 后端 API | http://localhost:8080 | REST API 接口 |
| MySQL | localhost:3306 | 数据库 |

---

## 3. 测试账号

| 角色 | 用户名 | 密码 | 说明 |
|------|--------|------|------|
| 管理员 | admin | admin123 | 拥有所有权限，可访问管理端 |
| 普通用户 | user | user123 | 基本功能权限，可收藏、获取推荐 |

若 admin 登录报「用户名或密码错误」，说明数据库为旧版本初始化，可执行修复：

```bash
# Docker 方式
docker exec -i travel-mysql mysql -u travel_user -ptravel123456 travel_recommend < database-mysql/fix_admin_password.sql

# 或本地 MySQL
mysql -u travel_user -ptravel123456 travel_recommend < database-mysql/fix_admin_password.sql
```

---

## 4. 题目内容

帮我制作一个基于Flask的旅游景点推荐系统，需要连接数据库，并且将爬取的数据上传到数据库里面去，包括用户端和管理端，如果是新用户就需要先注册登录，用户端的导航栏包括首页，旅游推荐，热门景点，个人中心

---

## 5. 项目结构

```
label-02688/
├── backend/                 # Flask 后端
│   ├── app/
│   │   ├── models/         # 数据模型
│   │   ├── routes/         # API 路由
│   │   ├── services/       # 业务逻辑
│   │   └── utils/          # 工具函数
│   ├── config.py           # 配置文件
│   ├── run.py              # 入口文件
│   ├── requirements.txt    # Python 依赖
│   ├── tests/              # 单元测试
│   └── Dockerfile
├── frontend-user/           # Vue 用户端
│   ├── src/
│   │   ├── api/            # API 接口
│   │   ├── components/     # 组件
│   │   ├── stores/         # 状态管理
│   │   ├── views/          # 页面
│   │   └── router/         # 路由
│   ├── package.json
│   └── Dockerfile
├── frontend-admin/          # Vue 管理端
│   ├── src/
│   │   ├── api/
│   │   ├── components/
│   │   ├── stores/
│   │   ├── views/
│   │   └── router/
│   ├── package.json
│   └── Dockerfile
├── database-mysql/          # 数据库
│   ├── init.sql            # 初始化脚本（含测试账号与示例数据）
│   └── Dockerfile
├── docs/                    # 文档
│   ├── project_design.md   # 设计文档
│   └── api_documentation.md # API 文档
├── docker-compose.yml       # Docker 编排
└── README.md               # 项目说明
```

---

## 6. 功能清单

### 用户端

| 功能 | 说明 |
|------|------|
| 首页 | 热门景点、分类浏览、个性化推荐 |
| 旅游推荐 | 基于用户行为的智能推荐 |
| 热门景点 | 按浏览量/评分/价格筛选排序 |
| 个人中心 | 用户信息管理、收藏夹 |
| 登录/注册 | JWT 认证 |

### 管理端

| 功能 | 说明 |
|------|------|
| 数据概览 | 统计数据与图表可视化 |
| 景点管理 | 景点 CRUD |
| 分类管理 | 分类 CRUD |
| 用户管理 | 用户状态控制 |
| 数据爬取 | 从演示/API 等源抓取景点数据 |

### 后端 API

- 认证：注册、登录、个人资料
- 景点：列表、详情、热门、推荐、搜索
- 分类：列表、详情
- 收藏：添加、移除、列表
- 行为：记录浏览/点击/停留
- 管理：用户管理、爬虫控制、统计接口

---

## 7. 开发与数据说明

本项目当前使用种子数据用于演示与开发联调：

- **数据来源**：`database-mysql/init.sql` 中插入的示例景点、用户、分类等
- **用途**：开发调试、演示展示
- **生产环境**：接入真实爬虫数据源或导入业务数据后替换即可
- **爬虫扩展**：支持通过环境变量 `CRAWLER_JSON_URL` 配置外部 JSON API 作为数据源

---

## 编码说明

本项目所有文件使用 UTF-8 编码，确保中文正常显示：

- 源代码：UTF-8 without BOM
- 数据库：utf8mb4
- 配置文件：UTF-8

---

## 附录：单元测试

```bash
cd backend
pip install -r requirements.txt
python -m pytest tests/ -v
# 带覆盖率
python -m pytest tests/ -v --cov=app --cov-report=term-missing
```
