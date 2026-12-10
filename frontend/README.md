# 钱袋子 Agent — 前端（Vue3 + Element-Plus）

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
├── main.ts                  createApp + ElementPlus(zh-cn) + router
├── App.vue                  根路由出口（<router-view />）
├── router/index.ts          嵌套路由（hash 模式、懒加载双壳）+ 文档标题
├── layouts/
│   ├── UserShell.vue        滚动区（含切页回顶）/ Tab 栏 / 记账 FAB
│   └── AdminShell.vue       侧栏 / 顶栏 / 内容滚动区（含切页回顶）
├── pages/user/              11 个用户端页面
├── pages/admin/             12 个管理端页面
├── components/
│   ├── ui/UiIcon.ts         SVG 图标组件（字典在 icons.ts）
│   └── charts/DualAxisChart.vue  ECharts 双轴图（按需引入 echarts/core）
├── styles/
│   ├── design-system.css    设计 token + 组件 + 手机/管理壳（与原型同源）
│   ├── element-theme.css    Element-Plus 变量 → 设计 token
│   └── app.css              响应式舞台 / 路由过渡 / 语义化按钮焦点与禁用态 / EP 定位修正
├── mock/index.ts            演示数据（虚构，非真实业务数据）
├── types/index.ts           领域类型
└── utils/                   cat.ts（分类→气泡/图标/来源标签）、format.ts（金额分→元）
```

## 约定

- **组件库优先（D12）**：输入框、开关、按钮、下拉、弹窗、抽屉、线性/环形进度条等通用控件一律直接调用 **Element-Plus**（图表用 ECharts），统一在 `src/styles/element-theme.css` 维护主题，不再手写自定义交互控件。布局与展示卡片沿用 `design-system.css`。
- **用户端去技术化（D13）**：`src/pages/user/` 全部使用面向普通用户的自然语言，不暴露模型名、框架名、向量维度、后端库名、工具调用入参或管理端跳转；技术观测仅保留在 `src/pages/admin/`。
- **二级页无底栏**：`UserShell.vue` 仅在路由声明了 `meta.tab`（且非 `bare`）时渲染底部 `.tabbar`，`chat` / `entry` / `entry-ai` / `entry-import` 等沉浸式二级页不显示底栏，避免与底部操作区重叠。
- 金额一律以 **分** 存储、展示时用 `utils/format.ts` 转元。
- 分类的图标/气泡/来源标签统一走 `utils/cat.ts`，不要在各页面重写映射。
- 新增依赖前先确认是否只在单点使用：ECharts 目前只服务 AI 观测页的双轴图，其余图表仍是 CSS 实现。
- 无 `src/api`、`src/stores`：接口层与状态管理待后端契约（OpenAPI）冻结后再建，届时替换 `src/mock`。

## 已知状态

- 登录页为演示表单（`demo / demo1234` 进 `/home`，`admin / admin1234` 进 `/admin/dashboard`），**尚无真实 JWT token 与路由守卫**（`/admin` 已预留 `meta.requiresAdmin`，待 W1 接入）。
- `vite build` 会提示 vendor chunk 约 1.03MB（Element-Plus 全量注册造成），属体积告警非错误。
- 自检级别：`vue-tsc -b` 通过（0 错误） / `vite build` 通过（827ms，`UserShell` 与 `AdminShell` 独立拆包） / 真实浏览器（390×844 & 1280×800）多页视觉与交互自检通过（0 控制台报错、0 横向溢出、0 重叠）。**待用户最终验收。**