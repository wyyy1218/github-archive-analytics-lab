# GitHub Archive Analytics Lab

基于 GitHub / GH Archive 公开数据的逆向工程数据库设计与分析平台。项目将原始事件数据结构化存入 MySQL，提供 FastAPI 分析接口、可视化大屏，以及可交互的 GitHub Lab 模拟子系统。

## 功能概览

- **数据分析库 (`github_archive_db`)**：用户、仓库、事件、PR、关注关系等 12 张表，支持统计排行、趋势、关系网络查询
- **实验室库 (`github_lab`)**：模拟 GitHub 的用户、组织、仓库、Issue、Commit、密钥等完整业务场景
- **REST API**：FastAPI 提供归档数据查询与 Lab 端注册、仓库管理、协作等功能
- **可视化前端**：单页大屏（ECharts），支持数据浏览与 Lab 模式操作

## 技术栈

| 层级 | 技术 |
|------|------|
| 数据库 | MySQL 8.0+ |
| 后端 | FastAPI, SQLAlchemy, PyMySQL, JWT |
| 前端 | HTML, JavaScript, ECharts, Tailwind CSS (CDN) |
| 数据导入 | pandas, SQLAlchemy |

## 目录结构

```
.
├── data/                 # CSV 数据集与 import_csv.py
├── data_sql/             # DDL、种子数据、迁移脚本
├── backend/              # FastAPI 应用
│   ├── app/
│   ├── requirements.txt
│   └── .env.example
├── frontend/
│   └── index.html        # 可视化大屏
└── entity_transformer.py # 原始 JSON 实体转换工具（可选）
```

## 环境要求

- Python 3.10+
- MySQL 8.0+
- VS Code（推荐）及 Live Server 插件（用于打开前端）

## 快速开始

### 1. 初始化数据库

启动 MySQL 后，依次执行：

```sql
source data_sql/init.sql;
source data_sql/init_lab.sql;
```

可选：导入 Lab 演示数据

```sql
source data_sql/insert.sql;
-- 或使用完整种子：insert_lab_full_data.sql 及 part2~part5
```

### 2. 配置后端

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Linux / macOS
pip install -r requirements.txt
copy .env.example .env          # Windows
# cp .env.example .env          # Linux / macOS
```

编辑 `backend/.env`，填写 MySQL 密码与 `SECRET_KEY`。

### 3. 导入 CSV 数据（archive 库）

确保已执行 `init.sql` 建表后，在项目根目录运行：

```bash
python data/import_csv.py
```

脚本会读取 `data/` 目录下 11 个 CSV 并写入 `github_archive_db`。`issues.csv` 为预留原始数据，当前 schema 未包含对应表，不会自动导入。

可选：补全缺失头像与 PR 状态

```bash
cd backend
python fix_data.py
```

### 4. 启动 API

```bash
cd backend
uvicorn app.main:app --reload
```

- API 根地址：http://127.0.0.1:8000
- 交互文档：http://127.0.0.1:8000/docs

### 5. 打开前端

用 VS Code Live Server 打开 `frontend/index.html`，默认请求 `http://127.0.0.1:8000/api/v1`。

## 数据库说明

| 数据库 | 用途 | 主要表数量 |
|--------|------|------------|
| `github_archive_db` | GH Archive 归档分析 | 12 张核心表 |
| `github_lab` | GitHub 业务模拟 | 20+ 张 `lab_*` 表 |

**`github_archive_db` 核心表**：`users`, `repositories`, `events`, `pull_requests`, `user_follows`, `repo_contributors`, `stargazers` 等。

**`github_lab` 核心模块**：用户与组织、仓库与分支/提交、Issue/PR/评论、星标/关注、密钥与 Webhook。

详细 DDL 见 `data_sql/init.sql` 与 `data_sql/init_lab.sql`。

## API 概览

| 前缀 | 说明 |
|------|------|
| `/api/v1/repos` | 归档仓库查询 |
| `/api/v1/stats` | 统计与原始表浏览 |
| `/api/v1/users` | 用户与事件 |
| `/api/v1/lab/auth` | Lab 注册 / 登录 |
| `/api/v1/lab/repos` | Lab 仓库、Issue、Commit |
| `/api/v1/lab/orgs` | 组织管理 |
| `/api/v1/lab/admin` | 管理员接口 |

## 其他脚本

- `entity_transformer.py`：将 GitHub 实体 JSON 转为规范化 DataFrame，供上游采集使用
- `data_sql/secret.sql`：Lab 用户隐私视图与字段
- `data_sql/add_commits_table.sql`：Commit 相关表迁移

## 课程说明

本项目为数据库实践课程作业：GH Archive 数据逆向工程、关系型建模、SQL 查询与 Web 应用集成。

## 许可证

仅供学习与课程交流使用。
