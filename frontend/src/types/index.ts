/** 分类来源：三层兜底 + 导入 */
export type ClassifySource = 'L1' | 'L2' | 'L3' | 'manual'

/** 流水来源渠道（列表上的溯源标签） */
export type EntryChannel = 'ai' | 'manual' | 'import'

export interface Category {
  id: number
  name: string
  parentId: number | null
  icon: string
  color: string
  budgeted: boolean
  enabled: boolean
  sort: number
}

export interface Merchant {
  id: number
  name: string
  aliases: string[]
  defaultCategoryId: number | null
  hits: number
  status: 'normal' | 'pending-merge'
}

export interface Transaction {
  id: number
  bookId: number
  merchant: string
  amount: number // 单位：分，展示时格式化
  direction: 'expense' | 'income'
  occurredAt: string
  categoryPath: string // 例如「餐饮 / 外卖」
  source: EntryChannel
  classifySource: ClassifySource
  note?: string
  budgeted: boolean
}

export interface Book {
  id: number
  name: string
  count: number
  active: boolean
}

export interface BudgetItem {
  category: string
  budgeted: number
  activity: number
  leftover: number
}

export interface Suggestion {
  id: number
  title: string
  detail: string
  saving?: number
  adopted: boolean
}

export interface AgentRun {
  runId: string
  title: string
  target: string
  startedAt: string
  duration: string
  steps: number
  status: 'ok' | 'running' | 'failed'
  tools: ToolCallStep[]
}

export interface ToolCallStep {
  name: string
  args: Record<string, unknown>
  result: string
  cost: string
  status: 'ok' | 'warn' | 'err'
}

export interface AiModel {
  scene: 'chat' | 'vision' | 'embedding'
  modelId: string
  temperature: number
  maxTokens: number
  batchLimit?: number
  status: 'healthy' | 'degraded'
}

export interface PromptTemplate {
  scene: string
  version: string
  updatedAt: string
  variables: string[]
  accuracy?: string
}

export interface ClassifyRule {
  id: number
  priority: number
  name: string
  conditions: string[]
  action: string
  hits: number
  enabled: boolean
}

export interface ToolDef {
  name: string
  kind: 'read' | 'write'
  desc: string
  todayCalls: number
  avgCost: string
  successRate: string
  enabled: boolean
  needsConfirm?: boolean
}

export interface ToolCallLog {
  time: string
  runId: string
  target: string
  tool: string
  cost: string
  status: 'ok' | 'warn' | 'err' | 'pending'
  note?: string
}

export interface AiCallLog {
  time: string
  user: string
  scene: string
  model: string
  tokensIn: number
  tokensOut: number | null
  latency: string
  status: 'ok' | 'warn' | 'err'
  promptVersion: string
}

export interface AdminUser {
  id: number
  name: string
  account: string
  registeredAt: string
  txCount: number
  aiCalls: number
  quota: string
  status: 'active' | 'quota-warning' | 'disabled'
}

export interface Preference {
  id: number
  text: string
  similarity: number
  enabled: boolean
  updatedAt: string
}