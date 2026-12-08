<script setup lang="ts">
import UiIcon from '../../components/ui/UiIcon'
import { aiTrend, sceneSplit } from '../../mock'

const metrics = [
  { k: '注册用户', v: '1,284', d: '+38', dTail: '本周新增', dColor: 'var(--income)' },
  { k: '日活用户', v: '412', d: 'DAU / MAU 34.6%' },
  { k: '今日流水', v: '3,208', d: '其中 AI 记账 1,986（62%）' },
  { k: '今日 AI 调用', v: '5,731', d: '失败率 0.42% · 987k tokens' }
]

const days = Array.from({ length: 14 }, (_, i) => String(i + 11))

const models = [
  { scene: '对话', model: 'qwen-plus', tag: 'ok', text: '正常', latency: '1.2s' },
  { scene: '视觉', model: 'qwen-vl-max', tag: 'ok', text: '正常', latency: '2.9s' },
  { scene: '向量', model: 'text-embedding-v4', tag: 'ok', text: '正常', latency: '0.3s' },
  { scene: '降级', model: 'qwen-flash', tag: 'warn', text: '未实测', latency: '—' }
]

const runs = [
  { target: '10 月消费诊断', user: '晓雨', tools: 8, cost: '8.2s', tag: 'ok', text: '完成' },
  { target: '外卖支出专项', user: '晓雨', tools: 5, cost: '6.1s', tag: 'ok', text: '完成' },
  { target: '预算异常排查', user: '阿哲', tools: 2, cost: '—', tag: 'info', text: '运行中' },
  { target: '9 月复盘', user: '林深', tools: 3, cost: '12.4s', tag: 'err', text: '失败' },
  { target: '年度储蓄计划', user: 'Momo', tools: 6, cost: '7.7s', tag: 'ok', text: '完成' }
]

const classifySplit = [
  { name: 'L1 规则', ratio: 0.61, color: 'linear-gradient(90deg,#4FD6AF,#0EA37B)' },
  { name: 'L2 统计', ratio: 0.26, color: 'linear-gradient(90deg,#6E93FF,#4A78EE)' },
  { name: 'L3 LLM', ratio: 0.09, color: 'linear-gradient(90deg,#9A7BFF,#7C5CF5)' },
  { name: '转人工', ratio: 0.04, color: '#F2634A' }
]

const todos = [
  { tag: 'warn', text: 'qwen-flash 降级模型未实测连通性', time: '2 天前' },
  { tag: 'err', text: '6 笔分类转人工待确认', time: '今天' },
  { tag: 'info', text: 'Prompt 模板 v3 待启用', time: '1 天前' },
  { tag: 'warn', text: '百炼月度配额已用 68%', time: '今天' }
]
</script>

<template>
  <div>
    <div class="metric-grid">
      <div v-for="m in metrics" :key="m.k" class="metric">
        <div class="k">{{ m.k }}</div>
        <div class="v num">{{ m.v }}</div>
        <div class="d">
          <span v-if="m.dColor" :style="{ color: m.dColor }">{{ m.d }}</span>
          <template v-else>{{ m.d }}</template>
          <template v-if="m.dTail"> {{ m.dTail }}</template>
        </div>
      </div>
    </div>

    <div class="dgrid dgrid-2w" style="margin-top: 14px">
      <div class="dcard">
        <div class="dcard-hd">
          <h3>AI 调用量 · 近 14 天</h3>
          <span class="more">按场景 <UiIcon name="chevronRight" :size="12" /></span>
        </div>
        <div class="bars" style="height: 150px">
          <div v-for="(v, i) in aiTrend" :key="i" class="b">
            <span :style="{ height: `${v}%` }" /><em>{{ days[i] }}</em>
          </div>
        </div>
      </div>

      <div class="dcard">
        <div class="dcard-hd"><h3>调用场景分布</h3></div>
        <div class="decomp">
          <div v-for="s in sceneSplit" :key="s.name" class="dc">
            <span class="nm" style="width: 72px">{{ s.name }}</span>
            <span class="track"><i :style="{ width: `${s.ratio * 100}%`, background: s.color }" /></span>
            <span class="pv">{{ Math.round(s.ratio * 100) }}%</span>
          </div>
        </div>
        <div class="divider" />
        <div class="stat3">
          <div><div class="k">平均耗时</div><div class="v num" style="font-size: 14px">1.84s</div></div>
          <div><div class="k">P95 耗时</div><div class="v num" style="font-size: 14px">4.62s</div></div>
          <div><div class="k">Token/日</div><div class="v num" style="font-size: 14px">987k</div></div>
        </div>
      </div>
    </div>

    <div class="dgrid dgrid-2wn" style="margin-top: 14px">
      <div class="dcard">
        <div class="dcard-hd"><h3>模型健康状态</h3><span class="more">连通性测试 5 分钟前</span></div>
        <table class="dtable">
          <thead><tr><th>用途</th><th>型号</th><th>状态</th><th>平均延迟</th></tr></thead>
          <tbody>
            <tr v-for="m in models" :key="m.model">
              <td>{{ m.scene }}</td>
              <td class="mono">{{ m.model }}</td>
              <td><span class="dtag" :class="m.tag">{{ m.text }}</span></td>
              <td class="num">{{ m.latency }}</td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="dcard">
        <div class="dcard-hd">
          <h3>最近 Agent 运行</h3>
          <router-link class="more" to="/admin/tool-logs">全部日志 <UiIcon name="chevronRight" :size="12" /></router-link>
        </div>
        <table class="dtable">
          <thead><tr><th>目标</th><th>用户</th><th>工具</th><th>耗时</th><th>状态</th></tr></thead>
          <tbody>
            <tr v-for="r in runs" :key="r.target">
              <td>{{ r.target }}</td>
              <td>{{ r.user }}</td>
              <td class="num">{{ r.tools }}</td>
              <td class="num">{{ r.cost }}</td>
              <td><span class="dtag" :class="r.tag">{{ r.text }}</span></td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="dgrid dgrid-2" style="margin-top: 14px">
      <div class="dcard">
        <div class="dcard-hd"><h3>分类判定来源分布</h3><span class="more">今日 3,208 笔</span></div>
        <div class="decomp">
          <div v-for="c in classifySplit" :key="c.name" class="dc">
            <span class="nm" style="width: 78px">{{ c.name }}</span>
            <span class="track"><i :style="{ width: `${c.ratio * 100}%`, background: c.color }" /></span>
            <span class="pv">{{ Math.round(c.ratio * 100) }}%</span>
          </div>
        </div>
        <div class="tiny" style="margin-top: 12px; line-height: 1.6">
          确定性层覆盖 87%，LLM 兜底仅占 9% —— 成本与延迟都在预期内。
        </div>
      </div>

      <div class="dcard">
        <div class="dcard-hd"><h3>待处理事项</h3></div>
        <div class="list">
          <div v-for="t in todos" :key="t.text" class="row-item" style="padding: 11px 0">
            <span class="dtag" :class="t.tag">
              {{ t.tag === 'warn' ? '配置' : t.tag === 'err' ? '异常' : '审核' }}
            </span>
            <div class="grow" style="margin-left: 6px; font-size: 12px">{{ t.text }}</div>
            <span class="tiny">{{ t.time }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>