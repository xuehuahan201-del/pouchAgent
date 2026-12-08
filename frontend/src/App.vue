<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import UserShell from './layouts/UserShell.vue'
import AdminShell from './layouts/AdminShell.vue'

const route = useRoute()
const isAdmin = computed(() => route.path.startsWith('/admin'))
</script>

<template>
  <AdminShell v-if="isAdmin" />
  <UserShell v-else />
</template>