# NOW — 当前状态与接续入口

> 更新：2026-12-09 ｜ 权威状态来源（其他文件只放摘要+链接，按 [AGENTS.md](../../AGENTS.md) 写入规则）

## 当前目标

进入 **W1 地基周**：搭建后端脚手架（FastAPI 骨架、MySQL 全量建表、JWT 认证、分类/商户/流水 CRUD）。前端界面先行已完成（原型 + Vue3 两版），后续按 [DECISIONS.md](DECISIONS.md) D2 里程碑推进。里程碑全表见 D2。

## 已完成

- [x] 竞品调研：BeeCount 源码级深挖 + 5 个同类项目 + DashScope 集成可行性 → 结论已固化至 [../可行性分析报告.md](../可行性分析报告.md)（2026-12-06）
- [x] 可行性分析报告交付并落盘（2026-12-06，Markdown，用户确认格式）
- [x] 前端选型确认：保持 Vue3，不换 React（见 [DECISIONS.md](DECISIONS.md) D1）
- [x] 开发路线确认：地基→AI记账→Agent，6 周里程碑（D2）
- [x] 基础文档体系建立：AGENTS / PROJECT_INDEX / README / context 六件套 / 可行性报告落盘（2026-12-06）
- [x] 高保真静态原型 v0.1：`prototype/` 24 页（用户端 11 + 管理端 12 + 总览 1），纯 HTML/CSS/JS 无依赖（D8）
- [x] **Vue3 工程化实现 v0.2**：`frontend/` 23 页（用户端 11 + 管理端 12）+ 2 个布局壳 + mock 数据层 + 1 个 ECharts 双轴图组件（D10）
  - 校验级别：**构建通过 + dev server 逐页 DOM 自检通过**
    - `npx vue-tsc -b` 通过（0 错误）；`npm run build` 通过（504ms，仅 1.04MB vendor chunk 体积告警，非错误）
    - 23 条路由逐页核验：用户端 `frame-scroll` 横向溢出 = 0、管理端 `admin-body` 横向溢出 = 0、`documentElement` 溢出 = 0、运行期报错 0、页面标题与侧栏/Tab 高亮随路由正确切换、单视图挂载（无重复渲染）
  - **未完成**：像素级视觉比对（浏览器截图仅抽查手机端机框、管理端概览、AI 观测图表）；**未经用户视觉验收**
- [x] **界面改版：去固定舞台，改真响应式**（2026-12-06，决策见 [DECISIONS.md](DECISIONS.md) D11）
  - 管理端：删除 `.admin-scaler` 固定 1280×800 整体缩放，改 `max-width:1440px` 流体框 + 侧栏 `clamp(76px,17vw,216px)`；新增 `.dgrid*` 响应式栅格工具类（`minmax(0,1fr)` 轨道），12 个管理页 36 处内联 `grid-template-columns` 全部替换，管理页内联栅格残留 = 0
  - 用户端：移动优先，手机满屏（圆角 0、隐藏假状态栏）、≥640px 限宽 430px 列、≥1024px 520px 列；Tab/页面底部计入 `env(safe-area-inset-bottom)`
  - 跨端隔离复核：用户端页面指向 `/admin` 的链接 = 0；`profile` 页「AI 服务」改为只读状态行（管理端统一配置）
  - **实测证据（浏览器 viewport 矩阵，非推断）**
    - 管理端 12 路由 × 1440/1280/1024/820：横向溢出均为 **0**；侧栏 216/216/76/76px；框宽 1400/1240/984/820px
    - 用户端 11 路由 × 390/430/768/1280：文档溢出与滚动容器溢出均为 **0**；框宽 390/430/430/520px；圆角 0；假状态栏高度 0
    - AI 观测页 ECharts 双轴图在 1440 下渲染 652×178，栅格列 688/430
    - 校验级别：构建通过（`npx vue-tsc -b` 0 错误；`npm run build` 通过，仅既有 1.04MB vendor chunk 告警）；**未经用户视觉验收**
- [x] **前端路由拆壳与交互缺陷优化**（2026-12-08，`feat/frontend-routing-a11y-fixes` 分支）
  - 路由与双壳拆包：`App.vue` 简化为 `<router-view />`，`router/index.ts` 改为 `/`（懒加载 `UserShell`）与 `/admin`（懒加载 `AdminShell`，预留 `meta.requiresAdmin`）嵌套路由；构建产物实测 `UserShell` 1.47 kB、`AdminShell` 3.22 kB 独立拆包
  - 状态与定时器修复：`ModelsPage` 改 `reactive` 浅拷贝 mock、`chatTimeout` 补 `v-model`、连通性测试按 key 隔离定时器并在卸载清理；`ChatPage` 修复 `.frame-scroll` 滚动目标、并发 `Set` 定时器与卸载清理、`pending` 消息改 `reactive`
  - 布局壳清理：`AdminShell` 补齐 `.admin-body` 路由切换自动回顶；`UserShell` 移除已隐藏的假手机状态栏 SVG 死 DOM
  - 核心交互语义化：`LoginPage` 补 `<form>` 回车提交，`EntryPage` / `ChatPage` / `ModelsPage` 核心开关与操作按钮改语义化 `<button>` 并补 `:disabled` / `role="switch"`；`app.css` 统一补 button 重置、`:focus-visible` 与 `:disabled` 样式
  - 校验级别：**构建通过**（`npm run build`：`vue-tsc -b` 0 错误，`vite build` 924ms 通过，仅既有 1.03MB vendor chunk 告警）；本地 dev server（5174）启动通过；**未经用户视觉验收**

## 进行中

（无）

## 阻塞

（无）

## 下一步（按顺序）

1. **前端视觉验收**：请用户浏览 http://127.0.0.1:5174/（命令见 [RUNBOOK.md](RUNBOOK.md) 3 节）逐页确认「通过 / 需要改哪一页」；顺手拖动窗口宽度看管理端侧栏收起与用户端限宽列是否符合预期；改样式时先改 `prototype/` 再同步 `frontend/`（D8 改版口径）
2. **W1 首项工程债（已记录，未实施）**：Element-Plus 与 Vant 4 分包注册/样式分离，避免移动端首屏加载整包 EP（约 1MB vendor chunk）——用户已同意推迟到 W1（见 [DECISIONS.md](DECISIONS.md) D11「延后项」）
3. **W1 后端脚手架**：目录结构按 [MAP.md](MAP.md) 规划态执行；先冻结前后端 API 契约（OpenAPI），再把 `frontend/src/mock` 换成真实 Axios 调用（对应 [RISKS.md](RISKS.md) R7）
4. **W2 首日 P1 实测**：DashScope 流式工具调用（[RISKS.md](RISKS.md) R1，当前为待核实项）
5. 清理 [RISKS.md](RISKS.md) 中其余「待核实」条目（MySQL/Node 实际版本、百炼可用型号清单）

## 证据入口

- Vue3 应用（dev）：http://127.0.0.1:5174/（本地服务，需自行起服，见 RUNBOOK）
- 高保真原型总览：[../../prototype/index.html](../../prototype/index.html)（本地静态页，直接浏览器打开）
- 前端工程说明：[../../frontend/README.md](../../frontend/README.md)
- 可行性论证与调研来源：[../可行性分析报告.md](../可行性分析报告.md)
- 决策记录：[DECISIONS.md](DECISIONS.md)
- 风险与待核实：[RISKS.md](RISKS.md)
- 历史归档索引：[history/README.md](history/README.md)