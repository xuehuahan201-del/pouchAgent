<script setup lang="ts">
import { computed } from 'vue'
import UiIcon from '../../components/ui/UiIcon'
import { yuan, amount, relTime } from '../../utils/format'
import { catBubble, catIcon, SOURCE_LABEL } from '../../utils/cat'
import { categoryShare, monthSummary, transactions, weekBars } from '../../mock'

const recent = computed(() => transactions.slice(0, 3))
const totalShare = computed(() => categoryShare.reduce((s, c) => s + c.value, 0))

/** 环形图分段：把占比拼成 conic-gradient */
const donutStyle = computed(() => {
  let acc = 0
  const stops = categoryShare.map((c) => {
    const from = (acc / totalShare.value) * 100
    acc += c.value
    const to = (acc / totalShare.value) * 100
    return `${c.color} ${from.toFixed(2)}% ${to.toFixed(2)}%`
  })
  return { background: `conic-gradient(${stops.join(', ')})` }
})
</script>

<template>
  <div>
    <div class="greet">
      <div>
        <div class="hi">10 月 24 日 · 周五</div>
        <div class="who">下午好，晓雨</div>
      </div>
      <div class="right">
        <router-link class="dot-btn" to="/chat" aria-label="财务问答">
          <UiIcon name="sparkles" :size="17" />
        </router-link>
        <router-link class="dot-btn" to="/profile" aria-label="消息">
          <UiIcon name="bell" :size="17" /><b />
        </router-link>
      </div>
    </div>

    <div class="page">
      <div class="hero" style="margin: 0">
        <div class="hero-top">
          <div class="hero-eyebrow">2026 年 10 月 · 本月结余</div>
          <span class="chip" style="background: rgba(255, 255, 255, 0.12); color: #fff">账本 · 日常</span>
        </div>
        <div class="big num"><span class="cur">¥</span>2,770</div>
        <span class="delta">
          <UiIcon name="arrowUp" :size="12" /> 支出比上月少 12.4%
        </span>
        <div class="hero-split">
          <div>
            <div class="k">本月收入</div>
            <div class="v income num">{{ yuan(monthSummary.income) }}</div>
          </div>
          <div>
            <div class="k">本月支出</div>
            <div class="v expense num">{{ yuan(monthSummary.expense) }}</div>
          </div>
        </div>
      </div>

      <div class="quick" style="margin: 14px 0 0">
        <router-link to="/entry">
          <span class="bubble t1"><UiIcon name="pen" :size="20" /></span>
          <span class="lbl">手动记账</span>
        </router-link>
        <router-link to="/entry-ai">
          <span class="bubble t2"><UiIcon name="sparkles" :size="20" /></span>
          <span class="lbl">一句话记账</span>
        </router-link>
        <router-link to="/entry-ai?tab=shot">
          <span class="bubble t3"><UiIcon name="camera" :size="20" /></span>
          <span class="lbl">截图记账</span>
        </router-link>
        <router-link to="/entry-import">
          <span class="bubble t4"><UiIcon name="upload" :size="20" /></span>
          <span class="lbl">Excel 导入</span>
        </router-link>
      </div>

      <router-link class="notice alert" to="/budget" style="margin-top: 16px">
        <UiIcon name="alert" :size="17" />
        <div>
          <b>餐饮大类本月已超支 ¥86</b>
          <div style="opacity: 0.8; margin-top: 2px">预算 ¥1,500 · 已用 ¥1,586</div>
        </div>
        <span class="go"><UiIcon name="chevronRight" :size="14" /></span>
      </router-link>

      <div class="section-title">
        <h2>AI 消费洞察</h2>
        <router-link class="more" to="/diagnosis">查看诊断 <UiIcon name="chevronRight" :size="12" /></router-link>
      </div>

      <div class="card" style="padding: 16px">
        <div class="hstack" style="gap: 10px; margin-bottom: 10px">
          <span class="icon-bubble purple" style="width: 34px; height: 34px; border-radius: 11px">
            <UiIcon name="sparkles" :size="17" />
          </span>
          <div class="grow">
            <div style="font-size: 12.5px; font-weight: 600">周末外卖支出环比上升 34%</div>
            <div class="tiny" style="margin-top: 2px">10 月 18 日 自动诊断 · 调用 4 个工具</div>
          </div>
        </div>
        <p style="margin: 0; font-size: 12px; line-height: 1.7; color: var(--ink-500)">
          本月 8 笔外卖集中在周六日，客单价 ¥46 高于工作日均值 ¥32。若把周末两餐改成自炊，预计每月可省
          <b style="color: var(--ink-900)">¥112</b>。
        </p>
        <div class="hstack" style="margin-top: 12px; gap: 8px">
          <span class="chip purple"><UiIcon name="robot" :size="11" /> ReAct · 4 步</span>
          <span class="chip">记忆命中 2 条</span>
          <span class="grow" />
          <router-link class="btn btn-sm btn-ghost" to="/diagnosis">详情</router-link>
        </div>
      </div>

      <div class="section-title">
        <h2>支出结构</h2>
        <span class="more">10 月 · 按大类</span>
      </div>
      <div class="card">
        <div class="donut-wrap">
          <div class="donut-box">
            <div class="donut" :style="donutStyle" />
            <div class="donut-center">
              <span><b>{{ yuan(monthSummary.expense, false).replace('.00', '') }}</b>总支出</span>
            </div>
          </div>
          <div class="legend">
            <div v-for="c in categoryShare" :key="c.name" class="lg">
              <i :style="{ background: c.color }" />{{ c.name }} <b>{{ yuan(c.value, false).replace('.00', '') }}</b>
            </div>
          </div>
        </div>
      </div>

      <div class="section-title">
        <h2>近 7 日支出</h2>
        <router-link class="more" to="/report">周报 <UiIcon name="chevronRight" :size="12" /></router-link>
      </div>
      <div class="card">
        <div class="bars">
          <div v-for="b in weekBars" :key="b.day" class="b" :class="{ dim: b.dim }">
            <span :style="{ height: `${b.ratio * 100}%` }" /><em>{{ b.day }}</em>
          </div>
        </div>
        <div class="divider" />
        <div class="stat3">
          <div>
            <div class="k">日均支出</div>
            <div class="v num">{{ yuan(monthSummary.dailyAvg, false).replace('.00', '') }}</div>
          </div>
          <div>
            <div class="k">最高单日</div>
            <div class="v num">{{ yuan(monthSummary.maxDay, false).replace('.00', '') }}</div>
          </div>
          <div>
            <div class="k">记账笔数</div>
            <div class="v num">{{ monthSummary.txCount }}</div>
          </div>
        </div>
      </div>

      <div class="section-title">
        <h2>最近流水</h2>
        <router-link class="more" to="/bills">全部 <UiIcon name="chevronRight" :size="12" /></router-link>
      </div>
      <div class="card" style="padding: 6px 18px">
        <div class="list">
          <div v-for="t in recent" :key="t.id" class="row-item">
            <span class="icon-bubble" :class="catBubble(t.categoryPath)">
              <UiIcon :name="catIcon(t.categoryPath)" :size="19" />
            </span>
            <div class="row-main">
              <div class="t">
                {{ t.note || t.merchant }}
                <span class="src-tag" :class="t.source">{{ SOURCE_LABEL[t.source] }}</span>
              </div>
              <div class="s">{{ relTime(t.occurredAt) }} · {{ t.categoryPath }}</div>
            </div>
            <div class="row-amt num" :style="{ color: t.direction === 'income' ? 'var(--income)' : '' }">
              {{ t.direction === 'income' ? '+' : '-' }}{{ yuan(t.amount) }}
            </div>
          </div>
        </div>
      </div>

      <div class="card" style="margin-top: 16px; padding: 16px">
        <div class="hstack" style="gap: 11px">
          <span class="icon-bubble" style="background: var(--brand-soft); color: var(--brand-ink)">
            <UiIcon name="fileText" :size="19" />
          </span>
          <div class="grow">
            <div style="font-size: 13px; font-weight: 600">10 月第 4 周周报已生成</div>
            <div class="tiny" style="margin-top: 2px">支出 {{ amount(184230) }} · 预算执行 118%</div>
          </div>
          <router-link class="btn btn-sm btn-ghost" to="/report">查看</router-link>
        </div>
      </div>
    </div>
  </div>
</template>