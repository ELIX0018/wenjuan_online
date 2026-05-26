# 在线问卷分发与收集系统

基于 Python FastAPI + Vue3 构建的在线问卷系统，支持问卷设计、分发、匿名填写与数据统计。

## 功能特性

- 用户注册/登录（JWT Token 认证）
- 问卷设计：单选题、多选题、简答题，可设置必填/选填
- 生成问卷分享链接，无需登录即可填写
- 问卷回复管理：查看列表、查看详情
- 简单统计：总回复数、今日回复数
- 设置截止日期或手动停止/恢复收集

## 技术栈

- **后端**: FastAPI + SQLAlchemy + SQLite + python-jose (JWT)
- **前端**: Vue3 + Vue Router + Pinia + Axios + Vite

## 快速启动

### 后端

```bash
cd backend
pip install -r requirements.txt
python run.py
```

后端启动在 http://localhost:8000，API 文档访问 http://localhost:8000/docs

### 前端

```bash
cd frontend
npm install
npm run dev
```

前端启动在 http://localhost:5173

## 项目结构

```
wenjuan/
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI 应用入口
│   │   ├── config.py        # 配置
│   │   ├── database.py      # 数据库连接
│   │   ├── dependencies.py  # 依赖注入
│   │   ├── utils.py         # JWT/密码工具
│   │   ├── models/          # SQLAlchemy 模型
│   │   ├── schemas/         # Pydantic 模式
│   │   └── routers/         # API 路由
│   ├── requirements.txt
│   └── run.py
├── frontend/
│   ├── src/
│   │   ├── api/             # API 调用模块
│   │   ├── components/      # 组件
│   │   ├── views/           # 页面
│   │   ├── router/          # 路由配置
│   │   └── stores/          # Pinia 状态管理
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## 使用流程

1. 注册并登录账号
2. 在 Dashboard 点击"创建问卷"
3. 设计题目（支持单选、多选、简答，可设必填）
4. 创建完成后在问卷详情页复制分享链接
5. 分享链接给他人，无需登录即可填写提交
6. 在问卷详情页查看回复列表和统计数据
7. 可随时设置截止日期或手动停止收集
