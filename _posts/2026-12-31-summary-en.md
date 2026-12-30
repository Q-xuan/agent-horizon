---
layout: default
title: "Horizon Summary: 2026-12-31 (EN)"
date: 2026-12-31
lang: en
---

{% raw %}
> From 186 items, 9 important content pieces were selected

---

**Agent Harness Architecture**
1. [OpenAI 开发者 2025 年度回顾](#item-harness-arch-1) ⭐️ 6.3/10
2. [cloudflare/agents 0.39.0 发布](#item-harness-arch-2) ⭐️ 5.8/10
3. [OpenCode Rust 客户端 0.1.0-preview.11](#item-harness-arch-3) ⭐️ 5.8/10

**AI Agent Engineer**
1. [HF Daily Paper: Agents Edit Weights Without Gradients](#item-agent-engineer-1) ⭐️ 7.0/10
2. [Ruler-SI：按噪声自适应分配验证预算](#item-agent-engineer-2) ⭐️ 6.0/10
3. [HyperCLOVA X OMNI 发布多模态 Agent 模型](#item-agent-engineer-3) ⭐️ 6.0/10
4. [FocalRL 长程信用分配](#item-agent-engineer-4) ⭐️ 6.0/10

**AI Daily**
1. [Sand.ai 开源 MAGI-2 视频模型](#item-ai-daily-1) ⭐️ 5.0/10

**AI Deals**
1. [RateZip 免费零鉴权 MCP 利率数据](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [OpenAI 开发者 2025 年度回顾](https://developers.openai.com/blog/openai-for-developers-2025) ⭐️ 6.3/10

OpenAI 开发者博客发布 2025 年度回顾：今年主线是 agent-native API 与「reasoning 成为核心旋钮」。官方点名的组件包括 Responses API、Agents SDK、AgentKit、Codex CLI、GPT-5.2-Codex，以及多模态输入输出（PDF、图像、音频、视频）和评测/grader/微调闭环。文中还提到一处变更：2026 年 9 月 5 日移除 Codex MCP server，需按迁移指引改造集成。全文停留在能力盘点层面，未给出实现细节或破坏性变更清单。

rss · OpenAI Developer · Dec 30, 00:00

**「设计要点」** 运行时侧给出的是抽象：Responses API 承担多模态输入输出、reasoning 控制与摘要、reasoning 期间的工具调用；状态由 Conversation state 与 Conversations API 负责可回放的持久线程，外部上下文走 Connectors 与 MCP server。Codex 侧以沙箱与审批模式保留人工介入，支持 AGENTS.md 与 MCP，并曾支持把 CLI 作为 MCP server 由 Agents SDK 编排（该 MCP server 已于 2026 年 9 月 5 日移除）。

**Tags**: `#tools`, `#planning`, `#runtime`, `#agents`

---

<a id="item-harness-arch-2"></a>
### [cloudflare/agents 0.39.0 发布](https://github.com/cloudflare/agents/releases/tag/agents%400.39.0) ⭐️ 5.8/10

cloudflare/agents 0.39.0 is an incremental compatibility release. It accepts Pi 1.12 alongside 1.11 and \`capnweb\` 0.13 alongside 0.12, so an app on the newer \`capnweb\` no longer bundles a second copy. \`ai.decision\(\)\` now suggests Clef 2 and Clef Omni; image input is no longer capped at four, and Clef Omni also takes audio and video. The release is breaking on imports: \`agents/schedule\` \(deprecated since 0.22.0\) must move to \`agents/schedules/parser\`, four chat paths that only threw since 0.3.2 are gone in favor of \`@cloudflare/ai-chat\`, and the experimental \`agents/experimental/webmcp\` entry point and \`registerWebMcp\(\)\` are removed.

github · github-actions\[bot\] · Dec 30, 14:50

**「设计要点」** Model calls go through \`ai.decision\(\)\` and AI Gateway dynamic routes; a dynamic route whose targets are all Workers AI now applies Workers AI request settings only when opted in via \`ai\(&quot;dynamic/&lt;route&gt;&quot;, \{ workersAI: true \}\)\`. WebMCP tool registration moves out of the SDK and into page code via \`document.modelContext.registerTool\(\)\`, following the draft&\#x27;s shift from \`navigator.modelContext\`.

**「改了什么」** Beyond the compatibility bumps, Workers AI replies via \`agents/models/pi-ai\` and the Pi harness no longer stop at 256 tokens when \`maxTokens\` is unset \(Llama, Mistral, gpt-oss, Granite, Qwen 2.5\). \`WorkersAINova3STT\` keeps utterances that Deepgram never marks final, and MCP sign-in links are issued to every concurrent authorization request. Chat fixes: stopping a Think turn hands \`onChatResponse\` the stored partial reply instead of an empty message, per-chunk metadata no longer copies the message each time, and long tool output is no longer truncated mid-emoji. \`Browser.close\(\)\` now ends an in-progress launch, so a waiting \`resolve\(\)\` or \`connect\(\)\` rejects. \`sanitizeMessageForPersistence\(\)\` runs on incoming user messages again, \`@modelcontextprotocol/sdk\` moves to exact peer 1.32.3, and pre-upgrade \`Last-Event-ID\` values get a 400 from \`WorkerTransport\` with an \`eventStore\`.

**Tags**: `#runtime`, `#tools`, `#models`

---

<a id="item-harness-arch-3"></a>
### [OpenCode Rust 客户端 0.1.0-preview.11](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.11) ⭐️ 5.8/10

Anomaly 发布 \`opencode-native\` 的 \`cli-rs-v0.1.0-preview.11\`，这是 OpenCode 的 Rust 终端客户端预览版，复用同一套 server，包内自带 \`opencode 2.7.0\`（preview.10 为 2.6.7）。本版集中在登录与引导：\`/connect\` picker 支持搜索关键词、OAuth 项加 \`Recommended\` 徽标、控制台 API key 链接、在非 SSH/headless Linux 下自动打开浏览器，并新增 Claude Agent 的配置对话框和就绪检查；检查已连接 provider 时忽略 MCP 与出错的连接。TUI 侧，同一步骤中工具仍在运行时先显示已完成的回复文本，支持撤销消息但保留文件改动，\`/side\` 作为 \`/btw\` 的别名，并把 server 创建的 \`/btw\` 侧线程从会话列表、\`/open\` 和置顶中隐藏。官方说明目前只在 Linux x64 上做过交互测试，macOS、Windows 与 arm64/musl 包仅在 CI 中构建与签名。

github · github-actions\[bot\] · Dec 30, 21:05

**「设计要点」** 客户端与 \`opencode\` 共享会话、设置和后台 server，两者可以同时使用。版本不一致时，启动各自会用自带版本重启 server，正在跑的会话会自行续上，但模型可能重复执行上一步，导致命令跑两次。存储目录无法创建时，UI 状态退回内存保存。

**「改了什么」** 相对 preview.10，新增 Claude Agent 配置对话框与就绪检查、Home 未登录时的 \`/connect\` 提示、\`/usage\` 里的 \`sign in\` 动作，以及仅向 \`opencode.ai\` 发送的 update-check \`User-Agent\`。\`opencode login\` 重新可见，\`auth\` 输出增加 \`console\`/\`zen\`/\`go\` 别名、凭证标签与 \`active\`、\`re-auth required\` 标记；secret flag 值不再写入日志；插件加载超时时改为失败，不再打印残缺目录。ACP 侧同步 \`opencode://\` API fetch、\`tool\_updates\`、\`side\_threads\` 和 opt-in 的 \`remote\_gui\_plugins\` 类型与开关。

**Tags**: `#tools`, `#mcp`, `#runtime`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [HF Daily Paper: Agents Edit Weights Without Gradients](https://huggingface.co/papers/2612.44245) ⭐️ 7.0/10

A Hugging Face Daily Papers listing \(86 upvotes\) for a preprint that tests coding agents editing model weights directly, with no gradients. Agents largely succeeded at format control, training-fault repair and architecture restructuring, but not at improving reasoning: the authors report that much of a previously reported MATH-500 gain came from fixing a repetition bug. Concrete numbers in the abstract: GPT-6.3 reached 95.6% mean compliance across five output rules; across twelve damaged RL runs agents recovered 78.2% of the lost score versus 23.5% for a fixed script; in an 800M model, editing about a thousand weights nearly eliminated post-answer restarts. The authors say the capability appeared only in recent months — an earlier frontier model \(GPT-5.6\) failed almost completely without gradients. Caveats: aggregator-hosted, non-peer-reviewed, abstract-level detail only, and model identifiers that cannot be independently verified from this item.

rss · Hugging Face Daily Papers · Dec 30, 00:00

**「Why It Matters」** For eval-minded engineers the cautionary finding may matter more than the capability claim: a reported reasoning gain traced back to a repetition bug is a measurement artifact, not an ability increase. The same abstract argues weight editing is now a workable agent tool surface rather than a hypothetical one, and that the ability is recent and model-dependent.

**「What to Watch」** Watch for: gains reported from agent-driven weight edits — check whether the baseline already had a decoding or repetition bug before reading a score delta as reasoning progress.

**Tags**: `#eval`, `#coding-agent`, `#harness`

---

<a id="item-agent-engineer-2"></a>
### [Ruler-SI：按噪声自适应分配验证预算](https://huggingface.co/papers/2612.43788) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 Ruler-SI（2026-12-30，45 个 upvote）。摘要指出，现有验证策略依赖预设的接受标准或固定评估预算，但评估噪声随模型与基准变化，同一设置下不同候选所需的任务数也差别很大。作者提出的方案是可插拔验证框架：按已观察到的分数差与评估噪声分配评估预算，提前淘汰没有希望的候选，再用一个学习到的门控在继续评估不太可能改变结论时停止比较。所给材料只有摘要，没有实验结果、代码、基准或实现细节，摘要本身在句子中途截断。

rss · Hugging Face Daily Papers · Dec 30, 00:00

**「为什么重要」** 自改进 agent 的迭代判断依赖评估，而固定预算与固定阈值默认噪声稳定；该文把“评估多少任务”也当作待决策量。是否真能降低评估开销或减少误判，材料尚未给出证据。

**「可关注」** 可关注：既然噪声随模型和基准波动、候选所需任务数也不同，可以先估计当前设置的评估噪声，再决定验证样本量，而不是沿用统一的接受阈值。

**Tags**: `#eval`, `#self-improvement`, `#validation`, `#orchestration`, `#agent`

---

<a id="item-agent-engineer-3"></a>
### [HyperCLOVA X OMNI 发布多模态 Agent 模型](https://huggingface.co/papers/2612.43893) ⭐️ 6.0/10

HyperCLOVA X OMNI 是一个多模态 Agent 模型，能接收文本、图像、视频和音频，输出文本和工具调用。在自建的 K-OnlineWebArena 上，它视觉模式完成 88.3%，比论文对比的最强商用 API 模型低 3.9 个百分点；该基准含 692 个任务，覆盖 24 个韩国在线站点。论文称，其混合专家架构与视觉输入将单任务成本压到 0.46 美分（按 GPU 租用价算），是所测六个模型里最低。同类开源模型中，它在 12 个韩语基准中的 10 个、10 个工具调用基准中的 6 个上得分最高。摘录未附代码、产物或详细架构说明，以上成绩均为作者自报，无法复现。

rss · Hugging Face Daily Papers · Dec 30, 00:00

**「为什么重要」** 88.3% 来自 692 道题的内部韩语网页基准，任务和评测脚本未公开，因此不能当作跨模型对比。今天值得看的是成本：0.46 美分/任务按 GPU 租用价计算，且模型同时处理视觉输入。

**「可关注」** 把 0.46 美分/任务视为作者自有环境下的 GPU 租金成本，把 88.3% 视为无公开任务的内部基准成绩，两者不要合并成通用的成本—性能结论。

**Tags**: `#eval`, `#orchestration`, `#tool-use`, `#multimodal-agent`

---

<a id="item-agent-engineer-4"></a>
### [FocalRL 长程信用分配](https://huggingface.co/papers/2612.37570) ⭐️ 6.0/10

Hugging Face Daily Papers 上的一条论文摘要（16 个赞）提出 FocalRL，用来处理长程 LLM agent 的信用分配问题。摘要指出，GRPO 把同一条轨迹级优势赋给所有动作，忽略了各动作对任务成功的不同贡献；作者通过策略梯度分析识别出两处错配：来自前序历史的价值漂移，以及后续交互中的随机性。作者还报告，剧烈的价值变化集中在少数动作上，因此用基于 LLM 的定位器找出关键动作，再做局部动作修复。这里只有被截断的摘要，没有给出结果、基线、代码或实现细节。

rss · Hugging Face Daily Papers · Dec 30, 00:00

**「为什么重要」** 它把长程 agent 训练中的信用分配问题具体归纳为两个可分析的来源，并给出一种用定位器缩小修补范围的做法；对做 outcome-based RL 的人，这个诊断思路比结论本身更可读。目前尚无实验证据支撑。

**「可关注」** 可关注：摘要缺少结果和代码，局部动作修复是否真能改善信用分配仍未验证；同时，LLM 定位器带来的额外推理开销，在超长轨迹下会占多少成本，也还需要查看。

**Tags**: `#agentic-rl`, `#credit-assignment`, `#long-horizon`, `#training`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Sand.ai 开源 MAGI-2 视频模型](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651084024&amp;idx=1&amp;sn=5ad4d020dd93269779be1b3c017ad01c) ⭐️ 5.0/10

Sand.ai 于 12 月 29 日开放 MAGI-2 基础模型权重与推理代码，仓库在 github.com/SandAI-org/MAGI-2 和 huggingface.co/sand-ai/MAGI-2。模型共 4800 亿参数，单次推理激活约 270 亿，BF16 精度下主模型权重约 965 GB，支持多模态参考与音画同步生成。它比 8 月的 Preview 版约 1140 亿参数扩大了四个多倍，预训练数据拓到 4 万亿 Token。文中给出的 Artificial Analysis 盲测 Elo 从预览版 998.5 升至正式版 1150.3、11 月 25 日发布后连续十余天居有声图生视频榜首、截至 12 月 28 日排第七，这些数据来自 Sand.ai 自己的统计。

rss · 机器之心 · Dec 30, 04:00

**「为什么重要」** 参数达到数千亿级、开源权重并可继续训练的视频基础模型目前仍很少。文中最直接的例子：英伟达打造实时渲染方案时让 Claude Code 逐层删减 MiniMax H3 解码器的层数，从 36 层减到 24 层，配合蒸馏与算子优化把 720p 解码速度提升 13.7 倍；其中还定位到分段首帧出现变暗，给特殊 Token 补上时间标记后画面亮度偏差从约 20 个灰度级降到 2 以内。这类需要查看模型变暗原因并动手验证的内部调试，通过 API 调用无法完成。

**「可关注」** 可关注：能否直接复现这些关于解码器裁剪和亮度偏差修正的结论；另需注意 965 GB 的 BF16 权重已超出单卡范围，做推理加速实验前要先估算显存与卡间通信。Sand.ai 此前开源的 MagiAttention 已被英伟达集成进训练框架，MiniMax 也基于它做了 M4 的稀疏注意力并行框架。

**Tags**: `#model`, `#open-source`, `#industry`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [RateZip 免费零鉴权 MCP 利率数据](https://mcp.ratezip.com/) ⭐️ 5.0/10

Height 用户在 Show HN 发布 RateZip：mcp.ratezip.com 提供一个免费的 MCP 服务器，返回美国银行、房贷与车贷的实时利率数据。服务器零鉴权，客户端无需申请 key 即可接入。帖子没有给出配额、条款、可用性承诺或截止时间，数据范围仅限美国。发布时该条目 1 分、0 条评论。

rss · HN Free API / Credits · Dec 30, 22:28

**「可关注」** 可关注：零鉴权便于在本地直接接进 agent 试用，但材料未写配额、条款与下线时间；数据只覆盖美国市场，非美国利率场景不适用。

**Tags**: `#free-tier`, `#api`, `#mcp`, `#region-us`

---
{% endraw %}
