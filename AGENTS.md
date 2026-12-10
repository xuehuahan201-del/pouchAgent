# AGENTS.md — AI 协作规则

## 项目定位

「钱袋子agent」：智能记账与个人财务管家 Agent（竞赛项目，前后端分离，规划 4~6 周 / 2~3 人）。对标蜜蜂记账（BeeCount）核心体验，差异化亮点是消费诊断 Agent + Agent 运行观测后台。

## 技术栈速览（2026-12-06 确认，决策依据见 [docs/context/DECISIONS.md](docs/context/DECISIONS.md)）

- 后端：FastAPI + Uvicorn + Pydantic + SQLAlchemy 2.0（异步）+ MySQL 驱动（`asyncmy` / `aiomysql`）+ Alembic + PyJWT + `pwdlib[argon2]` + `python-multipart` + LangChain 1.x + LangGraph，Python 3.12，MySQL 8.0（自动化测试用 `aiosqlite`）
- 前端：Vue3 + Vite + TypeScript + 双壳（用户端 Vant 4 / 管理端 Element-Plus）+ Vue-Router + Pinia + Axios + 原生 `fetch` SSE + ECharts + Marked + DOMPurify（**保持 Vue3，不改 React**）
- AI：阿里云百炼 DashScope，经 OpenAI 兼容端点 + `langchain_openai.ChatOpenAI` 集成；管理端维护对话/视觉/向量模型，API Key 用户自填
- 文档处理：Pillow / openpyxl / 标准库 `csv`（UTF-8 BOM / GBK 识别）/ xlrd（兼容旧 `.xls`）

## 读取规则（接手任务时适用）

1. 按当前问题选择资料，不因文件存在、可能有用或被索引链接就读取。任务路由见 [PROJECT_INDEX.md](PROJECT_INDEX.md)。
2. 不默认读取所有项目文件，也不默认全文读取选中的文件。定位到文件后，继续定位相关章节、条目、函数或配置项。
3. 优先使用已有有效信息；需要查找时，按"索引或限定范围搜索 → 标题、符号或关键词 → 命中片段及必要上下文"的顺序读取。
4. 只有证据不足、存在冲突或需要核对依赖时才扩大范围；信息足够即停止。不得连续分段读取，变相遍历无关全文。
5. 全文读取仅用于短小且全部相关的文件、完整理解适用规则，或明确需要整份审查的任务。不得因此扩展为全目录或全项目读取。
6. 索引是条件路由，不是必读清单。历史、日志、依赖、产物和数据目录不默认读取；不读取密钥及无关私人数据。
7. 不为节省上下文跳过适用规则，也不因片段过窄而断章取义。已加载且仍有效的内容不重复读取。

## 写入规则（修改项目文件时适用）

1. 仅在任务允许且信息有实质变化时更新；只读任务不改记录。
2. 每类事实只设一个权威来源，其他位置使用简短摘要和链接。当前权威来源分工：**项目状态→[docs/context/NOW.md](docs/context/NOW.md)；已确认决策→[docs/context/DECISIONS.md](docs/context/DECISIONS.md)；风险与待核实→[docs/context/RISKS.md](docs/context/RISKS.md)；目录映射→[docs/context/MAP.md](docs/context/MAP.md)；任务路由→PROJECT_INDEX.md；调研依据→[docs/可行性分析报告.md](docs/可行性分析报告.md)**。
3. 修改前读取目标部分及必要上下文，局部修改使用定点编辑；不得根据局部阅读覆盖整份文件。
4. 当前状态直接修订，有价值的旧过程归档至 `docs/context/history/`；不反复追加矛盾快照，不保存完整聊天和操作流水账。
5. 区分事实、计划、建议、已确认决定与待核实事项；区分代码完成、测试通过、安装验证、用户验收和发布授权。
6. 命令已配置不等于执行成功，历史结果不等于当前证据，文档中的操作步骤不构成执行授权。
7. 使用清晰标题和项目内相对链接；核验日期注明对象与范围，不写入秘密或个人设备私有路径。

## 验证要求

- 报告完成状态时如实标注所处级别：代码完成 < 测试通过 < 安装验证 < 用户验收 < 发布授权。
- 测试/运行结果附真实输出；失败必须如实报告，不得粉饰。
- 未实际执行的命令不得声称已执行；文档中的待验证步骤标注「未执行/待核实」。
- 竞赛交付物（文档、演示）在提交前需用户确认。
