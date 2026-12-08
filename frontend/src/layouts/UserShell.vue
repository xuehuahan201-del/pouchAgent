<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import UiIcon from '../components/ui/UiIcon'

const route = useRoute()
const scrollEl = ref<HTMLElement | null>(null)

/** 底部 Tab（与原型 TABS 一致，中间为记账 FAB） */
const TABS = [
  { key: 'home', label: '首页', icon: 'home', to: '/home' },
  { key: 'bills', label: '账本', icon: 'book', to: '/bills' },
  { key: 'fab' },
  { key: 'diagnosis', label: '诊断', icon: 'chart', to: '/diagnosis' },
  { key: 'profile', label: '我的', icon: 'user', to: '/profile' }
]

const activeTab = computed(() => (route.meta.tab as string) || '')
const bare = computed(() => Boolean(route.meta.bare))

// 路由切换后回到顶部（原型为每页独立文件，天然置顶）
watch(
  () => route.fullPath,
  () => {
    if (scrollEl.value) scrollEl.value.scrollTop = 0
  }
)
</script>

<template>
  <div class="stage">
    <div class="frame">
      <!-- 状态栏（登录页无外壳） -->
      <div v-if="!bare" class="statusbar">
        <div class="sb-left">9:41</div>
        <div class="sb-right">
          <svg width="17" height="12" viewBox="0 0 17 12" fill="currentColor">
            <rect x="0" y="7.5" width="3" height="4.5" rx="1" /><rect x="4.5" y="5.2" width="3" height="6.8" rx="1" /><rect x="9" y="2.6" width="3" height="9.4" rx="1" /><rect x="13.5" y="0" width="3" height="12" rx="1" />
          </svg>
          <svg width="16" height="12" viewBox="0 0 16 12" fill="currentColor">
            <path d="M8 10.6a1.5 1.5 0 1 1 0 .1zM4.6 7.2a4.8 4.8 0 0 1 6.8 0l-1.2 1.2a3.1 3.1 0 0 0-4.4 0zM1.4 4a9.3 9.3 0 0 1 13.2 0l-1.2 1.2a7.6 7.6 0 0 0-10.8 0z" />
          </svg>
          <svg width="25" height="12" viewBox="0 0 25 12" fill="none">
            <rect x=".8" y=".8" width="20.4" height="10.4" rx="3.2" stroke="currentColor" stroke-opacity=".42" stroke-width="1.1" /><rect x="2.4" y="2.4" width="15" height="7.2" rx="1.9" fill="currentColor" /><path d="M22.6 4.2v3.6c1.2-.3 1.8-1 1.8-1.8s-.6-1.5-1.8-1.8z" fill="currentColor" fill-opacity=".42" />
          </svg>
        </div>
      </div>

      <div ref="scrollEl" class="frame-scroll">
        <router-view v-slot="{ Component }">
          <transition name="fade-slide" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </div>

      <!-- 底部 Tab + FAB -->
      <nav v-if="!bare" class="tabbar">
        <template v-for="t in TABS" :key="t.key">
          <div v-if="t.key === 'fab'" class="fab-slot">
            <router-link class="fab" to="/entry" aria-label="记一笔">
              <UiIcon name="plus" :size="25" />
            </router-link>
          </div>
          <router-link v-else class="tab" :class="{ active: activeTab === t.key }" :to="t.to!">
            <UiIcon :name="t.icon!" :size="22" />
            <span>{{ t.label }}</span>
          </router-link>
        </template>
      </nav>
    </div>
  </div>
</template>