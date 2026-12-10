# RUNBOOK — 操作手册

> ⚠️ **当前状态（2026-12-06）：前端 Vue3 工程可运行（`frontend/`，已验证 dev server 与 build）；后端尚无代码；`prototype/` 为纯静态视觉稿可直接打开（见 3.5 节）。**
> 文档中的操作步骤不构成执行授权（[AGENTS.md](../../AGENTS.md) 写入规则第 6 条）。执行任何操作前，以本文件 + 当时的实际代码为准；方法变化时更新本文件。

## 1. 环境要求

| 依赖 | 版本 | 来源 |
|---|---|---|
| Node.js | v24.14.0（本机已核验） | 前端构建/运行必需 |
| Python | 3.12 | 项目需求（本机为 3.14.2，见 [MAP.md](MAP.md) 待核实 V-py） |
| MySQL | ≥8.0（待定） | 待核实（RISKS V5） |
| 阿里云百炼账号 + API Key | 使用者自备 | 项目需求 |

## 2. 后端启动（规划，未执行）

```
步骤未定，待 W1 后端脚手架落地后填写实际命令并标注验证日期与验证人。
```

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

> 已知告警：`vite build` 会输出「部分 chunk > 500 kB」——Element-Plus 全量注册 + ECharts 造成（vendor 约 1.04MB / gzip 338kB），**属告警非错误**。后续可改 EP 按需引入或手动分包。

## 3.5 原型预览（静态，已在本机实际运行）

无需安装依赖，任选其一：

```bash
# A. 直接打开文件
prototype/index.html          # 或双击；总览页含全部 24 页入口

# B. 起本地静态服务（避免个别浏览器对 file:// 的限制）
cd prototype && python -I -m http.server 5173 --bind 127.0.0.1
# 浏览器访问 http://127.0.0.1:5173/index.html
```

## 4. 数据库初始化（规划，未执行）

```
步骤未定。建表基线见 docs/可行性分析报告.md 3.4 数据模型要点。
```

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
| 真实浏览器视觉与交互自检（390×844 & 1280×800，覆盖 `chat`/`login`/`profile`/`budget`/`diagnosis`/`bills`/`home`/`entry`/`entry-ai`/`entry-import`/`report`/`admin/models`/`admin/params`/`admin/tools`） | 2026-12-09 | AI | 通过；0 控制台报错、0 横向溢出；验证 `chat` 无底栏重叠且自动滚底、`budget` 圆环居中偏差 `0px`、`diagnosis` 立即诊断与历史抽屉、`bills` 账本汇总联动、`login` `admin` 跳转后台；**待用户最终验收** |
