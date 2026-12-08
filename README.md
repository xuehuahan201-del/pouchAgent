# 钱袋子agent

智能记账与个人财务管家 Agent —— 前后端分离的 Web 应用。用户通过**手动记账、一句话记账、截图记账、Excel 导入**四种方式入账；系统提供**月度预算与超支预警、消费诊断 Agent（ReAct + 个人记忆 RAG）、SSE 流式财务问答、周报月报**；管理端维护基础数据（分类/商户/参数）、AI 配置（模型/Prompt/分类规则）及 **Agent 运行观测**（工具中心、工具调用日志、AI 调用观测）。

> **状态：界面层已完成（2026-12-06）。** 高保真静态原型 v0.1（`prototype/`，24 页）与 Vue3 + Element-Plus 工程化实现 v0.2（`frontend/`，23 页，构建通过、逐页 DOM 自检通过）均已产出，**待用户视觉验收**；后端代码尚未创建，数据目前全部来自前端 mock。本 README 的功能描述为规划能力，安装与使用方式后续补充（进展见 [docs/context/NOW.md](docs/context/NOW.md)）。界面预览：`cd frontend && npx vite --port 5174` 后访问 http://127.0.0.1:5174/ ，或直接打开静态原型 [prototype/index.html](prototype/index.html)。

## 技术栈

| 层 | 选型 |
|---|---|
| 后端 | FastAPI + Uvicorn + Pydantic + Tortoise ORM（异步）+ aiomysql + LangChain 1.x + LangGraph + PyJWT，Python 3.12 |
| 前端 | Vue3 + Vite + Element-Plus + Vue-Router + Axios + ECharts + Marked + DOMPurify |
| AI | 阿里云百炼 DashScope（OpenAI 兼容端点），对话/视觉/向量模型由管理端维护，API Key 使用者自填 |
| 数据 | MySQL；文档处理 Pillow / openpyxl / xlrd |

## 功能规划

**用户端**：首页收支概况 · 统一记账（手动/一句话/截图/Excel 导入）· 我的账本 · 月度预算 · 超支预警 · 消费诊断（含执行历史详情抽屉）· 财务问答（SSE 流式）· 周报月报 · 个人偏好

**管理端**：用户管理 · 分类体系 · 商户库 · 系统参数 · AI 模型配置（含连通性测试）· Prompt 模板 · 分类规则 · 分类测试 · 工具中心 · 工具调用日志 · AI 调用观测

完整功能规格与调研依据见 [docs/可行性分析报告.md](docs/可行性分析报告.md)。

## 文档入口

- [AGENTS.md](AGENTS.md) — AI 协作规则（读取/写入/验证）
- [PROJECT_INDEX.md](PROJECT_INDEX.md) — 任务路由（按需找文件从这里开始）
- [prototype/index.html](prototype/index.html) — 高保真静态原型总览（用户端 11 页 + 管理端 12 页，纯静态无依赖）
- [docs/可行性分析报告.md](docs/可行性分析报告.md) — 竞品调研与可行性论证
- [docs/context/NOW.md](docs/context/NOW.md) — 当前状态与下一步
- [docs/context/DECISIONS.md](docs/context/DECISIONS.md) — 已确认决策
- [docs/context/RISKS.md](docs/context/RISKS.md) — 风险与待核实项
- [docs/context/RUNBOOK.md](docs/context/RUNBOOK.md) — 操作手册（当前为待验证骨架）

## 许可与借鉴声明

本项目代码全部原创。对开源项目（BeeCount、Firefly III、Actual、Cent、ezbookkeeping、EasyAccounts）仅借鉴设计思路与交互模式，不复制代码、prompt 原文、关键词表与文案（依据见 [docs/context/DECISIONS.md](docs/context/DECISIONS.md) D4）。
