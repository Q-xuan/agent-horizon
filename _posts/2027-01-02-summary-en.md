---
layout: default
title: "Horizon Summary: 2027-01-02 (EN)"
date: 2027-01-02
lang: en
---

{% raw %}
> From 179 items, 7 important content pieces were selected

---

**Agent Harness Architecture**
1. [OpenCode 原生 Rust CLI preview.12 发布](#item-harness-arch-1) ⭐️ 6.3/10
2. [MCP servers v2.11.0 发布](#item-harness-arch-2) ⭐️ 6.3/10

**AI Agent Engineer**
1. [webProgramBench：黑盒交互重建应用评测](#item-agent-engineer-1) ⭐️ 6.5/10
2. [ABForge: post-training LLMs to design controlled ablations](#item-agent-engineer-2) ⭐️ 5.5/10

**AI Daily**
1. [蚂蚁开源 LLaDA3.0-Live 语音模型](#item-ai-daily-1) ⭐️ 5.5/10

**AI Deals**
1. [t.File 2.0：Rust 重写的独立同步盘](#item-ai-deals-1) ⭐️ 5.0/10
2. [Eulerpool 上线免费金融数据 API](#item-ai-deals-2) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [OpenCode 原生 Rust CLI preview.12 发布](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.12) ⭐️ 6.3/10

anomalyco/opencode 发布 \`opencode-native\` \`cli-rs-v0.1.0-preview.12\`，这是用 Rust 编写的 OpenCode 终端客户端预览版，与本轮打包的 \`opencode 2.7.0\`（与 preview.11 相同）共用同一个服务器。本次补丁集中修复登录体验：登录流程不再等待用量上限重新加载；登录后查找账户标签时设置了超时上限，使 \`auth login\` 不再卡住；当 OpenCode Go 可用但没有合适模型时，登录流程会提供模型选择。TUI 现在能原生渲染 \`generate\_text\`、\`generate\_image\`、\`generate\_video\`（含 \`generate.\*\`）和 \`classify\` 调用；实验性的 \`machine\` 子命令改为 \`device\`；四词配对码需要更高版本服务器提供 \`/api/experimental/device\`。官方说明，只有 Linux x64 经过人工交互测试；完整测试套件跑在 Linux 和 Windows CI 上；macOS、Windows、arm64 和 musl 的下载包由 CI 构建并签名/校验，但尚未在每个平台进行人工交互测试。

github · github-actions\[bot\] · Jan 1, 19:21

**「设计要点」** 客户端用 Rust 重写 TUI，复用 OpenCode 已有的服务器和会话状态，并把 \`opencode\` 服务器二进制一起放在 \`~/.opencode/native\` 中，因此它和现有 \`opencode\` 可以在同一会话、设置和后台服务器上互换使用。

**「改了什么」** 相对 \`0.1.0-preview.11\`：CLI 命令在收到 \`SIGUSR2\` 时保持存活，并在 \`exec\` 后重置该信号；OTLP 头会被解码，端点末尾的斜杠会被去掉，并遵循 \`OTEL\_SDK\_DISABLED\`、\`OTEL\_LOGS\_EXPORTER\` 和 \`OTEL\_EXPORTER\_OTLP\_\{LOGS\_,\}\{ENDPOINT,HEADERS,PROTOCOL\}\`（仅未压缩的 \`http/json\` 日志）；ACP 权限相关的统一 diff 处理在大型编辑上设置了上限；生成的类型和标志与 \`full\_codemode\` 默认开启、\`\{ disabled: true \}\` 禁用继承 MCP 服务器、browser tunnel 移入 core、双键 device 能力等同步。

**Tags**: `#tools`, `#runtime`, `#client`

---

<a id="item-harness-arch-2"></a>
### [MCP servers v2.11.0 发布](https://github.com/modelcontextprotocol/servers/releases/tag/v2.11.0) ⭐️ 6.3/10

modelcontextprotocol/servers v2.11.0 publishes @modelcontextprotocol/server-filesystem 3.0.0, @modelcontextprotocol/server-memory 2.2.5, and CalVer 2027.1.1 of mcp-server-git and mcp-server-fetch; server-everything, server-sequential-thinking and mcp-server-time stay unchanged. Two advisories are fixed, one per Python server: GHSA-767g-jfjh-q6cm \(a credential could still surface in a Git error message\) and GHSA-787h-3pcj-2q7j \(a Windows path spelling got past robots.txt\). Affected versions through 2026.12.25 must move to 2027.1.1. filesystem 3.0.0 carries two breaking changes: tools refuse an argument they do not declare, and the server refuses to start on an unknown CLI option.

github · cliffhall · Jan 1, 21:21

**「What changed」** filesystem 3.0.0: undeclared tool arguments are refused instead of ignored, so \`edit\_file\` with \`dry\_run: true\` in place of \`dryRun: true\` no longer edits the file \(\#6045\); a mistyped \`--readonly\` now stops startup instead of being skipped with a warning, and directory names starting with a dash must follow \`--\` or a path \(\#6068\). Also: \`edit\_file\` computes one line diff per call \(\#6055\), \`read\_media\_file\` and file resources are bounded \(\#6036\), excludePatterns names without \`\*\` match literally \(\#6057\), search\_files patterns starting with \`\#\` or \`\!\` are treated as names \(\#6063\), and minimatch 11.0.25 or later is required \(\#6077\). mcp-server-git 2027.1.1 completes GHSA-wmqp-mjqx-wrvr by withholding every address a remote can resolve to, including \`insteadOf\`-built ones and remotes defined in \`.git/remotes\` or \`.git/branches\`; it also fixes \`git\_show\` on merge commits and submodule paths, non-UTF-8 index paths, plain-date \`git\_log\`, and duplicate branch creation, and adds path limiting to \`git\_diff\`. mcp-server-fetch 2027.1.1 strips trailing dots and spaces and the default NTFS stream suffix before robots.txt matching, checks short names such as \`/PRIVAT~1\` against expansions, matches rules case-insensitively, and refuses non-http\(s\) URLs up front — the check can now refuse pages the rules allow, and applies only to model-started fetches. memory 2.2.5 makes \`search\_nodes\` match sigma in any form \(\#6053\).

**Tags**: `#mcp`, `#tools`, `#memory`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [webProgramBench：黑盒交互重建应用评测](https://huggingface.co/papers/2612.44359) ⭐️ 6.5/10

Hugging Face Daily Papers 收录了 webProgramBench，一个基于执行的基准，用来测 coding agent 能否只靠黑盒交互，从零重建真实线上应用。作者的出发点是现有软件开发基准的局限：需求驱动生成与截图克隆只覆盖部分能力，评分偏重视觉相似度、少量功能检查或模型判定，留出可投机的通路。论文摘要写道，该基准要求 agent 主动探索目标应用，但所给摘录在处截断：没有任务数量、基线成绩和评分方法细节。HF 条目当前 21 个赞，属于弱信号。

rss · Hugging Face Daily Papers · Jan 2, 03:34

**「为什么重要」** 对做 coding agent 评测的人来说，它把「重建一个完整应用」从截图对比推到执行层面，这正是现有 agent 基准普遍回避的一段。是否真的堵住作者所说的捷径，目前无法判断：摘录里没有结果，也没有评分细则。

**「可关注」** 可关注：论文自称执行式评测能消除视觉相似度与模型判定带来的捷径，但材料未给出评分方法，需读全文核对执行判据到底怎么定。

**Tags**: `#eval`, `#coding-agent`, `#benchmark`

---

<a id="item-agent-engineer-2"></a>
### [ABForge: post-training LLMs to design controlled ablations](https://huggingface.co/papers/2612.49973) ⭐️ 5.5/10

ABForge formulates controlled ablation design as two tasks, Ablation Objective Identification and Ablation Experiment Synthesis, and trains Qwen-3-8B to reconstruct complete ablation specifications from papers, including baselines and protocol details the ablation section leaves out. Reasoning traces are synthesized with an audit loop: a generator that sees only the task input drafts an answer, and an auditor that sees the full paper critiques it. Training runs SFT on those traces, then GRPO with task-specific rewards. The HF Daily Papers listing has 27 upvotes, and the supplied abstract truncates mid-sentence at &quot;yielding ABForge-&quot;, with no datasets, baselines, or evaluation numbers included, so any reported gain is unverified here.

rss · Hugging Face Daily Papers · Jan 2, 03:34

**「为什么重要」** Writing a controlled ablation means deciding what to test and changing only that factor, which is a routine but costly step in empirical ML. ABForge targets that step as a trained skill rather than a prompting trick. Whether the resulting model performs well enough to use is not established by the material provided.

**「可关注」** 可关注：the generator/auditor split, where the drafter never sees the full paper and the critic always does, is the part most portable to other synthesis pipelines; the excerpt provides no ablation or comparison numbers to judge how well it works.

**Tags**: `#eval`, `#orchestration`, `#research-automation`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [蚂蚁开源 LLaDA3.0-Live 语音模型](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247975313&amp;idx=1&amp;sn=dfdfc81ef09c1760e8567c1fbbaec036) ⭐️ 5.5/10

量子位报道，蚂蚁开源了全双工语音模型 LLaDA3.0-Live。该模型总参数 7.9B，每次推理激活 1.3B，采用扩散与自回归并行的架构。报道称，它在 AAIndex 的全双工对话动态评测中得到 94.3 分，在 Full-Duplex-Bench v3 的任务委派评测中得到 53.0%，两项成绩均为开源模型第一。三项延迟分别为 0.73 秒（接话）、0.60 秒（被打断后停下）和 0.99 秒（插话后续聊）。模型支持中英双语、9 种方言、8 种情绪和 11 种非语言表达，媒体还演示了它与桌面智能体 Agent-Venus 配合，让用户用语音操控电脑的原型。该报道未见蚂蚁官方公告或模型卡链接，因此开源范围、延迟和评测数字都无法由一手来源核验，且行文偏宣传。

rss · 量子位 · Jan 1, 05:01

**「为什么重要」** 全双工语音交互的评测和延迟数据此前多由闭源厂商自行公布；如果这次开源属实，可复现的基线就会向下延伸到 1.3B 激活参数这一量级，同时把语音层与桌面智能体的委派链路放在一个原型里展示。

**「可关注」** 可关注：语音模型与 Agent-Venus 之间的委派接口设计，以及扩散与自回归两条路径在同一条因果时间线上如何处理打断与改口；相关数字目前仍需等待官方模型卡和技术报告核对。

**Tags**: `#model`, `#lab`, `#open-source`, `#product`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [t.File 2.0：Rust 重写的独立同步盘](https://www.v2ex.com/t/1269231#reply42) ⭐️ 5.0/10

qiuai 把同步盘功能从钛盘（tmp.link）拆出，独立做成 t.File 2.0，同步核心用 Rust 重写，客户端 UI 也一并重做。官方提供 Windows、macOS、Linux、iOS、Android 原生客户端，以及约 40 MB 的单容器 NAS Docker 镜像，扫码即可完成配置。文件只保存在用户自己的硬盘上，不上传云端，因此没有云端容量上限；个人同步免费，自带 1 个同步盘，设备之间直连不限速，直连不通时由免费的基础中继兜底。终身 Pro 一次买断 30 元，包含最多 100 个同步盘、共享盘协作，以及每月 10 G 高速中继流量；共享协作由盘主付费，被邀请的免费账号也能加入。账号体系与钛盘完全独立，可用邮箱、Apple 或 Google 注册；作者会在本帖回复里抽 10 位送终身 Pro 兑换码，要求留下 base64 邮箱，未给出截止时间。

rss · V2EX Hot · Jan 1, 04:32

**「为什么重要」** 现在就能免费下载试用；因为文件不经过云端，所以没有额度会用尽；付费只换取更多同步盘数量、共享协作和更快的中继流量。此外，本帖还有 10 个终身 Pro 兑换码赠出，未标明截止时间；而且只要盘主是 Pro，就能把免费账号的用户拉进共享盘。

**「可关注」** 可关注：这是通用文件同步工具，不是 AI 或开发者 API。帖子没有写清免费档可用多少台设备、个人免费是否设有期限，以及外网直连不通时免费基础中继的实际速度。想领取 Pro 兑换码，需要在帖子回复里公开 base64 邮箱。

**Tags**: `#free-tier`, `#promo`, `#self-hosted`, `#sync`

---

<a id="item-ai-deals-2"></a>
### [Eulerpool 上线免费金融数据 API](https://eulerpool.com/financial-data-api) ⭐️ 5.0/10

Eulerpool 在 Show HN 发布 Financial Data API，宣称可免费获取全球 10 万+ 股票与加密资产的实时数据。发帖人称覆盖范围“对标 Bloomberg 全部能力”，这属于未经核实的宣传说法。帖中未说明免费额度、速率限制、是否需要 API key 或绑卡，也未给出截止时间，实际能免费用到多少仍是未知数。

rss · HN Free API / Credits · Jan 1, 06:25

**「为什么重要」** 如果免费访问属实，覆盖 10 万+ 股票与加密资产的实时数据对做回测和行情面板的人值得先收藏。但帖中没有给出免费层的具体边界，价值尚无法确认。

**「可关注」** 可关注：接入前先查清免费额度、速率限制，以及是否要 API key 或绑卡。发帖人没提这些，最好自己验证再动手。

**Tags**: `#free-tier`, `#api`, `#limited-free`

---
{% endraw %}
