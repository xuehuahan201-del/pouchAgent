<script setup lang="ts">
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import UiIcon from '../../components/ui/UiIcon'

const router = useRouter()
const mode = ref<'login' | 'register'>('login')
const form = reactive({ account: 'xuehua_97', password: 'demo1234' })
const remember = ref(true)
const submitted = ref(false)

function submit() {
  submitted.value = true
  const account = form.account.trim()
  if (!account || !form.password) return
  if (account.toLowerCase() === 'admin') {
    router.push('/admin/dashboard')
  } else {
    router.push('/home')
  }
}

function quickDemo() {
  form.account = 'demo'
  form.password = 'demo1234'
  submit()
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

      <el-form label-position="top" @submit.prevent="submit">
        <el-form-item label="账号" class="login-form-item">
          <el-input
            v-model="form.account"
            size="large"
            placeholder="手机号或账号"
            autocomplete="username"
            clearable
          >
            <template #prefix>
              <UiIcon name="user" :size="17" />
            </template>
          </el-input>
        </el-form-item>

        <el-form-item label="密码" class="login-form-item">
          <el-input
            v-model="form.password"
            size="large"
            type="password"
            placeholder="至少 8 位"
            autocomplete="current-password"
            show-password
          >
            <template #prefix>
              <UiIcon name="key" :size="17" />
            </template>
          </el-input>
        </el-form-item>

        <div class="hstack" style="margin: 4px 0 20px">
          <div class="hstack" style="gap: 8px; font-size: 12px; color: var(--ink-500)">
            <el-switch v-model="remember" size="small" aria-label="记住我 7 天" />
            <span>记住我 7 天</span>
          </div>
          <span class="grow" />
          <el-button link type="primary" style="font-size: 12px; padding: 0">忘记密码？</el-button>
        </div>

        <el-button type="primary" native-type="submit" size="large" class="w-full">
          <span>{{ mode === 'login' ? '登录' : '注册并登录' }}</span>
          <UiIcon name="arrowRight" :size="17" />
        </el-button>
      </el-form>
      <p v-if="submitted && (!form.account.trim() || !form.password)" class="tiny" style="color: var(--expense); margin: 8px 0 0">
        请填写账号与密码（演示可用 demo / demo1234）。
      </p>

      <div class="hstack" style="margin: 22px 0 16px; gap: 10px">
        <span class="divider grow" style="margin: 0" />
        <span class="tiny">或</span>
        <span class="divider grow" style="margin: 0" />
      </div>

      <el-button size="large" class="w-full" @click="quickDemo">
        <UiIcon name="shield" :size="16" />
        <span>演示账号快速进入</span>
      </el-button>

      <div class="card" style="margin-top: 24px; padding: 14px 16px; background: #FFFBF5; border: 1px solid #F8ECD8">
        <div class="hstack" style="gap: 8px">
          <UiIcon name="info" :size="15" style="color: var(--brand-ink)" />
          <div class="tiny" style="color: #8A5210; line-height: 1.6">
            用户端可用 <b>demo / demo1234</b> 登录（内置 3 个月演示账单）；管理后台可用 <b>admin / admin1234</b> 登录。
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

<style scoped>
.login-form-item {
  margin-bottom: 16px;
}
.login-form-item :deep(.el-form-item__label) {
  font-size: 12px;
  font-weight: 500;
  color: var(--ink-500);
  line-height: 1.4;
  padding-bottom: 6px;
}
</style>