<script setup lang="ts">
import { computed, ref } from 'vue'
import UiIcon from '../../components/ui/UiIcon'
import { toolLogs, tools } from '../../mock'

const STATUS: Record<string, { cls: string; text: string }> = {
  ok: { cls: 'ok', text: '成功' },
  err: { cls: 'err', text: '失败' },
  warn: { cls: 'warn', text: '重试' },
  pending: { cls: 'info', text: '待确认' }
}

const keyword = ref('')
const selected = ref(toolLogs[1])

const rows = computed(() =>
  toolLogs.filter((l) =>
    keyword.value ? l.runId.includes(keyword.value) || l.target.includes(keyword.value) || l.tool.includes(keyword.value) : true
  )
)

const stats = computed(() => {
  const sorted = [...tools].filter((t) => t.todayCalls > 0).sort((a, b) => b.todayCalls - a.todayCalls)
  const max = sorted[0]?.todayCalls ?? 1
  return sorted.map((t) => ({ name: t.name, calls: t.todayCalls, ratio: t.todayCalls / max }))
})

const argSample = `{
  "month": "2026-10",
  "category_name": "餐饮",
  "include_children": true,
  "page": 1,
  "size": 20
}`

const resultSample = `{
  "total": 42,
  "sum": 158600,
  "items": [
    { "id": 8812, "merchant": "美团外卖",
      "amount": 4600, "time": "2026-10-19 12:31",
      "category": "餐饮/外卖", "source": "AI" },
    { "id": 8804, "merchant": "海底捞",
      "amount": 10950, "time": "2026-10-23 12:30",
      "category": "餐饮/正餐", "source": "AI" }
    … 18 more
  ]
}`
</script>

<template>
  <div>
    <div class="dtoolbar">
      <div class="dinput" style="width: 200px">
        <UiIcon name="search" :size="14" />
        <input v-model="keyword" placeholder="run_id / 用户 / 工具" style="border: 0; outline: none; background: transparent; font-size: 12px; width: 100%" />
      </div>
      <span class="dinput"><UiIcon name="calendar" :size="14" />近 24 小时</span>
      <span class="dinput">工具：全部 <UiIcon name="chevronRight" :size="12" style="transform: rotate(90deg)" /></span>
      <span class="dinput">状态：全部 <UiIcon name="chevronRight" :size="12" style="transform: rotate(90deg)" /></span>
      <span class="grow" />
      <span class="dbtn"><UiIcon name="download" :size="13" />导出 CSV</span>
    </div>

    <div class="dgrid dgrid-2w">
      <div class="dcard" style="padding: 0; overflow: hidden">
        <table class="dtable">
          <thead>
            <tr>
              <th style="width: 140px">时间</th>
              <th>run_id / 目标</th>
              <th>工具</th>
              <th style="width: 68px">耗时</th>
              <th style="width: 78px">状态</th>
              <th style="width: 56px">入参</th>
            </tr>
          </thead>
          <tbody>
            <tr
              v-for="(l, i) in rows"
              :key="l.time"
              :style="l.status === 'err' ? { background: '#FFF6F4' } : i === 0 ? { background: '#FFFDF9' } : {}"
              style="cursor: pointer"
              @click="selected = l"
            >
              <td class="num tiny">{{ l.time }}</td>
              <td>
                <div class="mono tiny" style="font-weight: 600">{{ l.runId }}</div>
                <div class="tiny" style="color: var(--ink-400)">{{ l.target }}</div>
              </td>
              <td><span class="mono tiny">{{ l.tool }}</span></td>
              <td class="num">{{ l.cost }}</td>
              <td><span class="dtag" :class="STATUS[l.status].cls">{{ l.note ?? STATUS[l.status].text }}</span></td>
              <td>
                <UiIcon name="chevronRight" :size="13" style="color: var(--ink-300)" />
              </td>
            </tr>
          </tbody>
        </table>
        <div style="padding: 12px 16px">
          <div class="dpager">
            共 2,104 条 · 近 24 小时 <span><UiIcon name="chevronLeft" :size="11" /></span><b>1</b><span>2</span
            ><span>…</span><span>43</span><span><UiIcon name="chevronRight" :size="11" /></span>
          </div>
        </div>
      </div>

      <div class="dcard">
        <div class="hstack" style="margin-bottom: 8px">
          <span class="dtag info mono">run {{ selected.runId }}</span>
          <span class="dtag" :class="STATUS[selected.status].cls">{{ selected.note ?? STATUS[selected.status].text }}</span>
          <span class="grow" />
          <span class="tiny">step 2 / 8</span>
        </div>
        <h3 style="margin: 0; font-size: 13px; font-weight: 650">{{ selected.tool }}</h3>
        <div class="tiny mono" style="margin-top: 2px">2026-10-24 {{ selected.time }} · {{ selected.cost }}</div>

        <div class="divider" />
        <div class="tiny" style="margin-bottom: 6px; font-weight: 600">入参</div>
        <div class="code-block">{{ argSample }}</div>

        <div class="tiny" style="margin: 10px 0 6px; font-weight: 600">出参（截断）</div>
        <div class="code-block">{{ resultSample }}</div>

        <div class="hstack" style="margin-top: 12px; flex-wrap: wrap">
          <span class="dtag mute">SQL 2 条</span>
          <span class="dtag mute">rows 42</span>
          <span class="dtag mute">trace {{ selected.runId }}-05</span>
        </div>

        <div class="hstack" style="margin-top: 14px">
          <span class="dbtn" style="flex: 1; justify-content: center">看上一步</span>
          <span class="dbtn" style="flex: 1; justify-content: center">看下一步</span>
        </div>

        <div class="divider" />
        <div class="tiny" style="line-height: 1.6; color: var(--ink-400)">
          入参/出参默认保留 30 天；含用户可识别信息，导出受权限控制。
        </div>
      </div>
    </div>

    <div class="dcard" style="margin-top: 14px">
      <div class="dcard-hd"><h3>按工具统计</h3><span class="more">近 24 小时</span></div>
      <div class="dgrid dgrid-10 dgrid-6">
        <div v-for="s in stats" :key="s.name">
          <div class="tiny">{{ s.name }}</div>
          <div class="num" style="font-size: 16px; font-weight: 700; margin-top: 3px">{{ s.calls }}</div>
          <div class="bar thin" style="margin-top: 6px"><i :style="{ width: `${s.ratio * 100}%` }" /></div>
        </div>
        <div>
          <div class="tiny">写工具（2 个）</div>
          <div class="num" style="font-size: 16px; font-weight: 700; margin-top: 3px">60</div>
          <div class="bar thin" style="margin-top: 6px"><i style="width: 7%" /></div>
        </div>
      </div>
    </div>
  </div>
</template>