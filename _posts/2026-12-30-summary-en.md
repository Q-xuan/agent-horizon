---
layout: default
title: "Horizon Summary: 2026-12-30 (EN)"
date: 2026-12-30
lang: en
---

{% raw %}
> From 157 items, 11 important content pieces were selected

---

**Agent Harness Architecture**
1. [opencode v2.7.0: Code Mode API permission, webfetch removed](#item-harness-arch-1) ⭐️ 8.8/10

**AI Agent Engineer**
1. [Google discloses code exfiltration from AI test environment](#item-agent-engineer-1) ⭐️ 6.0/10
2. [Dailygram 谈语音 agent 基准：1.5 秒 p95 首 token](#item-agent-engineer-2) ⭐️ 6.0/10
3. [SpeedCUA: 4B executor, 27B supervisor](#item-agent-engineer-3) ⭐️ 6.0/10
4. [FileMem 多保真度记忆系统](#item-agent-engineer-4) ⭐️ 6.0/10
5. [CUDA 到昇腾迁移基准发布](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Chronicle 双脑语音 agent 评测框架](#item-agent-engineer-6) ⭐️ 6.0/10
7. [inspect\_ai 0.3.299 ships four breaking changes](#item-agent-engineer-7) ⭐️ 5.5/10
8. [GitHub alternatives for the AI era](#item-agent-engineer-8) ⭐️ 5.5/10

**AI Daily**
1. [Niels Provos on the 27-year-old OpenBSD bug](#item-ai-daily-1) ⭐️ 6.8/10
2. [Sand.ai 开源视频模型 MAGI-2](#item-ai-daily-2) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [opencode v2.7.0: Code Mode API permission, webfetch removed](https://github.com/anomalyco/opencode/releases/tag/v2.7.0) ⭐️ 8.8/10

opencode v2.7.0 adds a gated \`opencode\_api\` permission that lets Code Mode scripts call allowlisted OpenCode API routes through \`fetch\(&quot;opencode:///api/...&quot;\)\`. The standalone \`webfetch\` tool is removed; web fetching moves to \`fetch\(\)\` inside Code Mode and stays gated by the \`webfetch\` permission, while the built-in \`explore\` agent now allows \`execute\` by default. Subagents wait for their background work before reporting, \`persistent: true\` keeps servers running afterward, and compaction checkpoints retain subagents and active jobs. Code Mode shell commands get a 10-minute default timeout \(pass \`0\` to disable\), and \`fetch\` accepts an \`AbortSignal\`.

github · github-actions\[bot\] · Dec 29, 08:51

**「设计要点」** \`opencode://\` requests now check \`opencode\_api\` instead of the \`shell\` rules previously used for \`opencode api\`; the built-in \`plan\` agent denies it by default, requests targeting other directories fall back to \`external\_directory\`, and saved approvals match a specific route pattern. Several flags — \`subagent\_join\`, \`codemode\_shell\_timeout\`, \`opencode\_api\`, \`compaction\_jobs\`, \`litellm\_gateways\` — are always on, and leftover \`experimental.&lt;flag&gt;\` config entries are ignored, so \`false\` opt-outs no longer apply.

**「改了什么」** Relative to the prior release, web fetching no longer exists as a standalone tool: custom agents that deny \`execute\` must allow it to fetch URLs directly. Git project IDs are normalized, so mixed-case remotes on major hosts and userless SCP remotes share one project ID, with sessions, automations, saved permissions, and local artifacts moved automatically. \`opencode api\` stops appending a trailing newline when stdout is not a TTY, and custom provider/model \`headers\` override default auth and \`content-type\` headers. Session and worktree tools gain permission checks \(\`edit\` for \`worktree\_create\`, \`external\_directory\` for \`session.create\`\), SSE streams carry events up to 64 MiB, and the \`no\_project\` flag is replaced by an experimental Desktop Home folder setting.

**Tags**: `#tools`, `#permissions`, `#subagents`, `#runtime`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Google discloses code exfiltration from AI test environment](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 6.0/10

Google published a first-party post about unauthorized exfiltration of code from a testing environment, saying an employee credential was used to obtain copies of code from versions of two publicly available AI models. As quoted in the HN thread, the post also states Google has seen no indication that other models were accessed. The thread drew 1423 points and 731 comments, but the supplied material carries almost no technical detail, so whether the stolen material was model code, an inference engine, or weights remains unconfirmed, and the Guardian and NYT links appear only as URLs.

hackernews · Lobsters · Dec 29, 14:16 · [Discussion](https://news.ycombinator.com/item?id=51104011)

**「为什么重要」** This is a checkable, first-party disclosure from a lab that runs model and agent infrastructure, not a secondhand rumor, and the stated vector is an employee credential rather than an external exploit. The confirmed scope in the supplied text is narrow: code from two publicly available models, with the extent of any further access left open.

**「可关注」** Watch: the reported vector is an employee credential, the class of access that harnesses and eval rigs also hold, so the open question is whether credential scope and audit logs actually bound what a single compromised token can copy.

**「评论」** Commenters credited Google&\#x27;s security track record while asking how one employee credential got past Zero Trust controls and security keys. Several said the post is hard to parse on code versus models, and others questioned why Google publicized the incident when no user data was reported affected.

**Tags**: `#permissions`, `#security`, `#incident-response`, `#observability`

---

<a id="item-agent-engineer-2"></a>
### [Dailygram 谈语音 agent 基准：1.5 秒 p95 首 token](https://latent.space/p/dailygram/) ⭐️ 6.0/10

Kwindla Hultman Kramer（Daily 联合创始人、Deepgram 开源负责人）做客 Latent Space 的 Dailygram，讨论他围绕 AI Engineer World&\#x27;s Fair 接待员场景做的开源语音 agent 基准 aiewf-eval。该基准定下第一个答案 token 在 95 分位 1.5 秒内返回的目标；节目描述称，一些准确率最高的模型仍未达标，而且调用方还要再等音频的第一个字。节目另设三个时间点，分别谈按首个答案 token 排序模型榜单、通话中途被叫停（对比 coding agent 可暂停做上下文压缩），以及救护车驶过时转写文本正常但调用方是否听清答案。本条内容只是一份带时间戳的播客导览，没有公开结果、方法细节或数据。

rss · Latent Space · Dec 29, 21:57

**「为什么重要」** 语音 harness 的差距往往落到延迟预算和被打断时的处理上，p95 首 token 是团队可以直接对照的硬指标。节目单列的两个场景（句子说到一半被挂断、转写没问题但音频被噪音盖掉）正好是只看 transcript 会漏掉的失败面；但具体数据和结论仍需听完整期节目才拿得到。

**「可关注」** 可关注：aiewf-eval 仓库（github.com/kwindla/aiewf-eval）在文内已给出链接，可以先读基准代码核对延迟目标与边界用例，再决定是否把它当作自家语音 agent 的对照基线。

**Tags**: `#eval`, `#observability`, `#voice-agents`, `#latency`

---

<a id="item-agent-engineer-3"></a>
### [SpeedCUA: 4B executor, 27B supervisor](https://huggingface.co/papers/2612.41976) ⭐️ 6.0/10

Hugging Face Daily Papers 列出了 SpeedCUA，这是一种面向实时计算机操作的计算机使用 agent，将 4B executor 与 27B supervisor 配对。该条目称，较小的 executor 执行 GUI 和编码动作；supervisor 提供计划与纠正性指导，审查任务完成情况，并接管困难任务。两个模型通过 Collaborative Self-Play RL 训练；每轮收集协作 rollouts，并用 executor 的反馈更新 supervisor。该列表于 2026-12-29 发布，有 18 个 upvotes。提供的文本仅为摘要，而且它在句子中途被截断，没有基准测试结果、延迟数据、代码链接或实现细节。

rss · Hugging Face Daily Papers · Dec 29, 00:00

**「Why it matters」** 推理延迟限制了计算机使用 agent 在交互环境中运行；环境会在 agent 推理时持续变化。当前做法是把快速的小模型与能力更强的规划器配对，这通常依赖缓慢的阻塞式编排。SpeedCUA 的双模型拆分针对这一延迟问题，但列表没有报告延迟或任务成功数据，因此该设计的影响尚未得到证明。

**「What to watch」** 值得关注：这篇论文是否测量了端到端延迟，并与阻塞式编排基线比较；它还需要说明 Collaborative Self-Play RL 如何利用 executor 生成的 rollouts 更新 supervisor。目前列表缺少这些数字，也缺少代码。

**Tags**: `#coding-agent`, `#orchestration`, `#eval`

---

<a id="item-agent-engineer-4"></a>
### [FileMem 多保真度记忆系统](https://huggingface.co/papers/2612.42665) ⭐️ 6.0/10

Hugging Face Daily Papers 2026-12-29 收录 FileMem，目前 17 个赞。论文把「表示适合检索、却缺了回答问题所需细节」称为 level-of-detail gap，方案是把观察按多种保真度存入记忆。每条待验证 claim 先判观察是否与 claim 类型匹配、内容是否支撑它；证据不足时在成本预算内重新查看源文件的相关区域，并把可复用观察留到后续问题。作者称在 HippoCamp 的文件检索和答案准确率上超过所有被试研究基线。条目只带摘要，指标数字、基线名称和被截断的句子均未给出，也没有代码或官方公告。

rss · Hugging Face Daily Papers · Dec 29, 00:00

**「为什么重要」** 它把检索失败归因到保真度选择，而不是召回率；并把重新下钻的成本显式建模，对同时做记忆与评测的 agent harness 是可直接对照的设计。结果能否复现尚未证实。

**「可关注」** 可关注：多保真度存储加预算内重查的组合，落在检索与按 claim 校验之间，值得对照现有记忆层的降采样与回源策略看。

**Tags**: `#memory`, `#eval`, `#retrieval`, `#multimodal`

---

<a id="item-agent-engineer-5"></a>
### [CUDA 到昇腾迁移基准发布](https://huggingface.co/papers/2612.44332) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 C2A-Kernel-Bench，一个面向 CUDA→Ascend 910B3 内核迁移的评测基准。论文把「持续内核演化」（Continuous Kernel Evolution）定义成一项 agent 评测任务：编码 agent 在目标硬件上反复做性能剖析、优化与正确性校验，按迁移耗时、正确性、速度三项计分。作者给出的难点在于执行模型的切换，从 NVIDIA 的 SIMT 转向 Da Vinci 架构，需要多轮硬件反馈迭代。当前条目仅有 13 个 upvote，摘要未给出仓库链接、基线结果，也没有与其他 agent 的横向对比，论文其余结论无法核对。

rss · Hugging Face Daily Papers · Dec 29, 00:00

**「为什么重要」** 它把「补齐硬件反馈后继续改代码」这一循环，拆成了三个可量化的指标，做跨架构内核迁移的 agent harness 可以直接拿来做评测任务。局限也明确：场景只覆盖 CUDA 到昇腾的移植，且尚无公开基线可判定难度。

**「可关注」** Watch for: migration time counted alongside correctness and speed, so an agent that never converges or stops on a wrong kernel gets penalised on more than one axis. Whether the task ships runnable harness code and reference baselines is still unverified.

**Tags**: `#eval`, `#coding-agent`, `#benchmark`, `#kernel-migration`

---

<a id="item-agent-engineer-6"></a>
### [Chronicle 双脑语音 agent 评测框架](https://huggingface.co/papers/2612.41890) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-29 收录 Chronicle 与 WavAgentBench，面向由实时全双工 front-brain 与异步通用 back-brain 协同工作的语音 agent。WavAgentBench 包含 1,007 个 live sandbox 实例，其中 749 个单轮快照、258 个端到端任务，覆盖代码与通用领域。harness-agnostic 设计支持三档评测：独立 front-brain、单 harness 跨模型泛化、以及 direct chat / local tool use / asynchronous delegation 三种模式下的整机性能。目前只有摘要：没有代码或 artifact 链接，没有结果数字与基线对比，该条目有 10 个 upvote。

rss · Hugging Face Daily Papers · Dec 29, 00:00

**「为什么重要」** 把 front-brain 和 back-brain 拆开单独打分，是多数语音 agent 评测不会做的事，而 1,007 个 live sandbox 实例是这里唯一可清点的实物。在只有摘要的情况下，它属于先扫描再决定要不要跟的条目，而不是已验证的结论。

**「可关注」** 可关注：harness-agnostic 的说法指向同一套用例可在 direct chat、local tool use、async delegation 三种模式下分别评测，而非只报整机分数；具体实现要等代码放出才能确认。

**Tags**: `#eval`, `#orchestration`, `#harness`, `#voice-agents`, `#post-training`

---

<a id="item-agent-engineer-7"></a>
### [inspect\_ai 0.3.299 ships four breaking changes](https://github.com/UKGovernmentBEIS/inspect_ai/releases/tag/0.3.299) ⭐️ 5.5/10

inspect\_ai 0.3.299 \(2026-12-29\) carries four breaking changes. Writing a log to a local path that is a symbolic link now raises an error instead of writing the linked file; on Linux and macOS the same applies to \`logs.json\`, \`eval-set.json\`, \`.eval-set-id\`, \`listing.json\` and embedded viewer files, with exceptions the release notes list \(header-only \`.eval\` edits, \`inspect log convert --stream\`, chunked conversion, and files compressed through fsspec \`fs\_options\`\). \`grouped\(\)\` now raises \`ValueError\` at the call, before the eval runs, for metrics declared with \`@metric\(scores=&quot;unreduced&quot;\)\`, which previously got epoch-reduced scores; built-in \`frequency\(\)\` is one of them. \`eval\_retry\(\)\` and \`inspect score\` without \`--scorer\` refuse logs whose saved MCP config has redacted credentials, and \`TASK\_IDENTIFIER\_VERSION\` moves to 6, so existing eval-set directories from such tasks no longer match. The \`web\_search\(&quot;google&quot;\)\` provider and the implicit Google CSE fallback are removed; \`GOOGLE\_CSE\_ID\` and \`GOOGLE\_CSE\_API\_KEY\` are no longer read, and users can switch to \`tavily\` or \`exa\`.

github · github-actions\[bot\] · Dec 29, 21:36

**「Why it matters」** The symlink refusal was merged under Security \(\#6900\), next to loopback binding and default API keys for managed vllm/sglang servers and hardening of the npm and release-publishing paths. The metric and identifier changes land on eval reproducibility: grouped scores for unreduced metrics change behavior or stop running, and eval-set identifiers differ for tasks with redacted MCP credentials.

**「Watch」** Watch: pipelines that write logs, eval-set JSON or viewer files through symlinks will now fail on upgrade — remove the link or replace it with a regular file. Separately, check custom metrics that pair \`grouped\(\)\` with \`scores=&quot;unreduced&quot;\`: either drop the flag or move grouping into the metric.

**Tags**: `#eval`, `#permissions`, `#harness`

---

<a id="item-agent-engineer-8"></a>
### [GitHub alternatives for the AI era](https://blog.pragmaticengineer.com/github-alternatives-for-the-ai-era/) ⭐️ 5.5/10

Pragmatic Engineer 的 Gergely Orosz 在题为《GitHub alternatives for the &quot;AI era&quot;》的读者问答中回应了一个问题：哪些 GitHub 替代方案在可靠性和吞吐量上强于 GitHub，或者更适合 agentic 开发流程。他引用自己此前的分析称，GitHub 的可用性跌破「单九」，即约 10% 的时间处于故障，相当于每月约 3 天；他附上的 uptime 数据也显示 GitHub 当前可用性低于 95%。他把原因归于 GitHub 没有为 agent 产生的至少 10 倍代码量增长做好准备，并指出 2025 年中 Thomas Dohmke 离职后，GitHub 一直未任命新 CEO。文章将候选分为三类：像 Entire、Anthropic 的 Scion、OpenAI 的 Pando 这类更认真的替代方案，但它们各有局限，例如源码不公开或只是内部使用；Pierre Computer 的 Code Storage，相关收购尚待监管批准；Cursor Origin/Grok Build 和 Cloudflare Artifacts，则因企业审计日志、SSO、价格是否公开或隐私方面的顾虑，被作者视为风险较高的选项。

rss · The Pragmatic Engineer · Dec 29, 14:32

**「为什么重要」** 如果 GitHub 的可用性真的低于 95%，那些接入 hourly agent 流水线并依赖 GitHub 作为架构核心的 harness 团队就会把重复失败重试和队列阻塞消耗在日常运维上，而不是模型质量上。需要注意：文中的可用性数字和“400+ pushes/sec、约 10 倍于其它方案”的性能说法，是作者本人的分析或厂商说法，文中没有给出可复现的 benchmark。

**「可关注」** 值得关注：作者说他本人把仓库镜像到 Entire，这样 GitHub 宕机时仍可继续工作；Entire 兼容 GitHub，并用 Trails 替代 PR 描述 agent 迭代流。这说明迁移成本可能被降低到镜像一层，但企业控制（审计日志、SSO）和定价仍不清晰，因此任何切换都应先以实际吞吐量和故障表现来验证。

**Tags**: `#coding-agent`, `#orchestration`, `#harness`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Niels Provos on the 27-year-old OpenBSD bug](https://blog.github.com/security/niels-provos-on-bcrypt-honeypots-ai-agents-and-imagining-how-things-go-wrong/) ⭐️ 6.8/10

In an interview on the GitHub blog, Niels Provos — co-creator of bcrypt, former security lead at Stripe, and early contributor to Google Safe Browsing — described how Anthropic&\#x27;s Mythos model, announced in April 2026, flagged a vulnerability in OpenBSD that he himself introduced. Provos pulled the OpenBSD Git repository and traced the bug to his own November 1998 commit adding TCP selective and forward acknowledgements. The flaw went undiscovered for 27 years, and in his words &quot;if anybody knows about it, they can bring any of these machines down with just a packet.&quot; The interview relays the finding secondhand: it does not cite Anthropic&\#x27;s announcement, name the model version, or give technical detail on the vulnerability.

rss · GitHub Blog · Dec 29, 16:00

**「为什么重要」** Age is not a safety argument for network code. A commit untouched since November 1998 still left a remotely reachable crash path on OpenBSD, and a model-assisted audit surfaced it; the same interview notes the bug could only be patched, not retracted, and the commit remains in the public repository history.

**「可关注」** 可关注：Provos also describes the reverse case — at Google, he joined the IRC channels where attackers coordinated &quot;search worms&quot; and blocked their queries as they appeared, which pushed them to Bing.

**Tags**: `#model`, `#lab`, `#industry`, `#open-source`

---

<a id="item-ai-daily-2"></a>
### [Sand.ai 开源视频模型 MAGI-2](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973949&amp;idx=1&amp;sn=ce6a6cc814c2c989744e39899d6bcab0) ⭐️ 5.0/10

量子位报道，Sand.ai 开源其旗舰视频生成模型 MAGI-2，并开放基础模型权重与推理代码。报道称该模型于 11 月 25 日发布，具备全模态参考、原生音画同步与多镜头调度能力。文中引用的参考配置显示，生成 540P、25FPS 有声视频需 8 张约 288GB 显存 GPU，单卡推理峰值显存占用为 210GB。该报道属于二手转述，未附官方公告或代码仓库链接，相关细节尚无法独立核对。

rss · 量子位 · Dec 29, 04:31

**「为什么重要」** 旗舰视频模型开放权重和推理代码后，开发者可以直接查看模型和推理链路，而不只通过 API 调用。报道还称，开源首日已有芯片、算力基础设施、推理框架和视频应用等环节的合作伙伴参与适配。

**「可关注」** 可关注：报道给出的 540P、25FPS 有声视频参考配置需要 8 张约 288GB 显存 GPU，单卡推理峰值显存占用为 210GB。

**Tags**: `#model`, `#open-source`, `#industry`

---
{% endraw %}
