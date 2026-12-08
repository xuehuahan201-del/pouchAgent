# MAP — 目录与环境映射

> 定位修改或运行对象时读。只记必要关系，不虚构环境。更新遵循 [AGENTS.md](../../AGENTS.md) 写入规则。

## 现有结构（实际，2026-12-06 核验）

```
项目根\                     ← 项目根（git 仓库已初始化，远程见 V-git）
├── AGENTS.md                 ← AI 协作规则
├── PROJECT_INDEX.md          ← 任务路由
├── README.md                 ← 项目说明与文档入口
├── frontend\                 ← Vue3 工程（D10，2026-12-06 创建并实现 23 页）
│   ├── index.html            ← 应用入口（zh-CN、theme-color #F29A38）
│   ├── vite.config.ts  tsconfig*.json  package.json
│   ├── public\               ← favicon.svg、icons.svg（图标 sprite）
│   └── src\
│       ├── main.ts           ← createApp + ElementPlus(zh-cn) + router
│       ├── App.vue           ← 按 route.path 前缀切管理端/用户端壳
│       ├── router\index.ts   ← 全部路由（hash 模式）+ meta.title 写 document.title
│       ├── layouts\
│       │   ├── UserShell.vue  ← 用户端壳：frame-scroll / Tab / FAB（移动优先，≥640px 限宽列）
│       │   └── AdminShell.vue ← 管理端壳：admin-stage / admin-side 侧栏 / admin-top / admin-body（流体自适应）
│       ├── pages\user\       ← 11 页：Login Home Entry EntryAi EntryImport Bills Budget
│       │                        Diagnosis Chat Report Profile
│       ├── pages\admin\      ← 12 页：Dashboard Users Categories Merchants Params Models
│       │                        Prompts Rules RulesTest Tools ToolLogs AiLogs
│       ├── components\
│       │   ├── ui\UiIcon.ts  ← 图标组件（读 icons.ts 字典，sprite 水合）
│       │   ├── ui\icons.ts   ← 图标 path 字典
│       │   └── charts\DualAxisChart.vue ← ECharts 双轴（按需 echarts/core）
│       ├── styles\
│       │   ├── design-system.css ← 设计 token + 组件 + 两端壳；管理端响应式栅格工具类（.dgrid*）与 1200/1080/900/720 断点在此
│       │   ├── element-theme.css ← EP 变量映射到设计 token
│       │   └── app.css       ← 用户端移动优先舞台、管理端 .admin-stage、路由过渡、EP 位置修正
│       ├── mock\index.ts     ← 演示数据（与原型一致）
│       ├── types\index.ts    ← 领域类型（Transaction/Budget/Category/PromptTemplate…）
│       └── utils\            ← cat.ts（分类→气泡/图标/来源标签）、format.ts（金额分→元）
├── prototype\                ← 高保真静态原型（D8，2026-12-06 创建）
│   ├── index.html            ← 总览：全部页面入口 + 设计说明
│   ├── assets\styles.css     ← 单一设计系统（token / 组件 / 手机框+管理壳）
│   ├── assets\ui.js          ← 图标字典 + 手机状态栏/Tab栏 + 管理端侧栏注入
│   ├── login.html  home.html  entry.html  entry-ai.html  entry-import.html
│   ├── bills.html  budget.html  diagnosis.html  chat.html  report.html  profile.html
│   ├── admin-dashboard.html  admin-users.html  admin-categories.html
│   ├── admin-merchants.html  admin-params.html  admin-models.html
│   ├── admin-prompts.html  admin-rules.html  admin-rules-test.html
│   ├── admin-tools.html  admin-tool-logs.html  admin-ai-logs.html
│   └── screens\              ← 预留截图目录（当前为空）
└── docs\
    ├── 可行性分析报告.md      ← 调研与可行性权威依据
    └── context\
        ├── NOW.md            ← 当前状态
        ├── DECISIONS.md      ← 已确认决策
        ├── RISKS.md          ← 风险与待核实
        ├── MAP.md            ← 本文件
        ├── RUNBOOK.md        ← 操作手册
        └── history\
            └── README.md     ← 历史归档索引
```

> `prototype/` 与 `frontend/` 是两套并存产物：改视觉时先改原型再同步 Vue（D8 改版口径），避免视觉漂移。`frontend/src` 下当前**无 `api/` 与 `stores/` 目录**——接口层与状态管理待 W1 后端契约冻结后建，现数据全走 `mock/`。

> **两端布局口径（D11，2026-12-06 实测）**：管理端已无 `.admin-scaler` 固定缩放，改 `.admin-frame` 流体（`max-width:1440px`）+ `.dgrid*` 栅格；用户端 `.frame` 为 100%（手机）/ 430px（≥640）/ 520px（≥1024），假 `.statusbar` 已隐藏。原型 `prototype/` 仍保留评审用 390×844 / 1280×800 展示框，两者刻意不一致，以 `frontend/` 为运行态口径。

## 规划结构（**规划态，后端尚未创建**——W1 后端脚手架落地后以实际为准修订本节）

```
backend\    FastAPI 应用（api / service / dao / ai_core / agent / rag / observability 分层）
docker-compose.yml（W6，规划）
```

> 现状：仓库里**没有 backend 目录**，全部是前端产物（`frontend/`、`prototype/`）与文档。后端骨架属 W1 首项，见 [NOW.md](NOW.md) 下一步第 3 条。
> 规划细节的权威出处：[../可行性分析报告.md](../可行性分析报告.md) 4.1 总体架构。未创建前，任何文档不得把规划结构写成既成事实。

## 环境与版本

| 项 | 值 | 状态 |
|---|---|---|
| Python | 3.14.2（本机实测，`python -V`） | 已核验（项目需求指定 3.12，见下） |
| Node | v24.14.0（本机实测，`node -v`） | 已核验 |
| 前端 dev 端口 | 5174（`frontend/`，Vite）；原型静态服务用 5173 | 已核验（两者可并存） |
| MySQL | 版本未定 | 待核实（RISKS V5） |
| AI 端点 | `https://dashscope.aliyuncs.com/compatible-mode/v1`（OpenAI 兼容） | 已确认（DECISIONS D5） |
| API Key | 使用者自填，不入库不入文档 | 已确认（项目需求） |
| 部署环境 | 未定（本地演示/云服务器） | 待核实（RISKS V6） |

## 待核实补充

- V-git：项目已于 2026-12-08 `git init`（分支 `main`）并推送至 GitHub `xuehuahan201-del/pouchAgent`（仓库名为 pouchAgent，与项目名不同）。远程使用 **SSH** 形式 `git@github.com:...`——HTTPS 在本机被连接重置，SSH 22 端口可用（本机 `~/.ssh/id_ed25519` 已授权）。根 `.gitignore` 忽略 `frontend/node_modules`、`frontend/dist`、`.zcode/`、`.env*`。
- V-py：本机 Python 为 **3.14.2**，与项目需求指定的 3.12 不一致；是否新建 3.12 虚拟环境（或放宽到 3.14）需在 W1 建后端前确认——部分异步库/ORM 对 3.14 支持情况未验证。
- 原型与 Vue 版的自检都只做了 DOM 度量（尺寸/溢出/图标水合/路由可达）与构建/类型检查，**未做像素级视觉比对**；视觉评审以用户浏览器实际观看为准。
