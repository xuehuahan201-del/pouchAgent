<script setup lang="ts">
import { computed, ref } from 'vue'
import UiIcon from '../../components/ui/UiIcon'
import { categories, merchants } from '../../mock'

const keyword = ref('')

const catName = computed(() => {
  const map = new Map(categories.map((c) => [c.id, c]))
  return (id: number | null) => {
    if (id === null) return { path: '未设置', style: 'background:#F2F4F7;color:#6B7280' }
    const sub = map.get(id)
    const top = sub?.parentId ? map.get(sub.parentId) : sub
    const path = top && sub && top.id !== sub.id ? `${top.name} / ${sub.name}` : (sub?.name ?? '—')
    const style =
      top?.name === '餐饮'
        ? 'background:var(--brand-soft);color:var(--brand-ink)'
        : top?.name === '交通'
          ? 'background:var(--blue-soft);color:#2B53C6'
          : top?.name === '日用'
            ? 'background:var(--income-soft);color:#07745A'
            : 'background:#F2F4F7;color:#6B7280'
    return { path, style }
  }
})

const rows = computed(() =>
  merchants.filter((m) => (keyword.value ? m.name.includes(keyword.value) || m.aliases.some((a) => a.includes(keyword.value)) : true))
)

const merges = [
  { sim: '0.96', tag: 'warn', a: '美团外卖-朝阳店', b: '美团外卖', hits: '本月 6 + 3 笔', candidates: 3 },
  { sim: '0.91', tag: 'warn', a: '星巴克(国贸店)', b: '星巴克', hits: '本月 2 + 1 笔', candidates: 2 },
  { sim: '0.88', tag: 'info', a: '叮咚买菜', b: '叮咚', hits: '本月 1 + 1 笔', candidates: 2 }
]

const metrics = [
  { k: '商户总数', v: '386', d: '自动累积 + 手工补充' },
  { k: '已有别名', v: '214', d: '覆盖 55.4%' },
  { k: '本月命中流水', v: '2,918', d: '占全部流水的 91%' },
  { k: '待归并候选', v: '12', d: '疑似重复商户名', danger: true }
]
</script>

<template>
  <div>
    <div class="metric-grid">
      <div v-for="m in metrics" :key="m.k" class="metric">
        <div class="k">{{ m.k }}</div>
        <div class="v num" :style="m.danger ? { color: 'var(--expense)' } : {}">{{ m.v }}</div>
        <div class="d">{{ m.d }}</div>
      </div>
    </div>

    <div class="dcard" style="margin-top: 14px">
      <div class="dtoolbar" style="margin-bottom: 0">
        <div class="dinput" style="width: 180px">
          <UiIcon name="search" :size="14" />
          <input v-model="keyword" placeholder="商户名 / 别名" style="border: 0; outline: none; background: transparent; font-size: 12px; width: 100%" />
        </div>
        <el-select placeholder="默认分类：全部" style="width: 150px" clearable>
          <el-option v-for="c in categories.filter((c) => c.parentId === null)" :key="c.id" :label="c.name" :value="c.id" />
        </el-select>
        <el-select placeholder="来源：全部" style="width: 130px" clearable>
          <el-option label="自动累积" value="auto" />
          <el-option label="手工录入" value="manual" />
        </el-select>
        <span class="grow" />
        <span class="dbtn"><UiIcon name="download" :size="14" />导出</span>
        <span class="dbtn acc"><UiIcon name="plus" :size="14" />新增商户</span>
      </div>
    </div>

    <div class="dgrid dgrid-2w" style="margin-top: 14px">
      <div class="dcard" style="padding: 0; overflow: hidden">
        <table class="dtable">
          <thead>
            <tr><th>商户</th><th>别名</th><th>默认分类</th><th>本月笔数</th><th>来源</th><th>操作</th></tr>
          </thead>
          <tbody>
            <tr v-for="m in rows" :key="m.id" :style="m.status === 'pending-merge' ? { background: '#FFFBF5' } : {}">
              <td style="font-weight: 600">{{ m.name }}</td>
              <td class="tiny">{{ m.aliases.join(' / ') }}</td>
              <td><span class="dtag" :style="catName(m.defaultCategoryId).style">{{ catName(m.defaultCategoryId).path }}</span></td>
              <td class="num">{{ m.hits }}</td>
              <td>
                <span class="dtag" :class="m.status === 'pending-merge' ? 'warn' : 'mute'">
                  {{ m.status === 'pending-merge' ? '待归并' : '自动累积' }}
                </span>
              </td>
              <td><span style="color: var(--blue); font-size: 11.5px; cursor: pointer">编辑</span></td>
            </tr>
          </tbody>
        </table>
        <div style="padding: 12px 16px">
          <div class="dpager">
            共 386 条 <span><UiIcon name="chevronLeft" :size="11" /></span><b>1</b><span>2</span><span>…</span
            ><span>20</span><span><UiIcon name="chevronRight" :size="11" /></span>
          </div>
        </div>
      </div>

      <div>
        <div class="dcard">
          <div class="dcard-hd"><h3>待归并候选</h3><span class="more">12 组</span></div>
          <div style="display: flex; flex-direction: column">
            <div
              v-for="(g, i) in merges"
              :key="g.a"
              :style="{
                border: '1px solid var(--line)',
                borderRadius: '10px',
                padding: '11px 12px',
                background: i === 0 ? '#FFFBF5' : '#fff'
              }"
            >
              <div class="hstack" style="margin-bottom: 6px">
                <span class="dtag" :class="g.tag">相似度 {{ g.sim }}</span><span class="grow" />
                <span class="tiny">{{ g.hits }}</span>
              </div>
              <div style="font-size: 12px; font-weight: 600">「{{ g.a }}」 ↔ 「{{ g.b }}」</div>
              <div class="hstack" style="margin-top: 9px">
                <span class="dbtn pri" style="height: 26px; font-size: 11px">合并</span>
                <span class="dbtn" style="height: 26px; font-size: 11px">设为别名</span>
                <span v-if="i === 0" class="dbtn" style="height: 26px; font-size: 11px">忽略</span>
              </div>
            </div>
          </div>
        </div>

        <div class="dcard" style="margin-top: 14px">
          <div class="dcard-hd"><h3>规则联动</h3></div>
          <div class="tiny" style="line-height: 1.7">
            商户默认分类会成为 L1 规则的自动兜底；改这里会立即影响新流水的分类判定，历史流水不回填（除非在分类规则页手动执行「重跑」）。
          </div>
          <div class="hstack" style="margin-top: 12px">
            <router-link class="dbtn" to="/admin/rules"><UiIcon name="route" :size="14" />查看分类规则</router-link>
            <router-link class="dbtn" to="/admin/rules-test"><UiIcon name="flask" :size="14" />分类测试</router-link>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>