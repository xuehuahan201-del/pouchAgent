<script setup lang="ts">
import { onBeforeUnmount, reactive, ref } from 'vue'
import UiIcon from '../../components/ui/UiIcon'
import { aiModels, modelFallback } from '../../mock'

const chat = reactive({ ...aiModels.find((m) => m.scene === 'chat')! })
const vision = reactive({ ...aiModels.find((m) => m.scene === 'vision')! })
const embed = reactive({ ...aiModels.find((m) => m.scene === 'embedding')! })
const chatTimeout = ref(30)

const endpoint = 'https://dashscope.aliyuncs.com/compatible-mode/v1'
const fallbackOn = ref(true)

const testing = reactive<Record<string, boolean>>({})
const testResult = ref<Record<string, string>>({})
const testTimers = new Map<string, number>()

function testModel(key: string, latency: string) {
  const prev = testTimers.get(key)
  if (prev !== undefined) window.clearTimeout(prev)
  testing[key] = true
  testResult.value[key] = '测试中…'
  const id = window.setTimeout(() => {
    testTimers.delete(key)
    testResult.value[key] = `200 OK · ${latency}`
    testing[key] = false
  }, 700)
  testTimers.set(key, id)
}

onBeforeUnmount(() => {
  testTimers.forEach((id) => window.clearTimeout(id))
  testTimers.clear()
})

const keyRows = [
  { user: '晓雨', key: 'sk-••••••••3f9a', quota: 68, last: '2 分钟前', configured: true },
  { user: '阿哲', key: 'sk-••••••••b12c', quota: 24, last: '12 分钟前', configured: true },
  { user: '林深', key: '未配置', quota: 0, last: '—', configured: false }
]
</script>

<template>
  <div>
    <div class="dcard" style="display: flex; align-items: center">
      <span
        style="
          width: 34px;
          height: 34px;
          border-radius: 11px;
          display: grid;
          place-items: center;
          background: #EEF2FF;
          color: var(--blue);
        "
      >
        <UiIcon name="code" :size="17" />
      </span>
      <div class="grow">
        <div style="font-size: 12.5px; font-weight: 600">接入端点</div>
        <div class="mono tiny" style="margin-top: 2px">{{ endpoint }}</div>
      </div>
      <span class="dtag ok">OpenAI 兼容 · LangChain ChatOpenAI</span>
      <button type="button" class="dbtn"><UiIcon name="edit" :size="13" />修改</button>
    </div>

    <div class="dgrid dgrid-2" style="margin-top: 14px">
      <div class="dcard">
        <div class="dcard-hd">
          <span class="dtag info">对话</span>
          <h3>主链路模型</h3>
          <span class="grow" />
          <span class="dtag ok">连通 5 分钟前</span>
        </div>
        <div class="dgrid dgrid-12 dgrid-2">
          <div>
            <div class="tiny" style="margin-bottom: 6px">模型名</div>
            <el-input v-model="chat.modelId" />
          </div>
          <div>
            <div class="tiny" style="margin-bottom: 6px">temperature</div>
            <el-input-number v-model="chat.temperature" :min="0" :max="1" :step="0.1" style="width: 100%" />
          </div>
          <div>
            <div class="tiny" style="margin-bottom: 6px">max_tokens</div>
            <el-input-number v-model="chat.maxTokens" :min="0" :max="8192" :step="128" style="width: 100%" />
          </div>
          <div>
            <div class="tiny" style="margin-bottom: 6px">超时（秒）</div>
            <el-input-number v-model="chatTimeout" :min="5" :max="180" style="width: 100%" />
          </div>
        </div>
        <div class="divider" />
        <div class="tiny" style="margin-bottom: 6px">适用场景</div>
        <div class="hstack" style="flex-wrap: wrap">
          <span class="dtag info">一句话记账</span>
          <span class="dtag info">财务问答</span>
          <span class="dtag info">消费诊断</span>
          <span class="dtag info">分类 L3</span>
          <span class="dtag mute">周报摘要</span>
        </div>
        <div class="hstack" style="margin-top: 14px">
          <button type="button" class="dbtn acc" :disabled="testing.chat" @click="testModel('chat', '1.2s')">
            <UiIcon name="play" :size="13" />连通性测试
          </button>
          <button type="button" class="dbtn">保存</button>
          <span class="grow" />
          <span class="tiny">{{ testResult.chat ?? '上次测试 1.2s · 200 OK' }}</span>
        </div>
      </div>

      <div class="dcard">
        <div class="dcard-hd">
          <span class="dtag" style="background: var(--purple-soft); color: var(--purple)">视觉</span>
          <h3>截图识别</h3>
          <span class="grow" />
          <span class="dtag ok">连通 5 分钟前</span>
        </div>
        <div class="dgrid dgrid-12 dgrid-2">
          <div>
            <div class="tiny" style="margin-bottom: 6px">模型名</div>
            <el-input v-model="vision.modelId" />
          </div>
          <div>
            <div class="tiny" style="margin-bottom: 6px">图片长边上限</div>
            <div class="dinput" style="width: 100%; color: var(--ink-900)">1536 px</div>
          </div>
          <div>
            <div class="tiny" style="margin-bottom: 6px">输出模式</div>
            <div class="dinput" style="width: 100%; color: var(--ink-700)">
              json_object<span class="grow" />
              <UiIcon name="chevronRight" :size="12" style="transform: rotate(90deg)" />
            </div>
          </div>
          <div>
            <div class="tiny" style="margin-bottom: 6px">失败重试</div>
            <div class="dinput" style="width: 100%; color: var(--ink-900)">1 次</div>
          </div>
        </div>
        <div class="divider" />
        <div class="notice" style="padding: 10px 12px; font-size: 11.5px">
          <UiIcon name="info" :size="14" />
          <div style="line-height: 1.5">多模态请求下 json_schema 会自动降级为 json_object，解析层已统一处理两种模式。</div>
        </div>
        <div class="hstack" style="margin-top: 12px">
          <button type="button" class="dbtn acc" :disabled="testing.vision" @click="testModel('vision', '2.9s')">
            <UiIcon name="play" :size="13" />连通性测试
          </button>
          <button type="button" class="dbtn">保存</button>
          <span class="grow" />
          <span class="tiny">{{ testResult.vision ?? '上次测试 2.9s' }}</span>
        </div>
      </div>
    </div>

    <div class="dgrid dgrid-2wn" style="margin-top: 14px">
      <div class="dcard">
        <div class="dcard-hd">
          <span class="dtag" style="background: var(--income-soft); color: #07745A">向量</span>
          <h3>记忆检索</h3>
        </div>
        <div class="dgrid dgrid-12 dgrid-2">
          <div>
            <div class="tiny" style="margin-bottom: 6px">模型名</div>
            <el-input v-model="embed.modelId" />
          </div>
          <div>
            <div class="tiny" style="margin-bottom: 6px">维度</div>
            <div class="dinput" style="width: 100%; color: var(--ink-900)">1024</div>
          </div>
          <div>
            <div class="tiny" style="margin-bottom: 6px">单批上限</div>
            <div class="dinput" style="width: 100%; color: var(--ink-900)">{{ embed.batchLimit }} 条</div>
          </div>
          <div>
            <div class="tiny" style="margin-bottom: 6px">相似度度量</div>
            <div class="dinput" style="width: 100%; color: var(--ink-900)">余弦</div>
          </div>
        </div>
        <div class="hstack" style="margin-top: 14px">
          <button type="button" class="dbtn acc" :disabled="testing.embed" @click="testModel('embed', '0.3s')">
            <UiIcon name="play" :size="13" />连通性测试
          </button>
          <button type="button" class="dbtn">保存</button>
          <span class="grow" />
          <span class="tiny">{{ testResult.embed ?? '' }}</span>
        </div>
      </div>

      <div class="dcard">
        <div class="dcard-hd"><h3>降级链</h3><span class="more">主模型失败时依次尝试</span></div>
        <div style="display: flex; flex-direction: column">
          <div
            v-for="(name, i) in modelFallback"
            :key="name"
            class="hstack"
            style="padding: 10px 12px; border-radius: 10px"
            :style="i === 0 ? { background: '#F7F8FA' } : { border: `1px ${i === 2 ? 'dashed' : 'solid'} var(--line)` }"
          >
            <span class="mono tiny" style="color: var(--ink-400)">{{ i + 1 }}</span>
            <span class="mono" :style="{ fontSize: '12px', fontWeight: i === 0 ? 600 : 400, color: i === 2 ? 'var(--ink-400)' : '' }">
              {{ name }}
            </span>
            <span class="dtag" :class="i === 0 ? 'ok' : i === 1 ? 'info' : 'warn'">
              {{ i === 0 ? '主' : i === 1 ? '备' : '待实测' }}
            </span>
            <span class="grow" />
            <span class="tiny">{{ i === 0 ? '1.2s' : i === 1 ? '未实测' : '—' }}</span>
            <button
              v-if="i > 0"
              type="button"
              class="dbtn"
              style="height: 24px; font-size: 10.5px; padding: 0 8px"
              :disabled="testing[name]"
              @click="testModel(name, i === 1 ? '1.6s' : '2.2s')"
            >测试</button>
          </div>
        </div>
        <div class="divider" />
        <div class="hstack">
          <button
            type="button"
            role="switch"
            :aria-checked="fallbackOn"
            aria-label="主模型超时或限流时自动降级"
            class="switch"
            :class="{ on: fallbackOn }"
            @click="fallbackOn = !fallbackOn"
          />
          <span class="tiny">主模型超时/限流时自动降级（最多 2 次）</span>
        </div>
<div v-if="testResult['qwen-turbo']" class="tiny" style="margin-top: 8px; color: var(--income)">
          qwen-turbo：{{ testResult['qwen-turbo'] }}
        </div>
      </div>
    </div>

    <div class="dcard" style="margin-top: 14px">
      <div class="dcard-hd"><h3>API Key 管理</h3><span class="more">Key 不入库明文；仅存加密值，前端不回显</span></div>
      <table class="dtable">
        <thead><tr><th>用户</th><th>Key 状态</th><th>配额用量</th><th>最近调用</th><th>操作</th></tr></thead>
        <tbody>
          <tr v-for="k in keyRows" :key="k.user">
            <td>{{ k.user }}</td>
            <td>
              <span class="mono tiny" :style="k.configured ? {} : { color: 'var(--expense)' }">{{ k.key }}</span>
            </td>
            <td>
              <template v-if="k.configured">
                <div class="bar thin" style="width: 120px; display: inline-block; vertical-align: middle">
                  <i :style="{ width: `${k.quota}%` }" />
                </div>
                <span class="tiny" style="margin-left: 6px">{{ k.quota }}%</span>
              </template>
              <span v-else class="tiny">—</span>
            </td>
            <td class="num">{{ k.last }}</td>
            <td style="color: var(--ink-400); font-size: 11.5px; cursor: pointer">
              {{ k.configured ? '重置 · 停用' : '代填 Key' }}
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>