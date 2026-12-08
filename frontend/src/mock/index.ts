import type { AiCallLog, AiModel, AdminUser, AgentRun, Book, BudgetItem, Category, ClassifyRule, Merchant, PromptTemplate, Suggestion, ToolCallLog, ToolDef, Transaction } from '../types'

/**
 * Mock 数据层（与 prototype/ 演示数据一致）。
 * 目的：在接口未就绪时让页面可完整评审；接后端时只需把这里的导出换成 api/ 的请求。
 */

const D = (y: number, m: number, d: number, h = 12, mi = 0) =>
  `${y}-${String(m).padStart(2, '0')}-${String(d).padStart(2, '0')}T${String(h).padStart(2, '0')}:${String(mi).padStart(2, '0')}:00`

export const books: Book[] = [
  { id: 1, name: '日常', count: 892, active: true },
  { id: 2, name: '旅行', count: 164, active: false },
  { id: 3, name: '家庭', count: 201, active: false },
  { id: 4, name: '工作报销', count: 27, active: false }
]

export const categories: Category[] = [
  { id: 1, name: '餐饮', parentId: null, icon: 'food', color: '#F29A38', budgeted: true, enabled: true, sort: 1 },
  { id: 2, name: '交通', parentId: null, icon: 'car', color: '#4A78EE', budgeted: true, enabled: true, sort: 2 },
  { id: 3, name: '日用', parentId: null, icon: 'bag', color: '#0EA37B', budgeted: true, enabled: true, sort: 3 },
  { id: 4, name: '娱乐', parentId: null, icon: 'gamepad', color: '#7C5CF5', budgeted: true, enabled: true, sort: 4 },
  { id: 5, name: '医疗', parentId: null, icon: 'heart', color: '#E8506E', budgeted: false, enabled: true, sort: 5 },
  { id: 6, name: '居住', parentId: null, icon: 'house', color: '#0EA37B', budgeted: true, enabled: true, sort: 6 },
  { id: 7, name: '学习', parentId: null, icon: 'study', color: '#4A78EE', budgeted: true, enabled: true, sort: 7 },
  { id: 11, name: '外卖', parentId: 1, icon: 'food', color: '#F29A38', budgeted: true, enabled: true, sort: 1 },
  { id: 12, name: '正餐', parentId: 1, icon: 'food', color: '#F29A38', budgeted: true, enabled: true, sort: 2 },
  { id: 21, name: '打车', parentId: 2, icon: 'car', color: '#4A78EE', budgeted: true, enabled: true, sort: 1 },
  { id: 22, name: '地铁公交', parentId: 2, icon: 'car', color: '#4A78EE', budgeted: true, enabled: true, sort: 2 },
  { id: 31, name: '采购', parentId: 3, icon: 'bag', color: '#0EA37B', budgeted: true, enabled: true, sort: 1 }
]

export const merchants: Merchant[] = [
  { id: 1, name: '美团外卖', aliases: ['美团', '美团外卖-朝阳店', '美团外卖-万象城'], defaultCategoryId: 11, hits: 98, status: 'normal' },
  { id: 2, name: '海底捞', aliases: ['海底捞火锅'], defaultCategoryId: 12, hits: 12, status: 'normal' },
  { id: 3, name: '滴滴出行', aliases: ['滴滴', '滴滴打车'], defaultCategoryId: 21, hits: 74, status: 'normal' },
  { id: 4, name: '永辉超市', aliases: ['永辉', '永辉超市-万达店'], defaultCategoryId: 31, hits: 41, status: 'normal' },
  { id: 5, name: '沙县小吃', aliases: ['沙县'], defaultCategoryId: 12, hits: 33, status: 'normal' },
  { id: 6, name: '星巴克', aliases: ['Starbucks'], defaultCategoryId: 11, hits: 28, status: 'pending-merge' },
  { id: 7, name: '饿了么', aliases: ['饿了么-朝阳店'], defaultCategoryId: 11, hits: 16, status: 'pending-merge' }
]

export const transactions: Transaction[] = [
  { id: 8812, bookId: 1, merchant: '沙县小吃', amount: 2800, direction: 'expense', occurredAt: D(2026, 10, 24, 12, 38), categoryPath: '餐饮 / 正餐', source: 'ai', classifySource: 'L1', budgeted: true },
  { id: 8811, bookId: 1, merchant: '滴滴出行', amount: 1950, direction: 'expense', occurredAt: D(2026, 10, 24, 9, 14), categoryPath: '交通 / 打车', source: 'manual', classifySource: 'manual', budgeted: true },
  { id: 8804, bookId: 1, merchant: '永辉超市', amount: 18430, direction: 'expense', occurredAt: D(2026, 10, 23, 20, 2), categoryPath: '日用 / 采购', source: 'import', classifySource: 'L2', budgeted: true },
  { id: 8801, bookId: 1, merchant: '海底捞', amount: 10950, direction: 'expense', occurredAt: D(2026, 10, 23, 12, 30), categoryPath: '餐饮 / 正餐', source: 'ai', classifySource: 'L1', budgeted: true },
  { id: 8798, bookId: 1, merchant: '美团外卖', amount: 4600, direction: 'expense', occurredAt: D(2026, 10, 22, 19, 5), categoryPath: '餐饮 / 外卖', source: 'ai', classifySource: 'L1', budgeted: true },
  { id: 8790, bookId: 1, merchant: '房租', amount: 320000, direction: 'expense', occurredAt: D(2026, 10, 20, 8, 0), categoryPath: '居住 / 房租', source: 'manual', classifySource: 'manual', budgeted: true },
  { id: 8781, bookId: 1, merchant: '公司', amount: 820000, direction: 'income', occurredAt: D(2026, 10, 15, 10, 0), categoryPath: '收入 / 工资', source: 'manual', classifySource: 'manual', budgeted: false }
]

export const monthSummary = {
  income: 820000,
  expense: 543000,
  balance: 277000,
  deltaExpense: -0.124,
  txCount: 63,
  dailyAvg: 17500,
  maxDay: 42100
}

export const categoryShare = [
  { name: '餐饮', value: 158600, color: '#F29A38' },
  { name: '交通', value: 68000, color: '#4A78EE' },
  { name: '购物', value: 124000, color: '#7C5CF5' },
  { name: '居住', value: 132000, color: '#0EA37B' },
  { name: '其他', value: 60400, color: '#E8506E' }
]

export const weekBars = [
  { day: '18', ratio: 0.38, dim: false },
  { day: '19', ratio: 0.66, dim: false },
  { day: '20', ratio: 0.22, dim: true },
  { day: '21', ratio: 0.92, dim: false },
  { day: '22', ratio: 0.48, dim: false },
  { day: '23', ratio: 0.74, dim: false },
  { day: '24', ratio: 0.18, dim: true }
]

export const budgets: BudgetItem[] = [
  { category: '餐饮', budgeted: 150000, activity: 158600, leftover: -8600 },
  { category: '娱乐', budgeted: 50000, activity: 46000, leftover: 4000 },
  { category: '交通', budgeted: 40000, activity: 27200, leftover: 12800 },
  { category: '居住', budgeted: 350000, activity: 308000, leftover: 42000 },
  { category: '日用', budgeted: 60000, activity: 43200, leftover: 16800 },
  { category: '学习', budgeted: 30000, activity: 0, leftover: 30000 }
]

export const budgetSummary = {
  totalBudgeted: 680000,
  totalActivity: 615000,
  usedRatio: 0.905,
  forecastOverspend: 48600
}

export const suggestions: Suggestion[] = [
  { id: 1, title: '把外卖预算拆成「工作日 / 周末」两档', detail: '周末外卖客单价 ¥46，工作日 ¥32。分档后周末额度 800 元，超出即提醒。', saving: 11200, adopted: false },
  { id: 2, title: '取消 2 个低频订阅', detail: '视频会员与云盘近 90 天各只用过 1 次，合计每月 ¥46。', saving: 4600, adopted: false },
  { id: 3, title: '把「餐饮」额度上调 ¥100', detail: '按近 3 个月均值 ¥1,590 看，1,500 的额度会稳定超支；上调后预警更可信。', adopted: true }
]

export const agentRuns: AgentRun[] = [
  {
    runId: 'run_8f3a21',
    title: '10 月消费诊断',
    target: '晓雨',
    startedAt: '2026-10-24 15:41:18',
    duration: '8.2s',
    steps: 6,
    status: 'ok',
    tools: [
      { name: 'Plan', args: { month: '2026-10' }, result: '识别目标：餐饮超支归因；决定先取预算状态再查分类流水', cost: '0.4s', status: 'ok' },
      { name: 'query_budget_status', args: { month: '2026-10', scope: 'category' }, result: '6 条额度，餐饮 leftover=-86', cost: '812ms', status: 'ok' },
      { name: 'query_transactions', args: { category: '餐饮', page: 1, size: 20 }, result: '42 笔，周末 8 笔外卖', cost: '1.1s', status: 'ok' },
      { name: 'aggregate_by_merchant', args: { category: '餐饮', window: '2026-10' }, result: '美团外卖 ¥312（34%）· 海底捞 ¥219 · 沙县 ¥96', cost: '904ms', status: 'ok' },
      { name: 'search_memory', args: { query: '餐饮 预算 周末', topK: 3 }, result: '召回「周末不想做饭」「餐饮预算可放宽」两条偏好', cost: '640ms', status: 'ok' },
      { name: 'Generate', args: { style: '诊断报告' }, result: '3 条建议 · 引用 4 个工具结果', cost: '3.9s', status: 'ok' }
    ]
  },
  { runId: 'run_2c9b07', title: '9 月复盘', target: '林深', startedAt: '2026-10-24 14:02:11', duration: '12.4s', steps: 8, status: 'failed', tools: [] },
  { runId: 'run_77a1de', title: '外卖支出专项', target: '晓雨', startedAt: '2026-10-24 13:47:02', duration: '3.1s', steps: 4, status: 'ok', tools: [] },
  { runId: 'run_40fe55', title: '预算异常排查', target: '阿哲', startedAt: '2026-10-24 10:21:44', duration: '运行中', steps: 2, status: 'running', tools: [] }
]

export const diagnosisReport = {
  conclusion: '餐饮超支不是「吃得多」，而是周末外卖客单价翻了 1.4 倍。',
  saving: 71000,
  decomposition: [
    { label: '周末外卖频次', value: 8, ratio: 1, color: 'linear-gradient(90deg,#F7AE4C,#EE7A2F)' },
    { label: '客单价上升', value: 4600, ratio: 0.62, color: 'linear-gradient(90deg,#9A7BFF,#7C5CF5)' },
    { label: '工作日正餐', value: 3200, ratio: 0.4, color: 'linear-gradient(90deg,#6E93FF,#4A78EE)' }
  ]
}

export const preferences = [
  { id: 1, text: '周末不想做饭，外卖多一点可以接受', similarity: 0.91, enabled: true, updatedAt: '2026-10-21' },
  { id: 2, text: '餐饮预算可放宽到 1,600', similarity: 0.88, enabled: true, updatedAt: '2026-10-19' },
  { id: 3, text: '存钱目标是年底前攒到 20,000', similarity: 0.84, enabled: true, updatedAt: '2026-10-12' },
  { id: 4, text: '打车报销走工作账本', similarity: 0.79, enabled: true, updatedAt: '2026-10-08' },
  { id: 5, text: '不喜欢被频繁提醒预算', similarity: 0.72, enabled: false, updatedAt: '2026-09-30' }
]

export const savingsGoal = { target: 600000, current: 382000 }

export const chatThread = [
  {
    role: 'me' as const,
    text: '这个月我花在吃饭上的钱是不是太多了？'
  },
  {
    role: 'ai' as const,
    text: '是的，餐饮是本月最大支出项，并且已经超出分类额度。',
    kpi: [
      { k: '餐饮支出', v: '¥1,586' },
      { k: '额度', v: '¥1,500' },
      { k: '超支', v: '¥86' }
    ],
    bullets: [
      '超支主要来自周末外卖：8 笔、合计 ¥312，客单价 ¥46。',
      '工作日正餐反而比上月少 ¥38，说明不是整体饭量上升。',
      '若把周末两餐改成自炊，按当前频次每月可省约 ¥112。'
    ],
    cites: ['本月流水 63 笔', '分类额度 6 条', '偏好记忆 2 条']
  }
]

export const reports = {
  week: {
    range: '2026-10-18 ~ 10-24',
    total: 184230,
    delta: -0.147,
    deltaAmount: -31800,
    peakDay: '10-21',
    txCount: 21,
    aiSummary: '本周支出比上周少 ¥318（-14.7%），餐饮与娱乐是下降主力；预算执行 118%，仍处于超支区间。',
    topCategories: [
      { name: '餐饮', value: 42100, ratio: 0.9 },
      { name: '娱乐', value: 28600, ratio: 0.6 },
      { name: '交通', value: 15300, ratio: 0.33 }
    ],
    highlights: [
      { title: '外卖笔数降到 3 笔', detail: '比上周少 4 笔，是本周支出下降的主要原因。' },
      { title: '娱乐支出集中在周六', detail: '单日 ¥186，占本周娱乐支出 65%。' },
      { title: '日均支出 ¥263', detail: '低于本月日均 ¥175 的上限口径…' }
    ]
  }
}

export const aiModels: AiModel[] = [
  { scene: 'chat', modelId: 'qwen-plus', temperature: 0.3, maxTokens: 2048, status: 'healthy' },
  { scene: 'vision', modelId: 'qwen-vl-max', temperature: 0.1, maxTokens: 1024, status: 'healthy' },
  { scene: 'embedding', modelId: 'text-embedding-v4', temperature: 0, maxTokens: 0, batchLimit: 10, status: 'healthy' }
]

export const modelFallback = ['qwen-plus', 'qwen-turbo', 'qwen-flash']

export const prompts: PromptTemplate[] = [
  { scene: '一句话记账', version: 'v3', updatedAt: '2026-10-20', variables: ['{{today}}', '{{category_whitelist}}', '{{merchant_hint}}'], accuracy: '96.2%' },
  { scene: '截图记账', version: 'v2', updatedAt: '2026-10-18', variables: ['{{today}}', '{{category_whitelist}}'], accuracy: '91.8%' },
  { scene: '消费诊断', version: 'v2', updatedAt: '2026-10-16', variables: ['{{month}}', '{{budget_scope}}', '{{tools}}'], accuracy: '—' },
  { scene: '财务问答', version: 'v4', updatedAt: '2026-10-22', variables: ['{{month_summary}}', '{{memory_digest}}'], accuracy: '—' },
  { scene: '分类 L3', version: 'v1', updatedAt: '2026-10-10', variables: ['{{merchant}}', '{{amount}}', '{{category_whitelist}}'], accuracy: '94.7%' }
]

export const promptBody = `你是钱袋子 Agent 的记账助手。
用户会用一句话描述一笔消费。请抽取结构化字段并**只输出 JSON**。

约束：
1. category 必须从 {{category_whitelist}} 中选取二级分类名。
2. 金额以「分」为单位的整数返回；AA 场景请按用户自身份额计算。
3. 时间缺省用 {{today}}；方向缺省为 expense。
4. 不确定时把 confidence 打到 0.6 以下，交由用户核对。

商户别名提示：{{merchant_hint}}`

export const rules: ClassifyRule[] = [
  { id: 1, priority: 10, name: '外卖平台归外卖', conditions: ['merchant contains 美团|饿了么', 'amount between 5~500'], action: '餐饮 / 外卖', hits: 214, enabled: true },
  { id: 2, priority: 20, name: '打车平台归打车', conditions: ['merchant contains 滴滴|高德打车|曹操'], action: '交通 / 打车', hits: 176, enabled: true },
  { id: 3, priority: 30, name: '超市固定采购', conditions: ['merchant contains 永辉|盒马|沃尔玛'], action: '日用 / 采购', hits: 98, enabled: true },
  { id: 4, priority: 40, name: '地铁公交', conditions: ['merchant equals 地铁', 'amount <= 20'], action: '交通 / 地铁公交', hits: 64, enabled: true },
  { id: 5, priority: 50, name: '大额房租', conditions: ['amount >= 2000', 'merchant contains 房租'], action: '居住 / 房租', hits: 6, enabled: false }
]

export const tools: ToolDef[] = [
  { name: 'query_transactions', kind: 'read', desc: '按时间 / 分类 / 商户 / 金额区间分页查询流水，含 AI 溯源标记。', todayCalls: 842, avgCost: '28ms', successRate: '99.9%', enabled: true },
  { name: 'query_budget_status', kind: 'read', desc: '返回月 × 分类的 budgeted / activity / leftover 三元组与预警。', todayCalls: 316, avgCost: '16ms', successRate: '100%', enabled: true },
  { name: 'aggregate_by_merchant', kind: 'read', desc: '按商户聚合金额与笔数，支持时间窗与分类过滤。', todayCalls: 214, avgCost: '62ms', successRate: '99.1%', enabled: true },
  { name: 'search_memory', kind: 'read', desc: '个人偏好向量召回 Top-K，返回内容与相似度。', todayCalls: 408, avgCost: '88ms', successRate: '99.8%', enabled: true },
  { name: 'get_category_tree', kind: 'read', desc: '返回两级分类树与预算归属，供归类与统计口径使用。', todayCalls: 118, avgCost: '9ms', successRate: '100%', enabled: true },
  { name: 'get_spending_trend', kind: 'read', desc: '近 N 周 / 月的支出趋势序列（日 / 周粒度）。', todayCalls: 0, avgCost: '—', successRate: '—', enabled: false },
  { name: 'adopt_suggestion', kind: 'write', desc: '采纳诊断建议：调整预算额度或写入偏好记忆；调用前弹出确认。', todayCalls: 42, avgCost: '31ms', successRate: '100%', enabled: true, needsConfirm: true },
  { name: 'save_feedback', kind: 'write', desc: '保存用户对诊断结论的反馈（有用 / 无用 + 文字），入库供后续评估。', todayCalls: 18, avgCost: '24ms', successRate: '100%', enabled: true, needsConfirm: true }
]

export const toolLogs: ToolCallLog[] = [
  { time: '15:41:22.408', runId: '8f3a21', target: '10 月消费诊断 · 晓雨', tool: 'query_budget_status', cost: '812ms', status: 'ok' },
  { time: '15:41:23.219', runId: '8f3a21', target: '10 月消费诊断 · 晓雨', tool: 'query_transactions', cost: '1.1s', status: 'ok' },
  { time: '15:41:24.331', runId: '8f3a21', target: '10 月消费诊断 · 晓雨', tool: 'aggregate_by_merchant', cost: '904ms', status: 'ok' },
  { time: '15:41:25.238', runId: '8f3a21', target: '10 月消费诊断 · 晓雨', tool: 'search_memory', cost: '640ms', status: 'ok' },
  { time: '14:02:11.884', runId: '2c9b07', target: '9 月复盘 · 林深', tool: 'query_transactions', cost: '12.4s', status: 'err', note: '超时' },
  { time: '14:02:24.301', runId: '2c9b07', target: '9 月复盘 · 林深', tool: '—', cost: '—', status: 'err', note: '超步数上限' },
  { time: '13:47:02.115', runId: '77a1de', target: '外卖支出专项 · 晓雨', tool: 'aggregate_by_merchant', cost: '58ms', status: 'ok' },
  { time: '13:47:02.180', runId: '77a1de', target: '外卖支出专项 · 晓雨', tool: 'adopt_suggestion', cost: '31ms', status: 'pending' },
  { time: '13:47:05.902', runId: '77a1de', target: '外卖支出专项 · 晓雨', tool: 'adopt_suggestion', cost: '44ms', status: 'ok' },
  { time: '10:21:44.550', runId: '40fe55', target: '预算异常排查 · 阿哲', tool: 'query_budget_status', cost: '14ms', status: 'ok' }
]

export const aiLogs: AiCallLog[] = [
  { time: '15:41:31', user: '晓雨', scene: '消费诊断', model: 'qwen-plus', tokensIn: 3142, tokensOut: 1040, latency: '8.2s', status: 'ok', promptVersion: 'v2' },
  { time: '15:38:02', user: '晓雨', scene: '财务问答', model: 'qwen-plus', tokensIn: 2408, tokensOut: 612, latency: '2.1s', status: 'ok', promptVersion: 'v4' },
  { time: '15:34:44', user: '阿哲', scene: '一句话记账', model: 'qwen-plus', tokensIn: 1286, tokensOut: 184, latency: '1.2s', status: 'ok', promptVersion: 'v3' },
  { time: '15:33:10', user: '林深', scene: '截图记账', model: 'qwen-vl-max', tokensIn: 4820, tokensOut: 286, latency: '3.4s', status: 'warn', promptVersion: 'v2' },
  { time: '14:02:11', user: '林深', scene: '消费诊断', model: 'qwen-plus', tokensIn: 5920, tokensOut: null, latency: '12.4s', status: 'err', promptVersion: 'v2' },
  { time: '13:50:47', user: 'Momo', scene: '分类 L3', model: 'qwen-plus', tokensIn: 642, tokensOut: 48, latency: '0.9s', status: 'ok', promptVersion: 'v1' }
]

export const adminUsers: AdminUser[] = [
  { id: 1, name: '晓雨', account: 'xuehua_97', registeredAt: '2026-06-30', txCount: 1284, aiCalls: 3862, quota: '68%', status: 'active' },
  { id: 2, name: '林深', account: 'linshen_dev', registeredAt: '2026-07-14', txCount: 942, aiCalls: 2410, quota: '92%', status: 'quota-warning' },
  { id: 3, name: '阿哲', account: 'azhe_2026', registeredAt: '2026-08-02', txCount: 611, aiCalls: 1284, quota: '34%', status: 'active' },
  { id: 4, name: 'Momo', account: 'momo_x', registeredAt: '2026-09-11', txCount: 188, aiCalls: 402, quota: '17%', status: 'active' },
  { id: 5, name: '测试账号', account: 'qa_bot', registeredAt: '2026-10-01', txCount: 23, aiCalls: 61, quota: '3%', status: 'disabled' }
]

export const adminMetrics = {
  users: 1284,
  txToday: 3862,
  aiCallsToday: 24190,
  failureRate: '0.42%'
}

export const sceneSplit = [
  { name: '一句话', value: 19974, ratio: 0.52, color: 'linear-gradient(90deg,#F7AE4C,#EE7A2F)' },
  { name: '截图', value: 8450, ratio: 0.22, color: 'linear-gradient(90deg,#9A7BFF,#7C5CF5)' },
  { name: '问答', value: 5761, ratio: 0.15, color: 'linear-gradient(90deg,#6E93FF,#4A78EE)' },
  { name: '诊断', value: 3072, ratio: 0.08, color: 'linear-gradient(90deg,#4FD6AF,#0EA37B)' },
  { name: 'L3 分类', value: 1155, ratio: 0.03, color: '#C3C9D2' }
]

export const aiTrend = [40, 52, 46, 64, 57, 70, 36, 62, 74, 86, 60, 68, 80, 100]

export const systemParams = {
  classify: { l2MinSamples: 3, l2DecayDays: 90, l3Confidence: 0.85 },
  budget: { carryover: true, alertThreshold: 0.8, forecastDays: 7 },
  aiLimit: { dailyCallsPerUser: 200, timeoutSeconds: 90, retry: 2 },
  agent: { maxSteps: 8, toolTimeoutMs: 5000, memoryTopK: 3 }
}

export const categoryBugfix = {
  merchant: '美团外卖-朝阳店',
  amount: '33.00',
  direction: '支出',
  note: '黄焖鸡 红包抵扣',
  time: '10-24 12:40',
  book: '日常'
}