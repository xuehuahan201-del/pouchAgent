<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'
import UiIcon from '../../components/ui/UiIcon'
import { yuan } from '../../utils/format'
import { categories } from '../../mock'

const router = useRouter()

const direction = ref<'expense' | 'income'>('expense')
const rawAmount = ref('128.50')
const categoryId = ref(1)
const merchant = ref('海底捞（万象城店）')
const occurredAt = ref('2026-10-24 12:38')
const note = ref('午餐和同事拼单…')
const inBudget = ref(true)

const topCategories = computed(() => categories.filter((c) => c.parentId === null))

const BUBBLE: Record<string, string> = {
  餐饮: 'food',
  交通: 'move',
  日用: 'daily',
  娱乐: 'fun',
  医疗: 'health'
}

const amountCent = computed(() => Math.round(Number(rawAmount.value || 0) * 100))
const sign = computed(() => (direction.value === 'expense' ? '-' : '+'))
const remainAfter = computed(() => 11400 - amountCent.value)

const SUB: Record<number, { name: string; left: number }> = { 1: { name: '餐饮 / 正餐', left: 11400 } }
const budgetHint = computed(() => SUB[categoryId.value])

function save() {
  router.push('/bills')
}
</script>

<template>
  <div>
    <div class="appbar">
      <router-link class="icon-btn" to="/home" aria-label="关闭"><UiIcon name="close" :size="17" /></router-link>
      <div class="title">记一笔<small>账本 · 日常</small></div>
      <router-link class="plain" to="/entry-ai" style="display: flex; align-items: center; gap: 4px">
        <UiIcon name="sparkles" :size="14" />AI 记账
      </router-link>
    </div>

    <div class="page">
      <div class="type-toggle">
        <button type="button" :class="{ on: direction === 'expense', exp: direction === 'expense' }" :aria-pressed="direction === 'expense'" @click="direction = 'expense'">支出</button>
        <button type="button" :class="{ on: direction === 'income', inc: direction === 'income' }" :aria-pressed="direction === 'income'" @click="direction = 'income'">收入</button>
      </div>

      <div class="input big-amount" style="background: #fff; margin-bottom: 18px">
        <span :style="{ color: direction === 'expense' ? 'var(--expense)' : 'var(--income)', fontWeight: 700 }">¥</span>
        <input
          v-model="rawAmount"
          class="num"
          inputmode="decimal"
          style="border: 0; background: transparent; font-size: 30px; font-weight: 700; width: 100%; outline: none"
        />
        <span class="trail" style="margin-left: auto"><UiIcon name="refresh" :size="14" /></span>
      </div>

      <div class="field">
        <label>分类</label>
        <div class="cat-grid">
          <button
            v-for="c in topCategories"
            :key="c.id"
            type="button"
            :class="{ on: categoryId === c.id }"
            :aria-pressed="categoryId === c.id"
            @click="categoryId = c.id"
          >
            <span class="icon-bubble" :class="BUBBLE[c.name]"><UiIcon :name="c.icon" :size="19" /></span>{{ c.name }}
          </button>
          <button type="button">
            <span class="icon-bubble"><UiIcon name="more" :size="19" /></span>更多
          </button>
        </div>
      </div>

      <div class="field" style="margin-top: 16px">
        <label>商户</label>
        <el-input v-model="merchant" size="large" placeholder="输入或选择商户" clearable>
          <template #prefix>
            <UiIcon name="store" :size="17" />
          </template>
        </el-input>
        <div class="hstack" style="gap: 6px; margin-top: 8px">
          <span class="src-tag manual">最近使用</span>
          <button type="button" class="chip outline" style="cursor: pointer" @click="merchant = '田老师红烧肉'">田老师红烧肉</button>
          <button type="button" class="chip outline" style="cursor: pointer" @click="merchant = '星巴克'">星巴克</button>
        </div>
      </div>

      <div class="field">
        <label>时间</label>
        <el-input v-model="occurredAt" size="large" class="num" placeholder="YYYY-MM-DD HH:mm">
          <template #prefix>
            <UiIcon name="calendar" :size="17" />
          </template>
        </el-input>
      </div>

      <div class="field">
        <label>备注</label>
        <el-input v-model="note" type="textarea" :rows="3" placeholder="添加备注…" resize="none" />
      </div>

      <div class="field">
        <label>计入预算</label>
        <div class="hstack" style="padding: 2px 0">
          <div>
            <div style="font-size: 13px">{{ budgetHint ? budgetHint.name : '餐饮 · 正餐' }}</div>
            <div class="tiny" style="margin-top: 2px">
              剩余额度 {{ yuan(budgetHint ? budgetHint.left : 11400, false) }}，计入后剩余
              {{ yuan(remainAfter, true) }}
            </div>
          </div>
          <span class="grow" />
          <el-switch v-model="inBudget" aria-label="计入预算" />
        </div>
      </div>

      <div class="hstack" style="gap: 10px; margin-top: 22px">
        <el-button size="large" class="grow" style="margin: 0">存草稿</el-button>
        <el-button
          type="primary"
          size="large"
          class="grow"
          style="flex: 2; margin: 0"
          :disabled="amountCent <= 0"
          @click="save"
        >
          <UiIcon name="check" :size="17" />
          <span>确认记账 {{ sign }}{{ yuan(amountCent) }}</span>
        </el-button>
      </div>

      <div class="tiny" style="text-align: center; margin-top: 14px">
        连续记账 <b style="color: var(--ink-700)">23</b> 天 · 本月已记 63 笔
      </div>
    </div>
  </div>
</template>