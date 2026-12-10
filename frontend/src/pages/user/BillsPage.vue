<script setup lang="ts">
import { computed, ref } from 'vue'
import { showToast } from 'vant'
import 'vant/es/toast/style'
import UiIcon from '../../components/ui/UiIcon'
import { yuan } from '../../utils/format'
import { catBubble, catIcon, SOURCE_LABEL } from '../../utils/cat'
import { books as mockBooks, monthSummary, transactions as mockTransactions } from '../../mock'
import type { Book, Transaction } from '../../types'

const bookList = ref<Book[]>(mockBooks.map((b) => ({ ...b })))
const txList = ref<Transaction[]>(mockTransactions.map((t) => ({ ...t })))
const activeBook = ref<number | null>(null)
const showNewBook = ref(false)
const newBookName = ref('')

const bookChips = computed(() => bookList.value.map((b) => ({ id: b.id, name: b.name })))

const filtered = computed(() =>
  activeBook.value === null ? txList.value : txList.value.filter((t) => t.bookId === activeBook.value)
)

const activeBookName = computed(() => {
  if (activeBook.value === null) return '全部账本'
  return bookList.value.find((b) => b.id === activeBook.value)?.name ?? '当前账本'
})

const summary = computed(() => {
  if (activeBook.value === null && txList.value.length === mockTransactions.length) return monthSummary
  const list = filtered.value
  const income = list.filter((i) => i.direction === 'income').reduce((s, i) => s + i.amount, 0)
  const expense = list.filter((i) => i.direction === 'expense').reduce((s, i) => s + i.amount, 0)
  const days = new Set(list.map((i) => i.occurredAt.slice(0, 10))).size
  return {
    income,
    expense,
    balance: income - expense,
    txCount: list.length,
    dailyAvg: days > 0 ? Math.round(expense / days) : 0
  }
})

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

function removeTx(id: number) {
  txList.value = txList.value.filter((t) => t.id !== id)
  showToast('已删除该条流水')
}

function createBook() {
  const name = newBookName.value.trim()
  if (!name) return
  bookList.value.push({ id: Date.now(), name, count: 0, active: false })
  newBookName.value = ''
  showNewBook.value = false
  showToast(`已新建账本「${name}」`)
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
      <div class="title">账本<small>{{ bookList.length }} 个账本 · 共 1,284 笔</small></div>
      <router-link class="icon-btn" to="/budget" aria-label="月度预算"><UiIcon name="target" :size="17" /></router-link>
      <router-link class="icon-btn" to="/entry-import" aria-label="导入"><UiIcon name="upload" :size="17" /></router-link>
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
            <div style="font-size: 13px; font-weight: 600">2026 年 10 月 · {{ activeBookName }}</div>
            <div class="tiny" style="margin-top: 2px">
              {{ summary.txCount }} 笔 · 日均 {{ yuan(summary.dailyAvg, false).replace('.00', '') }}
            </div>
          </div>
          <span class="chip">结余 {{ yuan(summary.balance, false).replace('.00', '') }}</span>
        </div>
        <div class="divider" />
        <div class="hstack" style="gap: 16px; font-size: 11.5px; color: var(--ink-400)">
          <span>收入 <b class="num" style="color: var(--income)">{{ yuan(summary.income, false).replace('.00', '') }}</b></span>
          <span>支出 <b class="num">{{ yuan(summary.expense, false).replace('.00', '') }}</b></span>
          <span class="grow" />
          <router-link class="chip brand" to="/budget" style="font-size: 10.5px">
            月度预算 <UiIcon name="chevronRight" :size="11" />
          </router-link>
        </div>
      </div>

      <template v-for="g in groups" :key="g.key">
        <div class="day-hd">
          <span class="d">{{ g.label }} <span>{{ g.week }}</span></span>
          <span class="sum">支出 {{ yuan(g.expense, false).replace('.00', '') }} · 收入 {{ yuan(g.income, false).replace('.00', '') }}</span>
        </div>
        <div class="card" style="padding: 2px 0; overflow: hidden">
          <div class="list">
            <van-swipe-cell v-for="item in g.items" :key="item.id">
              <div class="row-item tx-row-pad">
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
              <template #right>
                <van-button
                  square
                  type="danger"
                  text="删除"
                  class="swipe-del-btn"
                  @click="removeTx(item.id)"
                />
              </template>
            </van-swipe-cell>
          </div>
        </div>
      </template>

      <div class="section-title">
        <h2>账本管理</h2>
        <span class="more">{{ bookList.length }} 个 · 1 个共享</span>
      </div>
      <div class="card" style="padding: 6px 16px">
        <div v-for="b in bookList" :key="b.id" class="set-row">
          <span
            v-if="b.id === 1"
            class="icon-bubble"
            style="width: 34px; height: 34px; border-radius: 11px; background: var(--brand-soft); color: var(--brand-ink)"
          >
            <UiIcon name="wallet" :size="16" />
          </span>
          <div class="grow">
            <div class="t">{{ b.name }}</div>
            <div class="s">{{ bookMeta[b.id]?.sub ?? `${b.count} 笔` }}</div>
          </div>
          <span v-if="bookMeta[b.id]?.chip" class="chip" :class="bookMeta[b.id].chip!.cls">
            <UiIcon v-if="bookMeta[b.id].chip!.cls === 'blue'" name="users" :size="10" />
            {{ bookMeta[b.id].chip!.text }}
          </span>
          <UiIcon v-else name="chevronRight" :size="15" style="color: var(--ink-300)" />
        </div>
      </div>

      <van-button size="large" block style="margin-top: 14px" @click="showNewBook = true">
        <UiIcon name="plus" :size="16" />
        <span>新建账本</span>
      </van-button>
    </div>

    <van-popup v-model:show="showNewBook" position="bottom" round closeable teleport="body">
      <div class="v-sheet-body">
        <div class="v-sheet-handle" />
        <div class="v-sheet-head">
          <h3>新建账本</h3>
        </div>
        <div class="field" style="margin-bottom: 16px">
          <label>账本名称</label>
          <van-field
            v-model="newBookName"
            class="v-field-box"
            placeholder="例如：旅行基金、装修账本"
            clearable
            @keyup.enter="createBook"
          />
        </div>
        <div class="hstack" style="gap: 10px">
          <van-button size="large" class="grow" @click="showNewBook = false">取消</van-button>
          <van-button
            type="primary"
            size="large"
            class="grow"
            style="flex: 2"
            :disabled="!newBookName.trim()"
            @click="createBook"
          >确认创建</van-button>
        </div>
      </div>
    </van-popup>
  </div>
</template>

<style scoped>
.tx-row-pad {
  padding-left: 16px;
  padding-right: 16px;
}
.swipe-del-btn {
  height: 100%;
  border-radius: 0;
}
</style>
