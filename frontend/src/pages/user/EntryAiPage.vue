<script setup lang="ts">
import { computed, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { showToast } from 'vant'
import 'vant/es/toast/style'
import UiIcon from '../../components/ui/UiIcon'
import { yuan } from '../../utils/format'

const route = useRoute()
const router = useRouter()

const mode = ref<'text' | 'shot'>(route.query.tab === 'shot' ? 'shot' : 'text')
const text = ref('昨天中午跟同事吃海底捞花了 328，AA 之后我付了 109.5')
const rawTotal = ref('328')
const personal = ref(10950)
const recognized = ref(true)
const shotFileName = ref('')

const confidence = computed(() => 0.94)

function onReadShot(file: unknown) {
  const item = Array.isArray(file) ? file[0] : file
  const f = (item as { file?: File } | undefined)?.file
  if (f) {
    shotFileName.value = f.name
    recognized.value = true
    showToast(`已载入 ${f.name}，识别结果已更新`)
  }
}
</script>

<template>
  <div>
    <div class="appbar">
      <router-link class="icon-btn" to="/home" aria-label="关闭"><UiIcon name="close" :size="17" /></router-link>
      <div class="title">AI 记账<small>自然语言 · 票据截图</small></div>
    </div>

    <div class="page">
      <div class="seg" style="margin-bottom: 16px">
        <button type="button" :class="{ on: mode === 'text' }" @click="mode = 'text'">一句话</button>
        <button type="button" :class="{ on: mode === 'shot' }" @click="mode = 'shot'">截图</button>
      </div>

      <template v-if="mode === 'text'">
        <div class="field">
          <label>说说这笔记了啥</label>
          <van-field
            v-model="text"
            class="v-field-box is-textarea"
            type="textarea"
            rows="3"
            autosize
            placeholder="例如：午饭点外卖花了 35"
          />
          <div class="hstack" style="gap: 6px; margin-top: 8px">
            <span class="src-tag ai">智能识别</span>
            <span class="tiny">支持一句话记录多笔消费，入账前可修改</span>
          </div>
        </div>

        <div class="hstack" style="gap: 8px">
          <van-button size="large" class="grow" @click="mode = 'shot'">
            <UiIcon name="camera" :size="17" />
            <span>改用截图</span>
          </van-button>
          <van-button type="primary" size="large" class="grow" :disabled="!text.trim()" @click="recognized = true">
            <UiIcon name="sparkles" :size="17" />
            <span>帮我还原</span>
          </van-button>
        </div>
      </template>

      <div v-if="mode === 'shot'">
        <div class="section-title" style="margin-top: 0">
          <h2>截图记账</h2>
          <span class="more">自动识别小票与账单</span>
        </div>
        <div class="dropzone">
          <div class="ic"><UiIcon name="image" :size="22" /></div>
          <h4>{{ shotFileName || '上传小票 / 账单截图' }}</h4>
          <p>支持 JPG / PNG · 单张 ≤ 8MB · 自动识别金额与商户</p>
          <van-uploader accept="image/*" :after-read="onReadShot" style="margin-top: 12px">
            <van-button size="small">
              <UiIcon name="upload" :size="14" />
              <span>{{ shotFileName ? '重新选择图片' : '选择图片' }}</span>
            </van-button>
          </van-uploader>
        </div>
        <div class="tiny" style="margin-top: 10px; line-height: 1.7">
          上传后系统会自动提取金额、时间与商户，如上传非账单图片会给出提示，入账前可逐项核对修改。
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
              <div class="tiny" style="margin-top: 2px">已自动识别分类，可点击修改</div>
            </div>
            <span class="chip income">可信度 {{ Math.round(confidence * 100) }}%</span>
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
            <span class="k">归类依据</span>
            <span class="v" style="font-weight: 400">
              <span class="chip blue">按常用商户自动归类</span>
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
          <van-button size="large" class="grow" @click="router.push('/home')">放弃</van-button>
          <van-button type="primary" size="large" class="grow" style="flex: 2" @click="router.push('/bills')">
            <UiIcon name="check" :size="17" />
            <span>确认入账</span>
          </van-button>
        </div>
        <div class="tiny" style="text-align: center; margin-top: 10px">
          入账后将标记为 <span class="src-tag ai">AI</span> 记账，方便后续筛选
        </div>
      </div>
    </div>
  </div>
</template>
