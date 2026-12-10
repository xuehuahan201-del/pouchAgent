<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import zhCn from 'element-plus/es/locale/lang/zh-cn'
import UiIcon from '../components/ui/UiIcon'
import '../styles/element-theme.css'

const route = useRoute()
const bodyEl = ref<HTMLElement | null>(null)
const active = computed(() => (route.meta.active as string) || '')
const title = computed(() => (route.meta.title as string) || '')

watch(
  () => route.fullPath,
  () => {
    if (bodyEl.value) bodyEl.value.scrollTop = 0
  }
)

const NAV = [
  { grp: '总览', items: [{ key: 'dashboard', label: '数据概览', icon: 'grid', to: '/admin/dashboard' }] },
  {
    grp: '基础数据',
    items: [
      { key: 'users', label: '用户管理', icon: 'users', to: '/admin/users' },
      { key: 'categories', label: '分类体系', icon: 'tags', to: '/admin/categories' },
      { key: 'merchants', label: '商户库', icon: 'store', to: '/admin/merchants' },
      { key: 'params', label: '系统参数', icon: 'sliders', to: '/admin/params' }
    ]
  },
  {
    grp: 'AI 配置',
    items: [
      { key: 'models', label: '模型配置', icon: 'cpu', to: '/admin/models' },
      { key: 'prompts', label: 'Prompt 模板', icon: 'fileText', to: '/admin/prompts' },
      { key: 'rules', label: '分类规则', icon: 'route', to: '/admin/rules' },
      { key: 'clstest', label: '分类测试', icon: 'flask', to: '/admin/rules-test' }
    ]
  },
  {
    grp: '运行观测',
    items: [
      { key: 'tools', label: '工具中心', icon: 'wrench', to: '/admin/tools' },
      { key: 'tool-logs', label: '工具调用日志', icon: 'list', to: '/admin/tool-logs' },
      { key: 'ai-logs', label: 'AI 调用观测', icon: 'activity', to: '/admin/ai-logs' }
    ]
  }
]
</script>

<template>
  <el-config-provider :locale="zhCn">
    <div class="admin-stage">
    <div class="admin-frame">
      <aside class="admin-side">
        <div class="brand">
          <div class="avatar" style="width:34px;height:34px;border-radius:11px;font-size:13px">钱</div>
          <div>
            <b>钱袋子 Agent</b>
            <div class="sub">管理后台</div>
          </div>
        </div>

        <div class="grp">运营</div>
        <router-link to="/home" style="color:#8A94A8"><UiIcon name="chevronLeft" :size="15" />返回用户端</router-link>

        <template v-for="g in NAV" :key="g.grp">
          <div class="grp">{{ g.grp }}</div>
          <router-link v-for="it in g.items" :key="it.key" :class="{ on: active === it.key }" :to="it.to">
            <UiIcon :name="it.icon" :size="17" />{{ it.label }}
          </router-link>
        </template>

        <div style="flex:1" />
        <router-link to="/login" style="color:#8A94A8"><UiIcon name="logout" :size="17" />退出登录</router-link>
      </aside>

      <div class="admin-main">
        <header class="admin-top">
          <h1>{{ title }}</h1>
          <span class="chip outline">{{ title }}视图 · 演示数据</span>
          <div class="grow" />
          <div class="hstack" style="gap:10px">
            <div class="input search-box">
              <UiIcon name="search" :size="15" /><span class="ph" style="font-size:12px">搜索用户 / 流水 / 日志</span>
            </div>
            <div class="icon-btn" style="background:#F7F8FA"><UiIcon name="bell" :size="17" /></div>
            <div class="avatar sm">管</div>
          </div>
        </header>

        <div ref="bodyEl" class="admin-body">
          <router-view v-slot="{ Component }">
            <transition name="fade-slide" mode="out-in">
              <component :is="Component" />
            </transition>
          </router-view>
        </div>
      </div>
    </div>
  </div>
  </el-config-provider>
</template>