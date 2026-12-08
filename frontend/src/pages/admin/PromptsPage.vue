<script setup lang="ts">
import { computed, ref } from 'vue'
import UiIcon from '../../components/ui/UiIcon'
import { promptBody, prompts } from '../../mock'
import type { PromptTemplate } from '../../types'

const ICONS: Record<string, { icon: string; style: string }> = {
  一句话记账: { icon: 'pen', style: 'background: var(--brand-soft); color: var(--brand-ink)' },
  截图记账: { icon: 'camera', style: 'background: var(--purple-soft); color: var(--purple)' },
  财务问答: { icon: 'sparkles', style: 'background: var(--blue-soft); color: var(--blue)' },
  消费诊断: { icon: 'robot', style: 'background: var(--income-soft); color: var(--income)' },
  '分类 L3': { icon: 'tags', style: 'background: #F2F4F7; color: #6B7280' },
  周报摘要: { icon: 'fileText', style: 'background: #F2F4F7; color: #6B7280' }
}

const active = ref('一句话记账')

const list = computed<PromptTemplate[]>(() => [
  ...prompts,
  { scene: '周报摘要', version: 'v1', updatedAt: '2026-10-08', variables: ['{{week_summary}}'] }
])

const current = computed(() => list.value.find((p) => p.scene === active.value) ?? list.value[0])

const body = promptBody

const whitelist = [
  { name: '{{category_whitelist}}', on: true },
  { name: '{{json_schema}}', on: true },
  { name: '{{few_shot_examples}}', on: true },
  { name: '{{user_memory_topk}}', on: true },
  { name: '{{now}}', on: false }
]

const versions = [
  { v: 'v4', state: '待启用', stateCls: 'info', gray: '0%', acc: '—', cost: '—', note: '新增 AA 场景规则' },
  { v: 'v3', state: '已启用', stateCls: 'ok', gray: '100%', acc: '96.4%', cost: '1.3s', note: '2026-10-12 生效' },
  { v: 'v2', state: '已归档', stateCls: 'mute', gray: '—', acc: '91.2%', cost: '1.5s', note: '新增 currency 兜底' },
  { v: 'v1', state: '已归档', stateCls: 'mute', gray: '—', acc: '84.7%', cost: '1.6s', note: '初版' }
]

const missingVars = computed(() => whitelist.filter((w) => w.on && !body.includes(w.name)).length)
</script>

<template>
  <div class="dgrid dgrid-side">
    <div class="dcard" style="padding: 0; overflow: hidden">
      <div
        style="
          padding: 12px 14px;
          border-bottom: 1px solid var(--line);
          display: flex;
          align-items: center;
        "
      >
        <h3 style="margin: 0; font-size: 12.5px; font-weight: 650">场景</h3>
        <span class="grow" />
        <span class="dbtn" style="height: 24px; font-size: 10.5px; padding: 0 8px">
          <UiIcon name="plus" :size="11" />
        </span>
      </div>
      <div class="side-item" style="padding: 6px">
        <div
          v-for="p in list"
          :key="p.scene"
          class="dside"
          :class="{ on: active === p.scene }"
          @click="active = p.scene"
        >
          <span class="ic" :style="ICONS[p.scene]?.style ?? ''">
            <UiIcon :name="ICONS[p.scene]?.icon ?? 'fileText'" :size="14" />
          </span>
          {{ p.scene }} <span class="cnt">{{ p.version }}</span>
        </div>
      </div>
    </div>

    <div>
      <div class="dcard">
        <div class="dcard-hd">
          <h3>{{ current.scene }} · 提取 Prompt</h3>
          <span class="dtag ok">{{ current.version }} 已启用</span>
          <span class="dtag info">草稿 v4</span>
          <span class="grow" />
          <span class="dbtn">历史版本</span>
          <span class="dbtn acc"><UiIcon name="check" :size="13" />启用 v4</span>
        </div>

        <div class="dgrid dgrid-12 dgrid-2" style="margin-bottom: 12px">
          <div>
            <div class="tiny" style="margin-bottom: 6px">System Prompt</div>
            <div
              class="code-block"
              style="color: #C9D3E4; min-height: 210px; white-space: pre-wrap"
            >{{ body }}</div>
          </div>
          <div>
            <div class="tiny" style="margin-bottom: 6px">变量白名单</div>
            <div class="hstack" style="flex-wrap: wrap; margin-bottom: 12px">
              <span
                v-for="w in whitelist"
                :key="w.name"
                class="dtag mono"
                :class="w.on ? 'info' : 'mute'"
                style="cursor: pointer"
                @click="w.on = !w.on"
              >{{ w.name }}</span>
            </div>
            <div class="tiny" style="margin-bottom: 6px">Few-shot 示例</div>
            <div
              style="
                border: 1px solid var(--line);
                border-radius: 10px;
                padding: 10px;
                background: #FAFBFC;
                font-size: 11.5px;
                line-height: 1.65;
              "
            >
              <div><b>输入</b>：中午吃了碗牛肉面 22 块</div>
              <div style="margin-top: 4px">
                <b>输出</b>：<span class="mono tiny">{ "amount": 22, "type": "expense", "category_name": "正餐", "note": "牛肉面" }</span>
              </div>
              <div class="divider" style="margin: 8px 0" />
              <div><b>输入</b>：发工资了 8200</div>
              <div style="margin-top: 4px">
                <b>输出</b>：<span class="mono tiny">{ "amount": 8200, "type": "income", "category_name": "工资" }</span>
              </div>
            </div>
          </div>
        </div>

        <div class="hstack">
          <span class="dbtn"><UiIcon name="flask" :size="13" />用样例测试</span>
          <span class="dbtn"><UiIcon name="eye" :size="13" />预览注入结果</span>
          <span class="grow" />
          <span class="tiny">变量缺失会阻止启用 · 当前 {{ missingVars }} 个缺失</span>
        </div>
      </div>

      <div class="dcard" style="margin-top: 14px">
        <div class="dcard-hd"><h3>版本与效果</h3><span class="more">按版本对比近 7 日抽取准确率</span></div>
        <table class="dtable">
          <thead>
            <tr><th>版本</th><th>启用状态</th><th>灰度</th><th>抽取成功率</th><th>平均耗时</th><th>备注</th></tr>
          </thead>
          <tbody>
            <tr v-for="v in versions" :key="v.v">
              <td class="mono">{{ v.v }}</td>
              <td><span class="dtag" :class="v.stateCls">{{ v.state }}</span></td>
              <td class="num">{{ v.gray }}</td>
              <td class="num">{{ v.acc }}</td>
              <td class="num">{{ v.cost }}</td>
              <td class="tiny">{{ v.note }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>