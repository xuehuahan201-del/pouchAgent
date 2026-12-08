<script setup lang="ts">
import { computed, reactive, ref } from 'vue'
import UiIcon from '../../components/ui/UiIcon'
import { categories } from '../../mock'

interface Sub {
  sort: number
  name: string
  icon: string
  color: string
  budgeted: boolean
  enabled: boolean
}

const topCategories = computed(() => categories.filter((c) => c.parentId === null))

const counts: Record<string, number> = { 餐饮: 6, 交通: 4, 日用: 5, 娱乐: 3, 医疗: 2, 居住: 4, 学习: 3, 其他: 2 }

const activeTop = ref('餐饮')

const bubbleStyle: Record<string, string> = {
  餐饮: 'background: var(--brand-soft); color: var(--brand-ink)',
  交通: 'background: var(--blue-soft); color: var(--blue)',
  日用: 'background: var(--income-soft); color: var(--income)',
  娱乐: 'background: var(--purple-soft); color: var(--purple)',
  医疗: 'background: var(--rose-soft); color: var(--rose)',
  居住: 'background: #F2F4F7; color: #6B7280',
  学习: 'background: #F2F4F7; color: #6B7280'
}

const subs = ref<Sub[]>([
  { sort: 1, name: '正餐', icon: 'food', color: '#F29A38', budgeted: true, enabled: true },
  { sort: 2, name: '外卖', icon: 'bag', color: '#F7AE4C', budgeted: true, enabled: true },
  { sort: 3, name: '咖啡奶茶', icon: 'food', color: '#C7893E', budgeted: true, enabled: true },
  { sort: 4, name: '聚餐', icon: 'users', color: '#EE7A2F', budgeted: false, enabled: true },
  { sort: 5, name: '零食', icon: 'gift', color: '#E8506E', budgeted: false, enabled: false },
  { sort: 6, name: '早餐', icon: 'food', color: '#FFB870', budgeted: false, enabled: true }
])

const editing = reactive({
  name: '聚餐',
  icon: 'users',
  color: '#EE7A2F',
  budgeted: false
})

const budgetedCount = computed(() => subs.value.filter((s) => s.budgeted).length)

function pick(s: Sub) {
  Object.assign(editing, { name: s.name, icon: s.icon, color: s.color, budgeted: s.budgeted })
}
</script>

<template>
  <div class="dgrid dgrid-2w">
    <div class="dcard" style="padding: 0; overflow: hidden">
      <div
        style="padding: 14px 16px; border-bottom: 1px solid var(--line); display: flex; align-items: center"
      >
        <h3 style="margin: 0; font-size: 13px; font-weight: 650">大类</h3>
        <span class="dtag mute">{{ topCategories.length }} 个</span>
        <span class="grow" />
        <span class="dbtn" style="height: 26px; padding: 0 9px; font-size: 11px">
          <UiIcon name="plus" :size="12" />新增
        </span>
      </div>
      <div style="padding: 6px">
        <div class="side-item">
          <div
            v-for="c in topCategories"
            :key="c.id"
            class="dside"
            :class="{ on: activeTop === c.name }"
            @click="activeTop = c.name"
          >
            <span class="ic" :style="bubbleStyle[c.name] ?? 'background:#F2F4F7;color:#6B7280'">
              <UiIcon :name="c.icon" :size="15" />
            </span>{{ c.name }}<span class="cnt">{{ counts[c.name] ?? 0 }}</span>
          </div>
          <div class="dside">
            <span class="ic" style="background: #F2F4F7; color: #6B7280"><UiIcon name="more" :size="15" /></span>其他
            <span class="cnt">2</span>
          </div>
        </div>
      </div>
    </div>

    <div>
      <div class="dcard">
        <div class="dcard-hd">
          <span
            class="ic"
            style="
              width: 26px;
              height: 26px;
              border-radius: 8px;
              display: grid;
              place-items: center;
              background: var(--brand-soft);
              color: var(--brand-ink);
            "
          >
            <UiIcon name="food" :size="14" />
          </span>
          <h3>{{ activeTop }} · 二级分类</h3>
          <span class="more">共 {{ subs.length }} 个 · {{ budgetedCount }} 个计入预算</span>
        </div>
        <table class="dtable">
          <thead>
            <tr>
              <th style="width: 40px">排序</th>
              <th>名称</th>
              <th>图标</th>
              <th>颜色</th>
              <th>计入预算</th>
              <th>状态</th>
              <th>操作</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="s in subs" :key="s.name">
              <td><span class="mono tiny">{{ String(s.sort).padStart(2, '0') }}</span></td>
              <td style="font-weight: 600">{{ s.name }}</td>
              <td><span class="dtag mute">{{ s.icon }}</span></td>
              <td>
                <span style="display: inline-flex; align-items: center">
                  <i :style="{ background: s.color }" style="width: 12px; height: 12px; border-radius: 4px; display: block" />
                  <span class="mono tiny">{{ s.color }}</span>
                </span>
              </td>
              <td><span class="dtag" :class="s.budgeted ? 'ok' : 'mute'">{{ s.budgeted ? '是' : '否' }}</span></td>
              <td><span class="dtag" :class="s.enabled ? 'ok' : 'mute'">{{ s.enabled ? '启用' : '停用' }}</span></td>
              <td>
                <span style="color: var(--blue); font-size: 11.5px; cursor: pointer" @click="pick(s)">编辑</span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <div class="dcard" style="margin-top: 14px">
        <div class="dcard-hd">
          <h3>新建 / 编辑分类</h3>
          <span class="more">二级分类，父级「{{ activeTop }}」</span>
        </div>
        <div class="dgrid dgrid-2">
          <div>
            <div class="tiny" style="margin-bottom: 6px">名称</div>
            <div class="dinput" style="width: 100%; color: var(--ink-900)">
              <input v-model="editing.name" style="border: 0; outline: none; background: transparent; font-size: 12px; width: 100%" />
            </div>
          </div>
          <div>
            <div class="tiny" style="margin-bottom: 6px">图标</div>
            <div class="dinput" style="width: 100%; color: var(--ink-700)">
              <UiIcon :name="editing.icon" :size="14" />
              <input v-model="editing.icon" style="border: 0; outline: none; background: transparent; font-size: 12px; width: 100%" />
            </div>
          </div>
          <div>
            <div class="tiny" style="margin-bottom: 6px">颜色</div>
            <div class="dinput" style="width: 100%; color: var(--ink-700)">
              <i :style="{ background: editing.color }" style="width: 14px; height: 14px; border-radius: 4px; display: block" />
              <input v-model="editing.color" style="border: 0; outline: none; background: transparent; font-size: 12px; width: 100%" />
            </div>
          </div>
          <div>
            <div class="tiny" style="margin-bottom: 6px">计入预算</div>
            <div class="dinput" style="width: 100%; color: var(--ink-700); cursor: pointer" @click="editing.budgeted = !editing.budgeted">
              {{ editing.budgeted ? '是' : '否' }}<span class="grow" />
              <UiIcon name="chevronRight" :size="12" style="transform: rotate(90deg)" />
            </div>
          </div>
        </div>
        <div class="hstack" style="margin-top: 14px">
          <span class="dbtn pri">保存</span>
          <span class="dbtn">取消</span>
          <span class="grow" />
          <span class="tiny">分类可停用不可物理删除，历史流水保留引用</span>
        </div>
      </div>
    </div>
  </div>
</template>