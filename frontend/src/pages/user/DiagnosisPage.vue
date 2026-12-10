<script setup lang="ts">
import { computed, onBeforeUnmount, ref } from 'vue'
import type { ActionSheetAction } from 'vant'
import UiIcon from '../../components/ui/UiIcon'
import { yuan } from '../../utils/format'
import { diagnosisReport } from '../../mock'

interface Advice {
  id: number
  title: string
  detail: string
}

interface HistoryReport {
  id: string
  title: string
  date: string
  scope: string
  summary: string
  conclusion: string
  status: 'ok' | 'failed'
  saving: number
  metrics: { label: string; value: string }[]
  advices: string[]
}

const tab = ref<'report' | 'history'>('report')
const selectedScope = ref('2026 年 10 月')
const scopes = ['2026 年 10 月', '近 30 天消费', '外卖支出专项']
const scopeSheetOpen = ref(false)
const diagnosing = ref(false)
const lastUpdated = ref('2026-10-24 15:41')
const adopted = ref<number[]>([])

const scopeActions = computed<ActionSheetAction[]>(() =>
  scopes.map((s) => ({
    name: s,
    color: s === selectedScope.value ? '#C76912' : undefined,
    subname: s === selectedScope.value ? '当前选中' : undefined
  }))
)

function onSelectScope(action: ActionSheetAction) {
  if (action.name) selectedScope.value = action.name
  scopeSheetOpen.value = false
}

const ADVICE: Advice[] = [
  {
    id: 1,
    title: '下调学习额度至 ¥200',
    detail: '学习类已连续 2 个月未支出，调出 ¥200 可补足餐饮预算，总预算保持不变。'
  },
  {
    id: 2,
    title: '设周末外卖周额度 ¥120',
    detail: '按近 8 周周末外卖均值 ¥118 设定，可把单月外卖控制在 ¥480 以内。'
  },
  {
    id: 3,
    title: '餐饮记账时优先区分正餐与外卖',
    detail: '采纳后会记入你的个人偏好，后续 AI 记账与消费分析将按此习惯提醒你。'
  }
]

const historyReports = ref<HistoryReport[]>([
  {
    id: 'rep-10',
    title: '2026 年 10 月消费诊断',
    date: '10-24 15:41',
    scope: '2026 年 10 月',
    summary: '餐饮超支 ¥86，建议将未用学习额度调入餐饮 · 3 条建议',
    conclusion:
      '本月总支出 ¥5,430，占预算 90.5%，整体可控但餐饮单类超支 ¥86，主要来自周末外卖（8 笔，占餐饮 34%）。交通与日用执行平稳，学习类全月未动用，建议做预算结构微调。',
    status: 'ok',
    saving: diagnosisReport.saving,
    metrics: [
      { label: '本月总支出', value: '¥5,430' },
      { label: '预算执行率', value: '90.5%' },
      { label: '预计月省', value: '¥420' }
    ],
    advices: [
      '下调学习额度至 ¥200，补足餐饮超支缺口',
      '设周末外卖周额度 ¥120，控制高频外食',
      '餐饮记账优先区分正餐与外卖，方便复盘'
    ]
  },
  {
    id: 'rep-takeout',
    title: '外卖支出专项分析',
    date: '10-18 21:07',
    scope: '外卖支出专项',
    summary: '周末外卖客单价偏高，减少两餐可省约 ¥112/月 · 2 条建议',
    conclusion:
      '近 30 天共点外卖 14 笔，其中 8 笔集中在周六日，平均客单价 ¥46，高于工作日均值 ¥32。若周末改为自炊两餐，可明显降低饮食波动。',
    status: 'ok',
    saving: 11200,
    metrics: [
      { label: '近 30 天外卖', value: '¥528' },
      { label: '周末占比', value: '59%' },
      { label: '预计月省', value: '¥112' }
    ],
    advices: [
      '周末提前规划 1~2 顿简单自炊替代高价外卖',
      '为咖啡奶茶单独设定每周 ¥50 上限'
    ]
  },
  {
    id: 'rep-09',
    title: '2026 年 9 月消费复盘',
    date: '09-30 22:14',
    scope: '2026 年 9 月',
    summary: '账单数据同步超时，未生成完整报告，可重新诊断',
    conclusion: '该次诊断因当时网络波动未完成，你可以点击上方「立即诊断」重新生成。',
    status: 'failed',
    saving: 0,
    metrics: [
      { label: '分析状态', value: '未完成' },
      { label: '建议操作', value: '重新诊断' }
    ],
    advices: []
  }
])

const drawerOpen = ref(false)
const activeReport = ref<HistoryReport | null>(null)
let diagTimer: number | undefined

function runDiagnosis() {
  if (diagnosing.value) return
  diagnosing.value = true
  diagTimer = window.setTimeout(() => {
    const now = new Date()
    const hh = String(now.getHours()).padStart(2, '0')
    const mm = String(now.getMinutes()).padStart(2, '0')
    const stamp = `刚刚 ${hh}:${mm}`
    lastUpdated.value = stamp
    historyReports.value.unshift({
      id: `rep-${Date.now()}`,
      title: `${selectedScope.value}消费诊断`,
      date: stamp,
      scope: selectedScope.value,
      summary: '已完成最新账单分析 · 生成 3 条省钱建议',
      conclusion:
        '已基于你最新的账单与预算重新评估：餐饮支出仍是主要波动项，建议结合未使用的学习类预算做结构平衡，并控制周末外卖频次。',
      status: 'ok',
      saving: diagnosisReport.saving,
      metrics: [
        { label: '分析范围', value: selectedScope.value },
        { label: '预算执行率', value: '90.5%' },
        { label: '预计月省', value: '¥420' }
      ],
      advices: ADVICE.map((a) => a.title)
    })
    diagnosing.value = false
  }, 700)
}

function adopt(id: number) {
  if (!adopted.value.includes(id)) adopted.value.push(id)
}

function openReport(r: HistoryReport) {
  activeReport.value = r
  drawerOpen.value = true
}

onBeforeUnmount(() => {
  if (diagTimer !== undefined) window.clearTimeout(diagTimer)
})
</script>

<template>
  <div style="position: relative; min-height: 100%">
    <div class="appbar">
      <div class="title">消费诊断<small>已生成 {{ historyReports.length }} 份诊断报告</small></div>
      <button
        type="button"
        class="icon-btn"
        aria-label="重新诊断"
        :disabled="diagnosing"
        @click="runDiagnosis"
      >
        <van-loading v-if="diagnosing" size="15" color="#F29A38" />
        <UiIcon v-else name="refresh" :size="16" />
      </button>
    </div>

    <div class="page">
      <div class="seg">
        <button type="button" :class="{ on: tab === 'report' }" :aria-pressed="tab === 'report'" @click="tab = 'report'">最新诊断</button>
        <button type="button" :class="{ on: tab === 'history' }" :aria-pressed="tab === 'history'" @click="tab = 'history'">历史报告</button>
      </div>

      <template v-if="tab === 'report'">
        <div class="card" style="margin-top: 14px; padding: 16px">
          <div class="hstack" style="gap: 12px">
            <span class="icon-bubble purple" style="width: 40px; height: 40px; border-radius: 13px">
              <UiIcon name="sparkles" :size="20" />
            </span>
            <div class="grow">
              <div style="font-size: 13.5px; font-weight: 650">智能消费诊断</div>
              <div class="tiny" style="margin-top: 3px; line-height: 1.5">结合账单、预算与个人偏好，帮你找出可省空间</div>
            </div>
          </div>
          <div class="hstack" style="gap: 8px; margin-top: 14px">
            <button
              type="button"
              class="scope-picker-btn"
              aria-label="选择诊断范围"
              @click="scopeSheetOpen = true"
            >
              <span>{{ selectedScope }}</span>
              <UiIcon name="chevronDown" :size="14" />
            </button>
            <span class="grow" />
            <van-button
              type="primary"
              size="small"
              :loading="diagnosing"
              loading-text="诊断中…"
              @click="runDiagnosis"
            >
              立即诊断
            </van-button>
          </div>
        </div>

        <div class="card" style="margin-top: 14px; padding: 18px">
          <div class="hstack" style="gap: 8px; margin-bottom: 10px">
            <span class="chip purple"><UiIcon name="sparkles" :size="11" />诊断结论</span>
            <span class="tiny">更新于 {{ lastUpdated }}</span>
          </div>
          <h3 style="margin: 0 0 8px; font-size: 15px; letter-spacing: -0.01em">本月支出可控，但餐饮结构性超支</h3>
          <p style="margin: 0; font-size: 12.5px; line-height: 1.75; color: var(--ink-500)">
            {{ diagnosisReport.conclusion }}
            总支出 ¥5,430，占预算 90.5%，节奏偏快；餐饮单类超支 ¥86，主要来自周末外卖（8 笔，占餐饮 34%）。
            交通与日用执行平稳，学习类额度全月未动用，可考虑下调并转移至餐饮。
          </p>

          <div class="divider" />

          <div class="decomp">
            <div class="dc">
              <span class="nm">餐饮超支</span>
              <div class="grow"><van-progress :percentage="100" :show-pivot="false" :stroke-width="7" color="#F2634A" track-color="#F2F4F7" /></div>
              <span class="pv">¥86</span>
            </div>
            <div class="dc">
              <span class="nm">外卖占比</span>
              <div class="grow"><van-progress :percentage="34" :show-pivot="false" :stroke-width="7" color="#F29A38" track-color="#F2F4F7" /></div>
              <span class="pv">34%</span>
            </div>
            <div class="dc">
              <span class="nm">未用额度</span>
              <div class="grow"><van-progress :percentage="74" :show-pivot="false" :stroke-width="7" color="#0EA37B" track-color="#F2F4F7" /></div>
              <span class="pv">¥710</span>
            </div>
          </div>
        </div>

        <div class="section-title">
          <h2>可执行建议 · {{ ADVICE.length }}</h2>
          <span class="more">采纳后记入个人偏好</span>
        </div>

        <div v-for="a in ADVICE" :key="a.id" class="card" style="padding: 16px">
          <div class="hstack" style="gap: 8px">
            <span class="chip brand">{{ String(a.id).padStart(2, '0') }}</span>
            <span style="font-size: 12.5px; font-weight: 600">{{ a.title }}</span>
            <span class="grow" />
            <van-button
              size="small"
              :type="adopted.includes(a.id) ? 'primary' : 'default'"
              @click="adopt(a.id)"
            >
              {{ adopted.includes(a.id) ? '已采纳' : '采纳' }}
            </van-button>
          </div>
          <p class="tiny" style="margin: 8px 0 0; line-height: 1.65; color: var(--ink-500)">
            {{ a.detail }}
          </p>
        </div>

        <div class="card" style="padding: 14px 16px">
          <div class="hstack" style="gap: 10px">
            <UiIcon name="target" :size="16" style="color: var(--brand-ink)" />
            <div class="grow">
              <div style="font-size: 12.5px; font-weight: 600">
                若完全采纳，预计每月可省 {{ yuan(diagnosisReport.saving, false).replace('.00', '') }}
              </div>
              <div class="tiny" style="margin-top: 2px">按近 3 个月同类支出估算 · 不含偶然大额收支</div>
            </div>
          </div>
        </div>
      </template>

      <template v-else>
        <div class="section-title" style="margin-top: 16px">
          <h2>历史诊断报告</h2>
          <span class="more">共 {{ historyReports.length }} 份 · 点击查看</span>
        </div>
        <div class="card" style="padding: 4px 16px">
          <div
            v-for="r in historyReports"
            :key="r.id"
            class="row-item"
            style="cursor: pointer"
            @click="openReport(r)"
          >
            <span
              class="icon-bubble"
              :style="r.status === 'ok' ? 'background: var(--income-soft); color: var(--income)' : 'background: var(--expense-soft); color: var(--expense)'"
            >
              <UiIcon :name="r.status === 'ok' ? 'checkCircle' : 'alert'" :size="19" />
            </span>
            <div class="row-main">
              <div class="t">{{ r.title }}</div>
              <div class="s">{{ r.date }} · {{ r.summary }}</div>
            </div>
            <van-tag
              :color="r.status === 'ok' ? '#E6F7F2' : '#FFEEE9'"
              :text-color="r.status === 'ok' ? '#0EA37B' : '#F2634A'"
            >
              {{ r.status === 'ok' ? '已完成' : '未完成' }}
            </van-tag>
          </div>
        </div>
      </template>
    </div>

    <van-action-sheet
      v-model:show="scopeSheetOpen"
      :actions="scopeActions"
      title="选择诊断范围"
      cancel-text="取消"
      close-on-click-action
      teleport="body"
      @select="onSelectScope"
    />

    <van-popup
      v-model:show="drawerOpen"
      position="bottom"
      round
      closeable
      teleport="body"
    >
      <div v-if="activeReport" class="v-sheet-body">
        <div class="v-sheet-handle" />
        <div class="v-sheet-head">
          <h3>{{ activeReport.title }}</h3>
        </div>

        <div class="hstack" style="gap: 8px; margin-bottom: 14px">
          <van-tag
            :color="activeReport.status === 'ok' ? '#E6F7F2' : '#FFEEE9'"
            :text-color="activeReport.status === 'ok' ? '#0EA37B' : '#F2634A'"
          >
            {{ activeReport.status === 'ok' ? '已完成' : '未完成' }}
          </van-tag>
          <span class="tiny">{{ activeReport.scope }} · {{ activeReport.date }}</span>
        </div>

        <div class="stat3" style="padding: 12px; border-radius: 14px; background: var(--surface-2); margin-bottom: 14px">
          <div v-for="m in activeReport.metrics" :key="m.label">
            <div class="k">{{ m.label }}</div>
            <div class="v num" style="font-size: 14px">{{ m.value }}</div>
          </div>
        </div>

        <div style="font-size: 13px; font-weight: 650; margin-bottom: 6px">诊断结论</div>
        <p style="margin: 0 0 16px; font-size: 12.5px; line-height: 1.75; color: var(--ink-500)">
          {{ activeReport.conclusion }}
        </p>

        <template v-if="activeReport.advices.length">
          <div style="font-size: 13px; font-weight: 650; margin-bottom: 8px">当时给出的建议</div>
          <ul style="margin: 0; padding-left: 18px; font-size: 12.5px; line-height: 1.85; color: var(--ink-700)">
            <li v-for="item in activeReport.advices" :key="item">{{ item }}</li>
          </ul>
        </template>
        <div v-else style="margin-top: 8px">
          <van-button type="primary" size="large" block @click="drawerOpen = false; tab = 'report'; runDiagnosis()">
            重新发起本次诊断
          </van-button>
        </div>
      </div>
    </van-popup>
  </div>
</template>

<style scoped>
.scope-picker-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  height: 30px;
  padding: 0 11px;
  border-radius: 9px;
  border: 1px solid var(--line);
  background: var(--surface-2);
  color: var(--ink-700);
  font-size: 12px;
  font-weight: 500;
  font-family: inherit;
  cursor: pointer;
}
.scope-picker-btn:active {
  background: #ECEEF2;
}
</style>
