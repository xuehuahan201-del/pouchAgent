<script setup lang="ts">
import { reactive, ref } from 'vue'
import UiIcon from '../../components/ui/UiIcon'
import { categoryBugfix } from '../../mock'

const text = ref('美团外卖点了份黄焖鸡 38 块，用红包减了 5 元')

const form = reactive({ ...categoryBugfix })
const running = ref(false)
const done = ref(true)

const layers = [
  {
    dot: 'ok',
    icon: 'check',
    title: 'L1 规则引擎 · 命中',
    detail: '规则 「外卖平台归外卖」（priority 10）· merchant contains 美团|饿了么 → 真 · amount between 5~500 → 真（33.00）',
    tags: [
      { text: '→ 餐饮 / 外卖', style: 'background: var(--brand-soft); color: var(--brand-ink)' },
      { text: 'stop_processing=true', cls: 'mute' }
    ],
    meta: '0.4ms'
  },
  {
    dot: '',
    icon: 'minus',
    title: 'L2 统计预测 · 跳过',
    detail: '因 L1 已短路未执行；若执行将参考该商户近 90 天分类分布',
    tags: [],
    meta: '—'
  },
  {
    dot: '',
    icon: 'minus',
    title: 'L3 LLM · 跳过',
    detail: '省一次调用（约 ¥0.0008 / 1.3s）',
    tags: [],
    meta: '—'
  }
]

const regression = [
  { layer: 'L1', hits: '122', acc: '98.4%', cls: 'ok', sample: '2 笔（便利店被归日用）' },
  { layer: 'L2', hits: '52', acc: '88.5%', cls: 'warn', sample: '6 笔（新商户无历史）' },
  { layer: 'L3', hits: '19', acc: '94.7%', cls: 'ok', sample: '1 笔（跨类混淆）' },
  { layer: '转人工', hits: '7', acc: '—', cls: '', sample: '待确认列表' }
]

function run() {
  running.value = true
  done.value = false
  window.setTimeout(() => {
    running.value = false
    done.value = true
  }, 600)
}

function autofill() {
  Object.assign(form, { ...categoryBugfix })
}
</script>

<template>
  <div class="dgrid dgrid-2wn">
    <div class="dcard">
      <div class="dcard-hd"><h3>模拟输入</h3><span class="more">或粘贴一句话</span></div>
      <div class="field" style="margin-bottom: 12px">
        <label>一句话描述（可选，会用 LLM 提取后测试）</label>
        <div class="input" style="background: #F7F8FA; height: 60px; align-items: flex-start; padding-top: 11px">
          <textarea
            v-model="text"
            style="border: 0; outline: none; background: transparent; font-size: 12.5px; line-height: 1.6; width: 100%; height: 100%; resize: none"
          />
        </div>
      </div>
      <div class="hstack" style="margin-bottom: 14px">
        <span class="dbtn" style="height: 28px; font-size: 11px" @click="autofill">用 LLM 填充</span>
        <span class="tiny">↓ 下面字段被自动填充</span>
      </div>

      <div class="dgrid dgrid-10 dgrid-2">
        <div>
          <div class="tiny" style="margin-bottom: 6px">金额（元）</div>
          <el-input v-model="form.amount" />
        </div>
        <div>
          <div class="tiny" style="margin-bottom: 6px">方向</div>
          <el-select v-model="form.direction" style="width: 100%">
            <el-option label="支出" value="支出" />
            <el-option label="收入" value="收入" />
          </el-select>
        </div>
        <div style="grid-column: 1 / -1">
          <div class="tiny" style="margin-bottom: 6px">商户</div>
          <el-input v-model="form.merchant" />
        </div>
        <div style="grid-column: 1 / -1">
          <div class="tiny" style="margin-bottom: 6px">备注</div>
          <el-input v-model="form.note" />
        </div>
        <div>
          <div class="tiny" style="margin-bottom: 6px">时间</div>
          <el-input v-model="form.time" />
        </div>
        <div>
          <div class="tiny" style="margin-bottom: 6px">账本</div>
          <el-input v-model="form.book" />
        </div>
      </div>

      <div class="hstack" style="margin-top: 16px">
        <span class="dbtn acc" style="flex: 1; justify-content: center" @click="run">
          <UiIcon name="play" :size="13" />{{ running ? '运行中…' : '运行分类' }}
        </span>
        <span class="dbtn" style="justify-content: center" @click="autofill">重置</span>
      </div>
      <div class="tiny" style="margin-top: 10px; line-height: 1.6">测试不写入数据库；结果包含每层入参、命中规则与耗时。</div>
    </div>

    <div>
      <div class="dcard" :style="{ border: '1px solid #F5DDB4', background: '#FFFDF9', opacity: done ? 1 : 0.5 }">
        <div class="hstack">
          <span
            style="
              width: 36px;
              height: 36px;
              border-radius: 12px;
              display: grid;
              place-items: center;
              background: var(--income-soft);
              color: var(--income);
            "
          >
            <UiIcon name="checkCircle" :size="18" />
          </span>
          <div class="grow">
            <div style="font-size: 13px; font-weight: 650">最终分类：餐饮 / 外卖</div>
            <div class="tiny" style="margin-top: 2px">
              来源 <b style="color: var(--income)">L1 规则</b> · 总耗时 1.8ms
            </div>
          </div>
          <span class="dtag ok">置信 1.00</span>
        </div>
      </div>

      <div class="dcard" style="margin-top: 12px">
        <div class="dcard-hd"><h3>逐层判定</h3><span class="more">短路：L1 命中后不再下探</span></div>
        <div class="timeline">
          <div v-for="(l, i) in layers" :key="i" class="tl-item">
            <span class="tl-dot" :class="l.dot"><UiIcon :name="l.icon" :size="13" /></span>
            <div class="tl-body">
              <div class="t">{{ l.title }}</div>
              <div class="s">{{ l.detail }}</div>
              <div v-if="l.tags.length" class="hstack" style="margin-top: 6px">
                <span
                  v-for="tag in l.tags"
                  :key="tag.text"
                  class="dtag"
                  :class="tag.cls"
                  :style="tag.style ?? ''"
                >{{ tag.text }}</span>
              </div>
            </div>
            <span class="tl-meta">{{ l.meta }}</span>
          </div>
        </div>
      </div>

      <div class="dgrid dgrid-12 dgrid-2" style="margin-top: 12px">
        <div class="dcard">
          <div class="dcard-hd" style="margin-bottom: 8px"><h3>若无 L1 会怎样</h3></div>
          <div class="tiny" style="line-height: 1.7">
            L2 会从历史取「美团外卖-朝阳店」最近 6 笔中 5 笔为外卖 → 置信 0.83，仍指向同一分类。
          </div>
          <div class="dtag ok" style="margin-top: 8px">结论稳健</div>
        </div>
        <div class="dcard">
          <div class="dcard-hd" style="margin-bottom: 8px"><h3>可能的问题</h3></div>
          <div class="tiny" style="line-height: 1.7">
            商户名带门店后缀「朝阳店」未被别名覆盖，是靠 <span class="mono">contains</span> 兜住的。建议在商户库补为别名。
          </div>
          <router-link class="dbtn" to="/admin/merchants" style="margin-top: 8px; height: 26px; font-size: 11px">
            去商户库处理
          </router-link>
        </div>
      </div>

      <div class="dcard" style="margin-top: 12px">
        <div class="dcard-hd"><h3>批量回归</h3><span class="more">最近 200 笔真实流水</span></div>
        <table class="dtable">
          <thead><tr><th>层</th><th>命中</th><th>与人工标注一致</th><th>错判样例</th></tr></thead>
          <tbody>
            <tr v-for="r in regression" :key="r.layer">
              <td>{{ r.layer }}</td>
              <td class="num">{{ r.hits }}</td>
              <td>
                <span v-if="r.cls" class="dtag" :class="r.cls">{{ r.acc }}</span>
                <span v-else class="tiny">{{ r.acc }}</span>
              </td>
              <td class="tiny">{{ r.sample }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>