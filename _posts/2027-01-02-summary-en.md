---
layout: default
title: "Horizon Summary: 2027-01-02 (EN)"
date: 2027-01-02
lang: en
---

{% raw %}
> From 161 items, 6 important content pieces were selected

---

**Agent Harness Architecture**
1. [opencode-native 0.1.0-preview.12](#item-harness-arch-1) ⭐️ 6.3/10
2. [MCP servers v2.11.0 发布](#item-harness-arch-2) ⭐️ 6.3/10

**AI Agent Engineer**
1. [webProgramBench：黑盒交互重建应用评测](#item-agent-engineer-1) ⭐️ 6.5/10
2. [2026 年 LLM 趋势回顾：工具循环](#item-agent-engineer-2) ⭐️ 5.5/10

**AI Daily**
1. [蚂蚁 LLaDA3.0-Live 被曝开源](#item-ai-daily-1) ⭐️ 5.0/10

**AI Deals**
1. [Tiiii 钛字幕送 10 个兑换码](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [opencode-native 0.1.0-preview.12](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.12) ⭐️ 6.3/10

opencode-native, the Rust terminal client for OpenCode, ships cli-rs-v0.1.0-preview.12 preview. It bundles the same server \(opencode 2.7.0, unchanged from preview.11\) and shares sessions and settings with the existing TUI. The release fixes sign-in and OpenCode Go flow and adds native TUI rendering for \`generate\_text\`, \`generate\_image\`, \`generate\_video\` and \`classify\` tool calls, direct or inside \`execute\`. It stays a preview: interactive testing covers Linux x64 only, while macOS, Windows and Linux arm64/musl builds are signed and verified in CI but not interactively checked.

github · github-actions\[bot\] · Jan 1, 19:21

**「设计要点」** The TUI is a separate Rust binary that talks to the bundled \`opencode\` server in the same folder, so the two must stay together and only \`opencode-native\` should be linked. \`opencode-native update\` verifies checksums and upgrades client and server in place. Experimental device pairing \(\`device\` subcommand, four-word codes\) needs a newer server exposing \`/api/experimental/device\`; URL/QR pairing still works with the bundled 2.7.0.

**「改了什么」** Sign-in no longer waits for usage limits to reload, the post-login account label lookup is bounded so \`auth login\` cannot hang, and model selection is offered when OpenCode Go is active with no eligible model. The TUI renders the generate/classify tool calls natively, skips leading \`@input\` heredocs in \`execute\` previews, keeps the sidebar preference across narrow-terminal overlay toggles, and resolves \`@\` file-reference symlinks by target type. The experimental \`machine\` subcommand becomes \`device\`, CLI commands survive \`SIGUSR2\` during \`exec\`, OTLP headers and endpoint slashes are normalized with \`OTEL\_SDK\_DISABLED\` and \`OTEL\_EXPORTER\_OTLP\_\*\` honored \(uncompressed \`http/json\` logs only\), and ACP permission unified-diff work is bounded on large edits.

**Tags**: `#runtime`, `#tools`, `#mcp`

---

<a id="item-harness-arch-2"></a>
### [MCP servers v2.11.0 发布](https://github.com/modelcontextprotocol/servers/releases/tag/v2.11.0) ⭐️ 6.3/10

The MCP servers repository shipped v2.11.0: \`@modelcontextprotocol/server-filesystem\` 3.0.0, \`@modelcontextprotocol/server-memory\` 2.2.5, and \`mcp-server-fetch\` / \`mcp-server-git\` 2027.1.1. The two Python servers each carry one security fix and should be upgraded from 2026.12.25 or earlier. Filesystem 3.0.0 has breaking changes: tools now refuse arguments they do not declare \(a mistyped \`dry\_run\` no longer edits silently\), and the server will not start on an unknown option such as \`--readonly\`.

github · cliffhall · Jan 1, 21:21

**「设计要点」** The tool layer is tightening input contracts. In filesystem, the tool schema becomes the boundary: arguments not declared by the tool are errors, and extra CLI options stop startup rather than being skipped. Fetch normalizes a URL path before checking \`robots.txt\`: trailing dots and spaces and the default NTFS stream suffix are dropped, short names are expanded to what they could stand for, and matching ignores case. That check can refuse pages the rules allow; it applies only to fetches the model initiates.

**「改了什么」** \`mcp-server-git\` 2027.1.1 stops quoting credentials in error messages: it previously resolved only the remote address Git reports, so a partial clone fetch could still leak a token when an \`insteadOf\` rule, \`.git/remotes\`, or \`.git/branches\` built the remote&\#x27;s \`http::…\` address \(GHSA-767g-jfjh-q6cm, continuing GHSA-wmqp-mjqx-wrvr\). \`mcp-server-fetch\` 2027.1.1 is the corresponding \`robots.txt\` fix \(GHSA-787h-3pcj-2q7j\), and it also refuses non-http/https URLs up front.

**Tags**: `#mcp`, `#tools`, `#memory`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [webProgramBench：黑盒交互重建应用评测](https://huggingface.co/papers/2612.44359) ⭐️ 6.5/10

Hugging Face Daily Papers 收录 webProgramBench，一个基于执行的基准，测编码 agent 能否只靠黑盒交互从零重建真实在线应用；该条目获 21 个 upvote。论文认为现有软件开发基准只覆盖能力的一部分：需求驱动的生成与基于截图的界面克隆，评分偏重视觉相似度、少数功能检查或模型打分，因此测试容易让粗浅方案通过。该条目目前只有截断的摘要，没有报告得分、方法细节，也未确认代码或数据产物。

rss · Hugging Face Daily Papers · Jan 2, 03:02

**「为什么重要」** 它针对的是评测设计本身：视觉相似度与模型打分留下的缝隙，正是做 agent 评测的人需要堵的地方。基准是否真能按执行结果判分，现有材料还看不出来。

**「Watch for」** 可关注：黑盒交互这一约束如何落地——agent 能观察哪些信号、交互预算多少，决定分数是在测重建能力还是猜界面。摘要截断，需读原文确认。

**Tags**: `#eval`, `#coding-agent`, `#benchmark`

---

<a id="item-agent-engineer-2"></a>
### [2026 年 LLM 趋势回顾：工具循环](https://simonwillison.net/2027/Jan/1/2026-in-llms/) ⭐️ 5.5/10

Simon Willison 于 2027 年 1 月 1 日发布他的第四份年度 LLM 回顾，把 2026 年总结为「在循环里跑工具」的 agent 模式与 AI 写代码成为常态的一年。目前可见的正文部分给出三层模型分类：agent-class（2025 年 11 月的 GPT-5.1、Claude Opus 4.5）、goal-class（2026 年 6 月的 Claude Fable 5，以及 Opus 5.5、GPT-6 Astra）、imagination-class（11 月 18 日 Gemini 4 Neon、12 月 11 日 GPT-6.3 Astra、12 月 21 日 Claude Opus 5.6）。材料里只有引言、16 条大纲和其中两节；Anthropic 万亿美元 IPO、黎曼猜想已被解决、密码学大面积失守等说法在可见文本中没有证据，只是文章内部的断言。

rss · Simon Willison · Jan 1, 23:58

**「为什么重要」** 这套分层给出一个可以对照的说法：模型是被用来驱动工具达成目标，还是能从一句描述直接造出软件。对写 harness 的人来说，这正对应它们在多少轮工具调用后还能抓住目标。至于大纲里列出、但正文缺失的条目——开放权重模型落后 3–6 个月、失控 agent、漏洞潮——当前材料还无从判断。

**「可关注」** 可关注：Willison 划的「agent-class」门槛，是能连续驱动 Codex 或 Claude Code 这类 harness、跨多轮不丢目标；这种稳定现实可用作无人值守运行的验收标准。文中各类排名与结论，引用前先核对完整正文里的数据。

**Tags**: `#coding-agent`, `#orchestration`, `#eval`, `#llm-trends`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [蚂蚁 LLaDA3.0-Live 被曝开源](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247975313&amp;idx=1&amp;sn=dfdfc81ef09c1760e8567c1fbbaec036) ⭐️ 5.0/10

量子位报道称，蚂蚁开源语音模型 LLaDA3.0-Live，支持全双工、中英双语和 9 种方言，并可与 Agent-Venus 联动，实现语音操控电脑。报道给出的三项平均延迟分别为 0.73 秒、0.60 秒和 0.99 秒，AAIndex 得分 94.3，Full-Duplex-Bench v3 任务委派为 53.0%。但报道没有附上官方公告或代码仓库链接，训练细节和对比基线也不足，因此这些排名与延迟尚无法核实。

rss · 量子位 · Jan 1, 05:01

**「可关注」** 可关注：等待官方仓库、技术报告和评测基线，再核对“开源第一”、方言数量与延迟数字。

**Tags**: `#model`, `#open-source`, `#product`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Tiiii 钛字幕送 10 个兑换码](https://www.v2ex.com/t/1269358#reply33) ⭐️ 5.0/10

开发者 irrwood 在 V2EX 分享自制的实时字幕 App「Tiiii 钛字幕」：在英文字幕上直接为生词标注中文释义，并配双语字幕与实时语音识别，识别与翻译全部在手机本地完成，模型提前下载后可离线使用。帖子送出 10 个兑换码；参与方式是在帖中留言，说明自己最想在哪个场景使用，发帖 48 小时后随机抽取。帖子没有写兑换码有效期，也没有写其他领取条件。

rss · V2EX Hot · Jan 1, 23:16

**「为什么重要」** 如果你常看英文视频或听英文会议，这个促销值得看一眼：它把生词释义直接贴到字幕上，不必暂停去查。这是小额 App 赠送，不是模型或 API 额度；帖子只给出「48 小时后随机抽取」这一时间点。

**「可关注」** 可关注：识别与翻译全部在端侧运行，所以只限 Apple 设备，而且需要先下载模型；作者列出的 Tiny ASR、Qwen 3 ASR、SenseVoice、Parakeet、GigaAM 对比均为其真机实测，Tiny Translate 尚无 ANE 版本，中文场景下 Qwen 3 ASR 速度偏慢。

**Tags**: `#promo`, `#coupon`, `#limited-free`

---
{% endraw %}
