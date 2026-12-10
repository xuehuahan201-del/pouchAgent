# RUNBOOK — 操作手册

> ⚠️ **当前状态（2026-12-10）：前端 Vue3 双壳工程已验收合入 `main`；后端 `backend/`（FastAPI + SQLAlchemy 2.0 async）W1-A/B 已在 `feat/w1-backend-foundation` 落地且 pytest 8/8 通过；本机真实 MySQL 建表待用户填写 `backend/.env` 后执行。**
> 文档中的操作步骤不构成执行授权（[AGENTS.md](../../AGENTS.md) 写入规则第 6 条）。执行任何操作前，以本文件 + 当时的实际代码为准；方法变化时更新本文件。

## 1. 环境要求

| 依赖 | 版本 | 来源 |
|---|---|---|
| Node.js | v24.14.0（本机已核验） | 前端构建/运行必需 |
| Python | 3.12.13（`backend/.venv`，由 `uv` 独立锁定） | 后端运行必需（已核验） |
| MySQL | 8.0.18（本机已安装；测试走内存 `aiosqlite`） | 后端持久化（本地库连接待填 `.env`） |
| 阿里云百炼账号 + API Key | 使用者自备 | 项目需求 |

## 2. 后端启动与测试（FastAPI + SQLAlchemy 2.0 async，2026-12-10 落地）

```bash
cd backend
uv sync                              # 自动锁定 Python 3.12 并安装依赖至 backend/.venv

# 自动化测试（零外部库依赖，走内存 SQLite）
uv run pytest -v

# 启动开发服务器（先复制 .env.example 为 .env 并填写本机 MySQL 连接串或临时 SQLite）
uv run uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

启动后可访问 Swagger OpenAPI 文档：`http://127.0.0.1:8000/docs` 与健康检查 `http://127.0.0.1:8000/health`。

## 3. 前端启动（Vue3 工程，已在本机实际运行）

依赖已安装（`frontend/node_modules` 就绪）。命令：

```bash
cd frontend

npm run dev              # 开发服务器，默认 5173（端口被原型占用时会自动换到 5174）
npx vite --port 5174 --strictPort --host 127.0.0.1   # 指定端口，避免与原型静态服务冲突
```

浏览器访问 `http://127.0.0.1:5174/`，默认跳 `#/home`。路由为 hash 模式，可直接改地址栏访问任一页（如 `#/admin/dashboard`）。

类型检查与生产构建：

```bash
npx vue-tsc -b           # 类型检查，0 错误才算通过
npm run build            # vue-tsc -b && vite build，产物在 frontend/dist
npm run preview          # 本地预览构建产物
```

> 构建拆包说明（2026-12-10 更新）：已按 D1 落地用户端 Vant 4 + 管理端 Element-Plus 按需自动引入与路由级拆包，入口 JS 仅 **113.10 kB**（gzip 43.74 kB），用户端与管理端零交叉依赖；仅管理端 `AiLogsPage` 懒加载 ECharts 时会有单个 542 kB chunk 体积告警（**属告警非错误**）。

## 3.5 原型预览（静态，已在本机实际运行）

无需安装依赖，任选其一：

```bash
# A. 直接打开文件
prototype/index.html          # 或双击；总览页含全部 24 页入口

# B. 起本地静态服务（避免个别浏览器对 file:// 的限制）
cd prototype && python -I -m http.server 5173 --bind 127.0.0.1
# 浏览器访问 http://127.0.0.1:5173/index.html
```

## 4. 数据库初始化（脚本已就绪，真实 MySQL 执行待填 `.env`）

```bash
# 1) 在本机 MySQL 8.0 创建空库：
#    CREATE DATABASE IF NOT EXISTS pouch_agent CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
# 2) 复制 backend/.env.example 为 backend/.env 并修改 DATABASE_URL 密码
# 3) 执行幂等建表与演示种子数据脚本（内置 admin/admin1234 与 demo/demo1234）：
cd backend
uv run python scripts/init_db.py
```

Alembic 异步迁移配置位于 `backend/alembic.ini` 与 `backend/alembic/env.py`（已绑定全量 17 张表 `Base.metadata`）。

## 5. 部署（规划，未执行）

```
Docker Compose 方案规划于 W6。部署目标环境待核实（RISKS V6）。
```

## 6. 已验证操作记录

| 操作 | 日期 | 执行者 | 结果 |
|---|---|---|---|
| `cd prototype && python -I -m http.server 5173 --bind 127.0.0.1` | 2026-12-06 | AI（用户授权全程自跑） | 成功；24 页均可加载，DOM 度量自检通过 |
| 原型逐页 DOM 自检（尺寸/横向溢出/图标水合/内部链接） | 2026-12-06 | AI | 通过；未做像素级视觉比对，视觉验收待用户 |
| `cd frontend && npm install`（Vue3 + TS + EP + Router + Axios + ECharts） | 2026-12-06 | AI | 成功；见 `frontend/package.json` |
| `cd frontend && npx vue-tsc -b` | 2026-12-06 | AI | 通过，0 错误（`noUnusedLocals`/`noUnusedParameters` 开启） |
| `cd frontend && npm run build` | 2026-12-06 | AI | 通过；504ms，仅 chunk 体积告警；产物 `frontend/dist` |
| `cd frontend && npx vite --port 5174 --strictPort --host 127.0.0.1` | 2026-12-06 | AI | 成功；dev server 常驻 |
| Vue 版 23 条路由逐页 DOM 自检 | 2026-12-06 | AI | 通过；用户端 `frame-scroll` / 管理端 `admin-body` / `documentElement` 横向溢出均为 0，运行期报错 0，标题与导航高亮随路由正确切换，单视图挂载 |
| 关键交互抽查（分类树切换、规则测试运行、聊天建议发送+流式回复、建议采纳开关、参数开关、EP 下拉/数字框尺寸） | 2026-12-06 | AI | 通过；**未做像素级视觉比对，用户验收未进行** |
| `npm --prefix frontend run build`（`vue-tsc -b && vite build`） | 2026-12-09 | AI | 通过；0 错误，827ms，`UserShell`（1.50 kB）与 `AdminShell`（3.22 kB）独立拆包，仅既有 1.03MB vendor chunk 告警 |
| 真实浏览器视觉与交互自检（390×844 & 1280×800，覆盖 `chat`/`login`/`profile`/`budget`/`diagnosis`/`bills`/`home`/`entry`/`entry-ai`/`entry-import`/`report`/`admin/models`/`admin/params`/`admin/tools`） | 2026-12-09 | AI | 通过；0 控制台报错、0 横向溢出；验证 `chat` 无底栏重叠且自动滚底、`budget` 圆环居中偏差 `0px`、`diagnosis` 立即诊断与历史抽屉、`bills` 账本汇总联动、`login` `admin` 跳转后台；**已于 2026-12-10 用户验收并合入 main** |
| D1 双壳重构构建与产物依赖图检验（`npm run build` + `check_chunks.mjs`） | 2026-12-10 | AI | 通过；`vue-tsc -b && vite build` 0 错误（1.37s），入口 JS 降至 113.10 kB（gzip 43.74 kB）；实测用户端 25 chunk 含 EP/ECharts = 0，管理端 25 chunk 含 Vant = 0 |
| 真实浏览器 Vant 4 移动端与管理端双壳核验（390×844 全 11 页 & 1280×800 核心 5 页） | 2026-12-10 | AI | 通过；0 控制台报错、0 横向溢出；验证 `entry` 数字键盘（接入 `@vant/touch-emulator` 后删除/输入/「完成」收起均通过）与滚轮时间选择器、`bills` 左滑单元格与新建账本弹层、`budget` `van-circle` 居中偏差 `0px`、`diagnosis` 底部 ActionSheet 与报告抽屉、`admin/*` EP 暖色主题与 ECharts；**已于 2026-12-10 用户验收并合入 main** |
| `uv sync --directory backend`（锁定 Python 3.12.13） | 2026-12-10 | AI | 成功；安装 45 个预编译包（`fastapi==0.166.0`、`sqlalchemy==2.1.10`、`asyncmy==0.3.0`、`alembic==1.20.1`、`pwdlib==0.4.2` 等） |
| `backend\.venv\Scripts\pytest.exe -v` | 2026-12-10 | AI | 通过；**8 passed in 2.75s**（覆盖健康/OpenAPI、注册/登录/改密踢旧 Token/头像上传、账本 CRUD、二级分类树与权限隔离、商户 CRUD 与归并、流水 CRUD/月度聚合/跨用户隔离/软删除、管理端用户列表与禁用即时踢下线） |
| SQLAlchemy MySQL 8.0 方言 DDL 编译校验 | 2026-12-10 | AI | 通过；全量 17 张表编译无误（注：真实本机 MySQL 实例连接待用户提供 `.env` 后核验） |
