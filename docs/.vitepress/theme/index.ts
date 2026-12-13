import DefaultTheme from 'vitepress/theme'
import './custom.css'
import type { Theme } from 'vitepress'
import 'viewerjs/dist/viewer.min.css';
import imageViewer from 'vitepress-plugin-image-viewer';
import vImageViewer from 'vitepress-plugin-image-viewer/lib/vImageViewer.vue';
import LabShowcase from './LabShowcase.vue'
import { useData, useRoute } from 'vitepress';
import { h } from 'vue';

// 公告栏组件
const Announcement = () => h('div', {
    class: 'announcement-banner',
}, [
    useData().lang.value === 'en-US' ? 'Alpha · ' : 'Alpha 内测版 · 欢迎',
    h('a', {
        href: 'https://github.com/datawhalechina/agentic-robotics/issues',
        target: '_blank',
        rel: 'noreferrer',
    }, useData().lang.value === 'en-US' ? 'Report an issue' : '提 Issue 反馈问题'),
])

export default {
    extends: DefaultTheme,
    enhanceApp({ app }) {
        // 注册全局组件（可选）
        app.component('vImageViewer', vImageViewer);
    },
    setup() {
        const route = useRoute();
        // 启用插件
        imageViewer(route);
    },
    Layout() {
        return h(DefaultTheme.Layout, null, {
            'layout-top': () => h(Announcement),
            'home-hero-after': () => h(LabShowcase)
        })
    }
} satisfies Theme
