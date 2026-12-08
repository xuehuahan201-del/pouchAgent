/**
 * 金额工具：库内一律以「分」存储，展示时格式化。
 * 与后端约定一致（原型 admin-tools 页「金额统一以分返回」）。
 */

const NF = new Intl.NumberFormat('zh-CN', { minimumFractionDigits: 2, maximumFractionDigits: 2 })

/** 分 → ¥1,234.50 */
export function yuan(cent: number, withSign = false): string {
  const sign = withSign && cent > 0 ? '+' : cent < 0 ? '-' : ''
  return `${sign}¥${NF.format(Math.abs(cent) / 100)}`
}

/** 分 → 1,234.50（不带货币符号，用于表格数字列） */
export function amount(cent: number): string {
  return NF.format(cent / 100)
}

/** 分 → 万元/千元 缩写，用于大数指标卡 */
export function compact(cent: number): string {
  const v = cent / 100
  if (Math.abs(v) >= 10000) return `${(v / 10000).toFixed(1)}万`
  return NF.format(v)
}

/** 百分比：0.905 → 90.5% */
export function percent(ratio: number, digits = 1): string {
  return `${(ratio * 100).toFixed(digits)}%`
}

/** 相对时间：与原型一致的「今天 12:38 / 昨天 20:02」 */
export function relTime(iso: string): string {
  const d = new Date(iso)
  const now = new Date('2026-10-24T18:00:00')
  const diff = (now.getTime() - d.getTime()) / 86400000
  const hm = `${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`
  if (diff < 1 && d.getDate() === now.getDate()) return `今天 ${hm}`
  if (diff < 2) return `昨天 ${hm}`
  return `${d.getMonth() + 1}-${String(d.getDate()).padStart(2, '0')} ${hm}`
}