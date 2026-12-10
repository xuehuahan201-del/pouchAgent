<script setup lang="ts">
import { computed, ref } from 'vue'
import { showToast } from 'vant'
import 'vant/es/toast/style'
import UiIcon from '../../components/ui/UiIcon'
import { yuan, percent, amount } from '../../utils/format'
import { budgets, budgetSummary } from '../../mock'

const carryoverEnabled = ref(true)

interface Meta {
  bubble: string
  icon: string
  style?: string
}

const META: Record<string, Meta> = {
  餐饮: { bubble: 'food', icon: 'food' },
  娱乐: { bubble: 'fun', icon: 'gamepad' },
  交通: { bubble: 'move', icon: 'car' },
  居住: { bubble: '', icon: 'house' },
  日用: { bubble: 'daily', icon: 'bag' },
  学习: { bubble: '', icon: 'study', style: 'background: var(--blue-soft); color: var(--blue)' }
}

const rows = computed(() =>
  budgets.map((b) => {
    const ratio = b.budgeted > 0 ? b.activity / b.budgeted : 0
    const over = b.leftover < 0
    return {
      ...b,
      meta: META[b.category] ?? { bubble: '', icon: 'more' },
      ratio,
      over,
      near: !over && ratio >= 0.9,
      tip: over
        ? `超出 ${yuan(-b.leftover, false)}`
        : ratio >= 0.9
          ? `剩余 ${yuan(b.leftover, false)} · 日均可用 ¥5`
          : b.activity === 0
            ? '本月未支出'
            : `剩余 ${yuan(b.leftover, false)}`
    }
  })
)

const usedRatio = computed(() => budgetSummary.usedRatio)
const ringTarget = computed(() => Math.min(100, Math.round(usedRatio.value * 100)))
const ringRate = ref(ringTarget.value)
</script>

<template>
  <div>
    <div class="appbar">
      <router-link class="icon-btn" to="/bills" aria-label="返回"><UiIcon name="chevronLeft" :size="17" /></router-link>
      <div class="title">预算<small>2026 年 10 月 · 日常账本</small></div>
      <button type="button" class="icon-btn" aria-label="编辑" @click="showToast('预算编辑将在 W3 接入接口')"><UiIcon name="edit" :size="16" /></button>
    </div>

    <div class="page">
      <div class="card" style="padding: 20px">
        <div class="hstack" style="gap: 6px; align-items: flex-start">
          <div>
            <div class="tiny">本月总预算</div>
            <div class="num" style="font-size: 28px; font-weight: 700; margin-top: 4px; letter-spacing: -0.025em">
              {{ yuan(budgetSummary.totalBudgeted, false).replace('.00', '') }}
            </div>
            <div class="tiny" style="margin-top: 6px">
              已用 <b style="color: var(--ink-900)">{{ yuan(budgetSummary.totalActivity, false).replace('.00', '') }}</b>
              · 剩余
              <b style="color: var(--expense)">
                {{ yuan(budgetSummary.totalBudgeted - budgetSummary.totalActivity, false).replace('.00', '') }}
              </b>
            </div>
          </div>
          <span class="grow" />
          <van-circle
            v-model:current-rate="ringRate"
            :rate="ringTarget"
            :size="86"
            :stroke-width="92"
            :color="usedRatio >= 1 ? '#F2634A' : '#F29A38'"
            layer-color="#F2F4F7"
            class="budget-ring"
          >
            <div class="budget-ring-center">
              <b class="num">{{ percent(usedRatio) }}</b>
              <span>已用</span>
            </div>
          </van-circle>
        </div>
        <div class="divider" />
        <div class="hstack" style="font-size: 11px; color: var(--ink-400); gap: 6px">
          <UiIcon name="trendUp" :size="13" />
          按当前速度，本月将超支
          <b style="color: var(--expense); margin: 0 2px">{{ yuan(budgetSummary.forecastOverspend, false).replace('.00', '') }}</b>
          · 预计 10-29 用完
        </div>
      </div>

      <div class="section-title">
        <h2>超支预警</h2>
        <span class="more">2 条未读</span>
      </div>

      <div class="notice alert">
        <UiIcon name="alert" :size="16" />
        <div class="grow">
          <b>餐饮已超支 ¥86</b>
          <div style="opacity: 0.8; margin-top: 2px">额度 ¥1,500 · 实际 ¥1,586 · 10-21 触发</div>
        </div>
        <span class="go"><UiIcon name="chevronRight" :size="14" /></span>
      </div>
      <div class="notice" style="margin-top: 8px">
        <UiIcon name="alert" :size="16" />
        <div class="grow">
          <b>娱乐使用 92%</b>
          <div style="opacity: 0.8; margin-top: 2px">额度 ¥500 · 实际 ¥460 · 剩余 ¥40</div>
        </div>
        <span class="go"><UiIcon name="chevronRight" :size="14" /></span>
      </div>

      <div class="section-title">
        <h2>分类额度</h2>
        <span class="more">按大类 · {{ rows.length }} 项</span>
      </div>
      <div class="card" style="padding: 4px 18px">
        <div v-for="r in rows" :key="r.category" class="budget-row">
          <div class="budget-top">
            <span class="icon-bubble" :class="r.meta.bubble" :style="`width: 28px; height: 28px; border-radius: 9px; ${r.meta.style ?? ''}`">
              <UiIcon :name="r.meta.icon" :size="15" />
            </span>
            <span class="name">{{ r.category }}</span>
            <span v-if="r.over" class="chip expense" style="font-size: 9.5px">超支</span>
            <span v-else-if="r.near" class="chip brand" style="font-size: 9.5px">接近上限</span>
            <span class="nums">
              <b class="num">{{ amount(r.activity).replace('.00', '') }}</b> /
              {{ amount(r.budgeted).replace('.00', '') }}
            </span>
          </div>
          <van-progress
            :percentage="Math.min(100, Math.round(r.ratio * 100))"
            :show-pivot="false"
            :stroke-width="7"
            :color="r.over ? '#F2634A' : r.near ? '#E8A020' : '#F29A38'"
            track-color="#F2F4F7"
          />
          <div
            class="tiny"
            style="margin-top: 6px"
            :style="{ color: r.over ? 'var(--expense)' : '' }"
          >{{ r.tip }}</div>
        </div>
      </div>

      <div class="card" style="margin-top: 14px; padding: 14px 16px">
        <div class="hstack" style="gap: 10px">
          <UiIcon name="info" :size="15" style="color: var(--brand-ink)" />
          <div class="grow">
            <div style="font-size: 12.5px; font-weight: 600">
              {{ carryoverEnabled ? '结余结转已开启' : '结余结转已关闭' }}
            </div>
            <div class="tiny" style="margin-top: 2px; line-height: 1.6">
              上月餐饮结余 ¥124 已结转至本月额度；居住类不参与结转。
            </div>
          </div>
          <van-switch v-model="carryoverEnabled" size="20px" aria-label="结余结转开关" />
        </div>
      </div>

      <van-button
        type="primary"
        size="large"
        block
        style="margin-top: 18px"
        @click="showToast('下月预算配置将在 W3 接入接口')"
      >
        <UiIcon name="sliders" :size="16" />
        <span>调整下月预算</span>
      </van-button>
    </div>
  </div>
</template>

<style scoped>
.budget-ring {
  flex: none;
}
.budget-ring-center {
  position: absolute;
  inset: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  line-height: 1.25;
}
.budget-ring-center b {
  font-size: 15px;
  font-weight: 700;
  color: var(--ink-900);
}
.budget-ring-center span {
  font-size: 10.5px;
  color: var(--ink-400);
  margin-top: 2px;
}
</style>
