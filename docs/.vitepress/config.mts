import { defineConfig } from 'vitepress'
import theorySidebar from './theory-sidebar.json'
import simulationSidebar from './simulation-sidebar.json'
// https://vitepress.dev/reference/site-config

// 1. 获取环境变量并判断
// 如果环境变量 EDGEONE 等于 '1'，说明在 EdgeOne 环境，使用根路径 '/'
// 否则默认是 GitHub Pages 环境，使用仓库子路径
const isEdgeOne = process.env.EDGEONE === '1'
// 仓库的地址和名称只在这里写一次，仓库转移或改名以后改这两行
const repoUrl = 'https://github.com/datawhalechina/agentic-robotics'
const repoName = 'agentic-robotics'
const baseConfig = isEdgeOne ? '/' : `/${repoName}/`

export default defineConfig({
  lang: 'zh-CN',
  title: "机器人智能体",
  description: "机器人智能体：原理、仿真与实战。从任务执行到技能演化与策略学习。",
  base: baseConfig,
  locales: {
    root: { label: '简体中文', lang: 'zh-CN' },
    en: { label: 'English', lang: 'en-US', title: 'Agentic Robotics',
      description: 'Principles, simulation, and real-world applications.',
      themeConfig: {
        nav: [
          { text: 'Theory', link: '/theory/' },
          { text: 'Simulation labs', link: '/en/simulation/' },
          { text: 'Study group', link: repoUrl + '/tree/main/team-learning' },
        ],
        outline: {label: 'On this page'}, returnToTopLabel: 'Back to top',
        darkModeSwitchLabel: 'Appearance',
        footer: { copyright: 'Licensed under <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>.' },
      }
    }
  },
  markdown: {
    math: true,
    // GitHub 从 Markdown 文件定位图片，VitePress 从站点根目录提供 public 下的资源。
    config(md) {
      const normalize = md.normalizeLink
      md.normalizeLink = url => normalize(url.replace(/^(?:\.\.\/)+public\/demos\//, '/demos/'))
    }
  },
  themeConfig: {
    // https://vitepress.dev/reference/default-theme-config
    logo: '/datawhale-logo.png',
    i18nRouting: false,
    nav: [
      { text: '理论教程', link: '/theory/' },
      { text: '仿真实验', link: '/simulation/' },
      { text: '真机实战', link: '/hardware/' },
      { text: '组队学习', link: repoUrl + '/tree/main/team-learning' },
    ],
    outline: { level: [2, 3], label: '本页目录' },
    docFooter: { prev: '上一页', next: '下一页' },
    sidebarMenuLabel: '目录',
    returnToTopLabel: '回到顶部',
    darkModeSwitchLabel: '外观',
    search: {
      provider: 'local',
      options: {
        miniSearch: {
          options: {
            // 中文的词之间没有空格。按词切分以后，句子中间的词才搜得到
            tokenize: (text: string) => {
              const segmenter = new Intl.Segmenter('zh', { granularity: 'word' })
              return Array.from(segmenter.segment(text)).filter(part => part.isWordLike).map(part => part.segment)
            }
          },
          searchOptions: {
            combineWith: 'AND',
            fuzzy: 0.2,
            prefix: true,
            boost: { title: 4, text: 2, titles: 1 }
          }
        },
        locales: {
          root: {
            translations: {
              button: {
                buttonText: '搜索文档',
                buttonAriaLabel: '搜索文档'
              },
              modal: {
                noResultsText: '无法找到相关结果',
                resetButtonTitle: '清除查询条件',
                footer: {
                  selectText: '选择',
                  navigateText: '切换'
                }
              }
            }
          }
        }
      }
    },
    // 理论和仿真实验的侧边栏由同步脚本生成，见 theory-sidebar.json 和 simulation-sidebar.json
    sidebar: {
      '/theory/': theorySidebar,
      '/simulation/': simulationSidebar,
      '/hardware/': [
        {
          text: '真机实战',
          items: [
            { text: '真机实战（建设中）', link: '/hardware/' },
          ]
        },
      ],
    },

    socialLinks: [
      { icon: 'github', link: repoUrl }
    ],

    editLink: {
      pattern: `${repoUrl}/blob/main/docs/:path`,
      text: '在 GitHub 上编辑此页'
    },

    footer: {
      copyright: '本作品采用 <a href="http://creativecommons.org/licenses/by-nc-sa/4.0/" target="_blank">知识共享署名-非商业性使用-相同方式共享 4.0 国际许可协议（CC BY-NC-SA 4.0）</a> 进行许可'
    }
  }
})
