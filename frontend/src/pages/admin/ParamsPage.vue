<script setup lang="ts">
import { reactive } from 'vue'
import UiIcon from '../../components/ui/UiIcon'

const state = reactive({
  threeLayer: true,
  toManual: true,
  l2Window: 90,
  l2Confidence: 0.6,
  tagAi: true,
  carryover: true,
  alertThreshold: 90,
  pushOverspend: true,
  autoRead: false,
  dailyCalls: 300,
  maxTextLen: 500,
  imageLongEdge: 1536,
  imageMaxMb: 8,
  parseRetry: 1,
  embedBatch: 10,
  maxSteps: 12,
  diagnoseTimeout: 90,
  memoryTopK: 5,
  logRetention: 90,
  logFullPrompt: true,
  writeNeedsConfirm: true
})

interface Row {
  key: keyof typeof state
  t: string
  s: string
  type: 'switch' | 'number'
  unit?: string
}

const groups: { title: string; more: string; rows: Row[] }[] = [
  {
    title: '记账与分类',
    more: '即时生效',
    rows: [
      { key: 'threeLayer', t: '开启分类三层兜底', s: 'L1 规则 → L2 统计 → L3 LLM', type: 'switch' },
      { key: 'toManual', t: '允许分类转人工', s: '三层全未命中时进入待确认列表', type: 'switch' },
      { key: 'l2Window', t: 'L2 统计窗口', s: '时间衰减半衰期', type: 'number', unit: '天' },
      { key: 'l2Confidence', t: 'L2 置信阈值', s: '低于此值交给 L3', type: 'number' },
      { key: 'tagAi', t: 'AI 记账打溯源标记', s: '流水标注 #AI', type: 'switch' }
    ]
  },
  {
    title: '预算与预警',
    more: '即时生效',
    rows: [
      { key: 'carryover', t: '预算结余结转', s: '上月 leftover 转入下月', type: 'switch' },
      { key: 'alertThreshold', t: '接近上限提醒阈值', s: '使用率达到该值时提醒', type: 'number', unit: '%' },
      { key: 'pushOverspend', t: '超支即时推送', s: 'leftover 转负即生成预警', type: 'switch' },
      { key: 'autoRead', t: '预警自动已读', s: '进入预算页 7 天后自动已读', type: 'switch' }
    ]
  },
  {
    title: 'AI 调用限制',
    more: '',
    rows: [
      { key: 'dailyCalls', t: '单用户日调用上限', s: '超出后返回友好提示', type: 'number', unit: '次' },
      { key: 'maxTextLen', t: '一句话记账最大长度', s: '字符数', type: 'number', unit: '字' },
      { key: 'imageLongEdge', t: '截图压缩长边', s: '超过则等比缩放', type: 'number', unit: 'px' },
      { key: 'imageMaxMb', t: '截图单张上限', s: '超出直接拒绝', type: 'number', unit: 'MB' },
      { key: 'parseRetry', t: '解析失败自动重试', s: 'Pydantic 校验失败重试次数', type: 'number', unit: '次' },
      { key: 'embedBatch', t: 'Embedding 单批上限', s: 'text-embedding-v4 限制', type: 'number', unit: '条' }
    ]
  },
  {
    title: 'Agent 与观测',
    more: '',
    rows: [
      { key: 'maxSteps', t: '诊断 Agent 最大步数', s: '超过则强制生成结论', type: 'number', unit: '步' },
      { key: 'diagnoseTimeout', t: '单次诊断超时', s: '超时标记失败并落库', type: 'number', unit: 's' },
      { key: 'memoryTopK', t: '记忆召回 Top-K', s: '问答与诊断共用', type: 'number', unit: '条' },
      { key: 'logRetention', t: '工具日志留存', s: '过期自动清理', type: 'number', unit: '天' },
      { key: 'logFullPrompt', t: '记录完整 Prompt', s: '关闭后只记摘要，省存储', type: 'switch' },
      { key: 'writeNeedsConfirm', t: '写工具需用户确认', s: '采纳建议 / 保存反馈', type: 'switch' }
    ]
  }
]

function setBool(k: keyof typeof state, val: boolean) {
  if (typeof state[k] === 'boolean') (state[k] as boolean) = val
}
</script>

<template>
  <div>
    <div class="dgrid dgrid-2">
      <div v-for="g in groups.slice(0, 2)" :key="g.title" class="dcard">
        <div class="dcard-hd"><h3>{{ g.title }}</h3><span class="more">{{ g.more }}</span></div>
        <div v-for="r in g.rows" :key="r.key" class="set-row">
          <div class="grow"><div class="t">{{ r.t }}</div><div class="s">{{ r.s }}</div></div>
          <el-switch
            v-if="r.type === 'switch'"
            :model-value="Boolean(state[r.key])"
            size="small"
            :aria-label="r.t"
            @update:model-value="setBool(r.key, Boolean($event))"
          />
          <div v-else class="dinput" style="width: 74px; justify-content: center; color: var(--ink-900)">
            {{ state[r.key] }}{{ r.unit ? ` ${r.unit}` : '' }}
          </div>
        </div>
      </div>
    </div>

    <div class="dgrid dgrid-2" style="margin-top: 14px">
      <div v-for="g in groups.slice(2)" :key="g.title" class="dcard">
        <div class="dcard-hd"><h3>{{ g.title }}</h3></div>
        <div v-for="r in g.rows" :key="r.key" class="set-row">
          <div class="grow"><div class="t">{{ r.t }}</div><div class="s">{{ r.s }}</div></div>
          <el-switch
            v-if="r.type === 'switch'"
            :model-value="Boolean(state[r.key])"
            size="small"
            :aria-label="r.t"
            @update:model-value="setBool(r.key, Boolean($event))"
          />
          <div v-else class="dinput" style="width: 74px; justify-content: center; color: var(--ink-900)">
            {{ state[r.key] }}{{ r.unit ? ` ${r.unit}` : '' }}
          </div>
        </div>
      </div>
    </div>

    <div class="dcard" style="margin-top: 14px; display: flex; align-items: center">
      <span class="tiny grow">
        参数变更会记为审计日志；最近一次变更：晓雨 · 10-22 16:20 · 记忆召回 Top-K 3 → 5
      </span>
      <el-button size="small">重置默认</el-button>
      <el-button type="primary" size="small" style="margin-left: 0">
        <UiIcon name="check" :size="14" />
        <span>保存变更</span>
      </el-button>
    </div>
  </div>
</template>