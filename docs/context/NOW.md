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
- [x] **前端路由拆壳与交互缺陷优化**（2026-12-08，`feat/frontend-routing-a11y-fixes` 分支，已提交 `6645d6d`）
  - 路由与双壳拆包：`App.vue` 简化为 `<router-view />`，`router/index.ts` 改为 `/`（懒加载 `UserShell`）与 `/admin`（懒加载 `AdminShell`，预留 `meta.requiresAdmin`）嵌套路由；构建产物实测 `UserShell` 1.50 kB、`AdminShell` 3.22 kB 独立拆包
  - 状态与定时器修复：`ModelsPage` 改 `reactive` 浅拷贝 mock、`chatTimeout` 补 `v-model`、连通性测试按 key 隔离定时器并在卸载清理；`ChatPage` 修复 `.frame-scroll` 滚动目标、并发 `Set` 定时器与卸载清理、`pending` 消息改 `reactive`
  - 布局壳清理：`AdminShell` 补齐 `.admin-body` 路由切换自动回顶；`UserShell` 移除已隐藏的假手机状态栏 SVG 死 DOM
- [x] **前端组件库化、视觉修复与用户端业务流程重构**（2026-12-09，`feat/frontend-routing-a11y-fixes` 分支，决策见 [DECISIONS.md](DECISIONS.md) D12/D13）
  - **布局与视觉缺陷修复**：
    - `UserShell` 改为仅主 Tab 页（`meta.tab` 存在且非 `bare`）渲染 `.tabbar`，彻底解决 `ChatPage`（及 `entry`/`entry-ai`/`entry-import` 二级页）底栏与输入区重叠问题；`ChatPage` 顶栏吸顶，流式展开后用 `nextTick + rAF` 滚到底部
    - `BudgetPage` 圆环图由尺寸不匹配的手写 CSS `.donut` 替换为 `<el-progress type="circle" :width="86">`，浏览器实测圆环与中心文字偏差 `dx=0, dy=0`；同步修复娱乐预警 `¥462/¥38` 与分类额度 `¥460/¥40` 数值矛盾
    - `LoginPage` 移除双重边框裸 `<input>`，重构为 `<el-form>` + `<el-input size="large" clearable/show-password>` + `<el-switch>` + `<el-button>`，并支持 `admin` 账号直达 `/admin/dashboard`、普通账号进 `/home`
  - **全站组件库优先迁移（D12）**：全站手写 `.switch` 清零；`ProfilePage`（偏好开关/新增偏好 `<el-dialog>`/目标进度/退出按钮）、`BudgetPage`（圆环/分类进度/结转开关/主按钮）、`EntryPage`、`EntryAiPage`、`EntryImportPage`、`ReportPage`、`BillsPage`、`DiagnosisPage`、`ModelsPage`、`ParamsPage`、`ToolsPage` 核心表单、按钮、进度条、开关、抽屉均统一改用 Element-Plus 组件，同步修复 `element-theme.css` 链接按钮阴影与进度条自定义颜色覆盖问题
  - **用户端去技术化与业务流程闭环（D13）**：
    - 彻底清理用户端 11 页中的模型名、框架名、向量维度、Python 库名、工具函数名及技术栈露出（正则复检 0 残留）
    - `DiagnosisPage` 重构为「智能诊断（范围 `<el-select>` + 真实 loading 模拟）+ 结论/建议 + 历史报告列表（Element-Plus `<el-drawer>` 仅展示结论、指标与建议）」，移除底部重复「运行记录」与越权跳 `/admin/tool-logs` 的「观测后台」按钮
    - `BillsPage` 增加顶栏与汇总卡直达 `/budget` 入口，切换账本时月度统计卡实时动态计算；`HomePage` 右上角铃铛改跳 `/budget`；`ChatPage` 去掉打开即永久卡在加载态的假消息
  - **实测证据（2026-12-09）**：
    - `npm run build`（`vue-tsc -b && vite build`）：0 错误，827ms 通过（仅既有 1.03MB vendor chunk 告警）
    - 真实浏览器（390×844 & 1280×800）多轮视觉与交互自检通过：全检路由 0 控制台报错、0 横向溢出、0 元素重叠（详见 [RUNBOOK.md](RUNBOOK.md) 第 6 节）
    - 校验级别：**构建通过 + 浏览器交互与视觉自检通过**；已推送至 `feat/frontend-routing-a11y-fixes` 分支，待用户最终视觉验收与合入 `main`

## 进行中

（无）

## 阻塞

（无）

## 下一步（按顺序）

1. **前端视觉验收与合入**：请用户浏览 http://127.0.0.1:5174/ 确认 2026-12-09 本轮视觉、组件库化与业务流程改动，确认后可将 `feat/frontend-routing-a11y-fixes` 合入 `main`；后续若需继续打磨前端，可优先处理工程配置（`vite.config.ts` `@` 别名、`/api` 代理、拆包）与清理未使用的 `@element-plus/icons-vue`
2. **W1 后端脚手架与契约冻结**：目录结构按 [MAP.md](MAP.md) 规划态执行（先锁定 Python 3.12 环境）；先冻结前后端 OpenAPI 契约，再建 `frontend/src/api/` 与 `src/stores/`，把 mock 替换为真实 Axios 调用并补齐 JWT 路由守卫（消费 `/admin` 预留的 `meta.requiresAdmin`，对应 [RISKS.md](RISKS.md) R7/R8）
3. **W1 工程债评估**：结合 D12（已全站采用 Element-Plus 组件），W1 前重新确认是否仍引入 Vant 4 或改为 Element-Plus 按需引入（`unplugin-vue-components`）解决 ~1MB vendor chunk 体积问题（原 D1/D11 延后项）
4. **W2 首日 P1 实测**：DashScope 流式工具调用（[RISKS.md](RISKS.md) R1，当前为待核实项）
5. 清理 [RISKS.md](RISKS.md) 中其余「待核实」条目（MySQL 实际版本、百炼可用型号清单）

## 证据入口

- Vue3 应用（dev）：http://127.0.0.1:5174/（本地服务，需自行起服，见 RUNBOOK）
- 高保真原型总览：[../../prototype/index.html](../../prototype/index.html)（本地静态页，直接浏览器打开）
- 前端工程说明：[../../frontend/README.md](../../frontend/README.md)
- 可行性论证与调研来源：[../可行性分析报告.md](../可行性分析报告.md)
- 决策记录：[DECISIONS.md](DECISIONS.md)
- 风险与待核实：[RISKS.md](RISKS.md)
- 历史归档索引：[history/README.md](history/README.md)