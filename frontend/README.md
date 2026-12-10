# 钱袋子 Agent — 前端（Vue3 + Vant 4 / Element-Plus 双壳）

高保真原型（`../prototype/`）的 Vue3 工程化实现。**当前仅界面层 + 交互状态，数据全部来自本地 mock，无后端调用。**

## 启动

```bash
npm install            # 首次
npm run dev            # 默认 5173；若被原型静态服务占用会自动换到 5174
npx vite --port 5174 --strictPort --host 127.0.0.1   # 指定端口

npx vue-tsc -b         # 类型检查（0 错误为准）
npm run build          # 类型检查 + 生产构建 → dist/
npm run preview        # 预览构建产物
```

访问 `http://127.0.0.1:5174/`，默认跳 `#/home`。路由为 hash 模式，可直接改地址栏进入任一页。

## 路由一览（23 页）

| 分组 | 路径 |
|---|---|
| 用户端（移动优先响应式） | `/login` `/home` `/entry` `/entry-ai` `/entry-import` `/bills` `/budget` `/diagnosis` `/chat` `/report` `/profile` |
| 管理端（桌面流体自适应） | `/admin/dashboard` `/admin/users` `/admin/categories` `/admin/merchants` `/admin/params` `/admin/models` `/admin/prompts` `/admin/rules` `/admin/rules-test` `/admin/tools` `/admin/tool-logs` `/admin/ai-logs` |

路由与页面标题集中在 [src/router/index.ts](src/router/index.ts)；采用 `/` 与 `/admin` 嵌套路由分别懒加载 `UserShell` / `AdminShell`（`/admin` 预留 `meta.requiresAdmin`），`App.vue` 仅保留 `<router-view />`。

## 目录

```
src/
├── main.ts                  createApp + router（不注册任何 UI 库，双壳按路由懒加载隔离）
├── App.vue                  根路由出口（<router-view />）
├── components.d.ts          unplugin-vue-components 自动生成的按需组件类型声明
├── router/index.ts          嵌套路由（hash 模式、懒加载双壳）+ 文档标题
├── layouts/
│   ├── UserShell.vue        用户端壳：Vant 4 主题 + @vant/touch-emulator + 滚动区/Tab/FAB
│   └── AdminShell.vue       管理端壳：Element-Plus 中文 ConfigProvider + EP 主题 + 侧栏/顶栏
├── pages/user/              11 个用户端页面（全量 Vant 4 移动端组件）
├── pages/admin/             12 个管理端页面（Element-Plus 桌面组件 + ECharts）
├── components/
│   ├── ui/UiIcon.ts         SVG 图标组件（字典在 icons.ts）
│   └── charts/DualAxisChart.vue  ECharts 双轴图（按需引入 echarts/core，仅管理端加载）
├── styles/
│   ├── design-system.css    设计 token + 卡片骨架 + 手机/管理壳（与原型同源）
│   ├── vant-theme.css       Vant 4 CSS 变量 → 设计 token（仅 UserShell 引入）
│   ├── element-theme.css    Element-Plus CSS 变量 → 设计 token（仅 AdminShell 引入）
│   └── app.css              响应式舞台 / 路由过渡 / 语义化按钮焦点与禁用态
├── mock/index.ts            演示数据（虚构，非真实业务数据）
├── types/index.ts           领域类型
└── utils/                   cat.ts（分类→气泡/图标/来源标签）、format.ts（金额分→元）
```

## 约定

- **双壳组件库隔离与组件库优先（D1 / D12）**：通过 `unplugin-vue-components` 按需自动引入：**用户端（`src/pages/user/`）只用 Vant 4**（主题在 `src/styles/vant-theme.css`，`UserShell` 加载 `@vant/touch-emulator` 兼容桌面鼠标预览），**管理端（`src/pages/admin/`）只用 Element-Plus + ECharts**（主题在 `src/styles/element-theme.css`）；两壳路由懒加载零交叉依赖。布局与展示卡片沿用 `design-system.css`。
- **工程配置**：`vite.config.ts` 已配置 `@` 指向 `src/`、`/api` 代理至 `http://127.0.0.1:8000`。
- **用户端去技术化（D13）**：`src/pages/user/` 全部使用面向普通用户的自然语言，不暴露模型名、框架名、向量维度、后端库名、工具调用入参或管理端跳转；技术观测仅保留在 `src/pages/admin/`。
- **二级页无底栏**：`UserShell.vue` 仅在路由声明了 `meta.tab`（且非 `bare`）时渲染底部 `.tabbar`，`chat` / `entry` / `entry-ai` / `entry-import` 等沉浸式二级页不显示底栏，避免与底部操作区重叠。
- 金额一律以 **分** 存储、展示时用 `utils/format.ts` 转元。
- 分类的图标/气泡/来源标签统一走 `utils/cat.ts`，不要在各页面重写映射。
- 新增依赖前先确认是否只在单点使用：ECharts 目前只服务 AI 观测页的双轴图，其余图表仍是 CSS 实现。
- 无 `src/api`、`src/stores`：接口层与状态管理待后端契约（OpenAPI）冻结后再建，届时替换 `src/mock`。

## 已知状态

- 登录页为演示表单（`demo / demo1234` 进 `/home`，`admin / admin1234` 进 `/admin/dashboard`），**尚无真实 JWT token 与路由守卫**（`/admin` 已预留 `meta.requiresAdmin`，待 W1 接入）。
- `vite build` 入口 JS 为 **113.10 kB**（gzip 43.74 kB），用户端 0 字节 `element-plus` / `echarts` 泄漏、管理端 0 字节 `vant` 泄漏；仅管理端 `AiLogsPage` 懒加载 ECharts 时产生单个 542 kB 体积告警（非错误）。
- 自检级别：**用户验收通过**（`vue-tsc -b` 0 错误 / `vite build` 1.37s / 真实浏览器 390×844 & 1280×800 双壳自检 0 控制台报错、0 横向溢出、0 重叠，已于 2026-12-10 合入 `main`）。