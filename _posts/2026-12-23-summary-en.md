---
layout: default
title: "Horizon Summary: 2026-12-23 (EN)"
date: 2026-12-23
lang: en
---

{% raw %}
> From 233 items, 17 important content pieces were selected

---

**Agent Harness Architecture**
1. [Codex rust-v0.180.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [Pydantic AI v2.84.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [opencode-native preview.8 发布](#item-harness-arch-3) ⭐️ 6.8/10

**AI Agent Engineer**
1. [Google DeepMind 为 AI Agent 增加实时安全监督](#item-agent-engineer-1) ⭐️ 6.8/10
2. [代码检索基准隐藏正例审计](#item-agent-engineer-2) ⭐️ 6.5/10
3. [Google DeepMind 谈 Gemini 后训练：无基准，社区质疑](#item-agent-engineer-3) ⭐️ 6.0/10
4. [Self-trained classifiers for LLM routing decisions](#item-agent-engineer-4) ⭐️ 6.0/10
5. [CyberPlayground repo vulnerability benchmark](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Datasette OTel traces debug SQL](#item-agent-engineer-6) ⭐️ 5.5/10
7. [SIMON：编码 Agent 写 50 Hz 人形机器人动作程序](#item-agent-engineer-7) ⭐️ 5.5/10

**AI Daily**
1. [ChatGPT for Financial Services gets GPT-6.3 Astra](#item-ai-daily-1) ⭐️ 8.8/10
2. [OpenAI updates how it uses safety cases for training](#item-ai-daily-2) ⭐️ 7.3/10
3. [GitHub Qubot adds two learning loops](#item-ai-daily-3) ⭐️ 7.3/10
4. [LongBanana 多图生成评测集开源](#item-ai-daily-4) ⭐️ 5.5/10

**AI Deals**
1. [黄龙岛 Token 自由岛送一年会员](#item-ai-deals-1) ⭐️ 6.0/10
2. [XLLM 发放 ¥6 API 体验额度](#item-ai-deals-2) ⭐️ 5.0/10
3. [Claude 节日双倍额度晒单，细节待确认](#item-ai-deals-3) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [Codex rust-v0.180.0 发布](https://github.com/openai/codex/releases/tag/rust-v0.180.0) ⭐️ 7.8/10

openai/codex 发布 rust-v0.180.0。\`codex exec\` 与 \`codex review\` 新增 \`--effort\`，本地运行还支持 \`--verbosity\` 与 \`--reasoning-summary\`；本地 \`codex exec\` 可直接控制 service tier、approval reviewer、web search 与 memory reads。符合条件的 \`workspace-write\` 会话改为默认走自动审批复核，同时保留显式 reviewer 选择与托管策略。Codex 现可跟踪长时间运行的 MCP task 至完成，并在 TUI 与 \`codex exec\` 显示实时进度。

github · github-actions\[bot\] · Dec 23, 01:47

**「设计要点」** 审批默认值同时受显式 reviewer 选择与托管策略约束，host feature policy 在配置层合并前和每类 host 上分别生效。MCP task 进度通过 app-server 客户端接口对外暴露，文档已给出说明。上下文压缩在回合开始前计入待发送的用户文本，以减少溢出。Linux 沙箱修正了符号链接与 bind mount 上的权限判定，并避免并发运行互相移除仍在使用的挂载点。

**「改了什么」** 相对 rust-v0.179.0，CLI 控制面扩展到 effort、verbosity、reasoning summary 以及 service tier、审批复核、web search、记忆读取的开关注入；\`workspace-write\` 默认审批行为改为自动复核；MCP 返回 task 的工具调用可被持续跟踪并输出进度。此外新增 turn 运行中开启会话、按名称或 ID 恢复线程、打开设置的能力。

**Tags**: `#runtime`, `#tools`, `#mcp`, `#permissions`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [Pydantic AI v2.84.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.84.0) ⭐️ 7.8/10

Pydantic AI v2.84.0 adds harness-level controls for tool withdrawal, compaction, state placement, and prompt authority. Withdrawn tools are recorded in \`ToolAvailabilityDeltaPart.tools\_removed\`, propagated to every model, refused when called, and kept withdrawn across compaction. Capabilities can retain their latest parts across compaction, state can be recorded before the user prompt by default, and stored \`SystemPromptPart\` content above a configured authority can be lowered to framed data.

github · dsfaccini · Dec 22, 23:46

**「设计要点」** Tool-availability deltas carry removed tools to models and block later calls, while \`CompactionSurvival\` controls which capability parts survive compaction. \`sanitize\_messages\(max\_authority=...\)\` lowers high-authority stored system-prompt parts to framed data, and state placement can default to before the user prompt with \`placement=&\#x27;append&\#x27;\` as an option.

**「改了什么」** This release adds persistent tool-withdrawal tracking, configurable compaction survival for capability parts, state recording before the user prompt by default, and authority-based sanitization of stored \`SystemPromptPart\` content. It also adds authority lowering for capabilities and workspace sources, plus Pax and model-provider features.

**Tags**: `#tools`, `#memory`, `#runtime`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [opencode-native preview.8 发布](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.8) ⭐️ 6.8/10

opencode-native 是 OpenCode 终端客户端的 Rust 重写版本，与 \`opencode\` TUI 共用同一个服务端。本次发布 cli-rs-v0.1.0-preview.8，主要改动是让运行中的 Code Mode 脚本和 subagent worker 可以在界面内直接查看并控制：运行中的脚本内联显示在 \`Subagents\` 弹窗中它所属的会话下，\`agent\(\)\` 子项嵌套并可折叠，按 \`Enter\` 打开完整的 \`execute\` 代码视图，按 \`ctrl+d\` 停止脚本前会先确认。该版本捆绑的 \`opencode\` 服务端从 2.6.6 升到 2.6.7。官方标明这只是预览版：只在 Linux x64 上实际运行过，macOS、Windows 和 Linux arm64 构建方式相同，但本版未测试；不提供 Alpine 等 musl 系统构建。

github · github-actions\[bot\] · Dec 22, 13:31

**「设计要点」** 客户端与服务端分开发布但同包下载，\`opencode-native\` 与 \`opencode\` 共享会话、设置和后台服务。若本地已有的 \`opencode\` 版本较旧，两边启动时会各自用自己的版本重启服务；正在进行的会话会自动继续，但模型可能重做上一步，导致命令执行两次。因此，官方要求先把 \`opencode\` 更新到 v2.6.7 或更高版本。

**「改了什么」** 相对 0.1.0-preview.7：\`Subagents\` 弹窗默认展开，嵌套显示 \`agent\(\)\` 子项，并内联显示运行中的 Code Mode 脚本；\`Active\` 视图保留已打开且处于空闲的 \`agent.start\(\)\` worker；深度大于等于 2 的正在工作的 subagent 现在可以稳定发现。处于 held 状态的 \`subagent\_join\` 任务会在子执行结束后继续保持 active，直到 \`experimental.job.updated\` 结算它。已弃用的 \`model.dialog.usage\` 键位被移除，同时为已发布的具名 LiteLLM 网关更新了生成的 flags 和类型。

**Tags**: `#subagents`, `#tools`, `#runtime`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Google DeepMind 为 AI Agent 增加实时安全监督](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) ⭐️ 6.8/10

On 2026-12-22, Google DeepMind published a blog post describing an early assessment of a built-in security oversight agent that monitors AI agents in real time. The post is first-party and framed as an early assessment rather than a release. The supplied material contains only the title and a one-line description, so no architecture, code, benchmark data, or availability details can be verified from it. It concerns the teams working on agent permissions, guardrails, and runtime observability.

rss · Google DeepMind · Dec 22, 14:02

**「Why it matters」** Security oversight baked into the agent runtime is a different approach from external guardrail layers that sit beside the agent. DeepMind naming this as a built-in component shows a major lab is developing oversight in this area. Since the material gives no technical details, how it observes, intervenes, or enforces policy is not yet established.

**「What to watch」** 可关注：一些 agent 平台正在把权限检查和运行时监控直接做进 harness，而不是挂在外面。当前材料没有说明监督 agent 如何检测或介入，也没有说明它是否可配置。在读到具体限制之前，值得继续关注。

**Tags**: `#permissions`, `#observability`, `#harness`, `#coding-agent`

---

<a id="item-agent-engineer-2"></a>
### [代码检索基准隐藏正例审计](https://huggingface.co/papers/2612.33656) ⭐️ 6.5/10

Hugging Face Daily Papers 于 2026-12-23 收录论文《Hidden Positives: Why Code Retrieval Benchmarks Underestimate Model Quality》（76 票），指出代码检索基准把有效的替代实现当作负例，导致跨模型比较不稳定并压低测得性能。审计覆盖 6 个基准、11,861 组采样 query-code 对，其中被 GPT-5.4 判为相关的候选中，58.9%–92.6% 不在原始正例标签里。论文提出统一协议：由单个 LLM 裁判在固定 prompt 下为每个模型重标 top-10 检索候选，用一致语义标准替代异构标注协议。摘要被截断，训练阶段的“smaller LLM-super…”部分细节尚不清楚。

rss · Hugging Face Daily Papers · Dec 23, 03:27

**「为什么重要」** 文本-代码嵌入支撑现代代码智能系统，而论文给出的比例说明：在这些基准上读出高低的差距，可能一部分来自标签缺漏而非模型差异。已发生的是审计与重标协议，重标之后各模型的排名是否改变，论文摘要未给出结论。

**「可关注」** 可关注：如果你在这 6 个基准上对比代码检索模型，top-10 候选经单一 LLM 裁判重标前后的读数不可直接互换，因为一致性语义标准变了。

**Tags**: `#eval`, `#coding-agent`, `#llm-as-judge`

---

<a id="item-agent-engineer-3"></a>
### [Google DeepMind 谈 Gemini 后训练：无基准，社区质疑](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/) ⭐️ 6.0/10

A Hacker News submission from December 22, 2026 links to a Google DeepMind Q&amp;A with Melvin Johnson on Gemini post-training, submitted under the framing that Google has returned Gemini to the frontier. The Q&amp;A is interview-level: no reproducible benchmarks, code, architecture details, or changelog accompany it. Commenters push back on the frontier claim, and one notes a third-party Zapier report where Neon beat Claude Opus 5.6 on business workflows while lagging on other benchmarks. The submission matters mainly to people tracking Gemini, not to agent harness work with a testable claim attached.

hackernews · xnx · Dec 22, 19:47 · [Discussion](https://news.ycombinator.com/item?id=51012173)

**「为什么重要」** The debate is about whether Google&\#x27;s public models match its internal ones, and the linked Q&amp;A provides no data to settle it. For agent engineers, the only concrete benchmark in the thread is third-party and narrow: business workflows only.

**「可关注」** Watch for: whether Google follows the post-training Q&amp;A with benchmark detail, since the frontier framing currently rests on a commenter-cited Zapier report on business workflows rather than first-party numbers.

**「评论」** One commenter ran the Q&amp;A text through Pangram, which flagged it as AI-written and said the wording looked off. Others doubt Google is at the public frontier, arguing it likely held stronger internal models that are only now appearing, while another points to tiered consumer access divided by model, which they see as unlike OpenAI and Anthropic.

**Tags**: `#gemini`, `#post-training`, `#frontier-models`, `#model-evaluation`, `#community-discussion`

---

<a id="item-agent-engineer-4"></a>
### [Self-trained classifiers for LLM routing decisions](https://www.gradiated.com/library/train-your-own-decision-model/) ⭐️ 6.0/10

A practitioner write-up on Hacker News argues that a &quot;decision model&quot; is just a classifier, and that teams routing or gating LLM calls may do better training one on their own labeled data than calling a general decision API. The author says Jev, after being used in production, &quot;didn&\#x27;t work well for me,&quot; and describes comparisons spanning Jev, Haiku and Luna Decision via API, local Gemma, D3 and Qwen, and fine-tuned BERT and TF-IDF with logistic regression. Commenters report a similar picture: off-the-shelf models get you fairly far, and fine-tuning wins only when the labeled data is plentiful and clean. No dataset sizes, benchmark numbers, or reproducible protocol appear in the material provided.

hackernews · joshsny · Dec 22, 16:53 · [Discussion](https://news.ycombinator.com/item?id=51009503)

**「为什么重要」** Anyone building routing or gating logic on top of an LLM app faces a concrete choice between an off-the-shelf decision API and a small classifier trained in-house. Because the thread reports no measured results, it is a prompt to run your own comparison rather than a settled finding.

**「可关注」** Calibration deserves a separate check. One commenter notes that naive cross-entropy training does not produce well-calibrated probabilities, and that learning a single temperature parameter on the logits \(Guo et al. 2017\) is a cheap fix — worth it if that low-confidence band gets escalated to a human.

**「评论」** Commenters converge on the bottleneck being high-quality labels rather than model size. They diverge on base models: one reports Gemma 4 31B with a light LoRA and a calibrated option-token readout getting close to top performers, with Gemma ahead of Qwen and dense ahead of MoE in their own project, while another flags the article&\#x27;s omission of probability calibration as a significant gap.

**Tags**: `#orchestration`, `#eval`, `#harness`

---

<a id="item-agent-engineer-5"></a>
### [CyberPlayground repo vulnerability benchmark](https://huggingface.co/papers/2612.18102) ⭐️ 6.0/10

A preprint listed on Hugging Face Daily Papers introduces CyberPlayground, a benchmark for repository-level agentic vulnerability discovery with 178 audit tasks, 501 synthesized vulnerabilities, and 90 real-world open-source projects. The authors target CVE leakage and outcome-only scoring, arguing that prior benchmarks show which models find more vulnerabilities but not why agents miss others. The item provides only an abstract excerpt, with no code, dataset release, baseline results, or contamination-validation details; it has 166 upvotes on Hugging Face.

rss · Hugging Face Daily Papers · Dec 23, 03:27

**「为什么重要」** It addresses two concrete weaknesses in existing security-audit benchmarks: tasks built on known CVEs risk pre-training contamination, and outcome-only scoring offers limited attribution for agent failures. The impact is narrow, focused on repository-level vulnerability-discovery agents.

**「可关注」** 可关注：Watch for the missing code, dataset, baseline results, and contamination checks before treating the benchmark&\#x27;s controllability and realism claims as established.

**Tags**: `#eval`, `#coding-agent`, `#benchmark`, `#security`

---

<a id="item-agent-engineer-6"></a>
### [Datasette OTel traces debug SQL](https://simonwillison.net/2026/Dec/22/opentelemetry-traces/) ⭐️ 5.5/10

Alex Garcia added OpenTelemetry support to Datasette earlier this year. In the Datasette Advent Day 22 video, he uses it to trace a slow SQL query in a dashboard built over 7 million flight rows, then fixes the query with indexes. The demo uses three plugins: datasette-otel-viewer for local trace debugging, datasette-otel-otlp-exporter for sending traces to OTLP endpoints, and datasette-otel-file-exporter for exporting traces to JSON or Parquet locally or in S3.

rss · Simon Willison · Dec 22, 23:58

**「Why it matters」** It is a concrete, reproducible example of using traces to locate a slow query before changing indexes, rather than guessing from query plans alone. The plugins also show how the same trace data can stay local or leave Datasette through OTLP and file exports.

**「Engineer takeaway」** Consider: trace the slow SQL path first, then add indexes based on the spans. The local viewer, OTLP exporter, and JSON/Parquet exporter cover different debugging and storage paths around the same OpenTelemetry data.

**Tags**: `#observability`, `#coding-agent`, `#tooling`, `#datasette`, `#opentelemetry`

---

<a id="item-agent-engineer-7"></a>
### [SIMON：编码 Agent 写 50 Hz 人形机器人动作程序](https://huggingface.co/papers/2612.35514) ⭐️ 5.5/10

Hugging Face Daily Papers 收录论文《Do as SIMON Says: Agentic Self-Improving Motion Synthesis for Humanoid Robots》，页面显示 11 个 upvote，无评论。方法上，SIMON 让编码 Agent 写出可编辑的 50 Hz 全身动作程序，交给物理验证器 HERO-S（带里程计感知的全局跟踪器）执行，再由 Agent 诊断失败并把已验证的反思、工具和技能蒸馏成语言上下文，全程不更新权重。摘要称系统从零开始、只给语言规格、不用动作先验，但摘要在此处截断，未见代码仓库或量化结果。

rss · Hugging Face Daily Papers · Dec 23, 00:00

**「为什么重要」** 它把「写代码—物理执行—失败诊断—技能记忆」这一验证器回路放到人形机器人动作这个窄领域里跑通。对做 agent harness 的人，可借鉴的是这种分层：可编辑的程序产物、外部物理验证器、纯语言技能记忆。是否可迁移到其他领域，材料尚未给出证据。

**「可关注」** 可关注：论文主张纯语言递归自我改进能沉淀可复用技能，但摘要没给量化结果，也没放代码；验证器回路是否真能脱离人形机器人动作场景，还需等完整论文或复现。

**Tags**: `#coding-agent`, `#eval`, `#memory`, `#orchestration`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [ChatGPT for Financial Services gets GPT-6.3 Astra](https://openai.com/index/chatgpt-financial-services-updates) ⭐️ 8.8/10

OpenAI 更新 ChatGPT for Financial Services，底层模型换为 GPT-6.3 Astra。官方页面列出四项变化：更强的金融推理、改进的金融搜索、公司筛选工具，以及扩充的金融数据。来源只是一段简短的宣传文字，没有基准测试、可用范围、定价，也没有说明这是否伴随更广的模型发布。

rss · OpenAI Blog · Dec 22, 19:00

**「为什么重要」** 金融是数据密集、检索与筛选占大头的工作流，这类垂直产品是观察 Astra 在受约束检索和结构化筛选上表现的一个窗口。不过目前只有厂商自述的能力描述，没有可核对的评测结果。

**「可关注」** 可关注：GPT-6.3 Astra 先以垂直产品名义出现，通用版发布说明、API 可用性与配额都还没有公布。

**Tags**: `#model`, `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-2"></a>
### [OpenAI updates how it uses safety cases for training](https://openai.com/index/openai-safety-cases-update) ⭐️ 7.3/10

OpenAI published a blog post describing how it uses safety cases to decide when to start or pause a training run. The post says teams assess alignment, containment, and monitoring as part of that decision. Beyond that overview, the source gives no new mechanism, timeline, or comparison with earlier practice.

rss · OpenAI Blog · Dec 22, 12:00

**「Why it matters」** The post ties evaluation of alignment, containment, and monitoring to an operational gate on training runs. That makes it a concrete statement of how OpenAI says it bounds a training decision, though the source does not show the criteria that actually trigger a pause.

**「What to watch」** What to watch: whether OpenAI later publishes the thresholds or evidence standard behind a start-or-pause decision. The post names the three assessment areas but states no thresholds.

**Tags**: `#policy`, `#lab`, `#eval`

---

<a id="item-ai-daily-3"></a>
### [GitHub Qubot adds two learning loops](https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream/) ⭐️ 7.3/10

GitHub&\#x27;s second post on Qubot, its internal Copilot-powered analytics agent, describes two automated loops that run between user requests. A nightly job pulls raw query history from both query engines, filters to successful human ad hoc queries, dedupes them by fingerprint, ranks by multi-day, multi-user adoption and recency, then has an agent describe each in plain English so the library is searchable by intent. A weekly job reviews Qubot&\#x27;s session logs, which record reasoning, failed queries and retries, and proposes fixes as pull requests. GitHub says the library raised offline accuracy on hard questions by about 20 percentage points with no meaningful response-time increase; it frames both loops as a first step toward a self-improving agent.

rss · GitHub Blog · Dec 22, 16:00

**「Why it matters」** The post shows a concrete alternative to retraining: keep the model fixed and have background jobs distill past work into curated context that the agent retrieves at request time. The stated criteria — actionable, generalizable, non-obvious — treat context as a scarce budget, not a store to fill.

**「What to watch」** What to watch: both loops run only when enough evidence has accumulated, and GitHub tags each description by engine, fingerprint, prompt version and model so repeat queries are not re-described — a cheap way to bound token spend on background enrichment.

**Tags**: `#product`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [LongBanana 多图生成评测集开源](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651082263&amp;idx=3&amp;sn=a37c020b23069b97a9237a15ac8418b4) ⭐️ 5.5/10

可灵 AI 联合华南师范大学与滑铁卢大学 TIGER Lab 提出 LongBanana，构建 90 个专家设计任务与 4670 个原子检查项，获 NeurIPS 2026 Evaluations &amp; Datasets Track 录用。典型用例平均约 32 张异构参考图、约 20 项约束、约 50 个评价项，分三个能力套件、九个子类别。固定 Nano Banana 2 图像后端时，OpenClaw 配合 RPR 工作流的总体平均分为 78.4，任务通过率为 47.8%，比获得额外任务结构信息的静态编排基线高 12.2 个百分点；报道同时指出，这一优势并未覆盖所有任务类型，该工作流在不同框架上也并非同样有效。

rss · 机器之心 · Dec 22, 09:02

**「为什么重要」** 多参考生图的错误往往发生在参考图之间：某种颜色属于哪只包、哪些素材该排除、数量与位置是否对齐。LongBanana 让合成指令与原子检查项共享同一份实体—关系图，漏生成的对象、错选的款式、被改写的属性都能落到具体实体或绑定关系上，而不是只给一个整体质量分。

**「可关注」** 可关注：从实体—关系图同时派生指令与原子检查项，评测失败时可回落到具体实体、属性或关系，而不是一个总分。

**Tags**: `#model`, `#eval`, `#product`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [黄龙岛 Token 自由岛送一年会员](https://www.ifanr.com/1703561?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 6.0/10

Alibaba Charity and Qianwen Office have partnered with Huanglong Island in Shengsi County, Zhejiang, on a program described as China&\#x27;s first &quot;Token Free Island.&quot; Visitors who physically land on the island can claim a one-year Qianwen Office membership for free, while long-term resident founders can apply for additional AI support. Those who use AI to take part in island projects or solve local problems may receive extra Token rewards, and the membership remains usable after departure. The report does not give a redemption link, deadline, or details on account binding or fees.

rss · 爱范儿 · Dec 22, 03:32

**「为什么重要」** Anyone already planning a trip to Huanglong Island can keep the year-long membership after leaving. It is not a remote claim.

**「可关注」** 可关注：The main barrier is physical presence on Huanglong Island; the report lists no redemption path, cutoff date, or account and payment terms.

**Tags**: `#free-tier`, `#promo`, `#limited-free`, `#credits`

---

<a id="item-ai-deals-2"></a>
### [XLLM 发放 ¥6 API 体验额度](https://www.v2ex.com/t/1266774#reply41) ⭐️ 5.0/10

XLLM is running a V2EX promotion from 16:00 on Dec 22 to Dec 28. New users who register during the event and reply with their site username or UID can receive ¥6 in API credits, limited to one per person, with no recharge or QQ required. Existing users who registered and used XLLM before Dec 24 can post real feedback and submit a ticket with their username and feedback to receive ¥6, also once per person. The post says all models are self-hosted with censorship and refusal variables removed, and it includes an affiliate registration link.

rss · V2EX Hot · Dec 22, 13:39

**「为什么重要」** The credit is small, but no recharge is required, so it offers a low-commitment way to test the API before deciding whether to integrate it.

**「可关注」** 可关注：New users must reply with a username or UID and pass manual verification; existing users must also submit a ticket. The post uses an affiliate link and makes vendor claims about removed censorship that are not independently verified.

**Tags**: `#credits`, `#promo`, `#api`, `#limited-free`

---

<a id="item-ai-deals-3"></a>
### [Claude 节日双倍额度晒单，细节待确认](https://www.v2ex.com/t/1266583#reply27) ⭐️ 5.0/10

V2EX 用户 tinywind 发帖称刚收到 Claude 的节日双倍额度，并附了 3 张截图。帖中没有翻倍后的具体额度、适用订阅档位、活动起止时间或地区限制，也没有官方公告与领取链接。发帖时间为 2026 年 12 月 22 日，作者同时询问其他人拿到的是哪个档位与活动。

rss · V2EX Hot · Dec 22, 03:44

**「可关注」** 可关注：目前只有社区一手晒单，未给出额度数值与截止时间；是否面向所有人、现在是否仍可领取，都无法从帖中确认。

**Tags**: `#promo`, `#limited-free`, `#credits`

---
{% endraw %}
