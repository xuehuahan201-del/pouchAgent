<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { useRoute } from 'vue-router'
import '@vant/touch-emulator'
import UiIcon from '../components/ui/UiIcon'
import '../styles/vant-theme.css'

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
const showTabbar = computed(() => Boolean(activeTab.value) && !route.meta.bare)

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
    <div class="frame" :class="{ 'no-tabbar': !showTabbar }">
      <div ref="scrollEl" class="frame-scroll">
        <router-view v-slot="{ Component }">
          <transition name="fade-slide" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </div>

      <!-- 底部 Tab + FAB（仅主 Tab 页展示） -->
      <nav v-if="showTabbar" class="tabbar">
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