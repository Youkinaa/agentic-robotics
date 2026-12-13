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
    title: 'How does the arm pick up a block on a moving conveyor belt?',
    body: 'The dashed outline on the left shows where the red block started. By the time the gripper closes, the block has moved outside the outline. On the right, the arm adjusts its aim as the block moves and picks it up.',
    note: 'First 12 s · 2× · 8.2 s loop',
    still: true, link: '/simulation/experiment-06.html', action: 'Try Lab 6 (Chinese)',
    alt: 'The left gripper closes on empty space. The right one catches the red block and stacks it on the green one.'
  }, {
    name: 'R1-7A', topic: 'Task evaluation', file: 'r17a-marker-en',
    title: 'How can we tell if the arm put the marker away correctly?',
    body: 'The arm’s control program reports “Done” in both runs, but the results are different. On the left, the marker’s square barrel is misaligned with the slot and catches on the grid when the gripper opens. On the right, the marker drops all the way to the bottom of the case.',
    note: 'Slow-motion release · 8 s loop',
    still: false, link: '/demos/r17a-marker-en.gif', action: 'View full-size GIF',
    alt: 'The marker on the left gets stuck in the grid. The one on the right reaches the bottom of the case.'
  }
] : [
  {
    name: 'SO-101', topic: '动态抓取', file: 'so101-belt',
    title: '机械臂怎样抓住传送带上的积木？',
    body: '左图中的虚线框标出了红色积木最初的位置。等夹爪合拢时，积木已经移到了框外。右图中，机械臂根据积木的位置不断调整抓取点，顺利抓住了积木。',
    note: '前 12 秒 · 两倍速 · 每轮 8.2 秒',
    still: true, link: '/simulation/experiment-06.html', action: '动手做实验 6 · 分层系统',
    alt: '左侧夹爪抓空，右侧夹爪将红色积木叠在绿色积木上'
  }, {
    name: 'R1-7A', topic: '任务判定', file: 'r17a-marker',
    title: '怎样判断机械臂有没有把马克笔放好？',
    body: '两次实验中，机械臂的控制程序都显示“完成”，实际结果却不一样。左图中，笔杆没有和方孔对齐，松开夹爪后就卡在了格栅上。右图中的笔则顺利落到了盒底。',
    note: '松爪时慢放 · 每轮 8 秒',
    still: false, link: '/demos/r17a-marker.gif', action: '查看原图',
    alt: '左图中的马克笔卡在格栅上，右图中的马克笔落到了盒底'
  }
])
const lab = computed(() => labs.value[selected.value])
const dimensions = computed(() => lab.value.name === 'R1-7A'
  ? { width: 644, height: 300 }
  : { width: 804, height: 374 })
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
          <canvas v-if="!lab.still" v-show="!motion" ref="poster" v-bind="dimensions" role="img" :aria-label="lab.alt" />
          <img v-show="motion || lab.still" @load="drawPoster" :key="media" :src="media" :alt="lab.alt" v-bind="dimensions" />
        </a>
        <figcaption>
          <button class="toggle" @click="motion = !motion">
            <svg viewBox="0 0 16 16" width="15" height="15" fill="currentColor" aria-hidden="true">
              <path v-if="motion" d="M2 3h12v10H2zm1.5 1.5v7h9v-7z" fill-rule="evenodd"/>
              <path v-else d="M4 2l10 6-10 6z"/>
            </svg>
            {{ motion ? (en ? 'Show still image' : '查看静态图') : (en ? 'Play GIF' : '播放动图') }}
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
