import type { EntryChannel } from '../types'

/** 一级分类 → 图标气泡配色（与原型 .icon-bubble.* 一致） */
const BUBBLE: Record<string, string> = {
  餐饮: 'food',
  交通: 'move',
  日用: 'daily',
  娱乐: 'fun',
  医疗: 'health',
  居住: '',
  学习: ''
}

/** 一级分类 → 内联图标名 */
const ICON: Record<string, string> = {
  餐饮: 'food',
  交通: 'car',
  日用: 'bag',
  娱乐: 'gamepad',
  医疗: 'heart',
  居住: 'house',
  学习: 'study'
}

/** 「餐饮 / 正餐」→ 餐饮 */
export function topCategory(categoryPath: string): string {
  return (categoryPath || '').split('/')[0].trim()
}

export function catBubble(categoryPath: string): string {
  return BUBBLE[topCategory(categoryPath)] ?? ''
}

export function catIcon(categoryPath: string): string {
  return ICON[topCategory(categoryPath)] ?? 'more'
}

/** 溯源标签文案 */
export const SOURCE_LABEL: Record<EntryChannel, string> = {
  ai: 'AI',
  manual: '手动',
  import: '导入'
}

/** 分类来源的中文解释，用于核对卡与表格 */
export const CLASSIFY_LABEL: Record<string, string> = {
  L1: 'L1 规则 · 商户命中',
  L2: 'L2 统计 · 历史频次',
  L3: 'L3 大模型 · 白名单校验',
  manual: '手动指定'
}