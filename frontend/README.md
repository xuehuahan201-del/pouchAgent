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

- **视觉改动先改 `../prototype/`，再同步到这里**，避免两套视觉漂移（见 `docs/context/DECISIONS.md` D8 改版口径）。
- **展示区块用设计系统 class**（`.page` `.card` `.dcard` `.metric-grid` `.dtable` …）；**交互控件才用 Element-Plus**（`el-select` `el-input-number` `el-table` 等）。EP 默认 `small` 尺寸会让控件偏矮，需要 32px 高时不要传 `size="small"`。
- 金额一律以 **分** 存储、展示时用 `utils/format.ts` 转元。
- 分类的图标/气泡/来源标签统一走 `utils/cat.ts`，不要在各页面重写映射。
- 新增依赖前先确认是否只在单点使用：ECharts 目前只服务 AI 观测页的双轴图，其余图表仍是 CSS 实现。
- 无 `src/api`、`src/stores`：接口层与状态管理待后端契约（OpenAPI）冻结后再建，届时替换 `src/mock`。

## 已知状态

- 登录页是演示表单（提交即跳 `/home`），**无 token、无路由守卫**。
- `vite build` 会提示 vendor chunk 约 1.04MB（Element-Plus 全量注册 + ECharts），属体积告警非错误。
- 自检级别：`vue-tsc -b` 通过（0 错误） / `vite build` 通过（924ms，`UserShell` 与 `AdminShell` 已独立拆包） / 此前 23 路由逐页 DOM 度量通过。**未做像素级视觉比对，待用户验收。**