<script setup lang="ts">
import { computed, ref } from 'vue'
import UiIcon from '../../components/ui/UiIcon'
import { adminUsers } from '../../mock'

const keyword = ref('')
const status = ref<'all' | 'active' | 'disabled'>('all')

/** 原型里的演示字段（账本 / AI 占比 / 活跃时间）与 mock 类型不完全对齐，这里补一层视图模型 */
const extra: Record<number, { books: number; aiShare: string; lastActive: string; avatar: string }> = {
  1: { books: 4, aiShare: '62%', lastActive: '2 分钟前', avatar: '晓' },
  2: { books: 1, aiShare: '74%', lastActive: '1 小时前', avatar: '林' },
  3: { books: 2, aiShare: '48%', lastActive: '12 分钟前', avatar: '哲' },
  4: { books: 3, aiShare: '55%', lastActive: '3 小时前', avatar: 'M' },
  5: { books: 1, aiShare: '0%', lastActive: '21 天前', avatar: '测' }
}

const avatarStyle: Record<number, string> = {
  2: 'background: linear-gradient(135deg,#BBD0FF,#7FA3F5); color:#1E3A75',
  4: 'background: linear-gradient(135deg,#BFEFE0,#5ED3B2); color:#065F46',
  5: 'background:#EEF0F4; color:#8A94A8'
}

const STATUS: Record<string, { cls: string; text: string }> = {
  active: { cls: 'ok', text: '正常' },
  'quota-warning': { cls: 'warn', text: '配额告警' },
  disabled: { cls: 'mute', text: '已禁用' }
}

const rows = computed(() =>
  adminUsers
    .filter((u) => (status.value === 'all' ? true : status.value === 'active' ? u.status !== 'disabled' : u.status === 'disabled'))
    .filter((u) => (keyword.value ? u.name.includes(keyword.value) || u.account.includes(keyword.value) : true))
    .map((u) => ({ ...u, ...extra[u.id], avatarBg: avatarStyle[u.id] ?? '' }))
)

const cards = [
  { k: '7 日留存', v: '48.2%' },
  { k: '人均账本', v: '1.8' },
  { k: '人均月流水', v: '86' },
  { k: '已配 Key 用户', v: '34%' }
]
</script>

<template>
  <div>
    <div class="dtoolbar">
      <div class="dinput" style="width: 190px">
        <UiIcon name="search" :size="14" />
        <input v-model="keyword" placeholder="昵称 / 账号" style="border: 0; background: transparent; outline: none; font-size: 12px; width: 100%" />
      </div>
      <span class="dinput"><UiIcon name="calendar" :size="14" />注册时间</span>
      <span class="dinput" style="cursor: pointer" @click="status = status === 'all' ? 'active' : status === 'active' ? 'disabled' : 'all'">
        状态：{{ status === 'all' ? '全部' : status === 'active' ? '正常' : '已禁用' }}
        <UiIcon name="chevronRight" :size="12" style="transform: rotate(90deg)" />
      </span>
      <span class="grow" />
      <span class="dbtn"><UiIcon name="download" :size="14" />导出</span>
      <span class="dbtn acc"><UiIcon name="plus" :size="14" />新建用户</span>
    </div>

    <div class="dcard" style="padding: 0; overflow: hidden">
      <table class="dtable">
        <thead>
          <tr>
            <th style="width: 220px">用户</th>
            <th>状态</th>
            <th>账本</th>
            <th>流水</th>
            <th>AI 记账占比</th>
            <th>本月 AI 调用</th>
            <th>最近活跃</th>
            <th style="width: 110px">操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="u in rows" :key="u.id">
            <td>
              <div class="hstack">
                <div class="avatar sm" :style="u.avatarBg">{{ u.avatar }}</div>
                <div>
                  <div style="font-weight: 600">{{ u.name }}</div>
                  <div class="tiny mono">{{ u.account }}</div>
                </div>
              </div>
            </td>
            <td><span class="dtag" :class="STATUS[u.status].cls">{{ STATUS[u.status].text }}</span></td>
            <td class="num">{{ u.books }}</td>
            <td class="num">{{ u.txCount.toLocaleString('zh-CN') }}</td>
            <td class="num">{{ u.aiShare }}</td>
            <td class="num">{{ u.aiCalls.toLocaleString('zh-CN') }}</td>
            <td class="num">{{ u.lastActive }}</td>
            <td>
              <span style="color: var(--blue); font-size: 11.5px; margin-right: 8px; cursor: pointer">查看</span>
              <span style="color: var(--ink-400); font-size: 11.5px; cursor: pointer">
                {{ u.status === 'disabled' ? '启用' : '禁用' }}
              </span>
            </td>
          </tr>
          <tr v-if="!rows.length">
            <td colspan="8" class="empty">没有匹配的用户</td>
          </tr>
        </tbody>
      </table>
      <div style="padding: 12px 16px">
        <div class="dpager">
          共 1,284 条 <span><UiIcon name="chevronLeft" :size="11" /></span><b>1</b><span>2</span><span>3</span
          ><span>…</span><span>65</span><span><UiIcon name="chevronRight" :size="11" /></span>
        </div>
      </div>
    </div>

    <div class="dgrid dgrid-4" style="margin-top: 14px">
      <div v-for="c in cards" :key="c.k" class="dcard" style="padding: 14px 16px">
        <div class="tiny">{{ c.k }}</div>
        <div class="num" style="font-size: 20px; font-weight: 700; margin-top: 4px">{{ c.v }}</div>
      </div>
    </div>
  </div>
</template>