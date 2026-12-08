# PROJECT_INDEX — 任务路由

## 项目定位（一句话）

智能记账与个人财务管家 Agent：FastAPI + LangGraph 后端 / Vue3 前端 / 阿里云百炼 AI，对标蜜蜂记账核心体验。

**当前阶段**：可行性调研与选型完成；高保真静态原型 v0.1 + **Vue3 工程化实现 v0.2（23 页，可运行、构建通过）** 已产出，待用户视觉验收；后端代码未创建（详见 [docs/context/NOW.md](docs/context/NOW.md)，更新于 2026-12-06）。

## 任务 → 文件路由

| 当你需要… | 读这个 |
|---|---|
| 接续任务、了解当前进展/阻塞/下一步 | [docs/context/NOW.md](docs/context/NOW.md) |
| 做技术或产品选择，查已确认决策及理由 | [docs/context/DECISIONS.md](docs/context/DECISIONS.md) |
| 评估风险、查看待核实项 | [docs/context/RISKS.md](docs/context/RISKS.md) |
| 定位目录、配置、部署位置 | [docs/context/MAP.md](docs/context/MAP.md) |
| 执行环境搭建/启动/部署等操作前 | [docs/context/RUNBOOK.md](docs/context/RUNBOOK.md) |
| 跑起来看实际界面 / 改页面实现 | [frontend/README.md](frontend/README.md)（启动命令见 RUNBOOK 第 3 节）；页面在 [frontend/src/pages](frontend/src/pages) |
| 改路由、布局壳（手机框 / 管理端侧栏） | [frontend/src/router/index.ts](frontend/src/router/index.ts)、[frontend/src/layouts](frontend/src/layouts) |
| 改设计 token / 组件样式 / EP 主题对齐 | [frontend/src/styles/design-system.css](frontend/src/styles/design-system.css)、[frontend/src/styles/element-theme.css](frontend/src/styles/element-theme.css) |
| 改演示数据 / 领域类型 | [frontend/src/mock/index.ts](frontend/src/mock/index.ts)、[frontend/src/types/index.ts](frontend/src/types/index.ts) |
| 评审界面视觉与信息架构、改视觉前对照 | [prototype/index.html](prototype/index.html)（24 页静态原型入口，D8 改版口径：先改原型再同步 Vue） |
| 查阅竞品调研依据与可行性论证 | [docs/可行性分析报告.md](docs/可行性分析报告.md) |
| 追溯历史调研与归档记录 | [docs/context/history/README.md](docs/context/history/README.md) |
| 了解项目用途与功能规划 | [README.md](README.md) |
| 确认 AI 协作读写规则与验证要求 | [AGENTS.md](AGENTS.md) |

## 路由原则

- 索引是条件路由，不是必读清单：按当前问题选择一行进入，命中即停。
- 本文件只做路由，不复制专题正文；各专题文件职责见 [AGENTS.md](AGENTS.md) 写入规则第 2 条。
- 入口或职责变化时更新本表；不新增等价职责的文件。
