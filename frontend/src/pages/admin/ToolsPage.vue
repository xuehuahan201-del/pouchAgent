<script setup lang="ts">
import { computed, ref } from 'vue'
import UiIcon from '../../components/ui/UiIcon'
import { tools } from '../../mock'

const keyword = ref('')
const kind = ref<'all' | 'read' | 'write'>('all')

const readTools = computed(() => tools.filter((t) => t.kind === 'read'))
const writeTools = computed(() => tools.filter((t) => t.kind === 'write'))

const enabled = ref<Record<string, boolean>>(
  Object.fromEntries(tools.map((t) => [t.name, t.enabled]))
)

const filteredRead = computed(() =>
  readTools.value.filter((t) => (keyword.value ? t.name.includes(keyword.value) || t.desc.includes(keyword.value) : true))
)

const metrics = [
  { k: '注册工具', v: '9', d: '读 7 · 写 2' },
  { k: '今日调用', v: '2,104', d: '成功率 99.6%' },
  { k: '平均耗时', v: '42ms', d: '纯 SQL 工具 < 20ms' },
  { k: '写操作确认率', v: '78%', d: '22% 用户取消' }
]

const specs = [
  { tag: '命名', text: 'snake_case 动词_对象；读以 query / get / aggregate / search 开头，写以动词本身开头。' },
  { tag: '入参', text: 'Pydantic 模型声明，禁止裸 dict；分页强制 size ≤ 50。' },
  { tag: '出参', text: '只返回结构化 JSON，不回原始行集；金额统一以分返回，前端再格式化。' },
  { tag: '埋点', text: '每次调用必落 tool_call_log：run_id / 入参 / 出参 / 耗时 / 成败。' }
]

const writeStats: Record<string, { confirm: string; cancel?: string; note: string }> = {
  adopt_suggestion: { confirm: '33', cancel: '9', note: '打 #AI 溯源' },
  save_feedback: { confirm: '16', note: '成功率 100%' }
}
</script>

<template>
  <div>
    <div class="metric-grid">
      <div v-for="m in metrics" :key="m.k" class="metric">
        <div class="k">{{ m.k }}</div>
        <div class="v num">{{ m.v }}</div>
        <div class="d">{{ m.d }}</div>
      </div>
    </div>

    <div class="dcard" style="margin-top: 14px">
      <div class="dtoolbar" style="margin-bottom: 0">
        <div class="dinput" style="width: 180px">
          <UiIcon name="search" :size="14" />
          <input v-model="keyword" placeholder="工具名 / 描述" style="border: 0; outline: none; background: transparent; font-size: 12px; width: 100%" />
        </div>
        <span class="dinput" style="cursor: pointer" @click="kind = kind === 'all' ? 'read' : kind === 'read' ? 'write' : 'all'">
          类型：{{ kind === 'all' ? '全部' : kind === 'read' ? '读' : '写' }}
          <UiIcon name="chevronRight" :size="12" style="transform: rotate(90deg)" />
        </span>
        <span class="dinput">状态：启用 <UiIcon name="chevronRight" :size="12" style="transform: rotate(90deg)" /></span>
        <span class="grow" />
        <span class="dbtn"><UiIcon name="refresh" :size="13" />校验注册表</span>
        <span class="dbtn acc"><UiIcon name="plus" :size="13" />注册工具</span>
      </div>
    </div>

    <div v-if="kind !== 'write'" class="dgrid dgrid-12 dgrid-3" style="margin-top: 14px">
      <div v-for="t in filteredRead" :key="t.name" class="dcard">
        <div class="hstack" style="margin-bottom: 10px">
          <span class="dtag" :class="t.enabled ? 'ok' : 'warn'">读</span>
          <span class="mono" style="font-size: 12px; font-weight: 600">{{ t.name }}</span>
          <span class="grow" />
          <span class="switch" :class="{ on: enabled[t.name] }" style="width: 34px; height: 20px" @click="enabled[t.name] = !enabled[t.name]" />
        </div>
        <p class="tiny" style="margin: 0; line-height: 1.65; color: var(--ink-500)">{{ t.desc }}</p>
        <div class="divider" />
        <div class="hstack">
          <template v-if="t.enabled">
            <span class="dtag mute">今日 {{ t.todayCalls }}</span>
            <span class="dtag mute">{{ t.avgCost }}</span>
            <span class="grow" />
            <span class="tiny">成功率 {{ t.successRate }}</span>
          </template>
          <template v-else>
            <span class="dtag warn">已停用</span>
            <span class="grow" />
            <span class="tiny">被 aggregate 替代</span>
          </template>
        </div>
      </div>
    </div>

    <div v-if="kind !== 'read'" class="dgrid dgrid-12 dgrid-2" style="margin-top: 12px">
      <div v-for="t in writeTools" :key="t.name" class="dcard" style="border: 1px solid #F7DDB4; background: #FFFDF9">
        <div class="hstack" style="margin-bottom: 10px">
          <span class="dtag err">写</span>
          <span class="mono" style="font-size: 12px; font-weight: 600">{{ t.name }}</span>
          <span class="grow" />
          <span class="dtag warn">需用户确认</span>
        </div>
        <p class="tiny" style="margin: 0; line-height: 1.65; color: var(--ink-500)">{{ t.desc }}</p>
        <div class="divider" />
        <div class="hstack">
          <span class="dtag mute">今日 {{ t.todayCalls }}</span>
          <span class="dtag ok">确认 {{ writeStats[t.name]?.confirm ?? '—' }}</span>
          <span v-if="writeStats[t.name]?.cancel" class="dtag mute">取消 {{ writeStats[t.name].cancel }}</span>
          <span class="grow" />
          <span class="tiny">{{ writeStats[t.name]?.note }}</span>
        </div>
      </div>
    </div>

    <div class="dcard" style="margin-top: 14px">
      <div class="dcard-hd"><h3>工具注册规范</h3><span class="more">实现约定</span></div>
      <div class="dgrid dgrid-4">
        <div v-for="s in specs" :key="s.tag">
          <div class="dtag info">{{ s.tag }}</div>
          <p class="tiny" style="margin: 6px 0 0; line-height: 1.65">{{ s.text }}</p>
        </div>
      </div>
    </div>
  </div>
</template>