<script setup lang="ts">
import { computed, ref } from 'vue'
import { showToast } from 'vant'
import 'vant/es/toast/style'
import UiIcon from '../../components/ui/UiIcon'
import { amount, percent, yuan } from '../../utils/format'
import { reports } from '../../mock'

const range = ref<'week' | 'month'>('week')
const week = reports.week

const weekBars = [
  { day: '一', ratio: 0.34 },
  { day: '二', ratio: 0.52 },
  { day: '三', ratio: 0.28 },
  { day: '四', ratio: 0.88 },
  { day: '五', ratio: 0.64 },
  { day: '六', ratio: 1 },
  { day: '日', ratio: 0.16, dim: true }
]

const top3 = [
  { name: '餐饮', text: '¥742', ratio: 1, pct: '40%', over: true },
  { name: '购物', text: '¥486', ratio: 0.66, pct: '26%' },
  { name: '交通', text: '¥218', ratio: 0.32, pct: '12%' }
]

const highlights = computed(() => [
  { chip: 'income', icon: 'check', text: '连续 23 天记账', meta: '个人最佳 31 天' },
  { chip: 'blue', icon: 'sparkles', text: 'AI 记账占比 62%', meta: '13 / 21 笔' },
  { chip: 'brand', icon: 'target', text: '交通额度余 32%', meta: '¥320 可用' }
])
</script>

<template>
  <div>
    <div class="appbar">
      <router-link class="icon-btn" to="/home" aria-label="返回"><UiIcon name="chevronLeft" :size="17" /></router-link>
      <div class="title">财务报告<small>{{ week.range }}</small></div>
      <button type="button" class="icon-btn" aria-label="导出" @click="showToast('报告导出将在 W4 接入')"><UiIcon name="download" :size="16" /></button>
    </div>

    <div class="page">
      <div class="seg">
        <button type="button" :class="{ on: range === 'week' }" @click="range = 'week'">周报</button>
        <button type="button" :class="{ on: range === 'month' }" @click="range = 'month'">月报</button>
      </div>

      <div v-if="range === 'week'">
        <div class="report-hero" style="margin-top: 14px">
          <div class="k">10 月第 4 周 · 总支出</div>
          <div class="v num">{{ yuan(week.total) }}</div>
          <p>
            比上周少 <b>{{ yuan(-week.deltaAmount, false).replace('.00', '') }}</b>（{{ percent(week.delta) }}），
            餐饮与娱乐是下降主力；预算执行 118%，仍是本月第 2 高的一周。
          </p>
        </div>

        <div class="section-title">
          <h2>本周概览</h2>
          <span class="more">{{ week.range }}</span>
        </div>
        <div class="card" style="padding: 16px">
          <div class="stat3">
            <div><div class="k">支出</div><div class="v num" style="color: var(--expense)">{{ yuan(week.total, false).replace('.30', '') }}</div></div>
            <div><div class="k">收入</div><div class="v num" style="color: var(--income)">¥0</div></div>
            <div><div class="k">笔数</div><div class="v num">{{ week.txCount }}</div></div>
          </div>
          <div class="divider" />
          <div class="bars" style="height: 88px">
            <div v-for="b in weekBars" :key="b.day" class="b" :class="{ dim: b.dim }">
              <span :style="{ height: `${b.ratio * 100}%` }" /><em>{{ b.day }}</em>
            </div>
          </div>
          <div class="tiny" style="text-align: center; margin-top: 6px">周六 ¥421 为本周峰值 · 周日仅 ¥28</div>
        </div>

        <div class="section-title">
          <h2>支出 TOP 3 类别</h2>
          <span class="more">占总支出 78%</span>
        </div>
        <div class="card" style="padding: 4px 18px">
          <div v-for="c in top3" :key="c.name" class="budget-row">
            <div class="budget-top">
              <span class="name">{{ c.name }}</span>
              <span v-if="c.over" class="chip expense" style="font-size: 9.5px">超支</span>
              <span class="nums"><b class="num">{{ c.text }}</b> · {{ c.pct }}</span>
            </div>
            <van-progress
              :percentage="Math.round(c.ratio * 100)"
              :show-pivot="false"
              :stroke-width="7"
              :color="c.over ? '#F2634A' : '#F29A38'"
              track-color="#F2F4F7"
            />
          </div>
        </div>

        <div class="section-title">
          <h2>AI 一句话总结</h2>
          <span class="more"><UiIcon name="sparkles" :size="11" /> 智能总结</span>
        </div>
        <div class="card" style="padding: 16px">
          <p style="margin: 0; font-size: 12.5px; line-height: 1.78; color: var(--ink-500)">
            这周你把伙食费的失控点从「每天外卖」收敛到了「周末一顿火锅 + 一场电影」，单笔金额大但频次低，属于可预期支出。
            <span style="color: var(--ink-900); font-weight: 600">购物类本月首次进入前三（¥486）</span>，其中 2 笔数码配件合计 ¥356
            属于一次性支出，不影响长期趋势。建议下周把餐饮周预算提到 ¥600、购物压到 ¥200。
          </p>
        </div>

        <div class="section-title">
          <h2>亮点</h2>
          <span class="more">{{ highlights.length }} 条</span>
        </div>
        <div class="stack">
          <div v-for="h in highlights" :key="h.text" class="card" style="padding: 13px 16px">
            <div class="hstack" style="gap: 8px">
              <span class="chip" :class="h.chip"><UiIcon :name="h.icon" :size="10" />{{ h.text }}</span>
              <span class="grow" />
              <span class="tiny">{{ h.meta }}</span>
            </div>
          </div>
        </div>
      </div>

      <div v-else>
        <div class="report-hero" style="margin-top: 14px">
          <div class="k">2026 年 10 月 · 总支出</div>
          <div class="v num">¥5,430.00</div>
          <p>
            餐饮单类超支 ¥86，占预算 90.5%；收入 ¥8,200 已于 10-15 入账，结余 {{ amount(277000) }}。月报于每月 1 日 08:00 自动生成。
          </p>
        </div>
        <div class="section-title">
          <h2>本月概览</h2>
          <span class="more">10-01 ~ 10-24</span>
        </div>
        <div class="card" style="padding: 16px">
          <div class="stat3">
            <div><div class="k">支出</div><div class="v num" style="color: var(--expense)">¥5,430</div></div>
            <div><div class="k">收入</div><div class="v num" style="color: var(--income)">¥8,200</div></div>
            <div><div class="k">预算执行</div><div class="v num">90.5%</div></div>
          </div>
        </div>
        <div class="notice" style="margin-top: 12px">
          <UiIcon name="info" :size="16" />
          <div style="line-height: 1.55">月报聚合口径与账本一致：不含转账，含 AI 与导入记账。</div>
        </div>
      </div>

      <van-button
        type="primary"
        size="large"
        block
        style="margin-top: 18px"
        @click="showToast('图片分享将在 W4 接入')"
      >
        <UiIcon name="download" :size="16" />
        <span>导出图片分享</span>
      </van-button>
      <p class="tiny" style="text-align: center; margin-top: 10px">月报于每月 1 日 08:00 自动生成</p>
    </div>
  </div>
</template>
