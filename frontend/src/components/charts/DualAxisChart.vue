<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import * as echarts from 'echarts/core'
import { BarChart, LineChart } from 'echarts/charts'
import { GridComponent, LegendComponent, TooltipComponent } from 'echarts/components'
import { CanvasRenderer } from 'echarts/renderers'

echarts.use([BarChart, LineChart, GridComponent, TooltipComponent, LegendComponent, CanvasRenderer])

/**
 * 双轴趋势图：柱 = 调用量，折线 = Token（M）。
 * 原型里该位只画了静态柱 + 一行「待接 ECharts」说明，Vue 版真正接上。
 */
const props = withDefaults(
  defineProps<{
    labels: string[]
    calls: number[]
    tokens: number[]
    height?: number
  }>(),
  { height: 190 }
)

const el = ref<HTMLElement | null>(null)
let chart: echarts.ECharts | null = null
let ro: ResizeObserver | null = null

function render() {
  if (!chart) return
  chart.setOption({
    grid: { left: 4, right: 4, top: 28, bottom: 4, containLabel: true },
    tooltip: { trigger: 'axis', borderWidth: 0, textStyle: { fontSize: 11 } },
    legend: {
      top: 0,
      right: 0,
      itemWidth: 9,
      itemHeight: 9,
      textStyle: { fontSize: 10.5, color: '#9AA1AC' },
      data: ['调用量', 'Token（M）']
    },
    xAxis: {
      type: 'category',
      data: props.labels,
      axisLine: { lineStyle: { color: '#EDEFF3' } },
      axisTick: { show: false },
      axisLabel: { fontSize: 10, color: '#9AA1AC' }
    },
    yAxis: [
      {
        type: 'value',
        axisLabel: { fontSize: 10, color: '#C3C9D2' },
        splitLine: { lineStyle: { color: '#F5F7FA' } }
      },
      {
        type: 'value',
        axisLabel: { fontSize: 10, color: '#C3C9D2' },
        splitLine: { show: false }
      }
    ],
    series: [
      {
        name: '调用量',
        type: 'bar',
        data: props.calls,
        barWidth: '46%',
        itemStyle: {
          borderRadius: [5, 5, 0, 0],
          color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
            { offset: 0, color: '#F7AE4C' },
            { offset: 1, color: '#EE7A2F' }
          ])
        }
      },
      {
        name: 'Token（M）',
        type: 'line',
        yAxisIndex: 1,
        data: props.tokens,
        smooth: true,
        symbol: 'circle',
        symbolSize: 5,
        lineStyle: { width: 2, color: '#4A78EE' },
        itemStyle: { color: '#4A78EE' }
      }
    ]
  })
}

onMounted(() => {
  if (!el.value) return
  chart = echarts.init(el.value)
  render()
  ro = new ResizeObserver(() => chart?.resize())
  ro.observe(el.value)
})

watch(() => [props.labels, props.calls, props.tokens], render, { deep: true })

onBeforeUnmount(() => {
  ro?.disconnect()
  chart?.dispose()
  chart = null
})
</script>

<template>
  <div ref="el" :style="{ width: '100%', height: `${height}px` }" />
</template>