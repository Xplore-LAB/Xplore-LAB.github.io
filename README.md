# Xplore-LAB

## 界面与视觉规范 v1.0

这份规范用于设计和审查 Xplore-LAB 的首页、文章目录、正文、关于页与科研绘图入口。首页、文章目录、正文和关于页的通用样式定义在 [editorial.css](css/editorial.css)。独立工具可根据工作流调整布局，并沿用站点的品牌和交互状态。

### 1. 设计原则

**主风格定为纸面编辑风格。** 浅天蓝纸面、深蓝灰文字、细线和少量雾蓝建立层级。导航和内容面板使用不透明实底。首页的柔光属于背景装饰，视觉重心放在标题、文字和原始图表上。

- **让读者尽快进入内容。** 首页首屏交代 Kevin 的研究与开发方向，并让读者找到 OKC-SFT 或文章入口。其他页面进入后先交代标题、内容范围和主要操作。
- **用排版建立层级。** 用字号、间距、对齐、细分隔线区分栏目。独立卡片用于需要把说明、证据和操作放在一起的内容。
- **让图承担解释。** 研究页面用实际结果图、方法示意或工具截图回答读者的问题。配色服务于阅读、操作或数据区分。
- **交互有反馈，阅读保持稳定。** 链接、折叠和切换应有明确状态。桌面首页标题区可以保留轻微鼠标跟随，长文阅读区采用静态背景。

### 2. 基础样式

#### 颜色与用途

| CSS 变量 | 色值 | 用途 |
| --- | --- | --- |
| `--paper` | `#F3F8FC` | 页面背景 |
| `--surface` | `#FCFEFF` | 导航、研究卡片、内容面板 |
| `--ink` | `#233646` | 标题与强调文本 |
| `--ink-soft` | `#43596A` | 正文与卡片说明 |
| `--ink-faint` | `#53697A` | 日期、图注、辅助说明 |
| `--accent` | `#3C6580` | 链接、焦点与研究结果强调 |
| `--accent-deep` | `#31566F` | 主按钮底色与当前状态 |
| `--line` | `#D7E5EF` | 分隔线与浅色外框 |
| `--wash` | `#EAF4FB` | 图表底色与轻量选中背景 |

普通文字和链接的实际颜色组合至少达到 4.5∶1。大号文字可用 3∶1。理解界面状态或图表所需的非文本元素与相邻颜色至少达到 3∶1。浅边线用于装饰分隔，操作状态配合文字、下划线或图标表达。数据图需要多色时，按数据语义选择配色，并同时使用标签、符号或线型区分。适用判据见 [WCAG 2.2 文字对比度](https://www.w3.org/TR/WCAG22/#contrast-minimum) 与 [非文本对比度](https://www.w3.org/TR/WCAG22/#non-text-contrast)。

#### 字体、留白与版心

| 层级 | 桌面字号 | 窄屏字号 | 字体与排版 |
| --- | --- | --- | --- |
| 首页站名 | 52–60 px | 34–40 px | Georgia 和中文宋体回退，行高约 1.1 |
| 正文页标题 | 36–42 px | 28–34 px | 同上，允许中英文自然换行 |
| 主要章节 | 24–28 px | 22–24 px | 衬线，行高约 1.3 |
| 小节与卡片标题 | 18–21 px | 18–20 px | 系统无衬线，字重 600–700 |
| 长文正文 | 17–18 px | 16–17 px | 系统无衬线和中文黑体回退，行高约 1.7 |
| 导航与按钮 | 14–16 px | 14–16 px | 系统无衬线，重要操作用字重区分 |
| 日期、图注和标签 | 13–14 px | 13–14 px | 系统无衬线，数字可用等宽数字 |

- 字号用 `rem` 或 `clamp()` 实现，表中像素值以浏览器默认字号 16 px 为参照。英文衬线用 Georgia，中文优先宋体或思源宋体，正文使用系统字体栈，代码用系统等宽字体。
- 桌面首页内容宽度约 1,120 px，阅读页正文宽度 680–740 px。宽图可以超出正文列，但应控制在页面内容容器内。章节和正文左对齐，图表与正文之间保留明确间距。
- 间距使用 4、8、12、16、24、32、48、64 px。桌面横向留白 32–40 px，手机 16–20 px。短列表优先使用细线分隔。
- 以内容决定换列。研究区有足够空间容纳说明和图表时并排。窄屏顺序为标题、说明、图表、链接。文章目录和项目列表在窄屏排成单列。

#### 圆角、图层与阴影

| 圆角 | 适用位置 |
| --- | --- |
| 0 px | 正文版心、文章列表与细分隔线 |
| 8 px | 按钮、导航选中项、折叠控件与提示 |
| 14 px | 项目卡片、图表容器与导航下拉 |
| 16 px | 首页代表研究区外框 |
| 圆形或胶囊形 | 圆形站点标志和短标签。操作按钮沿用 8 px。 |

| 图层 | 样式与用途 |
| --- | --- |
| 页面背景 | 浅天蓝 `--paper`。首页点阵与鼠标柔光位于内容下方，装饰层始终允许点击穿透。 |
| 内容层 | 正文、列表与纸面平铺。需要组合说明、证据和操作时使用 `--surface` 卡片与 1 px 细线。普通卡片静置时只用描边，代表研究区可用 `0 4px 16px rgba(35, 67, 91, .06)` 浅阴影。 |
| 固定导航 | 滚动时贴顶，以不透明的近白蓝色和底部细线与内容分隔。标题锚点给导航预留高度。 |
| 临时浮层 | 下拉菜单、移动端展开菜单与短时反馈使用实体背景。桌面下拉可用 `0 8px 24px rgba(35, 67, 91, .13)` 阴影。主动关闭菜单后，键盘焦点回到触发控件或随操作进入目标。短时反馈保留用户当前焦点。 |

### 3. 页面模板

| 页面 | 内容顺序 | 版式要求 |
| --- | --- | --- |
| 首页 | 站名与简短自介 → 代表研究 → 精选项目 → 文章与绘图 → 常读与友情链接 | OKC-SFT 放在最靠前的研究区。摘要交代方法，图表给出经过核对的结果，复盘为主要入口，数据集为次级入口。项目与文章用短摘要引导。 |
| 文章目录 | 标题与范围 → 分类入口 → 按类或时间排列的文章 | 每条展示标题、日期和可选短摘要。主题标签补充检索信息。分类名称与导航一致。 |
| 长文 | 标题 → 简介与元信息 → 目录（多节长文）→ 正文 → 来源和相关内容 | 标题区和正文沿用阅读版心。正文中的图跟随对应论述。宽屏可以附侧栏目录，窄屏把目录放到正文前。 |
| 关于页 | 姓名与方向 → 代表工作 → 经历与联系方式 | 用简短自述和真实成果建立背景，项目详情沿用首页或正文链接。 |
| 科研绘图与专题 | 目标和适用范围 → 快速入口或阅读路线 → 分类索引 → 示例、来源与可用资源 | 允许宽图和带图例的多组数据。教学图例、概念示意和实测结果在图注中写明各自的依据。 |
| 工具与演示 | 工具名称 → 目的或所需输入 → 操作区 → 结果与说明 | 主要操作紧邻输入及结果。加载、空状态和错误有明确文字，用户知道如何继续。 |

### 4. 组件与交互

| 组件 | 默认样式 | 状态与行为 |
| --- | --- | --- |
| 导航与语言切换 | 复用站点导航，当前页和当前语言有明确标识 | 鼠标与键盘均能打开和关闭菜单。窄屏点击菜单展开。中英切换保留当前页面和用户选择，文档语言随可见内容更新。 |
| 链接与按钮 | 文章内链接使用可辨认的下划线。区域内的主操作用沉静的深蓝实底，次级操作用文字链接或浅描边 | 聚焦有可见轮廓，悬停增加下划线或改变深浅。跳转使用链接，原地改变界面状态使用按钮或原生折叠组件。独立触控按钮目标大小建议至少 44 × 44 CSS px。 |
| 项目和文章条目 | 标题、摘要、发布日期或操作入口 | 文章列表保留正常链接语义和完整可读的标题。支持按 Tab 访问。精选项目轻抬最多 3 px，悬停可以增加局部高光。 |
| 折叠与目录 | 使用清晰的栏目名与展开标识 | 原生键盘操作可开关。标题锚点有明确语义，滚动到目标时预留固定导航高度。 |
| 数据图与内容图 | 浅底、直接标注、配图注和来源 | 对照图使用同一尺度和单位，条形图从零起点。首页 OKC-SFT 图列出对照方法、幻觉率和 61 条测试样本。必要时提供文字摘要、表格或完整复盘链接。 |

链接和导航悬停以颜色、下划线或浅底反馈为主，常规反馈用 150–220 ms。菜单与目录展开时轻微滑入，按钮按下时可短暂缩至约 97%–98%。精选项目轻抬最多 3 px，图标与局部高光随悬停响应。鼠标光晕与点阵高光限桌面首页标题区，指针离开后淡出。触屏和 `prefers-reduced-motion: reduce` 使用静态样式，折叠状态、焦点、链接和结果信息仍可使用。

### 5. 设计验收与维护

- [ ] **路由与层级**。关键页面可以从导航到达，首页首屏能看见代表研究标题，主要入口靠近摘要或结果图。阅读页有唯一的主标题。
- [ ] **中英文与窄屏**。检查 320、390、768、1440 CSS px 的典型视口，切换语言后复核长标题、图注和操作按钮。窄屏让内容自然重排，宽表或代码可在各自容器内横向滚动。判据见 [WCAG 2.2 重排](https://www.w3.org/TR/WCAG22/#reflow)。
- [ ] **键盘与触屏**。检查菜单、折叠、语言切换和关键链接。焦点清晰，固定导航不会遮住目标，核心操作在触屏上可以点按。判据见 [WCAG 2.2 键盘](https://www.w3.org/TR/WCAG22/#keyboard) 与 [焦点不被遮挡](https://www.w3.org/TR/WCAG22/#focus-not-obscured-minimum)。
- [ ] **颜色、图层与动效**。测量正文、图注、按钮与必要图形的实际对比度。核对圆角用途、下拉遮盖层级和关闭后的焦点。结果图核对数字、单位、刻度和数据来源。开启减少动态效果后复测主页操作。
- [ ] **发布验证**。本地用现有 Jekyll 构建并检查；发布以后复查线上首页、文章目录和代表正文，验证链接、语言选择和移动菜单。

每次新增页面时，可用同一张简表做设计审查。

| 检查项 | 本页记录 |
| --- | --- |
| 页面与读者任务 | 路径、面向谁、读者进来要完成什么 |
| 内容顺序与主操作 | 标题、内容区块、主要入口和次级入口 |
| 使用的样式与组件 | 适用的页面模板、颜色变量和通用组件 |
| 响应式与辅助访问 | 有变化的布局、键盘和触屏行为、动效处理 |
| 验证证据 | 已测视口和语言、截图或预览、线上验证结果 |

通用样式调整以本节为依据，沿用现有 Jekyll 公共布局和导航。影响多个页面的颜色、字体与间距由共享 CSS 集中定义。专用工具如需自己的数据布局，在该页面的实现中说明原因和影响。

规范的文档结构参考 [USWDS 设计变量](https://designsystem.digital.gov/design-tokens/) 和 [GOV.UK Design System](https://design-system.service.gov.uk/)。首页和索引参考 [Karpathy](https://karpathy.github.io/) 与 [Chip Huyen](https://huyenchip.com/)，长文和专题参考 [Lil’Log](https://lilianweng.github.io/posts/2023-06-23-agent/) 与 [Liuliming](https://keepkeen.github.io/series/reinforcement-learning-paper-reading/)，配图与叙述的关系参考 [Jay Alammar](https://jalammar.github.io/illustrated-transformer/) 和 [colah](https://colah.github.io/posts/2015-08-Understanding-LSTMs/)。

## 主题来源与搭建说明



![](https://raw.githubusercontent.com/qiubaiying/qiubaiying.github.io/master/img/readme-home.png)

[![Build Status](https://travis-ci.org/qiubaiying/qiubaiying.github.io.svg?branch=master)](https://travis-ci.org/qiubaiying/qiubaiying.github.io)
[![codebeat badge](https://codebeat.co/badges/5f031df3-f6c1-4ec0-911a-ff6617ca50b9)](https://codebeat.co/projects/github-com-qiubaiying-qiubaiying-github-io-master)
[![GitHub issues](https://img.shields.io/github/issues/qiubaiying/qiubaiying.github.io.svg?style=flat)](https://github.com/qiubaiying/qiubaiying.github.io/issues)
[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg?style=flat)](https://github.com/home-assistant/home-assistant-iOS/blob/master/LICENSE)
[![](https://img.shields.io/github/stars/qiubaiying/qiubaiying.github.io.svg?style=social&label=Star)](https://github.com/qiubaiying/qiubaiying.github.io)
[![](https://img.shields.io/github/forks/qiubaiying/qiubaiying.github.io.svg?style=social&label=Fork)](https://github.com/qiubaiying/qiubaiying.github.io)


博客的搭建教程修改自 [Hux](https://github.com/Huxpro/huxpro.github.io) 
 
更为详细的教程戳这 [《利用 GitHub Pages 快速搭建个人博客》](http://www.jianshu.com/p/e68fba58f75c) 或 [wiki](https://github.com/qiubaiying/qiubaiying.github.io/wiki/%E5%8D%9A%E5%AE%A2%E6%90%AD%E5%BB%BA%E8%AF%A6%E7%BB%86%E6%95%99%E7%A8%8B)

>
### [查看博客戳这里 👆](http://qiubaiying.github.io)



## 使用

* 开始
	* [环境](#环境)
	* [开始](#开始)
	* [撰写博文](#撰写博文)
* 组件
	* [侧边栏](#侧边栏)
	* [迷你关于我](#mini-about-me)
	* [推荐标签](#featured-tags)
	* [好友链接](#friends)
	* [HTML5 演示文档布局](#keynote-layout)
* 评论与 Google/Baidu Analytics
	* [评论](#comment)
	* [网站分析](#analytics) 
* 高级部分
	* [自定义](#customization)
	* [标题底图](#header-image)
	* [搜索展示标题-头文件](#seo-title)



### 环境

如果你安装了 [jekyll](http://jekyllcn.com/)，那你只需要在命令行输入`jekyll serve` 或 `jekyll s`就能在本地浏览器中输入`http://127.0.0.1:4000/`预览主题，对主题的修改也能实时展示（需要强刷浏览器）。



### 开始

你可以通用修改 `_config.yml`文件来轻松的开始搭建自己的博客:

```
# Site settings
title: BY Blog                    # 你的博客网站标题
SEOTitle: 柏荧的博客 | BY Blog		# SEO 标题
description: "Hey"	   	   # 随便说点，描述一下

# SNS settings      
github_username: qiubaiying     # 你的github账号
jianshu_username: e71990ada2fd  # 你的简书ID。

# Build settings
# paginate: 10              # 一页你准备放几篇文章
```

Jekyll官方网站还有很多的参数可以调，比如设置文章的链接形式...网址在这里：[Jekyll - Official Site](http://jekyllrb.com/) 中文版的在这里：[Jekyll中文](http://jekyllcn.com/).

### 撰写博文

要发表的文章一般以 **Markdown** 的格式放在这里`_posts/`，你只要看看这篇模板里的文章你就立刻明白该如何设置。

中文 Markdown 原稿提交到 `master` 后，部署主机上的 `xplore-blog-translation.timer` 每 10 分钟检查一次，自动生成和发布 `_data/blog_en/` 中的英文译文。首页、文章目录和正文默认显示英文，读者可在顶部导航切换为中文，浏览器会记住语言选择。发布原生英文文章时，在 front matter 中设置 `lang: en`。部署主机上可运行 `systemctl --user start xplore-blog-translation.service` 立即处理。

yaml 头文件长这样:

```
---
layout:     post
title:      定时器 你真的会使用吗？
subtitle:   iOS定时器详解
date:       2016-12-13
author:     BY
header-img: img/post-bg-ios9-web.jpg
catalog: 	 true
tags:
    - iOS
    - 定时器
---

```

### 侧边栏

看右边:
![](https://raw.githubusercontent.com/qiubaiying/qiubaiying.github.io/master/img/readme-side.png)

设置是在 `_config.yml`文件里面的`Sidebar settings`那块。

```
# Sidebar settings
sidebar: true  #添加侧边栏
sidebar-about-description: "简单的描述一下你自己"
sidebar-avatar: /img/avatar-by.jpg     #你的大头贴，请使用绝对地址.注意：名字区分大小写！后缀名也是
```

侧边栏是响应式布局的，当屏幕尺寸小于992px的时候，侧边栏就会移动到底部。具体请见bootstrap栅格系统 <http://v3.bootcss.com/css/>


### Mini About Me

Mini-About-Me 这个模块将在你的头像下面，展示你所有的社交账号。这个也是响应式布局，当屏幕变小时候，会将其移动到页面底部，只不过会稍微有点小变化，具体请看代码。

### Featured Tags

看到这个网站 [Medium](http://medium.com) 的推荐标签非常的炫酷，所以我将他加了进来。
这个模块现在是独立的，可以呈现在所有页面，包括主页和发表的每一篇文章标题的头上。

```
# Featured Tags
featured-tags: true  
featured-condition-size: 1     # A tag will be featured if the size of it is more than this condition value
```

唯一需要注意的是`featured-condition-size`: 如果一个标签的 SIZE，也就是使用该标签的文章数大于上面设定的条件值，这个标签就会在首页上被推荐。
 
内部有一个条件模板 `{% if tag[1].size > {{site.featured-condition-size}} %}` 是用来做筛选过滤的.

### Social-media Account

在下面输入的社交账号，没有的添加的不会显示在侧边框中。新加入了[简书](https:/www.jianshu.com)链接, <http://www.jianshu.com/u/e71990ada2fd>

	# SNS settings
	RSS: false
	jianshu_username: 	jianshu_id 
	zhihu_username:     username
	facebook_username:  username
	github_username:    username
	# weibo_username:   username
	
	

![](http://ww4.sinaimg.cn/large/006tKfTcgy1fgrgbgf77aj308i02v748.jpg)

### Friends

好友链接部分。这会在全部页面显示。

设置是在 `_config.yml`文件里面的`Friends`那块，自己加吧。

```
# Friends
friends: [
    {
        title: "BY Blog",
        href: "https://qiubaiying.github.io/"
    },
    {
        title: "Apple",
        href: "https://apple.com/"
    }
]
```


### Keynote Layout

HTML5幻灯片的排版：

![](https://camo.githubusercontent.com/f30347a118171820b46befdf77e7b7c53a5641a9/687474703a2f2f6875616e677875616e2e6d652f696d672f626c6f672d6b65796e6f74652e6a7067)

这部分是用于占用html格式的幻灯片的，一般用到的是 Reveal.js, Impress.js, Slides, Prezi 等等.我认为一个现代化的博客怎么能少了放html幻灯的功能呢~

其主要原理是添加一个 `iframe`，在里面加入外部链接。你可以直接写到头文件里面去，详情请见下面的yaml头文件的写法。

```
---
layout:     keynote
iframe:     "http://huangxuan.me/js-module-7day/"
---
```

iframe在不同的设备中，将会自动的调整大小。保留内边距是为了让手机用户可以向下滑动，以及添加更多的内容。


### Comment

博客不仅支持 [Disqus](http://disqus.com) 评论系统,还加入了 [Gitalk](https://gitalk.github.io/) 评论系统，[支持 Markdwon 语法](https://guides.github.com/features/mastering-markdown/)，cool~

#### Disqus

优点：国际比较流行，界面也很大气、简洁，如果有人评论，还能实时通知，直接回复通知的邮件就行了；

缺点：评论必须要去注册一个disqus账号，分享一般只有Facebook和Twitter，另外在墙内加载速度略慢了一点。想要知道长啥样，可以看以前的版本点[这里](http://brucezhaor.github.io/about.html) 最下面就可以看到。

> Node：有很多人反映 Disqus 插件加载不出来，可能墙又架高了，有条件的话翻个墙就好了~

**使用：**

**首先**，你需要去注册一个Disqus帐号。**不要直接使用我的啊！**

**其次**，你只需要在下面的 yaml 头文件中设置一下就可以了。

```
# 评论系统
# Disqus（https://disqus.com/）
disqus_username: qiubaiying
```

#### Gitalk

优点：界面干净简洁，利用 Github issue API 做的评论插件，使用 Github 帐号进行登录和评论，最喜欢的支持 Markdown 语法，对于程序员来说真是太 cool 了。

缺点：配置比较繁琐，每篇文章的评论都需要初始化。

**使用：**

参考我的这篇文章：[《为博客添加 Gitalk 评论插件》](http://qiubaiying.top/2017/12/19/%E4%B8%BA%E5%8D%9A%E5%AE%A2%E6%B7%BB%E5%8A%A0-Gitalk-%E8%AF%84%E8%AE%BA%E6%8F%92%E4%BB%B6/)


### Analytics

网站分析，现在支持百度统计和Google Analytics。需要去官方网站注册一下，然后将返回的code贴在下面：

```
# Baidu Analytics
ba_track_id: 4cc1f2d8f3067386cc5cdb626a202900

# Google Analytics
ga_track_id: 'UA-49627206-1'            # 你用Google账号去注册一个就会给你一个这样的id
ga_domain: huangxuan.me			# 默认的是 auto, 这里我是自定义了的域名，你如果没有自己的域名，需要改成auto。
```

### Customization

如果你喜欢折腾，你可以去自定义这个模板的 Code。

**如果你可以理解 `_include/` 和 `_layouts/`文件夹下的代码（这里是整个界面布局的地方），你就可以使用 Jekyll 使用的模版引擎 [Liquid](https://github.com/Shopify/liquid/wiki)的语法直接修改/添加代码，来进行更有创意的自定义界面啦！**

### Header Image

博客每页的标题底图是可以自己选的，看看几篇示例post你就知道如何设置了。
  
标题底图的选取完全是看个人的审美了。每一篇文章可以有不同的底图，你想放什么就放什么，最后宽度要够，大小不要太大，否则加载慢啊。

> 上传的图片最好先压缩，这里推荐 imageOptim 图片压缩软件，让你的博客起飞。

但是需要注意的是本模板的标题是**白色**的，所以背景色要设置为**灰色**或者**黑色**，总之深色系就对了。当然你还可以自定义修改字体颜色，总之，用github pages就是可以完全的个性定制自己的博客。

### SEO Title

我的博客标题是 **“BY Blog”** 但是我想要在搜索的时候显示 **“柏荧的博客 | BY Blog”** ，这个就需要 SEO Title 来定义了。

其实这个 SEO Title 就是定义了<head><title>标题</title></head>这个里面的东西和多说分享的标题，你可以自行修改的。

### 关于收到"Page Build Warning"的 Email

由于jekyll升级到3.0.x,对原来的 pygments 代码高亮不再支持，现只支持一种-rouge，所以你需要在 `_config.yml`文件中修改`highlighter: rouge`.另外还需要在`_config.yml`文件中加上`gems: [jekyll-paginate]`.

同时,你需要更新你的本地 jekyll 环境.

使用`jekyll server`的同学需要这样：

1. `gem update jekyll` # 更新jekyll
2. `gem update github-pages` #更新依赖的包

使用`bundle exec jekyll server`的同学在更新 jekyll 后，需要输入`bundle update`来更新依赖的包.

> Note：
> 可以使用 `jekyll -s` 命令在本地实时配置博客，提高效率。详见 [Jekyll.com](http://jekyllcn.com/)

参考文档：[using jekyll with pages](https://help.github.com/articles/using-jekyll-with-pages/) & [Upgrading from 2.x to 3.x](http://jekyllrb.com/docs/upgrading/2-to-3/)


## 致谢

1. 这个模板是从这里 [Hux](https://github.com/Huxpro/huxpro.github.io) fork 的, 感谢这个作者。 
2. 感谢 Jekyll、Github Pages 和 Bootstrap!

## License

遵循 MIT 许可证。有关详细,请参阅 [LICENSE](https://github.com/qiubaiying/qiubaiying.github.io/blob/master/LICENSE)。

