<script setup lang="ts">
import { computed, ref } from 'vue'
import UiIcon from '../../components/ui/UiIcon'
import { yuan } from '../../utils/format'
import { catBubble, catIcon, SOURCE_LABEL } from '../../utils/cat'
import { books, monthSummary, transactions } from '../../mock'
import type { Transaction } from '../../types'

const activeBook = ref<number | null>(null)

const bookChips = computed(() => books.map((b) => ({ id: b.id, name: b.name })))

const filtered = computed(() =>
  activeBook.value === null ? transactions : transactions.filter((t) => t.bookId === activeBook.value)
)

const WEEK = ['周日', '周一', '周二', '周三', '周四', '周五', '周六']

interface DayGroup {
  key: string
  label: string
  week: string
  expense: number
  income: number
  items: Transaction[]
}

const groups = computed<DayGroup[]>(() => {
  const buckets = new Map<string, Transaction[]>()
  for (const t of filtered.value) {
    const key = t.occurredAt.slice(0, 10)
    const list = buckets.get(key)
    if (list) list.push(t)
    else buckets.set(key, [t])
  }
  return [...buckets.entries()]
    .sort((a, b) => (a[0] < b[0] ? 1 : -1))
    .map(([key, items]) => {
      const [y, m, d] = key.split('-').map(Number)
      const date = new Date(y, m - 1, d)
      const expense = items.filter((i) => i.direction === 'expense').reduce((s, i) => s + i.amount, 0)
      const income = items.filter((i) => i.direction === 'income').reduce((s, i) => s + i.amount, 0)
      return {
        key,
        label: `${m} 月 ${d} 日`,
        week: WEEK[date.getDay()],
        expense,
        income,
        items: items.slice().sort((a, b) => (a.occurredAt < b.occurredAt ? 1 : -1))
      }
    })
})

function clockOf(iso: string): string {
  return iso.slice(11, 16)
}

const bookMeta: Record<number, { sub: string; chip?: { text: string; cls: string } }> = {
  1: { sub: '默认账本 · 1,042 笔', chip: { text: '默认', cls: 'brand' } },
  2: { sub: '共享给 1 人 · 86 笔', chip: { text: '共享', cls: 'blue' } },
  3: { sub: '156 笔' }
}
</script>

<template>
  <div>
    <div class="appbar">
      <div class="title">账本<small>{{ books.length }} 个账本 · 共 1,284 笔</small></div>
      <router-link class="icon-btn" to="/entry-import" aria-label="导入"><UiIcon name="upload" :size="17" /></router-link>
      <div class="icon-btn" aria-label="筛选"><UiIcon name="filter" :size="17" /></div>
    </div>

    <div class="page">
      <div class="pill-row" style="margin-bottom: 14px">
        <span class="chip" :class="{ on: activeBook === null }" @click="activeBook = null">全部账本</span>
        <span
          v-for="b in bookChips"
          :key="b.id"
          class="chip"
          :class="{ on: activeBook === b.id }"
          @click="activeBook = b.id"
        >{{ b.name }}</span>
      </div>

      <div class="card" style="padding: 14px 16px">
        <div class="hstack" style="gap: 10px">
          <span
            class="icon-bubble"
            style="width: 36px; height: 36px; background: var(--brand-soft); color: var(--brand-ink)"
          >
            <UiIcon name="calendar" :size="17" />
          </span>
          <div class="grow">
            <div style="font-size: 13px; font-weight: 600">2026 年 10 月</div>
            <div class="tiny" style="margin-top: 2px">
              {{ monthSummary.txCount }} 笔 · 日均 {{ yuan(monthSummary.dailyAvg, false).replace('.00', '') }}
            </div>
          </div>
          <span class="chip">原路收支 {{ yuan(monthSummary.balance, false).replace('.00', '') }}</span>
        </div>
        <div class="divider" />
        <div class="hstack" style="gap: 20px; font-size: 11.5px; color: var(--ink-400)">
          <span>收入 <b class="num" style="color: var(--income)">{{ yuan(monthSummary.income, false).replace('.00', '') }}</b></span>
          <span>支出 <b class="num">{{ yuan(monthSummary.expense, false).replace('.00', '') }}</b></span>
          <span class="grow" />
          <span class="chip outline" style="font-size: 10px">口径：不含转账</span>
        </div>
      </div>

      <template v-for="g in groups" :key="g.key">
        <div class="day-hd">
          <span class="d">{{ g.label }} <span>{{ g.week }}</span></span>
          <span class="sum">支出 {{ yuan(g.expense, false).replace('.00', '') }} · 收入 {{ yuan(g.income, false).replace('.00', '') }}</span>
        </div>
        <div class="card" style="padding: 2px 16px">
          <div class="list">
            <div v-for="item in g.items" :key="item.id" class="row-item">
              <span
                v-if="item.direction === 'income'"
                class="icon-bubble"
                style="background: var(--income-soft); color: var(--income)"
              >
                <UiIcon name="arrowDown" :size="19" />
              </span>
              <span v-else class="icon-bubble" :class="catBubble(item.categoryPath)">
                <UiIcon :name="catIcon(item.categoryPath)" :size="19" />
              </span>
              <div class="row-main">
                <div class="t">
                  {{ item.note || item.merchant }}
                  <span v-if="item.direction === 'expense'" class="src-tag" :class="item.source">
                    {{ SOURCE_LABEL[item.source] }}
                  </span>
                </div>
                <div class="s">{{ clockOf(item.occurredAt) }} · {{ item.categoryPath }}</div>
              </div>
              <div class="row-amt num" :style="{ color: item.direction === 'income' ? 'var(--income)' : '' }">
                {{ item.direction === 'income' ? '+' : '-' }}{{ yuan(item.amount) }}
              </div>
            </div>
          </div>
        </div>
      </template>

      <div class="section-title">
        <h2>账本管理</h2>
        <span class="more">{{ books.length }} 个 · 1 个共享</span>
      </div>
      <div class="card" style="padding: 6px 16px">
        <div v-for="b in books.slice(0, 3)" :key="b.id" class="set-row">
          <span
            v-if="b.id === 1"
            class="icon-bubble"
            style="width: 34px; height: 34px; border-radius: 11px; background: var(--brand-soft); color: var(--brand-ink)"
          >
            <UiIcon name="wallet" :size="16" />
          </span>
          <div class="grow">
            <div class="t">{{ b.name }}</div>
            <div class="s">{{ bookMeta[b.id]?.sub }}</div>
          </div>
          <span v-if="bookMeta[b.id]?.chip" class="chip" :class="bookMeta[b.id].chip!.cls">
            <UiIcon v-if="bookMeta[b.id].chip!.cls === 'blue'" name="users" :size="10" />
            {{ bookMeta[b.id].chip!.text }}
          </span>
          <UiIcon v-else name="chevronRight" :size="15" style="color: var(--ink-300)" />
        </div>
      </div>

      <div class="btn btn-block btn-ghost" style="margin-top: 14px"><UiIcon name="plus" :size="16" />新建账本</div>
    </div>
  </div>
</template>