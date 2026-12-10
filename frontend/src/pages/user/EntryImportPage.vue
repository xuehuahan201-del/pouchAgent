<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'
import { showToast } from 'vant'
import 'vant/es/toast/style'
import UiIcon from '../../components/ui/UiIcon'
import { yuan } from '../../utils/format'

const router = useRouter()

interface PreviewRow {
  date: string
  merchant: string
  category: string
  amount: number
}

const preview: PreviewRow[] = [
  { date: '10-01', merchant: '永辉超市', category: '日用', amount: -18430 },
  { date: '10-02', merchant: '滴滴出行', category: '交通', amount: -2600 },
  { date: '10-03', merchant: '星巴克', category: '餐饮', amount: -3500 },
  { date: '10-05', merchant: '工资代发', category: '工资', amount: 820000 },
  { date: '10-06', merchant: '美团外卖', category: '餐饮', amount: -4280 },
  { date: '10-08', merchant: '国网电力', category: '居住', amount: -21360 }
]

const fileName = ref('微信账单_2026Q3.xlsx')
const dropActive = ref(false)
const stat = { ok: 121, skip: 5, fix: 2 }

const anomalies = [
  { row: '第 47 行', reason: '金额无法解析', raw: '「-1,2O8.00」（字母 O 误写）', fix: '¥-1,208.00 · 餐饮/正餐' },
  { row: '第 103 行', reason: '分类未命中', raw: '￥%#杂货铺', fix: '归入「日用 / 其他」' }
]

const total = computed(() => stat.ok + stat.skip + stat.fix)

function onDrop(e: DragEvent) {
  dropActive.value = false
  const f = e.dataTransfer?.files?.[0]
  if (f) fileName.value = f.name
}

function downloadTemplate() {
  showToast('演示模板已准备，待 W2 接入下载接口')
}
</script>

<template>
  <div>
    <div class="appbar">
      <router-link class="icon-btn" to="/home" aria-label="关闭"><UiIcon name="close" :size="17" /></router-link>
      <div class="title">批量导入<small>支持 Excel / CSV 账单文件</small></div>
    </div>

    <div class="page">
      <div class="steps" style="margin-bottom: 18px">
        <span class="s done" />
        <span class="s done" />
        <span class="s now" />
        <span class="s" />
      </div>
      <div class="hstack" style="justify-content: space-between; margin-bottom: 16px">
        <span class="tiny" style="color: var(--brand-ink); font-weight: 600">3 / 4 · 校验结果</span>
        <span class="tiny">已解析 {{ total }} 行</span>
      </div>

      <div
        class="dropzone"
        :style="dropActive ? { borderColor: 'var(--brand)', background: 'var(--brand-soft)' } : {}"
        @dragover.prevent="dropActive = true"
        @dragleave.prevent="dropActive = false"
        @drop.prevent="onDrop"
      >
        <div class="ic"><UiIcon name="fileText" :size="22" /></div>
        <h4>{{ fileName }}</h4>
        <p>拖入文件可替换 · 312 KB · 上传于 10-24 15:02</p>
      </div>

      <div class="card" style="margin-top: 12px; padding: 16px">
        <div class="stat3">
          <div><div class="k">可导入</div><div class="v num" style="color: var(--income)">{{ stat.ok }}</div></div>
          <div><div class="k">重复跳过</div><div class="v num">{{ stat.skip }}</div></div>
          <div><div class="k">需修正</div><div class="v num" style="color: var(--expense)">{{ stat.fix }}</div></div>
        </div>
      </div>

      <div class="notice" style="margin-top: 12px">
        <UiIcon name="info" :size="16" />
        <div style="line-height: 1.55">去重依据：时间 + 金额 + 商户三字段组合，命中历史流水自动跳过。</div>
      </div>

      <div class="section-title">
        <h2>异常行 · {{ anomalies.length }}</h2>
        <span class="more">逐条修正后可继续</span>
      </div>

      <div class="card" style="padding: 4px 16px">
        <div v-for="a in anomalies" :key="a.row" class="budget-row">
          <div class="hstack" style="gap: 8px">
            <span class="chip expense">{{ a.row }}</span>
            <span class="tiny">{{ a.reason }}</span>
            <span class="grow" />
            <span class="chip outline">改</span>
          </div>
          <table class="mini-table" style="margin-top: 8px">
            <tbody>
              <tr><td style="color: var(--ink-400)">原始值</td><td>{{ a.raw }}</td></tr>
              <tr><td style="color: var(--ink-400)">建议</td><td>{{ a.fix }}</td></tr>
            </tbody>
          </table>
        </div>
      </div>

      <div class="section-title">
        <h2>导入预览</h2>
        <span class="more">前 {{ preview.length }} 条</span>
      </div>
      <div class="card" style="padding: 6px 16px; overflow: hidden">
        <table class="mini-table">
          <thead>
            <tr><th>日期</th><th>商户</th><th>分类</th><th style="text-align: right">金额</th></tr>
          </thead>
          <tbody>
            <tr v-for="r in preview" :key="r.date + r.merchant">
              <td class="num">{{ r.date }}</td>
              <td>{{ r.merchant }}</td>
              <td>{{ r.category }}</td>
              <td class="n num" :style="{ color: r.amount > 0 ? 'var(--income)' : '' }">
                {{ r.amount > 0 ? '+' : '-' }}{{ yuan(r.amount).replace('-', '') }}
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="hstack" style="gap: 10px; margin-top: 18px">
        <van-button size="large" class="grow" @click="downloadTemplate">
          <UiIcon name="download" :size="16" />
          <span>下载模板</span>
        </van-button>
        <van-button type="primary" size="large" class="grow" style="flex: 2" @click="router.push('/bills')">
          <UiIcon name="upload" :size="16" />
          <span>导入 {{ stat.ok }} 条</span>
        </van-button>
      </div>
    </div>
  </div>
</template>
