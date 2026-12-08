<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'
import UiIcon from '../../components/ui/UiIcon'
import { yuan } from '../../utils/format'
import { agentRuns, diagnosisReport } from '../../mock'
import type { AgentRun } from '../../types'

const router = useRouter()

const tab = ref<'report' | 'history'>('report')
const adopted = ref<number[]>([])
const drawerRun = ref<AgentRun | null>(agentRuns[0] ?? null)
const drawerOpen = ref(false)

const run = computed(() => agentRuns[0])

interface Advice {
  id: number
  title: string
  detail: string
  tool?: string
}

const ADVICE: Advice[] = [
  {
    id: 1,
    title: '下调学习额度至 ¥200',
    detail: '连续 2 月未使用，释放 ¥200 可覆盖餐饮超支。工具调用：query_budget_status',
    tool: 'query_budget_status'
  },
  { id: 2, title: '设周末外卖周额度 ¥120', detail: '按近 8 周周末外卖均值 ¥118 设定，可把单月外卖压到 ¥480 以内。' },
  {
    id: 3,
    title: '记住：记账时餐饮优先拆到二级分类',
    detail: '将写入个人偏好并向量化，后续 AI 记账与问答会召回该条记忆。'
  }
]

const historyStatus: Record<string, { cls: string; text: string; icon: string; bubble: string }> = {
  ok: { cls: 'income', text: '已完成', icon: 'checkCircle', bubble: 'var(--income-soft); color: var(--income)' },
  failed: { cls: 'expense', text: '失败', icon: 'alert', bubble: 'var(--expense-soft); color: var(--expense)' },
  running: { cls: 'brand', text: '运行中', icon: 'clock', bubble: 'var(--brand-soft); color: var(--brand-ink)' }
}

const history = [
  { title: '2026 年 10 月消费诊断', sub: '10-24 15:41 · 8 步工具 · 8.2s', status: 'ok' },
  { title: '外卖支出专项', sub: '10-18 21:07 · 5 步工具 · 6.1s', status: 'ok' },
  { title: '9 月复盘', sub: '09-30 22:14 · 3 步后失败 · 12.4s', status: 'failed' },
  { title: '预算执行异常排查', sub: '10-24 16:02 · 运行中 · 2 步', status: 'running' }
]

const totals = computed(() => {
  const saved = diagnosisReport.saving
  return { saved }
})

function adopt(id: number) {
  if (!adopted.value.includes(id)) adopted.value.push(id)
}

function openRun(r: AgentRun | null) {
  if (!r) return
  drawerRun.value = r
  drawerOpen.value = true
}
</script>

<template>
  <div style="position: relative; min-height: 100%">
    <div class="appbar">
      <div class="title">消费诊断<small>本月已运行 6 次</small></div>
      <div class="icon-btn" aria-label="刷新"><UiIcon name="refresh" :size="16" /></div>
    </div>

    <div class="page">
      <div class="seg">
        <button :class="{ on: tab === 'report' }" @click="tab = 'report'">诊断报告</button>
        <button :class="{ on: tab === 'history' }" @click="tab = 'history'">执行历史</button>
      </div>

      <template v-if="tab === 'report'">
        <div class="card" style="margin-top: 14px; padding: 16px">
          <div class="hstack" style="gap: 12px">
            <span class="icon-bubble purple" style="width: 40px; height: 40px; border-radius: 13px">
              <UiIcon name="robot" :size="20" />
            </span>
            <div class="grow">
              <div style="font-size: 13px; font-weight: 650">诊断 2026 年 10 月消费</div>
              <div class="tiny" style="margin-top: 3px">工具集 9 个 · 只读优先 · 写操作需确认</div>
            </div>
          </div>
          <div class="hstack" style="gap: 8px; margin-top: 14px">
            <span class="chip purple">LangGraph</span>
            <span class="chip">qwen-plus</span>
            <span class="chip">记忆 RAG Top-5</span>
            <span class="grow" />
            <div class="btn btn-sm btn-primary" @click="openRun(run)">立即诊断</div>
          </div>
        </div>

        <div class="card" style="margin-top: 14px; padding: 18px">
          <div class="hstack" style="gap: 8px; margin-bottom: 10px">
            <span class="chip purple"><UiIcon name="sparkles" :size="11" />诊断结论</span>
            <span class="tiny">2026-10-24 15:41 · 8.2s</span>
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
              <span class="track"><i style="width: 100%; background: linear-gradient(90deg, #F2634A, #E8506E)" /></span>
              <span class="pv">¥86</span>
            </div>
            <div class="dc">
              <span class="nm">外卖占比</span>
              <span class="track"><i style="width: 34%; background: linear-gradient(90deg, #F7AE4C, #EE7A2F)" /></span>
              <span class="pv">34%</span>
            </div>
            <div class="dc">
              <span class="nm">未用额度</span>
              <span class="track"><i style="width: 74%; background: linear-gradient(90deg, #6EE7C0, #0EA37B)" /></span>
              <span class="pv">¥710</span>
            </div>
          </div>
        </div>

        <div class="section-title">
          <h2>可执行建议 · {{ ADVICE.length }}</h2>
          <span class="more">采纳后写入记忆</span>
        </div>

        <div v-for="a in ADVICE" :key="a.id" class="card" style="padding: 16px">
          <div class="hstack" style="gap: 8px">
            <span class="chip brand">{{ String(a.id).padStart(2, '0') }}</span>
            <span style="font-size: 12.5px; font-weight: 600">{{ a.title }}</span>
            <span class="grow" />
            <div
              class="btn btn-sm"
              :class="adopted.includes(a.id) ? 'btn-primary' : 'btn-ghost'"
              @click="adopt(a.id)"
            >{{ adopted.includes(a.id) ? '已采纳' : '采纳' }}</div>
          </div>
          <p class="tiny" style="margin: 8px 0 0; line-height: 1.65; color: var(--ink-500)">
            <template v-if="a.tool">
              连续 2 月未使用，释放 ¥200 可覆盖餐饮超支。工具调用：
              <span class="mono" style="font-size: 10px">{{ a.tool }}</span>
            </template>
            <template v-else>{{ a.detail }}</template>
          </p>
        </div>

        <div class="card" style="padding: 14px 16px">
          <div class="hstack" style="gap: 10px">
            <UiIcon name="target" :size="16" style="color: var(--brand-ink)" />
            <div class="grow">
              <div style="font-size: 12.5px; font-weight: 600">
                若完全采纳，预计每月可省 {{ yuan(totals.saved, false).replace('.00', '') }}
              </div>
              <div class="tiny" style="margin-top: 2px">口径：近 3 个月同结构支出回测 · 未计入一次性收入</div>
            </div>
          </div>
        </div>
      </template>

      <template v-else>
        <div class="section-title" style="margin-top: 20px">
          <h2>执行历史</h2>
          <span class="more">近 4 次</span>
        </div>
        <div class="card" style="padding: 4px 16px">
          <div
            v-for="h in history"
            :key="h.title"
            class="row-item"
            style="cursor: pointer"
            @click="openRun(agentRuns.find((r) => r.title === h.title) ?? agentRuns[0])"
          >
            <span class="icon-bubble" :style="historyStatus[h.status].bubble">
              <UiIcon :name="historyStatus[h.status].icon" :size="19" />
            </span>
            <div class="row-main">
              <div class="t">{{ h.title }}</div>
              <div class="s">{{ h.sub }}</div>
            </div>
            <span class="chip" :class="historyStatus[h.status].cls" style="font-size: 9.5px">
              {{ historyStatus[h.status].text }}
            </span>
          </div>
        </div>
      </template>

      <div class="section-title">
        <h2>运行记录</h2>
        <span class="more">点击查看执行步骤</span>
      </div>
      <div class="card" style="padding: 4px 16px">
        <div
          v-for="r in agentRuns"
          :key="r.runId"
          class="row-item"
          style="cursor: pointer"
          @click="openRun(r)"
        >
          <span class="icon-bubble" :style="historyStatus[r.status].bubble">
            <UiIcon :name="historyStatus[r.status].icon" :size="19" />
          </span>
          <div class="row-main">
            <div class="t">{{ r.title }}</div>
            <div class="s">{{ r.runId }} · {{ r.steps }} 步 · {{ r.duration }}</div>
          </div>
          <span class="chip" :class="historyStatus[r.status].cls" style="font-size: 9.5px">
            {{ historyStatus[r.status].text }}
          </span>
        </div>
      </div>
    </div>

    <!-- 执行详情抽屉 -->
    <div v-if="drawerOpen && drawerRun" class="drawer-mask" @click.self="drawerOpen = false">
      <div class="drawer">
        <div class="hstack" style="margin-bottom: 6px">
          <span class="chip purple"><UiIcon name="history" :size="11" />{{ drawerRun.runId }}</span>
          <span class="grow" />
          <UiIcon
            name="close"
            :size="16"
            style="color: var(--ink-400); cursor: pointer"
            @click="drawerOpen = false"
          />
        </div>
        <h2>{{ drawerRun.title }}</h2>
        <div class="sub">{{ drawerRun.startedAt }} · qwen-plus · {{ drawerRun.duration }} · 4,182 tokens</div>

        <div class="kv">
          <div class="pair"><span class="k">触发方式</span><span class="v">用户手动</span></div>
          <div class="pair"><span class="k">工具调用</span><span class="v">{{ drawerRun.steps }} 次</span></div>
          <div class="pair"><span class="k">记忆召回</span><span class="v">2 条（相似度 0.82 / 0.76）</span></div>
          <div class="pair">
            <span class="k">结论状态</span>
            <span class="v" style="color: var(--income)">已生成 3 条建议</span>
          </div>
        </div>

        <div class="divider" />
        <div style="font-size: 12px; font-weight: 650; margin-bottom: 12px">执行步骤</div>

        <div class="timeline">
          <template v-if="drawerRun.tools.length">
            <div v-for="(s, i) in drawerRun.tools" :key="i" class="tl-item">
              <span class="tl-dot" :class="s.name === 'Generate' ? 'run' : 'ok'">
                <UiIcon :name="s.name === 'Generate' ? 'sparkles' : s.name === 'Plan' ? 'check' : 'wrench'" :size="13" />
              </span>
              <div class="tl-body">
                <div class="t" :class="{ mono: s.name !== 'Plan' && s.name !== 'Generate' }" style="font-size: 11.5px">
                  {{ s.name === 'Plan' ? '规划 Plan' : s.name === 'Generate' ? '生成诊断 Generate' : s.name }}
                </div>
                <div class="s">{{ s.result }}</div>
              </div>
              <span class="tl-meta">{{ s.cost }}</span>
            </div>
          </template>
          <div v-else class="empty">该运行未记录工具明细（实例数据仅 run_8f3a21 完整）</div>
        </div>

        <div class="divider" />
        <div style="font-size: 12px; font-weight: 650; margin-bottom: 8px">原始入参样本</div>
        <div class="code-block">{
  "tool": "query_transactions",
  "args": { "month": "2026-10", "category_name": "餐饮",
            "include_children": true, "page": 1, "size": 20 },
  "trace_id": "8f3a21-05"
}</div>

        <div class="hstack" style="gap: 8px; margin-top: 16px">
          <div class="btn btn-sm grow">只看失败步</div>
          <div class="btn btn-sm grow btn-ghost" @click="router.push('/admin/tool-logs')">观测后台</div>
        </div>
      </div>
    </div>
  </div>
</template>