<script setup lang="ts">
import { computed, onMounted, ref } from 'vue'
import { useData, withBase } from 'vitepress'

const { lang } = useData()
const en = computed(() => lang.value === 'en-US')
const selected = ref(0)
const motion = ref(false)
onMounted(() => {
  motion.value = !window.matchMedia('(prefers-reduced-motion: reduce)').matches
})
const labs = computed(() => en.value ? [
  {
    name: 'SO-101', topic: 'Tracking', file: 'so101-belt-en',
    title: 'Can the arm catch a moving block with a one-second delay?',
    body: 'Watch the outline on the left. The gripper closes where the block used to be. On the right, the controller updates the target 50 times a second and catches it.',
    note: 'First 12 s · 2× · 8.2 s loop',
    still: true, link: '/simulation/experiment-06.html', action: 'Try Lab 6 (Chinese)',
    alt: 'The left gripper closes on empty space. The right one catches the red block and stacks it on the green one.'
  }, {
    name: 'R1-7A', topic: 'Wrist vision', file: 'r17a-marker-en',
    title: 'The marker moved 48 mm. Where will the gripper close?',
    body: 'The red crosshair shows where the gripper is set to close. On the left, the arm reaches for a fixed point. On the right, it uses the wrist camera to locate the blue ends of the marker, then grips the middle and moves the marker into the target area.',
    note: '2× · 8 s loop',
    still: false, link: '/demos/r17a-marker-en.gif', action: 'View full-size GIF',
    alt: 'The marker stays on the table on the left. The right gripper lifts it and sets it inside the marked area.'
  }
] : [
  {
    name: 'SO-101', topic: '动态抓取', file: 'so101-belt',
    title: '决策慢了 1 秒，机械臂还能抓住传送带上的积木吗？',
    body: '请看左图中的虚线框。等夹爪合拢时，红色积木已经移出了框。右图中，控制程序每秒测量 50 次积木的位置，夹爪就能追上积木。',
    note: '前 12 秒 · 两倍速 · 每轮 8.2 秒',
    still: true, link: '/simulation/experiment-06.html', action: '动手做实验 6 · 分层系统',
    alt: '左侧夹爪抓空，右侧夹爪将红色积木叠在绿色积木上'
  }, {
    name: 'R1-7A', topic: '腕部视觉', file: 'r17a-marker',
    title: '笔横向移动了 48 mm，怎么确定新的抓取位置？',
    body: '红色十字准心标出了预定的抓取位置。左边的机械臂按原来的坐标抓取，笔还留在桌上。右边的机械臂通过腕部相机识别笔两端的蓝色部分，将夹爪对准笔身中间，抓起笔并放进收纳区。',
    note: '两倍速 · 每轮 8 秒',
    still: false, link: '/demos/r17a-marker.gif', action: '查看原图',
    alt: '左侧的笔留在桌上，右侧夹爪把笔放进了收纳区'
  }
])
const lab = computed(() => labs.value[selected.value])
const media = computed(() => withBase('/demos/' + lab.value.file + (motion.value || !lab.value.still ? '.gif' : '.png')))
// For GIF-only demos the browser can draw the first frame without a separate poster.
const poster = ref<HTMLCanvasElement>()
function drawPoster(event: Event) {
  poster.value?.getContext('2d')?.drawImage(event.target as HTMLImageElement, 0, 0)
}
</script>

<template>
  <section class="showcase" :aria-label="en ? 'Simulation demos' : '仿真实验对照'">
    <div class="top">
      <div class="switch" role="group" :aria-label="en ? 'Choose a lab' : '选择实验'">
        <button v-for="(item, i) of labs" :key="item.file" :aria-pressed="selected === i" @click="selected = i">
          <strong>{{ item.name }}</strong> {{ item.topic }}
        </button>
      </div>
      <span class="kind">{{ en ? 'Simulation replay · Program control' : '仿真回放 · 程序控制' }}</span>
    </div>
    <div class="comparison">
      <figure>
        <a :href="withBase(lab.link)" :aria-label="lab.action">
          <canvas v-if="!lab.still" v-show="!motion" ref="poster" width="804" height="374" role="img" :aria-label="lab.alt" />
          <img v-show="motion || lab.still" @load="drawPoster" :key="media" :src="media" :alt="lab.alt" width="804" height="374" />
        </a>
        <figcaption>
          <button class="toggle" @click="motion = !motion">
            <svg viewBox="0 0 16 16" width="15" height="15" fill="currentColor" aria-hidden="true">
              <path v-if="motion" d="M2 3h12v10H2zm1.5 1.5v7h9v-7z" fill-rule="evenodd"/>
              <path v-else d="M4 2l10 6-10 6z"/>
            </svg>
            {{ motion ? (en ? 'Show still frame' : '查看静帧') : (en ? 'Play replay' : '播放动图') }}
          </button>
          <span>{{ lab.note }}</span>
        </figcaption>
      </figure>
      <div class="copy" aria-live="polite">
        <h2>{{ lab.title }}</h2>
        <p>{{ lab.body }}</p>
        <a :href="withBase(lab.link)">{{ lab.action }} <span aria-hidden="true">→</span></a>
      </div>
    </div>
    <p class="foot">{{ en ? 'Annotations were added after each run. The final frame reports the independent score for the full trial.' : '图中的标记都是在回放时加上的。动图的最后一帧显示独立评分器对整个回合的判定结果。' }}</p>
  </section>
</template>

<style scoped>
.showcase {max-width:1152px; margin:0 auto 54px; width:calc(100% - 128px); color:var(--vp-c-text-1)}
.top,.switch,figcaption,.toggle {display:flex; align-items:center}
.top,figcaption {justify-content:space-between}
.top {border-bottom:1px solid var(--vp-c-divider);margin-bottom:24px;gap:12px}
.switch {gap:32px}
.switch button {padding:12px 1px; border-bottom:3px solid transparent; color:var(--vp-c-text-2);font-size:16px;transition:color .15s}
.switch strong {font-weight:680; margin-right:5px}
.switch button[aria-pressed=true],.switch button:hover {color:var(--vp-c-brand-1)}
.switch button[aria-pressed=true] {border-color:currentColor}
.kind,figcaption,.foot {font-size:13px;color:var(--vp-c-text-2);line-height:1.55}
.comparison {display:grid;grid-template-columns: 1.72fr 1fr;gap:5%;align-items:center}
figure {margin:0;min-width:0}
figure img,figure canvas {display:block;border-radius:10px;width:100%;height:auto;border:1px solid var(--vp-c-divider)}
figcaption {gap:8px; margin-top:12px;flex-wrap:wrap}
.toggle {gap:5px;color:var(--vp-c-brand-1);font-weight:600;min-height:32px}
.copy h2 {font-size:clamp(23px,2.1vw,30px); line-height:1.37;font-weight:680;letter-spacing:-.02em;text-wrap:balance}
.copy p {font-size:16px;color:var(--vp-c-text-2);line-height:1.8;margin:16px 0 21px}
.copy a {color:var(--vp-c-brand-1);font-weight:600;font-size:16px}
.copy a:hover,.toggle:hover {text-decoration:underline}
.copy a span {display:inline-block;margin-left:4px}
.foot {margin-top:5px}
@media (max-width:959px) {
  .showcase {width:calc(100% - 80px);margin-bottom:36px}
  .comparison {grid-template-columns:1fr;gap:14px}
  .copy {display:contents}
  .copy h2 {grid-row:1}
  .copy p,.foot {margin:0}
  .foot {margin-top:14px}
}
@media (max-width:660px) {
  .showcase {width:calc(100% - 40px)}
  .top {display:block;position:relative;margin:0 0 46px}
  .kind {position:absolute;top:calc(100% + 13px);left:0}
  .switch {justify-content:space-between;gap:8px}
  .switch button {font-size:14px}
  .switch strong {margin-right:1px}
  figcaption,.foot {font-size:12px}
  .copy h2 {font-size:21px}
  .copy p,.copy a {font-size:15px}
  figcaption {margin-top:6px}
}
</style>
