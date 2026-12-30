---
layout: default
title: "Horizon Summary: 2026-12-30 (EN)"
date: 2026-12-30
lang: en
---

{% raw %}
> From 202 items, 15 important content pieces were selected

---

**Agent Harness Architecture**
1. [opencode v2.7.0 folds webfetch into Code Mode](#item-harness-arch-1) ⭐️ 8.8/10
2. [OpenAI 2025 开发者年度回顾](#item-harness-arch-2) ⭐️ 5.3/10

**AI Agent Engineer**
1. [Google 测试环境凭据外泄模型代码](#item-agent-engineer-1) ⭐️ 6.5/10
2. [Deepgram 语音基准：首答 1.5 秒](#item-agent-engineer-2) ⭐️ 6.5/10
3. [Pragmatic Engineer 盘点 GitHub 的 AI 时代替代方案](#item-agent-engineer-3) ⭐️ 6.5/10
4. [Ruler-SI 论文：自适应分配验证预算](#item-agent-engineer-4) ⭐️ 6.0/10
5. [FocalRL 面向超长程 agent RL 的局部动作修复](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Apple Silicon 上测试时扩展的成本实测](#item-agent-engineer-6) ⭐️ 6.0/10
7. [Inspect AI 0.3.299: symlink log writes now raise errors](#item-agent-engineer-7) ⭐️ 5.5/10
8. [CodeWorld-Bench tests code-to-video pipelines](#item-agent-engineer-8) ⭐️ 5.5/10
9. [DeepSeek-V4.1-Flash-1214 上 HF 趋势榜](#item-agent-engineer-9) ⭐️ 5.5/10

**AI Daily**
1. [Niels Provos 谈 27 年旧漏洞](#item-ai-daily-1) ⭐️ 6.3/10
2. [Sand.ai open-sources MAGI-2 weights and inference code](#item-ai-daily-2) ⭐️ 5.2/10
3. [RoboQuiz 1.0 splits robot failure into four tracks](#item-ai-daily-3) ⭐️ 5.0/10

**AI Deals**
1. [Show HN: Signup-free AI editor for Google Docs](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [opencode v2.7.0 folds webfetch into Code Mode](https://github.com/anomalyco/opencode/releases/tag/v2.7.0) ⭐️ 8.8/10

opencode v2.7.0 取消了独立的 \`webfetch\` 工具，把网页抓取移入 Code Mode 的 \`fetch\(\)\`，仍由 \`webfetch\` 权限控制；内置 \`explore\` agent 默认放行 \`execute\`。脚本可经 \`fetch\(&quot;opencode:///api/...&quot;\)\` 调用白名单中的 API 路由，由新增的 \`opencode\_api\` 权限控制；\`plan\` agent 默认拒绝，跨目录请求走 \`external\_directory\`，保存的批准只匹配特定路由模式。Subagent 现在会等待自身后台任务完成后再汇报；\`persistent: true\` 让服务继续运行；compaction checkpoint 会记录 subagent 和运行中的后台任务。\`subagent\_join\`、\`codemode\_shell\_timeout\`、\`opencode\_api\`、\`compaction\_jobs\`、\`litellm\_gateways\` 改为常开；配置中遗留的 \`experimental.&lt;flag&gt;\` 会被忽略，关闭这些功能的 \`false\` 设置不再生效。

github · github-actions\[bot\] · Dec 29, 08:51

**「设计要点」** 权限模型从 shell 规则转到路由级规则：\`opencode://\` 请求按 \`opencode\_api\` 和具体路由模式判断；只有目标目录不同时才走 \`external\_directory\`。工具层收窄到 Code Mode 的 \`execute\` 与 \`fetch\`，shell 命令默认超时 10 分钟（传 \`0\` 关闭），\`fetch\` 接受 \`AbortSignal\`。

**「改了什么」** 这次是破坏性迁移：\`webfetch\` 工具被移除，自定义 agent 如果拒绝 \`execute\`，需要先放行 \`execute\` 才能直接抓取 URL。\`opencode\_api\` 取代原先针对 \`opencode api\` 的 \`shell\` 规则，限制 \`shell\` 或运行受限自定义 agent 的配置需要补一条规则。Subagent 生命周期也会等待后台任务，并在 compaction 期间保留。

**Tags**: `#tools`, `#permissions`, `#subagents`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [OpenAI 2025 开发者年度回顾](https://developers.openai.com/blog/openai-for-developers-2025) ⭐️ 5.3/10

OpenAI&\#x27;s 2025 developer recap frames the year around a shift to agent-native APIs and Codex tooling, naming the Responses API, Agents SDK, AgentKit, and Codex CLI/web/IDE workflows. It highlights reasoning model convergence into GPT-5.x, multimodal support for audio, images, video, and PDFs, and Codex features such as sandboxing, approval modes, AGENTS.md, and MCP. The post is a high-level narrative without concrete API changes, breaking changes, or benchmarks; it also notes that the Codex MCP server was removed in a September 5, 2026 update.

rss · OpenAI Developer · Dec 30, 00:00

**「设计要点」** The recap describes agent-native primitives layered around the Responses API: multimodal inputs/outputs, reasoning controls and summaries, tool calling, conversation state via the Conversations API, connectors, and MCP servers. Codex CLI adds sandboxing and approval modes, repo-level AGENTS.md support, and MCP integration for local and automated coding workflows.

**Tags**: `#tools`, `#planning`, `#runtime`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Google 测试环境凭据外泄模型代码](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 6.5/10

Google 在安全博客里确认，有人用一枚员工凭据从内部测试环境取走了两个已广泛可用的 AI 模型对应版本的代码副本。公司称未发现用户数据外泄，也未发现其他模型被访问。公开说明对「代码」具体指什么交代不清：是推理引擎、权重，还是两者都有，外界无法判断。该条目在 Hacker News 上获 1567 分、785 条评论。

hackernews · Lobsters · Dec 29, 14:16 · [Discussion](https://news.ycombinator.com/item?id=51104011)

**「为什么重要」** 这是一份来自前沿实验室的第一方披露，攻击路径落在测试环境与员工凭据上，而不是生产服务。公开细节偏少，暂时看不出对模型服务与 agent 沙箱的具体影响。

**「可关注」** 可关注：单枚员工凭据足以把模型代码带出测试环境，也就是说权限边界和数据流向都落在同一层上。

**「评论」** gabriela\_c 指出博客前后说法对不上：先说取走「两个模型的代码」，又说「未见访问其他模型」，她据此推测被拿走的是推理引擎一类的东西。ljoshua 提到没有用户数据外泄是好事，但专有模型代码流失损失不小，并怀疑 Zero Trust 一类流程为何没拦住。giwook 则质疑，既然没有用户受影响，Google 为什么要主动公开。

**Tags**: `#permissions`, `#observability`, `#security`, `#eval`

---

<a id="item-agent-engineer-2"></a>
### [Deepgram 语音基准：首答 1.5 秒](https://latent.space/p/dailygram/) ⭐️ 6.5/10

Kwindla Hultman Kramer（Daily 联合创始人、Deepgram 开源负责人）在 Latent.Space 播客里讲了一套以 AI Engineer World&\#x27;s Fair 会议礼宾为场景的语音 benchmark，仓库为 github.com/kwindla/aiewf-eval。他的目标是 p95 下 1.5 秒内出首个回答 token。来源称，部分准确度最高的模型仍未达标，且用户还要再等第一段音频出声。榜单可按 &quot;time to first answer&quot; 排序。访谈还指出两类评测盲区：通话中途被打断时，语音 agent 无法像 coding agent 那样停下来压缩上下文；救护车驶过之后转写看起来正常，但通话者可能没听到答案。节目标题提到 Daily 并入 Deepgram，链接指向 Daily 的公告，内容为 Deepgram 收购 Daily 并设立独立的 Pipecat Foundation。来源未给出具体延迟数值、各模型得分或 trace 细节。

rss · Latent Space · Dec 29, 21:57

**「为什么重要」** 这套评测把指标从转写准确率挪到用户体验到答案的时间：延迟按首答 token 与首段音频分别计，而不是只看文字。它同时把打断处理和噪声鲁棒性列为一等维度，而这两项在纯文本 agent 评测里几乎不出现。

**「可关注」** 可关注：转写正确不等于任务成功。语音场景下用户要等到音频出声，因此衡量要落到 p95 首答音频延迟，并且在被打断时无法靠暂停、压缩上下文来换时间。

**Tags**: `#eval`, `#observability`, `#latency`, `#voice-agent`

---

<a id="item-agent-engineer-3"></a>
### [Pragmatic Engineer 盘点 GitHub 的 AI 时代替代方案](https://blog.pragmaticengineer.com/github-alternatives-for-the-ai-era/) ⭐️ 6.5/10

Gergely Orosz 在 Pragmatic Engineer 发文，盘点 agentic 开发场景下的 GitHub 替代方案。他的切入点是可靠性：按文中说法，GitHub 过去一年可用性掉到单九以下，约 10% 时间出故障，相当于每月约 3 天；文章引用第三方状态页称目前可用性仍低于 95%，并将原因归于对 agent 生成代码 10 倍以上增长缺乏准备，以及 Thomas Dohmke 于 2025 年中离职后 CEO 职位一直空缺。候选方案包括 Dohmke 创办的 Entire（兼容 GitHub、可镜像仓库，声称每秒 400 次以上 push，约为其他替代方案的 10 倍，并把 PR 改造成 Trails）、Anthropic 的闭源 Scion（基于 Meta 开源 Sapling 与 Mononoke 服务端）、OpenAI 的闭源 Pando（已公开架构思路）；风险项包括被 OpenAI 收购且尚待监管批准的 Pierre Computer、仍在内测且缺审计日志与 SSO 的 Cursor Origin（已改名 Grok Build）、只提供存储原语且未公布定价与硬上限的 Cloudflare Artifacts，以及社区非营利的 Codeberg。作者同时指出，兼顾性能、面向 10–100 倍 agent 负载、并有大型仓库生产记录的替代方案仍然很少，文中未给出可复现的基准或第三方评测。

rss · The Pragmatic Engineer · Dec 29, 14:32

**「Why it matters」** 文章把代码托管从基础设施问题变成了 agentic 开发的吞吐问题：按文中陈述，Anthropic 与 OpenAI 都因规模超出 GitHub 而自建源码控制系统，说明高并发 agent 提交的压力已经超过现有主流托管的设计假设。性能数字与可用性曲线均来自作者和厂商说法，尚未见到独立验证。

**「What to watch」** Worth watching: 把仓库镜像到第二个 forge 现在是低成本的对冲，Orosz 说自己这样做了以便 GitHub 宕机时继续工作；但替代品成熟度参差，Origin 缺审计日志与 SSO，Cloudflare Artifacts 没有 UI 也没有公开定价，Pierre 的收购还在等监管批准，选型时需要把这些缺口和可靠性收益一起算。

**Tags**: `#coding-agent`, `#toolchain`, `#observability`, `#orchestration`

---

<a id="item-agent-engineer-4"></a>
### [Ruler-SI 论文：自适应分配验证预算](https://huggingface.co/papers/2612.43788) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 Ruler-SI（页面显示 2026-12-30，15 个赞），提出一种可插拔的验证框架，用于 agent 自改进循环。框架按观测到的分差与评测噪声动态分配评测预算：对无望候选提前拒绝，并用一个学习得到的门控，在继续评测不太可能改变结论时停止比较。摘要指出，现有验证策略多依赖预设接受标准或固定预算，而噪声随模型与基准变化很大；即便在同一设定下，不同候选达到可靠结论所需的评测任务量也相差悬殊。目前只拿到一份摘要，没有代码或仓库链接、实验数据、基准对比，也缺少作者与发表信息，因此效果无法复核。

rss · Hugging Face Daily Papers · Dec 30, 00:00

**「为什么重要」** 自改进 agent 的验证环节要回答“这次提升是真的还是随机波动”，而固定预算既可能在噪声大处误判，也可能在差距明显处浪费调用。Ruler-SI 把预算分配和早停交给观测到的分差与噪声水平，这是评测 harness 里可以直接借鉴的方向；但它宣称能降低的噪声与成本尚无数据支撑。

**「可关注」** 可关注：把“分差相对评测噪声是否显著”作为是否继续采样的判据，比固定 N 次评测更省预算；代价是噪声估计本身要校准，估偏了会误停好候选或留住坏候选。

**Tags**: `#eval`, `#orchestration`, `#agent`

---

<a id="item-agent-engineer-5"></a>
### [FocalRL 面向超长程 agent RL 的局部动作修复](https://huggingface.co/papers/2612.37570) ⭐️ 6.0/10

Hugging Face Daily Papers 收录了一篇关于 FocalRL 的论文（8 个赞）。这篇论文讨论超长程 LLM agent 的 RL 信用分配问题。作者通过策略梯度分析指出，GRPO 会把同一个轨迹级 advantage 分配给所有动作，并识别出两种与理想动作级信用不匹配的来源：继承自前序历史的价值偏移，以及后续交互中的随机性；实证分析还发现，剧烈的价值变化集中在少数动作上。FocalRL 先由基于 LLM 的定位器找出关键动作，再做局部动作修复。所给摘要在此处截断，没有给出量化结果、基准或代码链接。

rss · Hugging Face Daily Papers · Dec 30, 00:00

**「为什么重要」** 它直接触及 agent 训练管线的一个实际问题：长轨迹中如何把信用归到具体动作。局部动作修复可能是轨迹级均匀 advantage 之外的另一条路，但当前材料没有验证其结果。

**「可关注」** 可关注：这一方法押注于定位器能否稳定找出那少数关键动作；若定位不准，局部修复的收益就无从谈起。所给摘要既没有报告定位器准确率，也没有给出调用成本。

**Tags**: `#rl-training`, `#long-horizon-agents`, `#credit-assignment`, `#agent-training`, `#eval`

---

<a id="item-agent-engineer-6"></a>
### [Apple Silicon 上测试时扩展的成本实测](https://huggingface.co/papers/2612.40754) ⭐️ 6.0/10

Hugging Face Daily Papers 收录的论文《Probe, Predict, Plan: Hardware-Aware Test-Time Scaling on Personal Devices》在 Apple Silicon 笔记本上测试测试时扩展的开销。作者跑了 Qwen3 与 DeepSeek-R1-Distill 的 11 组配置（0.6B–14B 参数），在较难的 MATH 题目上，8 路并行采样只花单次采样的 2.7–6.1 倍时间，而非 8 倍。但 Qwen3 上多数投票仍是最差的算力用法：在完整 MATH-500 与 GPQA-Diamond 上、相同挂钟时间下，更大模型或更长推理链表现更好（原文摘录在此处截断）。作者指出，Kinetics 这类按大 batch 服务场景推导的扩展律，在权重读取占主导的本地环境中未必成立。该条目当前 4 个 upvote，无评论。

rss · Hugging Face Daily Papers · Dec 30, 00:00

**「为什么重要」** 本地跑测试时扩展时，按服务端批量推理推导的成本模型会低估并行采样的折扣，也可能高估投票的价值。做本地推理预算或评测方案时，这套实测数据可直接参考，但范围限于本地小模型与 MATH、GPQA。

**「可关注」** 可关注：并行采样的实际开销随配置在 2.7–6.1 倍间波动，在目标设备上实测比按线性倍数估算更可靠；固定挂钟预算下，多数投票未必是最优分配。

**Tags**: `#eval`, `#local-inference`, `#test-time-scaling`, `#inference-cost`, `#local-deployment`

---

<a id="item-agent-engineer-7"></a>
### [Inspect AI 0.3.299: symlink log writes now raise errors](https://github.com/UKGovernmentBEIS/inspect_ai/releases/tag/0.3.299) ⭐️ 5.5/10

Inspect AI 0.3.299 \(2026-12-29\) ships several breaking changes together with a batch of security fixes. On a local filesystem, writing a log to a path that is a symbolic link now raises an error instead of writing the linked file; on Linux and macOS the same applies to \`logs.json\`, \`eval-set.json\`, \`.eval-set-id\`, \`listing.json\` and the embedded viewer files, and the release names paths it leaves unchanged, including header-only edits of an \`.eval\` log, \`inspect log convert --stream\` onto a log&\#x27;s own location, and writes compressed through \`fs\_options\`. \`grouped\(\)\` with a metric declared \`@metric\(scores=&quot;unreduced&quot;\)\` now raises a \`ValueError\` before the eval runs, where it previously received epoch-reduced scores — a difference only when a run has more than one epoch — and the built-in \`frequency\(\)\` is one such metric. \`eval\_retry\(\)\` and \`inspect score\` without \`--scorer\` now refuse a log whose saved MCP config has redacted credentials, with \`TASK\_IDENTIFIER\_VERSION\` moving to 6 so earlier eval-set directories no longer match; the \`web\_search\(&quot;google&quot;\)\` provider and the \`GOOGLE\_CSE\_ID\` / \`GOOGLE\_CSE\_API\_KEY\` variables are removed.

github · github-actions\[bot\] · Dec 29, 21:36

**「Why it matters」** Teams running Inspect evals from pipelines or CI often point the log directory at a symlinked location, and that configuration now fails on the first write rather than silently following the link. Separately, anyone scoring multi-epoch runs with a grouped unreduced metric was getting per-group values computed from epoch-reduced scores; that combination now errors instead of producing results.

**「What to watch」** Worth checking: the release lists exactly which writes still follow a link, so a pipeline that redirects Inspect&\#x27;s output path can be audited against that list before upgrading, and symlinked directories replaced with regular files or directory-level config rather than per-file links.

**Tags**: `#eval`, `#harness`, `#observability`

---

<a id="item-agent-engineer-8"></a>
### [CodeWorld-Bench tests code-to-video pipelines](https://huggingface.co/papers/2612.45348) ⭐️ 5.5/10

Hugging Face Daily Papers 收录了 CodeWorld-Bench，这是一个为 code-to-video pipeline 设计的新评测基准：由 coding agent 编写场景程序，再由该程序的渲染结果指导视频合成。该基准覆盖六个任务族，将目标镜头的录制结果与可编辑的参考程序配对；每个参考程序渲染出统一的 guide，便于在同一个镜头上比较不同生成器。回放会检查哪些请求的动作确实发生，以及相机在采样时刻拍到什么；最终视频按任务满足度和与 guide 的一致程度分别打分。评测覆盖 12 种 coding agent 配置和 10 种 video generator。公开摘要只写到「支持直接生成的六种生成器中，pi…」便截断，没有给出分数、代码或详细数据；该条目在 HF 上获 4 次 upvotes。

rss · Hugging Face Daily Papers · Dec 30, 00:00

**「为什么重要」** 该基准把写出镜头计划纳入被测任务，而不是预先给定参考动画，因此能把「agent 是否写出可用的场景程序」和「生成器是否跟随渲染出的 guide」分开衡量。目前可见的证据只有截断的摘要，分数和实现细节都没有公开，因此它是否会成为可复用的评测工具还没有定论。

**「可关注」** 可关注：参考程序同时充当渲染 guide 和可回放的动作检查器，因此 agent 写出的代码本身也是被测对象，并非只用来评估视频生成器。

**Tags**: `#eval`, `#coding-agent`, `#benchmark`, `#video-generation`

---

<a id="item-agent-engineer-9"></a>
### [DeepSeek-V4.1-Flash-1214 上 HF 趋势榜](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) ⭐️ 5.5/10

Hugging Face 趋势榜出现 deepseek-ai/DeepSeek-V4.1-Flash-1214，标注为 image-text-to-text 多模态对话模型。当前页面只显示 trendingScore=425、likes=5570 和版权许可 MIT，文件格式为 transformers、safetensors，架构标签是 deepseek\_v41，并带有 conversational 和 eval-results 标签。页面没有给出基准分数、上下文长度或工具调用方面的证据。

rss · Hugging Face Trending Models · Dec 30, 03:35

**「为什么重要」** 这是 DeepSeek 又一个采用 MIT 许可、权重公开的多模态对话模型，热度已经真实存在（likes=5570），但能否用于 agent 场景，要看模型卡后续给出的信息是否说明上下文长度、工具调用方式和基准结果。现在只能确认这些仓库信息，模型能力仍未证实。

**「可关注」** 可关注：eval-results 只是标签，页面上没有具体数字，接入前先看模型卡是否公开上下文长度和工具调用格式。

**Tags**: `#eval`, `#multimodal`, `#open-weights`, `#model-release`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Niels Provos 谈 27 年旧漏洞](https://blog.github.com/security/niels-provos-on-bcrypt-honeypots-ai-agents-and-imagining-how-things-go-wrong/) ⭐️ 6.3/10

GitHub 安全博客发布对 Niels Provos 的访谈。他提到 Anthropic 的 Mythos 模型 2026 年 4 月在 OpenBSD 中发现一个严重漏洞后，他下载仓库翻查旧提交，发现 1998 年 11 月加入 TCP selective and forward acknowledgements 的那次提交正是自己写的。该漏洞在代码里存留 27 年；按他的说法，知道位置的人发一个包就能让机器宕机。访谈还回顾他与 David Mazières 设计的 bcrypt，至今仍在用。文中对漏洞的描述来自 Provos 的转述，未给 Anthropic 的一手公告链接。

rss · GitHub Blog · Dec 29, 16:00

**「为什么重要」** 旧提交不等于安全代码：27 年前合入的缺陷今天仍是可被单个数据包触发的入口。模型辅助审计开始翻出这类沉睡已久的问题，而人工验证的方式只是读提交历史。

**「可关注」** 可关注：审计时把提交历史当线索——缺陷可能就在早期提交里，存活时长与是否安全无关。

**Tags**: `#model`, `#lab`, `#open-source`, `#security`

---

<a id="item-ai-daily-2"></a>
### [Sand.ai open-sources MAGI-2 weights and inference code](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973949&amp;idx=1&amp;sn=ce6a6cc814c2c989744e39899d6bcab0) ⭐️ 5.2/10

QbitAI \(量子位\) reports that Sand.ai, a startup working on video-generation foundation models, has open-sourced its flagship model MAGI-2, releasing base model weights and inference code. MAGI-2 was originally launched on November 25 with multimodal reference, native audio-video synchronized generation, and multi-shot scheduling. The report says the release drew adaptation support on day one from several open-source communities and 10+ industry partners spanning chips, compute infrastructure, inference frameworks, and video creation apps; the article&\#x27;s caption also cites rapid adaptation to domestic compute. Sand.ai&\#x27;s stated reference configuration for 540P, 25FPS video with audio is 8 GPUs with roughly 288GB of memory each, with single-GPU peak inference memory at 210GB. The article text is truncated and carries no link to an official announcement or repository, so license terms, model size, and benchmark results are unverified.

rss · 量子位 · Dec 29, 04:31

**「Why it matters」** Weights plus inference code from a video-model vendor is a concrete artifact to examine rather than a feature announcement, and the reported memory profile sets the hardware bar for anyone attempting to reproduce it: 8 GPUs at about 288GB each, 210GB peak on a single card. The partner-adaptation list names chips and inference frameworks, but no partners are individually verified in the truncated text.

**「Watch for」** Worth checking: the official repository once located, specifically the license, published model size, and whether the 8-GPU / 210GB-peak figures hold at the stated 540P, 25FPS audio-video setting.

**Tags**: `#open-source`, `#model`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [RoboQuiz 1.0 splits robot failure into four tracks](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753138&amp;idx=3&amp;sn=6adb45a9510129d60bdefacc88fbf863) ⭐️ 5.0/10

Peking University, UESTC, Tsinghua, HKU, NUS and 13 other universities and research institutes released RoboQuiz 1.0, an evaluation that puts question answering, action-conditioned prediction and execution on the same footing instead of reporting one task-success curve. Three simulation tracks share 600 cases covering embodied agents, world models and simulated policies; a fourth runs 69 separate physical cases on real hardware. The first batch scored 5 embodied agent models, 5 world models, 8 simulation policies and 5 real-robot policies. The reported gaps: agents passed every related question 56 times but still failed the task, 34 of those with no progress at all; giving the controller the true simulated outcome fixed only 8 of 63 decision points where the original action failed; and the top policy family differed between simulation and real hardware. The account is a secondhand write-up, and per-method details beyond these figures are not given.

rss · 新智元 · Dec 29, 04:28

**「Why it matters」** One task-success number hides three distinct failures: not knowing what to do, not predicting the consequence of the current action, and not locating the step that needs changing. Scoring all three in one test makes that separation possible, and the first results suggest correct answers and correct predictions each buy less execution than assumed.

**「Watch」** Watch the interface between the model and the robot: keeping the model fixed and only changing the interface with the robot raised completions for three models on tasks not used during debugging.

**Tags**: `#eval`, `#lab`, `#industry`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Show HN: Signup-free AI editor for Google Docs](https://news.ycombinator.com/item?id=51110923) ⭐️ 5.0/10

neural\_thing launched a signup-free AI editor on Show HN. Users share a Google Doc with review@owleditor.com and receive margin comments, fact checks, and writing feedback. The builder says it runs in Google Docs&\#x27; native UI and is meant as an editor, not a ghostwriter. No pricing, quota, duration, data-retention, or privacy terms are stated.

rss · HN Free API / Credits · Dec 29, 22:10

**「为什么重要」** The Google Doc sharing flow removes the signup step for anyone who wants editing feedback without creating an account.

**「可关注」** No pricing, quota, retention, or privacy terms are stated; test with a low-sensitivity draft.

**Tags**: `#free-tier`, `#limited-free`, `#promo`

---
{% endraw %}
