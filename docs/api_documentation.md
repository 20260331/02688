# API 接口文档 - 旅游景点推荐系统

## 基础信息

- **Base URL**: `http://localhost:8080/api`
- **认证方式**: JWT Bearer Token
- **响应格式**: JSON

## 通用响应格式

### 成功响应
```json
{
  "code": 200,
  "message": "success",
  "data": {}
}
```

### 错误响应
```json
{
  "code": 400,
  "message": "错误描述",
  "data": null
}
```

### 状态码说明
| 状态码 | 说明 |
|--------|------|
| 200 | 成功 |
| 400 | 请求参数错误 |
| 401 | 未授权/Token过期 |
| 403 | 无权限 |
| 404 | 资源不存在 |
| 500 | 服务器内部错误 |

---

## 认证模块

### 用户注册
```
POST /auth/register
```

**请求体**
```json
{
  "username": "string (4-20字符)",
  "password": "string (6-20字符)",
  "email": "string (邮箱格式)"
}
```

**响应**
```json
{
  "code": 200,
  "message": "注册成功",
  "data": {
    "id": 1,
    "username": "testuser",
    "email": "test@example.com"
  }
}
```

### 用户登录
```
POST /auth/login
```

**请求体**
```json
{
  "username": "string",
  "password": "string"
}
```

**响应**
```json
{
  "code": 200,
  "message": "登录成功",
  "data": {
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "user": {
      "id": 1,
      "username": "testuser",
      "email": "test@example.com",
      "role": 0
    }
  }
}
```

### 获取当前用户信息
```
GET /auth/profile
Authorization: Bearer <token>
```

**响应**
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "id": 1,
    "username": "testuser",
    "email": "test@example.com",
    "avatar": "https://...",
    "phone": "13800138000",
    "role": 0,
    "created_at": "2024-01-01 12:00:00"
  }
}
```

### 更新用户信息
```
PUT /auth/profile
Authorization: Bearer <token>
```

**请求体**
```json
{
  "avatar": "string (可选)",
  "phone": "string (可选)",
  "email": "string (可选)"
}
```

---

## 景点模块

### 获取景点列表
```
GET /attractions
```

**查询参数**
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| page | int | 否 | 页码，默认1 |
| page_size | int | 否 | 每页数量，默认10 |
| category_id | int | 否 | 分类ID |
| province | string | 否 | 省份 |
| keyword | string | 否 | 搜索关键词 |
| sort_by | string | 否 | 排序字段: rating/view_count/price |
| sort_order | string | 否 | 排序方向: asc/desc |

**响应**
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "list": [
      {
        "id": 1,
        "name": "九寨沟",
        "province": "四川",
        "city": "阿坝藏族羌族自治州",
        "cover_image": "https://...",
        "rating": 4.8,
        "price": 250.00,
        "view_count": 10000,
        "category": {
          "id": 1,
          "name": "自然风光"
        }
      }
    ],
    "total": 100,
    "page": 1,
    "page_size": 10
  }
}
```

### 获取景点详情
```
GET /attractions/:id
```

**响应**
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "id": 1,
    "name": "九寨沟",
    "province": "四川",
    "city": "阿坝藏族羌族自治州",
    "address": "九寨沟县漳扎镇",
    "description": "九寨沟位于四川省阿坝藏族羌族自治州...",
    "cover_image": "https://...",
    "images": ["https://...", "https://..."],
    "rating": 4.8,
    "price": 250.00,
    "open_time": "07:00-18:00",
    "tags": ["世界遗产", "自然风光", "国家5A级"],
    "view_count": 10000,
    "category": {
      "id": 1,
      "name": "自然风光"
    },
    "is_collected": false,
    "created_at": "2024-01-01 12:00:00"
  }
}
```

### 获取热门景点
```
GET /attractions/hot
```

**查询参数**
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| limit | int | 否 | 数量限制，默认10 |

### 获取个性化推荐
```
GET /attractions/recommend
Authorization: Bearer <token>
```

**查询参数**
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| limit | int | 否 | 数量限制，默认10 |

### 搜索景点
```
GET /attractions/search
```

**查询参数**
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| keyword | string | 是 | 搜索关键词 |
| page | int | 否 | 页码 |
| page_size | int | 否 | 每页数量 |

### 创建景点（管理员）
```
POST /attractions
Authorization: Bearer <token>
```

**请求体**
```json
{
  "name": "string",
  "province": "string",
  "city": "string",
  "address": "string",
  "description": "string",
  "cover_image": "string",
  "images": ["string"],
  "rating": 4.5,
  "price": 100.00,
  "open_time": "string",
  "tags": ["string"],
  "category_id": 1
}
```

### 更新景点（管理员）
```
PUT /attractions/:id
Authorization: Bearer <token>
```

### 删除景点（管理员）
```
DELETE /attractions/:id
Authorization: Bearer <token>
```

---

## 分类模块

### 获取分类列表
```
GET /categories
```

**响应**
```json
{
  "code": 200,
  "message": "success",
  "data": [
    {
      "id": 1,
      "name": "自然风光",
      "icon": "mountain",
      "sort_order": 1,
      "attraction_count": 10
    }
  ]
}
```

### 创建分类（管理员）
```
POST /categories
Authorization: Bearer <token>
```

**请求体**
```json
{
  "name": "string",
  "icon": "string",
  "sort_order": 1
}
```

---

## 收藏模块

### 获取我的收藏
```
GET /collections
Authorization: Bearer <token>
```

**查询参数**
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| page | int | 否 | 页码 |
| page_size | int | 否 | 每页数量 |

### 添加收藏
```
POST /collections
Authorization: Bearer <token>
```

**请求体**
```json
{
  "attraction_id": 1
}
```

### 取消收藏
```
DELETE /collections/:attraction_id
Authorization: Bearer <token>
```

---

## 用户行为模块

### 记录用户行为
```
POST /behaviors
Authorization: Bearer <token> (可选)
```

**请求体**
```json
{
  "attraction_id": 1,
  "behavior_type": "view" // view: 浏览, click: 点击, stay: 停留
}
```

---

## 管理端接口

### 爬虫控制

#### 启动爬虫
```
POST /admin/crawler/start
Authorization: Bearer <token>
```

**请求体**
```json
{
  "source": "mafengwo", // 数据源
  "category": "自然风光", // 可选
  "limit": 50 // 爬取数量
}
```

#### 获取爬虫状态
```
GET /admin/crawler/status
Authorization: Bearer <token>
```

**响应**
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "status": "running", // idle/running/completed/failed
    "progress": 45,
    "total": 50,
    "current_task": "正在爬取: 九寨沟",
    "started_at": "2024-01-01 12:00:00"
  }
}
```

### 数据统计

#### 获取数据概览
```
GET /admin/statistics/overview
Authorization: Bearer <token>
```

**响应**
```json
{
  "code": 200,
  "message": "success",
  "data": {
    "total_users": 1000,
    "total_attractions": 500,
    "total_views": 50000,
    "today_views": 1000,
    "user_growth": [
      {"date": "2024-01-01", "count": 50},
      {"date": "2024-01-02", "count": 60}
    ],
    "view_growth": [
      {"date": "2024-01-01", "count": 500},
      {"date": "2024-01-02", "count": 600}
    ],
    "category_distribution": [
      {"name": "自然风光", "count": 100},
      {"name": "历史古迹", "count": 80}
    ]
  }
}
```

---

## 错误码说明

| 错误码 | 说明 |
|--------|------|
| 10001 | 用户名已存在 |
| 10002 | 邮箱已注册 |
| 10003 | 用户名或密码错误 |
| 10004 | Token已过期 |
| 10005 | 无效的Token |
| 20001 | 景点不存在 |
| 20002 | 分类不存在 |
| 20003 | 分类下存在景点，无法删除 |
| 30001 | 爬虫任务正在运行 |
| 30002 | 爬虫任务失败 |
