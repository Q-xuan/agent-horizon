---
layout: default
title: "Horizon Summary: 2026-12-31 (EN)"
date: 2026-12-31
lang: en
---

{% raw %}
> From 177 items, 6 important content pieces were selected

---

**Agent Harness Architecture**
1. [gemini-cli v0.76.0 nightly 加固沙箱与权限](#item-harness-arch-1) ⭐️ 6.8/10
2. [OpenCode native preview.11 发布](#item-harness-arch-2) ⭐️ 6.8/10
3. [Cloudflare Agents 0.39.0 released](#item-harness-arch-3) ⭐️ 5.8/10

**AI Agent Engineer**
1. [DECAF：预算约束下的成本感知 Agent 规划](#item-agent-engineer-1) ⭐️ 6.0/10

**AI Daily**
1. [Sand.ai open-sources MAGI-2, a 480B-parameter video model](#item-ai-daily-1) ⭐️ 5.0/10

**AI Deals**
1. [Korgino 送 30 个 Mac 翻译终身 License](#item-ai-deals-1) ⭐️ 7.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [gemini-cli v0.76.0 nightly 加固沙箱与权限](https://github.com/google-gemini/gemini-cli/releases/tag/v0.76.0-nightly.20261230.g4b0312ccb) ⭐️ 6.8/10

google-gemini/gemini-cli published v0.76.0-nightly.20261230.g4b0312ccb on 2026-12-31, an auto-cut nightly by gemini-cli-robot. The batch concentrates on permission and sandbox hardening: folder trust now applies to project sandbox files with adjusted launch defaults \(\#30917\), shell file reads outside the workspace require confirmation \(\#31036\), headless \`exit\_plan\_mode\` can no longer escalate to YOLO \(\#31123\), and shell policy checks handle ANSI-C quoting plus parsed substitutions \(\#31126\). Local subagent execution is hardened with better failure feedback \(\#30851\), and initial IDE trust is synchronized before workspace trust is evaluated \(\#30890\). CI changes cover chained E2E workflow context validation and fork gating \(\#30995\) and moving npm publishing to the OSS Exit Gate \(\#31018\); the release notes carry PR titles only, with no design rationale or breaking-change notes.

github · gemini-cli-robot · Dec 31, 00:15

**「Design notes」** The permission model layers folder trust at sandbox launch, per-action confirmation for shell file reads outside the workspace, and string-level policy parsing that now accounts for ANSI-C quoting and parsed substitutions. Headless plan mode is capped so it cannot silently promote to YOLO, and IDE trust is resolved before workspace trust is evaluated.

**「What changed」** Compared with nightly 20261218.gd2cc59adf, this cut adds folder trust for project sandbox files, out-of-workspace read confirmation, subagent execution hardening, the headless \`exit\_plan\_mode\` escalation fix, and quote-aware shell policy checks. Two first-time contributors landed in this window: @msuozzo \(\#30978\) and @zarturod \(\#31018\).

**Tags**: `#sandbox`, `#permissions`, `#subagents`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [OpenCode native preview.11 发布](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.11) ⭐️ 6.8/10

OpenCode 发布 \`opencode-native\` \`0.1.0-preview.11\`；这是用 Rust 编写的 OpenCode 新终端客户端，随包附带 \`opencode\` 2.7.0 server（上一版为 2.6.7）。相对 preview.10，本次改动集中在登录与接入流程：连接选择器与设备授权改进、\`Recommended\` OAuth 徽章、控制台 API key 链接、在非 SSH/无头 Linux 环境下自动打开浏览器，以及检查已连接 provider 时忽略 MCP 连接和发生错误的连接；新增 Claude Agent 设置对话框与就绪检查。TUI 侧新增同一步骤中工具仍在运行时显示已完成的回复文本，并允许回滚消息但保留文件改动；CLI 侧隐藏 \`opencode login\`，日志中不再出现 secret flag 值。仅 Linux x64 做过交互式运行，Linux 与 Windows 在 CI 跑完整测试套件；macOS、Windows 与 arm64/musl 产物只在 CI 构建并签名验证，未逐平台手测。

github · github-actions\[bot\] · Dec 30, 21:05

**「设计要点」** \`opencode-native\` 是独立 Rust 客户端，与现有 \`opencode\` TUI 共用同一个 server，两者共享会话、设置与后台 server，可来回切换。下载包内 \`opencode\` server 与客户端同目录放置，升级时由 \`opencode-native update\` 一起就地更新。若已有 \`opencode\` 版本低于 2.7.0，两边会各自按自身版本重启 server；会话会自动续上，但模型可能重跑原步骤。

**「改了什么」** 新增认证与引导：\`/connect\` 提示、\`/usage\` 内的 \`sign in\` 动作、\`Free usage limit reached\` 与余额文案更新，以及 Go upsell 结账竞态的等待/轮询、重试修复。TUI 侧把 \`/side\` 作为 \`/btw\` 别名，server 创建的 \`/btw\` 侧线程不再进入 session 列表、\`/open\` 与 pins。CLI 侧新增 \`console\`/\`zen\`/\`go\` 别名与 \`active\`、\`re-auth required\` 标记，插件加载超时时直接失败，不再打印残缺 catalog。

**Tags**: `#runtime`, `#mcp`, `#tools`

---

<a id="item-harness-arch-3"></a>
### [Cloudflare Agents 0.39.0 released](https://github.com/cloudflare/agents/releases/tag/agents%400.39.0) ⭐️ 5.8/10

Cloudflare released agents 0.39.0, adding compatibility with Pi 1.12 alongside 1.11 and capnweb 0.13 alongside 0.12, so apps no longer bundle a duplicate capnweb copy. \`ai.decision\(\)\` now offers Clef 2 and Clef Omni and accepts more than four images; Clef Omni also takes audio and video. The release removes legacy \`agents/schedule\`, \`agents/ai-\*\` and \`agents/experimental/webmcp\` import paths and pins the exact \`@modelcontextprotocol/sdk\` peer dependency to 1.32.3. It also fixes Workers AI reply limits, Think and AI Chat handling, and dropped voice utterances.

github · github-actions\[bot\] · Dec 30, 14:50

**「What changed」** This version adds Pi 1.12 and capnweb 0.13 compatibility, Clef 2/Omni support in \`ai.decision\(\)\`, and longer Workers AI replies when no \`maxTokens\` is set. It removes deprecated schedule and chat import paths plus the experimental WebMCP entry point, and fixes chat, voice and MCP authorization behavior; upgraders must follow the rename, peer-dependency and \`Browser.close\(\)\` notes.

**Tags**: `#runtime`, `#tools`, `#harness`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [DECAF：预算约束下的成本感知 Agent 规划](https://huggingface.co/papers/2612.47551) ⭐️ 6.0/10

Hugging Face Daily Papers 收录了 DECAF（论文编号 2612.47551）。这是一种预算约束下的成本感知 Agent 规划方法：它在同一预算下协调三个决策，即在扩展计划图之前先为执行预留资金，为可行路径定价，并在进度明显落后于预测时请求修复。在五个基准上，各控制器只能看到公开任务、观测和自身历史，并且每次在线调用都计入成本；与在同等调参预算下选出的基线相比，DECAF 花费更少，其中四个基准的原生成功率上升，第五个持平。在另一项不设上限、与固定宽度 TAPE 的对比中，它以 0.65 倍的 token 成本取得平均 4.2 个百分点的准确率提升；作者还重放了 100 次 AppWorld 决策，以说明选择性修复何时起作用。目前这只是摘要级条目、HF 点赞为 0，没有代码或可复现产物。

rss · Hugging Face Daily Papers · Dec 31, 00:00

**「为什么重要」** 规划搜索本身会消耗预算，而预算控制是许多 Agent harness 的薄弱点。DECAF 把执行预留、路径定价和选择性重规划放进同一预算，这在思路上与每次在线调用都计入成本的系统直接相关。目前只有摘要和基准数字，还没有方法细节或发布代码，因此收益大小和可复现性尚不清楚。

**「可关注」** 可关注：0.65 倍 token 成本、4.2 个百分点的增益，是在不设上限、与固定宽度 TAPE 的对比中报告的，而原生对比是四个基准上升、一个基准持平。引入预算机制前，先核实这两条基线各自的设置。

**Tags**: `#orchestration`, `#eval`, `#harness`, `#observability`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Sand.ai open-sources MAGI-2, a 480B-parameter video model](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651084024&amp;idx=1&amp;sn=5ad4d020dd93269779be1b3c017ad01c) ⭐️ 5.0/10

Sand.ai opened the weights and inference code of its flagship video model MAGI-2 on December 29; the repository links are github.com/SandAI-org/MAGI-2 and huggingface.co/sand-ai/MAGI-2. The base model has about 480 billion parameters, activates roughly 27 billion parameters per inference, and its BF16 main weights take up about 965 GB. It supports multimodal reference input and synchronized audio-video generation. The report compares this version with the August MAGI-2 Preview, which had about 114 billion parameters and about one-quarter of the current parameter count; it says the pretraining corpus was expanded to 4 trillion tokens. Sand.ai&\#x27;s own blind-test statistics on Artificial Analysis put the average Elo score at 1150.3, up from 998.5 for Preview, and the article says the model ranked first on audio image-to-video for over ten days after its November 25 release and was seventh as of December 28. The excerpt cuts off before license terms or detailed benchmark conditions, so those details cannot be checked here.

rss · 机器之心 · Dec 30, 04:00

**「为什么重要」** Models at the several-hundred-billion-parameter scale that are also open for modification and continued training remain rare, and speedup work done on smaller models does not automatically transfer to that scale. A released 480B video model gives outside researchers an inspectable target for those experiments. Sand.ai&\#x27;s own MagiAttention is an earlier example of the same pattern: Sand.ai published it to address uneven load across GPUs during video training; NVIDIA later integrated it into its training framework, and MiniMax used it to build sparse-attention parallelism for M4.

**「可关注」** 可关注：MAGI-2&\#x27;s released weights and inference code, and the reported activation of about 27 billion of 480 billion parameters per inference. The gap between total and active parameters is the lever for inference-cost work. The article also describes one case where access to the model&\#x27;s internals mattered: NVIDIA researchers pruned a MiniMax H3 decoder from 36 layers to 24 with Claude Code; after distillation and operator optimization, 720p decoding became 13.7 times faster, and they traced periodic frame darkening to special summary tokens that lacked segment time markers. Adding those markers cut the brightness deviation from about 20 gray levels to under 2. Calling an API lets you locate the dark frames, but it does not let you examine that kind of internal layer. Elo figures come from Sand.ai&\#x27;s own statistics and have not been independently verified here.

**Tags**: `#model`, `#open-source`, `#industry`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Korgino 送 30 个 Mac 翻译终身 License](https://www.v2ex.com/t/1268781#reply71) ⭐️ 7.0/10

V2EX 用户 irvinglove 放出 Mac 翻译工作台 Korgino 的 30 个终身 License，激活码全部公开列在帖子代码块里。一个码可绑定 3 台 Mac，超出会踢掉最先绑定的机器，也可自行解绑。兑换走官网购买页 store.sliiu.app/products/korgino，先到先得，兑完为止，帖子里没写截止时间。产品用纯 Swift（AppKit + SwiftUI，无 Electron）写，功能包括按住 Fn 语音输入、连按三下空格翻译、划词翻译、双路会议实时双语字幕、离线声纹，发出前还可由 SecretCover 在本地自动脱敏；支持 40+ AI 服务与 Ollama 离线运行。作者声明没有遥测、没有统计、没有数据传输，只保留激活用的授权验证。

rss · V2EX Hot · Dec 30, 06:46

**「为什么重要」** 送出去的是终身授权，不是限时试用；激活码公开在帖子里，不用抽奖也不用申请。同时支持 Ollama 本地运行，不想为翻译服务付费的人也能直接用。这是终端应用的授权，不是模型或 API 额度。

**「可关注」** 可关注：每个码最多绑定 3 台 Mac，超出会踢掉最先绑定的机器，如果多台 Mac 都要用，需要手动解绑。激活码公开列出，可能已被兑完，作者让没抢到的人留邮箱。

**Tags**: `#promo`, `#limited-free`, `#license-giveaway`

---
{% endraw %}
