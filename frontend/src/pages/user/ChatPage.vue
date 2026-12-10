<script setup lang="ts">
import { nextTick, onBeforeUnmount, reactive, ref } from 'vue'
import UiIcon from '../../components/ui/UiIcon'
import { chatThread } from '../../mock'

interface Msg {
  role: 'me' | 'ai'
  text: string
  kpi?: { k: string; v: string }[]
  bullets?: string[]
  cites?: string[]
  streaming?: boolean
}

const messages = ref<Msg[]>(
  chatThread.map((m) => ({
    role: m.role,
    text: m.text,
    kpi: 'kpi' in m ? m.kpi : undefined,
    bullets: 'bullets' in m ? m.bullets : undefined,
    cites: 'cites' in m ? m.cites : undefined
  }))
)

const input = ref('')
const scrollEl = ref<HTMLElement | null>(null)

const SUGG = ['本月哪类花得最多？', '我离存钱目标还差多少', '周末支出为什么高']

const REPLY: Msg = {
  role: 'ai',
  text: '建议把餐饮额度从 ¥1,500 上调到 ¥1,600，同时把学习类从 ¥300 降到 ¥200。',
  kpi: [
    { k: '调整后总预算', v: '¥6,000' },
    { k: '餐饮额度', v: '¥1,600' },
    { k: '学习额度', v: '¥200' }
  ],
  bullets: [
    '近 3 个月餐饮均值 ¥1,590，1,500 的额度会稳定触发预警。',
    '学习类连续 2 月零支出，下调后仍有 ¥100 缓冲。',
    '总预算不变，只是结构重排，月末结余更可预期。'
  ],
  cites: ['分类额度 6 条', '近 90 天账单', '个人偏好 2 条']
}

const timers = new Set<number>()

function send(preset?: string) {
  const text = (preset ?? input.value).trim()
  if (!text) return
  messages.value.push({ role: 'me', text })
  input.value = ''
  const pending = reactive<Msg>({ role: 'ai', text: '', streaming: true })
  messages.value.push(pending)
  scrollToBottom()
  const id = window.setTimeout(() => {
    timers.delete(id)
    Object.assign(pending, { ...REPLY, streaming: false })
    scrollToBottom()
  }, 900)
  timers.add(id)
}

function scrollToBottom() {
  nextTick(() => {
    window.requestAnimationFrame(() => {
      const container = (scrollEl.value?.closest('.frame-scroll') as HTMLElement | null) ?? scrollEl.value
      if (container) container.scrollTop = container.scrollHeight
    })
  })
}

onBeforeUnmount(() => {
  timers.forEach((id) => window.clearTimeout(id))
  timers.clear()
})
</script>

<template>
  <div style="display: flex; flex-direction: column; min-height: 100%">
    <div class="appbar chat-appbar">
      <router-link class="icon-btn" to="/home" aria-label="返回"><UiIcon name="chevronLeft" :size="17" /></router-link>
      <div class="title">财务问答<small>已结合本月 63 笔账单与个人偏好</small></div>
      <div class="icon-btn" aria-label="历史"><UiIcon name="history" :size="16" /></div>
    </div>

    <div class="page" ref="scrollEl" style="padding-bottom: 8px; flex: 1">
      <div class="chat-list">
        <template v-for="(m, i) in messages" :key="i">
          <div v-if="m.role === 'me'" class="msg me">
            <div class="bub">{{ m.text }}</div>
          </div>
          <div v-else class="msg ai">
            <span class="ai-av"><UiIcon name="sparkles" :size="16" /></span>
            <div class="bub">
              <div v-if="m.streaming" class="typing"><i /><i /><i /></div>
              <template v-else>
                <p style="margin: 0 0 8px">{{ m.text }}</p>
                <div v-if="m.kpi" class="kpi-line">
                  <div v-for="k in m.kpi" :key="k.k">
                    <div class="k">{{ k.k }}</div>
                    <div
                      class="v num"
                      :style="{ color: k.k === '超支' ? 'var(--expense)' : '' }"
                    >{{ k.v }}</div>
                  </div>
                </div>
                <div v-if="m.bullets?.length" class="divider" style="margin: 8px 0" />
                <ul v-if="m.bullets?.length" style="margin: 0; padding-left: 16px; line-height: 1.8">
                  <li v-for="b in m.bullets" :key="b">{{ b }}</li>
                </ul>
                <template v-if="m.cites?.length">
                  <div class="divider" />
                  <div class="tiny" style="display: flex; gap: 6px; align-items: center">
                    <UiIcon name="info" :size="12" />引用：{{ m.cites.join(' · ') }}
                  </div>
                </template>
              </template>
              <div v-if="m.streaming" class="tiny" style="margin-top: 6px; color: var(--ink-400)">
                正在思考中…
              </div>
            </div>
          </div>
        </template>
      </div>

      <div class="hstack" style="justify-content: center; margin: 14px 0 0">
        <span class="tiny" style="display: flex; align-items: center; gap: 5px">
          <UiIcon name="shield" :size="11" />回答基于你的账本数据，不构成投资建议
        </span>
      </div>
    </div>

    <div class="composer sticky">
      <div style="flex: 1; min-width: 0">
        <div class="sugg">
          <button v-for="s in SUGG" :key="s" type="button" class="s" @click="send(s)">{{ s }}</button>
        </div>
        <div class="hstack" style="gap: 8px">
          <van-field
            v-model="input"
            placeholder="问问你的账本…"
            clearable
            class="v-field-box chat-input"
            @keyup.enter="send()"
          >
            <template #left-icon>
              <UiIcon name="sparkles" :size="17" style="color: var(--brand)" />
            </template>
          </van-field>
          <van-button
            type="primary"
            class="chat-send-btn"
            :disabled="!input.trim()"
            aria-label="发送"
            @click="send()"
          >
            <UiIcon name="arrowUp" :size="19" />
          </van-button>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.chat-appbar {
  position: sticky;
  top: 0;
  z-index: 15;
  background: rgba(245, 246, 248, .94);
  backdrop-filter: blur(12px);
}
.chat-input {
  flex: 1;
  min-width: 0;
  padding: 9px 12px !important;
  min-height: 42px;
  background: #fff !important;
  box-shadow: var(--shadow-card);
  border-radius: 15px !important;
}
.chat-send-btn {
  width: 42px;
  height: 42px;
  padding: 0;
  border-radius: 13px;
  flex: none;
}
</style>
