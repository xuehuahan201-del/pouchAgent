<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'
import UiIcon from '../../components/ui/UiIcon'
import { yuan } from '../../utils/format'
import { preferences, savingsGoal } from '../../mock'

const router = useRouter()

const items = ref(preferences.map((p) => ({ ...p })))
const enabledCount = computed(() => items.value.filter((i) => i.enabled).length)
const goalRatio = computed(() => savingsGoal.current / savingsGoal.target)

function toggle(id: number) {
  const it = items.value.find((i) => i.id === id)
  if (it) it.enabled = !it.enabled
}
</script>

<template>
  <div>
    <div class="appbar">
      <div class="title">我的</div>
      <div class="icon-btn" aria-label="设置"><UiIcon name="settings" :size="17" /></div>
    </div>

    <div class="page">
      <div class="card" style="padding: 18px">
        <div class="hstack" style="gap: 13px">
          <div class="avatar" style="width: 54px; height: 54px; border-radius: 18px; font-size: 19px">晓</div>
          <div class="grow">
            <div style="font-size: 16px; font-weight: 700; letter-spacing: -0.01em">晓雨</div>
            <div class="tiny" style="margin-top: 3px">xuehua_97 · 注册 128 天</div>
          </div>
          <UiIcon name="chevronRight" :size="16" style="color: var(--ink-300)" />
        </div>
        <div class="divider" />
        <div class="stat3">
          <div><div class="k">累计记账</div><div class="v num">1,284</div></div>
          <div><div class="k">连续天数</div><div class="v num">23</div></div>
          <div><div class="k">AI 记账占比</div><div class="v num">62%</div></div>
        </div>
      </div>

      <div class="section-title">
        <h2>个人偏好（AI 记忆）</h2>
        <span class="more">管理 <UiIcon name="chevronRight" :size="12" /></span>
      </div>
      <div class="card" style="padding: 16px">
        <div class="tiny" style="line-height: 1.6; color: var(--ink-400); margin-bottom: 12px">
          {{ enabledCount }} 条已启用 · text-embedding-v4 · 1024 维 · 问答与诊断时按余弦相似度召回 Top-5
        </div>
        <div class="stack" style="gap: 8px">
          <div
            v-for="p in items"
            :key="p.id"
            class="hstack"
            style="gap: 8px; padding: 11px 13px; border-radius: 13px; background: var(--surface-2)"
          >
            <UiIcon name="sparkles" :size="14" style="color: var(--purple)" />
            <div class="grow" style="font-size: 12px; line-height: 1.55">{{ p.text }}</div>
            <span
              class="switch"
              :class="{ on: p.enabled }"
              style="width: 36px; height: 22px"
              @click="toggle(p.id)"
            />
          </div>
        </div>
        <div class="btn btn-sm btn-ghost" style="margin-top: 12px; width: 100%">
          <UiIcon name="plus" :size="14" />新增偏好
        </div>
      </div>

      <div class="section-title">
        <h2>目标与预算</h2>
        <span class="more">1 个进行中</span>
      </div>
      <div class="card" style="padding: 16px">
        <div class="hstack" style="gap: 10px; margin-bottom: 10px">
          <span
            class="icon-bubble"
            style="background: var(--brand-soft); color: var(--brand-ink); width: 36px; height: 36px; border-radius: 12px"
          >
            <UiIcon name="target" :size="17" />
          </span>
          <div class="grow">
            <div style="font-size: 13px; font-weight: 600">旅行基金 · 年底 ¥6,000</div>
            <div class="tiny" style="margin-top: 2px">
              已存 {{ yuan(savingsGoal.current, false).replace('.00', '') }} · 还差
              {{ yuan(savingsGoal.target - savingsGoal.current, false).replace('.00', '') }}
            </div>
          </div>
          <span class="chip brand">{{ Math.round(goalRatio * 100) }}%</span>
        </div>
        <div class="bar"><i :style="{ width: `${goalRatio * 100}%` }" /></div>
      </div>

      <div class="section-title">
        <h2>设置</h2>
      </div>
      <div class="card" style="padding: 6px 16px">
        <router-link class="set-row" to="/budget">
          <UiIcon name="target" :size="17" style="color: var(--ink-400)" />
          <div class="grow"><div class="t">预算与预警</div><div class="s">额度、结转、提醒阈值</div></div>
          <span class="r">已开 <UiIcon name="chevronRight" :size="14" /></span>
        </router-link>
        <div class="set-row">
          <UiIcon name="cpu" :size="17" style="color: var(--ink-400)" />
          <div class="grow"><div class="t">AI 服务</div><div class="s">由管理员统一配置 · qwen-plus / qwen-vl-max</div></div>
          <span class="r">正常 <UiIcon name="checkCircle" :size="14" style="color: var(--income)" /></span>
        </div>
        <div class="set-row">
          <UiIcon name="bell" :size="17" style="color: var(--ink-400)" />
          <div class="grow"><div class="t">通知</div><div class="s">超支、周报、诊断完成</div></div>
          <UiIcon name="chevronRight" :size="14" style="color: var(--ink-300)" />
        </div>
        <div class="set-row">
          <UiIcon name="shield" :size="17" style="color: var(--ink-400)" />
          <div class="grow"><div class="t">账号安全</div><div class="s">密码、头像、设备</div></div>
          <UiIcon name="chevronRight" :size="14" style="color: var(--ink-300)" />
        </div>
        <div class="set-row">
          <UiIcon name="info" :size="17" style="color: var(--ink-400)" />
          <div class="grow"><div class="t">关于</div><div class="s">v0.1.0 · Vue3 + Element-Plus</div></div>
          <UiIcon name="chevronRight" :size="14" style="color: var(--ink-300)" />
        </div>
      </div>

      <div
        class="btn btn-block"
        style="margin-top: 14px; background: #fff; color: var(--expense); border: 1px solid #F6D5CE"
        @click="router.push('/login')"
      >
        <UiIcon name="logout" :size="16" />退出登录
      </div>
    </div>
  </div>
</template>