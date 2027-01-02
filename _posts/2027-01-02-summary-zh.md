---
layout: default
title: "Horizon Summary: 2027-01-02 (ZH)"
date: 2027-01-02
lang: zh
---

{% raw %}
> 从 161 条内容中筛选出 6 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [opencode-native .12 发布](#item-harness-arch-1) ⭐️ 6.3/10
2. [MCP servers v2.11.0 发布](#item-harness-arch-2) ⭐️ 6.3/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [webProgramBench：黑盒重建线上应用](#item-agent-engineer-1) ⭐️ 6.5/10
2. [Willison 年度回顾：工具循环成主线](#item-agent-engineer-2) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [蚂蚁开源语音模型 LLaDA3.0-Live](#item-ai-daily-1) ⭐️ 5.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [Tiiii 钛字幕送 10 个兑换码](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [opencode-native .12 发布](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.12) ⭐️ 6.3/10

opencode-native 是 OpenCode 的 Rust 终端客户端，界面与 opencode TUI 一致，复用同一 server，并随包附带 opencode 2.7.0。v0.1.0-preview.12 修复登录与 OpenCode Go 流程：登录不再等待用量限制刷新，post-login 账号标签查询加了超时限制，OpenCode Go 激活但无可用模型时可选模型。TUI 原生渲染 generate\_text、generate\_image、generate\_video（含 generate.\*）与 classify 调用，覆盖直接调用和 execute 内调用；新增实验性 device 子命令与四词配对码，但需更新的 server 提供 /api/experimental/device。发布说明称仅在 Linux x64 上交互运行，完整测试套件在 Linux 与 Windows 的 CI 中运行，macOS、Windows、Linux arm64/musl 包已构建并校验但未逐平台交互测试。

github · github-actions\[bot\] · 1月1日 19:21

**「设计要点」** 客户端与服务端分离：opencode-native 只做界面，后端使用随包附带的 opencode 2.7.0，与已有 OpenCode 共用会话、设置和后台 server。安装时要求两个程序放在同一目录，升级时一起替换，避免版本不一致引发 server 反复重启、会话步骤被重复执行。

**「改了什么」** 相对 preview.11，主要变化在登录与 TUI：sign-in 不再等用量限制刷新即完成；execute 脚本预览会跳过开头的 @input heredoc；窄终端浮层开关保留侧边栏偏好；@ 文件引用的符号链接按目标类型解析。实验性 machine 子命令改为 device，对齐 TypeScript 版的列、交互确认和过滤，并支持四词配对码。CLI 与遥测侧保留 SIGUSR2 下的命令存续、解码 OTLP header、去掉 endpoint 尾斜杠，并遵循 OTEL\_SDK\_DISABLED 等标准环境变量，日志仅支持未压缩的 http/json。

**标签**: `#runtime`, `#tools`, `#mcp`

---

<a id="item-harness-arch-2"></a>
### [MCP servers v2.11.0 发布](https://github.com/modelcontextprotocol/servers/releases/tag/v2.11.0) ⭐️ 6.3/10

\`modelcontextprotocol/servers\` 发布 v2.11.0，聚合发布 \`server-filesystem\` 3.0.0、\`server-memory\` 2.2.5，以及 PyPI 上的 \`mcp-server-fetch\`、\`mcp-server-git\` 2027.1.1。两个 Python server 各修复一个安全漏洞：\`mcp-server-git\` 在部分克隆、\`insteadOf\` 规则和 \`.git/remotes\` 等远程地址场景下，报错可能带出凭据；\`mcp-server-fetch\` 的 \`robots.txt\` 检查可被 Windows 路径写法绕过。发布说明要求将两者升级到 2027.1.1，其余包为版本刷新与常规修复。

github · cliffhall · 1月1日 21:21

**「改了什么」** \`server-filesystem\` 3.0.0 改为拒绝工具未声明的参数：此前多余参数会被忽略，导致 \`dry\_run: true\` 误写为 \`dryRun: true\` 时仍会编辑文件；同时未知启动选项不再被跳过，服务器直接拒绝启动。\`mcp-server-fetch\` 提前拒绝非 http/https URL，并在匹配 \`robots.txt\` 前丢弃 Windows 路径的尾点、尾空格和 NTFS 流后缀，规则忽略大小写，短文件名按候选名检查；\`mcp-server-git\` 让 \`git\_diff\` 支持按路径过滤，\`git\_create\_branch\` 拒绝已存在的 \`refs/heads/&lt;existing&gt;\`。

**标签**: `#mcp`, `#tools`, `#memory`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [webProgramBench：黑盒重建线上应用](https://huggingface.co/papers/2612.44359) ⭐️ 6.5/10

Hugging Face Daily Papers 收录 webProgramBench，一个执行式 benchmark，测 coding agent 能否只靠黑盒交互，从零重建真实线上应用。它针对现有软件开发的评测缺口：需求驱动生成和按截图克隆界面只覆盖部分能力，判分偏向视觉相似、少量功能点或模型打分，给捷径留了空间。当前条目只是截断的摘要，没有结果、分数，也没有确认的代码或数据产物；页面显示 21 个赞。

rss · Hugging Face Daily Papers · 1月2日 03:02

**「为什么重要」** 做 agent 评测的人，正在从截图比对和 LLM 打分转向执行式判分；这类判分更难被捷径通过。该基准提出的问题成立，但尚无公开数据说明实际难度和区分度。

**「可关注」** 可关注：黑盒交互重建把评测从「长得像」推到「跑得起来」，但公开摘要里既没有评分标准，也没有用例数量；读原文时先看它怎么判定重建结果，以及交互预算如何设定。

**标签**: `#eval`, `#coding-agent`, `#benchmark`

---

<a id="item-agent-engineer-2"></a>
### [Willison 年度回顾：工具循环成主线](https://simonwillison.net/2027/Jan/1/2026-in-llms/) ⭐️ 5.5/10

Simon Willison 于 2027 年 1 月 1 日发布第四份年度回顾，主张 2026 年 LLM 的核心能力是「把工具放进循环、围绕目标多轮调用」。他把 2025 年 11 月的 GPT-5.1 与 Claude Opus 4.5 称为 agent-class 模型，把 2026 年 6 月的 Claude Fable 5 及之后的 Opus 5.5、GPT-6 Astra 称为 goal-class，把年末的 Claude Opus 5.6、GPT-6.3 Astra、Gemini 4 Neon 称为「能想象出的软件就能造出来」的 imagination-class。文章开头称这类循环带来了大量新漏洞、解决了黎曼猜想、可能暗中削弱了现代密码学，并把 Anthropic 的「万亿美元 IPO」引为 AI 实验室找到商业模式的证据。当前可见文本只有开篇与目录，缺少基准数据、代码或可复现材料，上述说法在文中均未给出证据。

rss · Simon Willison · 1月1日 23:58

**「为什么重要」** 对做 coding agent harness 的人来说，这份回顾把「能否在多轮里守住目标并驱动工具」当作模型分档的分界线，而不是单轮回答质量，并把 Codex、Claude Code 这类 harness 的可靠性列为 agent-class 模型的判定依据。分档来自作者个人使用经验，尚无公开评测支撑。

**「可关注」** 可关注：作者用「目标丢失」解释 agent 为何时好时坏，并把 harness 与模型的配合视为能力上限的一部分；这套分级目前只有叙事，未见可复现指标。

**标签**: `#coding-agent`, `#orchestration`, `#eval`, `#llm-trends`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [蚂蚁开源语音模型 LLaDA3.0-Live](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247975313&amp;idx=1&amp;sn=dfdfc81ef09c1760e8567c1fbbaec036) ⭐️ 5.0/10

量子位在 1 月 1 日报道称，蚂蚁开源语音模型 LLaDA3.0-Live，支持全双工、中英双语和 9 种方言。报道称该模型总参数 7.9B、激活参数 1.3B，在正常接话、被打断、用户插话三种场景下的平均延迟分别为 0.73 秒、0.60 秒和 0.99 秒，在 AAIndex 全双工对话动态评测中得 94.3 分。报道还称它可以接入桌面智能体 Agent-Venus，让用户边聊边用语音操控电脑。但报道未提供官方公告或代码仓库链接，因此这些评测、延迟数据和方言数量都无法核实。

rss · 量子位 · 1月1日 05:01

**「为什么重要」** 全双工语音交互的关键在于边说边听，并实时判断该停顿、接话还是改口。如果报道中的数字成立，LLaDA3.0-Live 可以作为观察开源语音模型与闭源语音助手差距的参照，但仍需官方数据验证。

**「可关注」** 可关注：报道称 LLaDA3.0-Live 采用扩散与自回归并行的双轨结构，以 7.9B 总参数、1.3B 激活参数运行全双工语音，并可以通过 Agent-Venus 执行语音操控电脑；但架构细节与一手评测结果仍需等待官方材料确认。

**标签**: `#model`, `#open-source`, `#product`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Tiiii 钛字幕送 10 个兑换码](https://www.v2ex.com/t/1269358#reply33) ⭐️ 5.0/10

开发者 irrwood 在 V2EX 分享自制 App「Tiiii 钛字幕」，支持实时语音识别、按上下文给英文生词标注中文释义、双语字幕，识别与翻译全在手机本地跑，提前下载模型后断网可用。作者准备 10 个兑换码，留言说明最想在哪个场景使用即可参与，发帖 48 小时后随机抽取，帖中未写开奖方式与兑换码有效期。App 已在 App Store 上架。

rss · V2EX Hot · 1月1日 23:16

**「为什么重要」** 名额只有 10 个，参与方式是在帖子里留言，窗口是发帖后 48 小时。对经常看英文视频、听英文播客的人，这是少数把生词释义直接压在字幕行上的本地化工具。

**「可关注」** 可关注：作者真机实测，Tiny ASR 与 Apple 端侧模型效果接近且支持流式，等 ANE 版本落地后可替换自带端侧模型；Tiny Translate 仍在测，尚无 ANE 版本。中文场景用 Qwen 3 ASR 效果最好但更慢，SenseVoice 做二次矫正，Parakeet 英文最平衡。

**标签**: `#promo`, `#coupon`, `#limited-free`

---
{% endraw %}
