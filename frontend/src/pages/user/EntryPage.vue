<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'
import { showToast } from 'vant'
import 'vant/es/toast/style'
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

const showKeyboard = ref(false)
const showTimePicker = ref(false)
const pickerDate = ref(['2026', '10', '24'])
const pickerTime = ref(['12', '38'])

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

function openTimePicker() {
  const match = occurredAt.value.match(/^(\d{4})-(\d{2})-(\d{2})\s+(\d{2}):(\d{2})$/)
  if (match) {
    pickerDate.value = [match[1], match[2], match[3]]
    pickerTime.value = [match[4], match[5]]
  }
  showTimePicker.value = true
}

function onConfirmTime() {
  occurredAt.value = `${pickerDate.value.join('-')} ${pickerTime.value.join(':')}`
  showTimePicker.value = false
}

function onKeyboardInput(key: string) {
  if (key === '.' && rawAmount.value.includes('.')) return
  const parts = rawAmount.value.split('.')
  if (parts[1] && parts[1].length >= 2) return
  if (rawAmount.value === '0' && key !== '.') {
    rawAmount.value = key
  } else {
    rawAmount.value += key
  }
}

function onKeyboardDelete() {
  rawAmount.value = rawAmount.value.slice(0, -1)
}

function saveDraft() {
  showToast('已保存到草稿')
}

function save() {
  showToast('记账成功')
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
        <button
          type="button"
          class="trail-btn keypad-trigger"
          aria-label="打开数字键盘"
          @click="showKeyboard = !showKeyboard"
        >
          <span class="chip outline" style="font-size: 11px; padding: 3px 8px">键盘</span>
        </button>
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
          <button type="button" @click="showToast('更多二级分类将在 W1 接口接入后开放')">
            <span class="icon-bubble"><UiIcon name="more" :size="19" /></span>更多
          </button>
        </div>
      </div>

      <div class="field" style="margin-top: 16px">
        <label>商户</label>
        <van-field v-model="merchant" class="v-field-box" placeholder="输入或选择商户" clearable>
          <template #left-icon>
            <UiIcon name="store" :size="17" />
          </template>
        </van-field>
        <div class="hstack" style="gap: 6px; margin-top: 8px">
          <span class="src-tag manual">最近使用</span>
          <button type="button" class="chip outline" style="cursor: pointer" @click="merchant = '田老师红烧肉'">田老师红烧肉</button>
          <button type="button" class="chip outline" style="cursor: pointer" @click="merchant = '星巴克'">星巴克</button>
        </div>
      </div>

      <div class="field">
        <label>时间</label>
        <van-field
          :model-value="occurredAt"
          class="v-field-box is-clickable num"
          readonly
          is-link
          placeholder="选择日期与时间"
          @click="openTimePicker"
        >
          <template #left-icon>
            <UiIcon name="calendar" :size="17" />
          </template>
        </van-field>
      </div>

      <div class="field">
        <label>备注</label>
        <van-field
          v-model="note"
          class="v-field-box is-textarea"
          type="textarea"
          rows="3"
          autosize
          placeholder="添加备注…"
        />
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
          <van-switch v-model="inBudget" size="22px" aria-label="计入预算" />
        </div>
      </div>

      <div class="hstack" style="gap: 10px; margin-top: 22px">
        <van-button size="large" class="grow" @click="saveDraft">存草稿</van-button>
        <van-button
          type="primary"
          size="large"
          class="grow"
          style="flex: 2"
          :disabled="amountCent <= 0"
          @click="save"
        >
          <UiIcon name="check" :size="17" />
          <span>确认记账 {{ sign }}{{ yuan(amountCent) }}</span>
        </van-button>
      </div>

      <div class="tiny" style="text-align: center; margin-top: 14px">
        连续记账 <b style="color: var(--ink-700)">23</b> 天 · 本月已记 63 笔
      </div>
    </div>

    <van-number-keyboard
      :show="showKeyboard"
      theme="custom"
      extra-key="."
      close-button-text="完成"
      @close="showKeyboard = false"
      @blur="showKeyboard = false"
      @input="onKeyboardInput"
      @delete="onKeyboardDelete"
    />

    <van-popup v-model:show="showTimePicker" position="bottom" round teleport="body">
      <van-picker-group
        title="选择记账时间"
        :tabs="['日期', '时间']"
        @confirm="onConfirmTime"
        @cancel="showTimePicker = false"
      >
        <van-date-picker v-model="pickerDate" />
        <van-time-picker v-model="pickerTime" />
      </van-picker-group>
    </van-popup>
  </div>
</template>

<style scoped>
.keypad-trigger {
  flex: none;
  margin-left: auto;
}
</style>
