<script setup lang="ts">
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import UiIcon from '../../components/ui/UiIcon'

const router = useRouter()
const mode = ref<'login' | 'register'>('login')
const form = reactive({ account: 'xuehua_97', password: 'demo1234' })
const remember = ref(true)
const showPassword = ref(false)
const submitted = ref(false)

function submit() {
  submitted.value = true
  if (!form.account || !form.password) return
  router.push('/home')
}
</script>

<template>
  <div>
    <div class="login-hero">
      <div class="logo"><UiIcon name="wallet" :size="27" /></div>
      <h1>钱袋子 Agent</h1>
      <p>记账不必费力 —— 一句话、一张截图就够了。</p>
    </div>

    <div class="page" style="padding-top: 26px">
      <div class="seg" style="margin-bottom: 20px">
        <button type="button" :class="{ on: mode === 'login' }" :aria-pressed="mode === 'login'" @click="mode = 'login'">登录</button>
        <button type="button" :class="{ on: mode === 'register' }" :aria-pressed="mode === 'register'" @click="mode = 'register'">注册</button>
      </div>

      <form @submit.prevent="submit">
        <div class="field">
          <label>账号</label>
          <div class="input">
            <UiIcon name="user" :size="18" style="color: var(--ink-400)" />
            <input v-model="form.account" placeholder="手机号或账号" autocomplete="username" />
            <span v-if="form.account" class="trail">
              <UiIcon name="check" :size="14" style="color: var(--income)" />
            </span>
          </div>
        </div>

        <div class="field">
          <label>密码</label>
          <div class="input">
            <UiIcon name="key" :size="18" style="color: var(--ink-400)" />
            <input
              v-model="form.password"
              :type="showPassword ? 'text' : 'password'"
              placeholder="至少 8 位"
              autocomplete="current-password"
            />
            <button
              type="button"
              class="trail trail-btn"
              :aria-label="showPassword ? '隐藏密码' : '显示密码'"
              :aria-pressed="showPassword"
              @click="showPassword = !showPassword"
            >
              <UiIcon name="eye" :size="15" />
            </button>
          </div>
        </div>

        <div class="hstack" style="margin: 4px 0 20px">
          <div class="hstack" style="gap: 6px; font-size: 11.5px; color: var(--ink-500)">
            <button
              type="button"
              role="switch"
              :aria-checked="remember"
              aria-label="记住我 7 天"
              class="switch"
              :class="{ on: remember }"
              @click="remember = !remember"
            />记住我 7 天
          </div>
          <span class="grow" />
          <span style="font-size: 11.5px; color: var(--brand-ink)">忘记密码？</span>
        </div>

        <button type="submit" class="btn btn-primary btn-block">
          {{ mode === 'login' ? '登录' : '注册并登录' }} <UiIcon name="arrowRight" :size="17" />
        </button>
      </form>
      <p v-if="submitted && (!form.account || !form.password)" class="tiny" style="color: var(--expense); margin: 8px 0 0">
        请填写账号与密码（演示可用 demo / demo1234）。
      </p>

      <div class="hstack" style="margin: 22px 0 16px; gap: 10px">
        <span class="divider grow" style="margin: 0" />
        <span class="tiny">或</span>
        <span class="divider grow" style="margin: 0" />
      </div>

      <div class="oauth">
        <button type="button" class="o" @click="form.account = 'demo'; form.password = 'demo1234'; submit()">
          <UiIcon name="shield" :size="16" />演示账号快速进入
        </button>
      </div>

      <div class="card" style="margin-top: 24px; padding: 14px 16px; background: #FFFBF5; border: 1px solid #F8ECD8">
        <div class="hstack" style="gap: 8px">
          <UiIcon name="info" :size="15" style="color: var(--brand-ink)" />
          <div class="tiny" style="color: #8A5210; line-height: 1.6">
            演示环境可用 <b>demo / demo1234</b> 直接登录，内置 3 个月演示流水与预算数据。
          </div>
        </div>
      </div>

      <p class="tiny" style="text-align: center; margin: 24px 0 0">
        注册即代表同意 <span style="color: var(--ink-500)">用户协议</span> 与
        <span style="color: var(--ink-500)">隐私政策</span>
      </p>
    </div>
  </div>
</template>