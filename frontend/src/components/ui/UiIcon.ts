import { defineComponent, h } from 'vue'
import { ICONS } from './icons'

/**
 * 内联 SVG 图标。
 * 用 innerHTML 注入一段 path，避免每个图标一个组件带来的样板代码。
 */
export default defineComponent({
  name: 'UiIcon',
  props: {
    name: { type: String, required: true },
    size: { type: Number, default: 20 }
  },
  setup(props) {
    return () =>
      h('span', {
        class: 'ui-icon',
        style: {
          display: 'inline-flex',
          alignItems: 'center',
          justifyContent: 'center',
          flex: 'none',
          width: `${props.size}px`,
          height: `${props.size}px`
        },
        innerHTML: `<svg width="${props.size}" height="${props.size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICONS[props.name] || ICONS.info}</svg>`
      })
  }
})