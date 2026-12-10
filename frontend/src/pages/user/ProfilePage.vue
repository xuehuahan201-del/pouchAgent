<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'
import { showToast } from 'vant'
import 'vant/es/toast/style'
import UiIcon from '../../components/ui/UiIcon'
import { yuan } from '../../utils/format'
import { preferences, savingsGoal } from '../../mock'

const router = useRouter()

const items = ref(preferences.map((p) => ({ ...p })))
const enabledCount = computed(() => items.value.filter((i) => i.enabled).length)
const goalRatio = computed(() => savingsGoal.current / savingsGoal.target)

const addDialogVisible = ref(false)
const newPrefText = ref('')

function addPreference() {
  const text = newPrefText.value.trim()
  if (!text) return
  items.value.push({
    id: Date.now(),
    text,
    similarity: 1,
    enabled: true,
    updatedAt: '刚刚'
  })
  newPrefText.value = ''
  addDialogVisible.value = false
  showToast('已新增个人偏好')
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
        <h2>个人偏好</h2>
        <span class="more">用于智能提醒</span>
      </div>
      <div class="card" style="padding: 16px">
        <div class="tiny" style="line-height: 1.6; color: var(--ink-400); margin-bottom: 12px">
          已启用 {{ enabledCount }} 条偏好 · 财务问答与消费诊断时会自动参考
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
            <van-switch v-model="p.enabled" size="20px" :aria-label="`切换偏好：${p.text}`" />
          </div>
        </div>
        <van-button block style="margin-top: 12px" @click="addDialogVisible = true">
          <UiIcon name="plus" :size="14" />
          <span>新增偏好</span>
        </van-button>
      </div>

      <van-popup v-model:show="addDialogVisible" position="bottom" round closeable teleport="body">
        <div class="v-sheet-body">
          <div class="v-sheet-handle" />
          <div class="v-sheet-head">
            <h3>新增个人偏好</h3>
          </div>
          <div class="field" style="margin-bottom: 16px">
            <label>偏好描述</label>
            <van-field
              v-model="newPrefText"
              class="v-field-box is-textarea"
              type="textarea"
              rows="3"
              autosize
              placeholder="例如：工作日尽量不点 40 元以上外卖"
            />
          </div>
          <div class="hstack" style="gap: 10px">
            <van-button size="large" class="grow" @click="addDialogVisible = false">取消</van-button>
            <van-button
              type="primary"
              size="large"
              class="grow"
              style="flex: 2"
              :disabled="!newPrefText.trim()"
              @click="addPreference"
            >添加偏好</van-button>
          </div>
        </div>
      </van-popup>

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
        <van-progress
          :percentage="Math.round(goalRatio * 100)"
          :show-pivot="false"
          :stroke-width="7"
          color="#F29A38"
          track-color="#F2F4F7"
        />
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
          <UiIcon name="sparkles" :size="17" style="color: var(--ink-400)" />
          <div class="grow"><div class="t">智能助手服务</div><div class="s">运行正常 · 记账、问答与消费诊断均可用</div></div>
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
          <div class="grow"><div class="t">关于</div><div class="s">v0.1.0 · 智能记账与个人财务管家</div></div>
          <UiIcon name="chevronRight" :size="14" style="color: var(--ink-300)" />
        </div>
      </div>

      <van-button
        type="danger"
        plain
        size="large"
        block
        style="margin-top: 14px"
        @click="router.push('/login')"
      >
        <UiIcon name="logout" :size="16" />
        <span>退出登录</span>
      </van-button>
    </div>
  </div>
</template>
