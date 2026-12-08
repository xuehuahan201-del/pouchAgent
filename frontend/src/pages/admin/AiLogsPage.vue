<script setup lang="ts">
import UiIcon from '../../components/ui/UiIcon'
import DualAxisChart from '../../components/charts/DualAxisChart.vue'
import { aiLogs, aiTrend, sceneSplit } from '../../mock'

const days = Array.from({ length: 14 }, (_, i) => String(i + 11))

/** 调用量按 aiTrend 的占比换算成绝对量（基准 5,731 次/日峰值） */
const callSeries = aiTrend.map((v) => Math.round((v / 100) * 5731))
/** Token 量与调用量同形但带轻微相位差，用来体现双轴差异 */
const tokenSeries = aiTrend.map((v, i) => Number((((v / 100) * 1.05 + (i % 3) * 0.02) * 620).toFixed(1)))

const STATUS: Record<string, { cls: string; text: string }> = {
  ok: { cls: 'ok', text: '成功' },
  warn: { cls: 'warn', text: '重试成功' },
  err: { cls: 'err', text: '超时' }
}

const metrics = [
  { k: '调用总量（7 天）', v: '38,412', d: '+6.2% 环比', dColor: 'var(--income)' },
  { k: '总 Token', v: '6.94M', d: '输入 4.81M / 输出 2.13M' },
  { k: '平均延迟', v: '1.84s', d: 'P95 4.62s · P99 7.10s' },
  { k: '失败率', v: '0.42%', d: '超时 74% · 限流 18% · 解析 8%' }
]

const modelTable = [
  { model: 'qwen-plus', calls: '26,884', tokens: '4.12M' },
  { model: 'qwen-vl-max', calls: '8,450', tokens: '2.38M' },
  { model: 'text-embedding-v4', calls: '3,078', tokens: '0.44M' }
]

const cost = [
  { model: 'qwen-plus', input: '2.86M', output: '1.26M', fee: '¥3.92' },
  { model: 'qwen-vl-max', input: '1.62M', output: '0.76M', fee: '¥9.34' },
  { model: 'text-embedding-v4', input: '0.33M', output: '—', fee: '¥0.13' },
  { model: '合计（7 天）', input: '4.81M', output: '2.02M', fee: '¥13.39', total: true }
]

const anomalies = [
  { name: '超时', value: 119, ratio: 0.74, color: 'linear-gradient(90deg,#F2634A,#E8506E)' },
  { name: '限流', value: 29, ratio: 0.18, color: 'linear-gradient(90deg,#F7AE4C,#EE7A2F)' },
  { name: '解析失败', value: 13, ratio: 0.08, color: '#C3C9D2' }
]
</script>

<template>
  <div>
    <div class="dtoolbar">
      <span class="dinput"><UiIcon name="calendar" :size="14" />近 7 天</span>
      <span class="dinput">场景：全部 <UiIcon name="chevronRight" :size="12" style="transform: rotate(90deg)" /></span>
      <span class="dinput">模型：全部 <UiIcon name="chevronRight" :size="12" style="transform: rotate(90deg)" /></span>
      <span class="dinput">状态：全部 <UiIcon name="chevronRight" :size="12" style="transform: rotate(90deg)" /></span>
      <span class="grow" />
      <span class="dbtn"><UiIcon name="download" :size="13" />导出</span>
    </div>

    <div class="metric-grid">
      <div v-for="m in metrics" :key="m.k" class="metric">
        <div class="k">{{ m.k }}</div>
        <div class="v num">{{ m.v }}</div>
        <div class="d">
          <span v-if="m.dColor" :style="{ color: m.dColor }">+6.2%</span>
          {{ m.dColor ? '环比' : m.d }}
        </div>
      </div>
    </div>

    <div class="dgrid dgrid-2w" style="margin-top: 14px">
      <div class="dcard">
        <div class="dcard-hd">
          <h3>调用量 × Token 双轴趋势</h3>
          <span class="more">近 14 天 <UiIcon name="chevronRight" :size="12" /></span>
        </div>
        <DualAxisChart :labels="days" :calls="callSeries" :tokens="tokenSeries" :height="178" />
        <div class="tiny" style="margin-top: 4px; text-align: right">柱 = 调用量 · 折线 = Token（M）</div>
      </div>

      <div class="dcard">
        <div class="dcard-hd"><h3>按场景拆分</h3></div>
        <div class="decomp">
          <div v-for="s in sceneSplit" :key="s.name" class="dc">
            <span class="nm" style="width: 66px">{{ s.name }}</span>
            <span class="track"><i :style="{ width: `${s.ratio * 100}%`, background: s.color }" /></span>
            <span class="pv">{{ s.value.toLocaleString('zh-CN') }}</span>
          </div>
        </div>
        <div class="divider" />
        <table class="dtable">
          <thead><tr><th>模型</th><th class="num">调用</th><th class="num">Tokens</th></tr></thead>
          <tbody>
            <tr v-for="m in modelTable" :key="m.model">
              <td class="mono">{{ m.model }}</td>
              <td class="num">{{ m.calls }}</td>
              <td class="num">{{ m.tokens }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="dcard" style="margin-top: 14px; padding: 0; overflow: hidden">
      <div style="padding: 13px 18px; border-bottom: 1px solid var(--line)" class="hstack">
        <h3 style="margin: 0; font-size: 13px; font-weight: 650">调用明细</h3>
        <span class="dtag mute">38,412 条</span>
        <span class="grow" />
        <span class="tiny">只展示含异常的会话 + 抽样</span>
      </div>
      <table class="dtable">
        <thead>
          <tr>
            <th style="width: 120px">时间</th>
            <th style="width: 80px">用户</th>
            <th>场景</th>
            <th>模型</th>
            <th class="num">In</th>
            <th class="num">Out</th>
            <th class="num">耗时</th>
            <th style="width: 86px">状态</th>
            <th style="width: 80px">Prompt</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="l in aiLogs" :key="l.time" :style="l.status !== 'ok' ? { background: '#FFF6F4' } : {}">
            <td class="num tiny">{{ l.time }}</td>
            <td>{{ l.user }}</td>
            <td>{{ l.scene }}</td>
            <td class="mono tiny">{{ l.model }}</td>
            <td class="num">{{ l.tokensIn.toLocaleString('zh-CN') }}</td>
            <td class="num">{{ l.tokensOut === null ? '—' : l.tokensOut.toLocaleString('zh-CN') }}</td>
            <td class="num">{{ l.latency }}</td>
            <td>
              <span class="dtag" :class="STATUS[l.status].cls">
                {{ l.status === 'warn' ? '重试成功' : l.status === 'err' ? '超时' : '成功' }}
              </span>
            </td>
            <td>
              <router-link to="/admin/prompts" style="color: var(--blue); font-size: 11px">{{ l.promptVersion }}</router-link>
            </td>
          </tr>
        </tbody>
      </table>
      <div style="padding: 12px 16px">
        <div class="dpager">
          共 38,412 条 <span><UiIcon name="chevronLeft" :size="11" /></span><b>1</b><span>2</span><span>…</span
          ><span>961</span><span><UiIcon name="chevronRight" :size="11" /></span>
        </div>
      </div>
    </div>

    <div class="dgrid dgrid-2" style="margin-top: 14px">
      <div class="dcard">
        <div class="dcard-hd"><h3>Token 成本估算</h3><span class="more">按公开价 · 仅供内部参考</span></div>
        <table class="dtable">
          <thead><tr><th>模型</th><th class="num">输入</th><th class="num">输出</th><th class="num">估算费用</th></tr></thead>
          <tbody>
            <tr v-for="c in cost" :key="c.model" :style="c.total ? { fontWeight: 600 } : {}">
              <td :class="c.total ? '' : 'mono'">{{ c.model }}</td>
              <td class="num">{{ c.input }}</td>
              <td class="num">{{ c.output }}</td>
              <td class="num">{{ c.fee }}</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="dcard">
        <div class="dcard-hd"><h3>异常分布</h3><span class="more">失败 161 次</span></div>
        <div class="decomp">
          <div v-for="a in anomalies" :key="a.name" class="dc">
            <span class="nm" style="width: 70px">{{ a.name }}</span>
            <span class="track"><i :style="{ width: `${a.ratio * 100}%`, background: a.color }" /></span>
            <span class="pv">{{ a.value }}</span>
          </div>
        </div>
        <div class="divider" />
        <div class="tiny" style="line-height: 1.7">
          超时集中在消费诊断场景（步数多、上下文长），建议把单次超时从 90s 调到 120s，或对诊断启用非流式 FC + 中间步骤摘要压缩。
        </div>
        <router-link class="dbtn" to="/admin/params" style="margin-top: 10px; height: 26px; font-size: 11px">去调整参数</router-link>
      </div>
    </div>
  </div>
</template>