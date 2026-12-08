<script setup lang="ts">
import { computed, ref } from 'vue'
import UiIcon from '../../components/ui/UiIcon'
import { rules } from '../../mock'

const keyword = ref('')
const onlyEnabled = ref(false)

const ACTION_STYLE: Record<string, string> = {
  '餐饮 / 外卖': 'background: var(--brand-soft); color: var(--brand-ink)',
  '交通 / 打车': 'background: var(--blue-soft); color: #2B53C6',
  '日用 / 采购': 'background: var(--income-soft); color: #07745A',
  '交通 / 地铁公交': 'background: var(--blue-soft); color: #2B53C6',
  '居住 / 房租': 'background: #F2F4F7; color: #6B7280'
}

/** 条件串「merchant contains 美团|饿了么」拆成 field / op / value 三段渲染 */
function parseCondition(c: string) {
  const m = c.match(/^(\S+)\s+(\S+)\s+(.*)$/)
  if (!m) return { field: c, op: '', value: '' }
  return { field: m[1], op: m[2], value: m[3] }
}

const rows = computed(() =>
  rules
    .filter((r) => (keyword.value ? r.name.includes(keyword.value) || r.conditions.some((c) => c.includes(keyword.value)) : true))
    .filter((r) => (onlyEnabled.value ? r.enabled : true))
)

const selected = ref(rules[0])

const conditions = computed(() => [
  { field: 'merchant', op: 'contains', value: '美团|饿了么' },
  { field: 'amount', op: 'between', value: '5 ~ 500' }
])

const engine = [
  { cls: 'ok', icon: 'route', t: 'L1 规则引擎', s: '按 priority 升序；strict=AND 全满足；命中即短路', pct: '61%' },
  { cls: '', icon: 'chart', t: 'L2 统计预测', s: '时间衰减频次，取该商户历史最高分类', pct: '26%' },
  { cls: '', icon: 'sparkles', t: 'L3 LLM 兜底', s: '返回分类名，白名单校验后落库', pct: '9%' },
  { cls: 'err', icon: 'alert', t: '转人工待确认', s: '进入待确认列表，不计入预算', pct: '4%' }
]
</script>

<template>
  <div>
    <div class="dtoolbar">
      <div class="dinput" style="width: 190px">
        <UiIcon name="search" :size="14" />
        <input v-model="keyword" placeholder="规则名 / 关键词" style="border: 0; outline: none; background: transparent; font-size: 12px; width: 100%" />
      </div>
      <span class="dinput">目标分类：全部 <UiIcon name="chevronRight" :size="12" style="transform: rotate(90deg)" /></span>
      <span class="dinput" style="cursor: pointer" @click="onlyEnabled = !onlyEnabled">
        状态：{{ onlyEnabled ? '仅启用' : '全部' }}
        <UiIcon name="chevronRight" :size="12" style="transform: rotate(90deg)" />
      </span>
      <span class="grow" />
      <span class="dbtn"><UiIcon name="refresh" :size="13" />重跑历史</span>
      <span class="dbtn acc"><UiIcon name="plus" :size="13" />新建规则</span>
    </div>

    <div class="dcard" style="padding: 0; overflow: hidden">
      <table class="dtable">
        <thead>
          <tr>
            <th style="width: 56px">优先级</th>
            <th style="width: 180px">规则名</th>
            <th>条件（全部满足）</th>
            <th style="width: 140px">动作</th>
            <th style="width: 76px">命中</th>
            <th style="width: 84px">状态</th>
            <th style="width: 70px">操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="r in rows" :key="r.id">
            <td><span class="dtag mono" :class="r.enabled ? 'info' : 'mute'">{{ r.priority }}</span></td>
            <td style="font-weight: 600">{{ r.name }}</td>
            <td>
              <template v-for="(c, i) in r.conditions" :key="c">
                <span v-if="i" class="tiny" style="margin: 0 6px">且</span>
                <span class="dtag mute mono">{{ parseCondition(c).field }}</span>
                {{ parseCondition(c).op }}
                <span class="dtag mute mono">{{ parseCondition(c).value }}</span>
              </template>
            </td>
            <td><span class="dtag" :style="ACTION_STYLE[r.action] ?? 'background:#F2F4F7;color:#6B7280'">{{ r.action }}</span></td>
            <td class="num">{{ r.hits.toLocaleString('zh-CN') }}</td>
            <td><span class="dtag" :class="r.enabled ? 'ok' : 'mute'">{{ r.enabled ? '启用' : '停用' }}</span></td>
            <td>
              <span style="color: var(--blue); font-size: 11.5px; cursor: pointer" @click="selected = r">编辑</span>
            </td>
          </tr>
          <tr v-if="!rows.length">
            <td colspan="7" class="empty">没有匹配的规则</td>
          </tr>
        </tbody>
      </table>
      <div style="padding: 12px 16px">
        <div class="dpager">
          共 24 条规则 · 命中覆盖 61% 流水 <span><UiIcon name="chevronLeft" :size="11" /></span><b>1</b
          ><span>2</span><span><UiIcon name="chevronRight" :size="11" /></span>
        </div>
      </div>
    </div>

    <div class="dgrid dgrid-2w" style="margin-top: 14px">
      <div class="dcard">
        <div class="dcard-hd">
          <h3>编辑规则 · {{ selected?.name }}</h3>
          <span class="grow" />
          <span class="dtag warn">strict：需全部条件满足</span>
        </div>

        <div v-for="(c, i) in conditions" :key="i">
          <div class="dgrid dgrid-10 dgrid-3">
            <div>
              <div class="tiny" style="margin-bottom: 6px">字段</div>
              <div class="dinput" style="width: 100%; color: var(--ink-900)">{{ c.field }}</div>
            </div>
            <div>
              <div class="tiny" style="margin-bottom: 6px">操作符</div>
              <div class="dinput" style="width: 100%; color: var(--ink-900)">{{ c.op }}</div>
            </div>
            <div>
              <div class="tiny" style="margin-bottom: 6px">值</div>
              <div class="dinput mono" style="width: 100%; color: var(--ink-900)">{{ c.value }}</div>
            </div>
          </div>
          <div v-if="i < conditions.length - 1" class="hstack" style="margin: 10px 0">
            <span class="dtag mute">AND</span>
            <span class="grow" />
            <span class="dbtn" style="height: 26px; font-size: 11px"><UiIcon name="plus" :size="12" />新增条件</span>
          </div>
        </div>

        <div class="divider" />

        <div class="dgrid dgrid-10 dgrid-3">
          <div>
            <div class="tiny" style="margin-bottom: 6px">目标分类</div>
            <div class="dinput" style="width: 100%; color: var(--ink-900)">{{ selected?.action }}</div>
          </div>
          <div>
            <div class="tiny" style="margin-bottom: 6px">优先级</div>
            <div class="dinput" style="width: 100%; color: var(--ink-900)">{{ selected?.priority }}</div>
          </div>
          <div>
            <div class="tiny" style="margin-bottom: 6px">命中后短路</div>
            <div class="dinput" style="width: 100%; color: var(--ink-700)">
              是<span class="grow" /><UiIcon name="chevronRight" :size="12" style="transform: rotate(90deg)" />
            </div>
          </div>
        </div>

        <div class="hstack" style="margin-top: 14px">
          <span class="dbtn acc"><UiIcon name="check" :size="13" />保存规则</span>
          <span class="dbtn"><UiIcon name="flask" :size="13" />用 20 笔历史流水试跑</span>
          <span class="grow" />
          <span class="tiny">保存后仅影响新流水</span>
        </div>
      </div>

      <div class="dcard">
        <div class="dcard-hd"><h3>引擎执行顺序</h3></div>
        <div class="timeline">
          <div v-for="e in engine" :key="e.t" class="tl-item">
            <span class="tl-dot" :class="e.cls"><UiIcon :name="e.icon" :size="13" /></span>
            <div class="tl-body">
              <div class="t">{{ e.t }}</div>
              <div class="s">{{ e.s }}</div>
            </div>
            <span class="tl-meta">{{ e.pct }}</span>
          </div>
        </div>
        <div class="divider" />
        <router-link class="dbtn" to="/admin/rules-test" style="width: 100%; justify-content: center">
          <UiIcon name="flask" :size="14" />打开分类测试台
        </router-link>
      </div>
    </div>
  </div>
</template>