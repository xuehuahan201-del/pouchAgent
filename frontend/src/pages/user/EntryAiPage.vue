<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import UiIcon from '../../components/ui/UiIcon'
import { yuan } from '../../utils/format'

const route = useRoute()
const router = useRouter()

const mode = ref<'text' | 'shot'>(route.query.tab === 'shot' ? 'shot' : 'text')
const text = ref('昨天中午跟同事吃海底捞花了 328，AA 之后我付了 109.5')
const rawTotal = ref('328')
const personal = ref(10950)
const recognized = ref(true)

const confidence = computed(() => 0.94)
</script>

<template>
  <div>
    <div class="appbar">
      <router-link class="icon-btn" to="/home" aria-label="关闭"><UiIcon name="close" :size="17" /></router-link>
      <div class="title">AI 记账<small>自然语言 · 票据截图</small></div>
    </div>

    <div class="page">
      <div class="seg" style="margin-bottom: 16px">
        <button :class="{ on: mode === 'text' }" @click="mode = 'text'">一句话</button>
        <button :class="{ on: mode === 'shot' }" @click="mode = 'shot'">截图</button>
      </div>

      <template v-if="mode === 'text'">
        <div class="field">
          <label>说说这笔记了啥</label>
          <div
            class="input"
            style="height: 96px; align-items: flex-start; padding-top: 13px; line-height: 1.65; background: #fff"
          >
            <textarea
              v-model="text"
              style="border: 0; background: transparent; font-size: 13px; line-height: 1.65; width: 100%; height: 100%; outline: none; resize: none"
            />
          </div>
          <div class="hstack" style="gap: 6px; margin-top: 8px">
            <span class="src-tag ai">qwen-plus</span>
            <span class="tiny">按回车发送 · 支持一天内多笔</span>
          </div>
        </div>

        <div class="hstack" style="gap: 8px">
          <div class="btn grow" @click="mode = 'shot'"><UiIcon name="camera" :size="17" />改用截图</div>
          <div class="btn btn-primary grow" @click="recognized = true">
            <UiIcon name="sparkles" :size="17" />帮我还原
          </div>
        </div>
      </template>

      <div v-if="mode === 'shot'">
        <div class="section-title" style="margin-top: 0">
          <h2>截图记账</h2>
          <span class="more">qwen-vl-max · 长边压至 1536px</span>
        </div>
        <div class="dropzone">
          <div class="ic"><UiIcon name="image" :size="22" /></div>
          <h4>上传小票 / 账单截图</h4>
          <p>支持 JPG / PNG · 单张 ≤ 8MB · 非票据返回空结果</p>
          <div class="btn btn-sm btn-ghost" style="margin-top: 12px"><UiIcon name="upload" :size="14" />选择图片</div>
        </div>
        <div class="tiny" style="margin-top: 10px; line-height: 1.7">
          多模态请求会自动降级为 json_object 输出，解析层用 Pydantic 二次校验，失败自动重试一次。
        </div>
      </div>

      <div v-if="recognized && mode === 'text'" id="result">
        <div class="section-title">
          <h2>识别结果 · 待核对</h2>
          <span class="chip brand"><UiIcon name="checkCircle" :size="11" />1 笔</span>
        </div>

        <div class="card review-card">
          <div class="hstack" style="gap: 8px; margin-bottom: 4px">
            <span class="icon-bubble food" style="width: 34px; height: 34px; border-radius: 11px">
              <UiIcon name="food" :size="17" />
            </span>
            <div class="grow">
              <div style="font-size: 13px; font-weight: 650">餐饮 · 正餐</div>
              <div class="tiny" style="margin-top: 2px">LLM 提取 → 白名单匹配成功</div>
            </div>
            <span class="chip income">置信 {{ confidence.toFixed(2) }}</span>
          </div>

          <div class="divider" />

          <div class="field-row">
            <span class="k">金额</span>
            <span class="v amount num">{{ yuan(personal) }}</span>
            <span class="edit"><UiIcon name="edit" :size="11" />改</span>
          </div>
          <div class="field-row">
            <span class="k">时间</span>
            <span class="v num">2026-10-23 12:30</span>
            <span class="edit"><UiIcon name="edit" :size="11" />改</span>
          </div>
          <div class="field-row">
            <span class="k">商户</span>
            <span class="v">海底捞 <span class="conf-low">从备注推断</span></span>
            <span class="edit"><UiIcon name="edit" :size="11" />改</span>
          </div>
          <div class="field-row">
            <span class="k">备注</span>
            <span class="v" style="font-weight: 400; color: var(--ink-500)">与同事拼单，AA 后个人支付</span>
            <span class="edit"><UiIcon name="edit" :size="11" />改</span>
          </div>
          <div class="field-row">
            <span class="k">分类来源</span>
            <span class="v" style="font-weight: 400">
              <span class="chip blue">L1 规则 · 商户命中</span>
            </span>
          </div>
        </div>

        <div class="card" style="margin-top: 12px; padding: 14px 16px">
          <div class="hstack" style="gap: 8px">
            <UiIcon name="info" :size="14" style="color: var(--brand-ink)" />
            <div class="tiny" style="line-height: 1.6">
              识别到「{{ rawTotal }}」为拼单总额，已按「AA 后我付了 109.5」取个人实际支出。若不符请直接改金额。
            </div>
          </div>
        </div>

        <div class="hstack" style="gap: 10px; margin-top: 18px">
          <div class="btn grow" @click="router.push('/home')">放弃</div>
          <div class="btn btn-primary grow" style="flex: 2" @click="router.push('/bills')">
            <UiIcon name="check" :size="17" />确认入账
          </div>
        </div>
        <div class="tiny" style="text-align: center; margin-top: 10px">
          入账后打 <span class="src-tag ai">AI</span> 溯源标记
        </div>
      </div>
    </div>
  </div>
</template>