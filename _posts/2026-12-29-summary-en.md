---
layout: default
title: "Horizon Summary: 2026-12-29 (EN)"
date: 2026-12-29
lang: en
---

{% raw %}
> From 178 items, 11 important content pieces were selected

---

**Agent Harness Architecture**
1. [pydantic-ai v2.85.0 发布](#item-harness-arch-1) ⭐️ 6.8/10
2. [FastMCP v4.2.12 发布](#item-harness-arch-2) ⭐️ 5.5/10
3. [microsoft/agent-lightning trends on GitHub](#item-harness-arch-3) ⭐️ 5.0/10

**AI Agent Engineer**
1. [SteerGen: policy-checked feedback for LLM agents](#item-agent-engineer-1) ⭐️ 6.0/10
2. [Anthropic removes Claude Desktop fraud-prevention test](#item-agent-engineer-2) ⭐️ 5.5/10
3. [与 LLM 下棋实验：非法落子与推理状态](#item-agent-engineer-3) ⭐️ 5.5/10
4. [Chronicle 双脑语音评测框架](#item-agent-engineer-4) ⭐️ 5.5/10
5. [NumericBridge 诊断 GPU 与 NPU 数值差异](#item-agent-engineer-5) ⭐️ 5.5/10
6. [GLM-5.4 登上 HF 趋势榜：新模型发布，技术细节尚待核实](#item-agent-engineer-6) ⭐️ 5.5/10

**AI Daily**
1. [ICLR 2027: DRBench Pro benchmark for deep research agents](#item-ai-daily-1) ⭐️ 5.0/10

**AI Deals**
1. [Free zero-auth MCP server for SEC filings](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [pydantic-ai v2.85.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.85.0) ⭐️ 6.8/10

pydantic-ai v2.85.0 adds an incremental runtime with deferred capability loading, compaction-scoped state, and MCP-related interfaces. \`SubAgents\` loaded mid-run with \`defer\_loading=True\` can use task control, and \`MCP\(include\_skills=True\)\` offers MCP server skills as deferred capabilities. \`DynamicWorkflow\` and \`RepoContext\` keep their run-scoped parts across a compaction with \`lifetime=&\#x27;run&\#x27;\`, while \`get\_state\` now reports \`MemoryState\` snapshots and stale files from \`ReportStaleFiles\`. The notes are PR titles plus links; there is no migration guidance or breaking-change section.

github · dsfaccini · Dec 28, 17:07

**「设计要点」** Per-run state moves onto \`CapabilityState\`, and \`for\_run\` reading or changing \`CapabilityState\` now warns, becoming an error in the next major version. \`StatePart.frame\_overhead\(\)\` budgets the memory snapshot around its data frame, alongside \`DataCapabilityPart.frame\_overhead\(\)\`.

**「改了什么」** New interfaces include \`DurableTraits.deferred\_replay\_patches\` for capability loaded on demand, \`RunContext.run\_error\` for \`on\_deactivate\`, \`LogfireHistorySource\` so \`ConversationSearch\` can search past runs in Logfire traces, and \`skill\_source\` in \`pydantic\_ai\_harness.skills\`. Pax gains \`/copy\`, \`/rename\`, an \`in\_context\` opt-in for \`InContextCompaction\`, and an \`agent37\` provider for \`/workspace\`.

**Tags**: `#runtime`, `#subagents`, `#mcp`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [FastMCP v4.2.12 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.12) ⭐️ 5.5/10

FastMCP v4.2.12 is out from PrefectHQ/fastmcp. The client now stores each OAuth refresh token with the token endpoint that issued it and only sends it back there; logins saved by 4.2.10 or earlier may require one more browser login, which passing \`issuer=\` can skip, and tokens saved by 4.2.11 must be deleted because the fix cannot fully protect them. A parameter supplied only through FastAPI&\#x27;s \`Depends\(function\)\` now fails to register on FastMCP tools, resources and prompts — previously the client could send any value — while FastMCP&\#x27;s own \`Depends\`, \`@mcp.tool\` on a FastAPI route and \`from\_fastapi\(\)\` behave as before. The release also adds \`AWSCognitoMCPProvider\` and multi-algorithm \`JWTVerifier\(algorithms=\[...\]\)\`, makes HTTP servers wait for lifespan cleanup on SIGTERM or Ctrl+C, returns error \`-32021\` when a client has not declared support for a requested capability, and makes empty \`tags\` or \`components\` sets in \`enable\(\)\`/\`disable\(\)\` match nothing.

github · github-actions\[bot\] · Dec 28, 22:05

**「设计要点」** The auth fix lives in token storage and in registration: each refresh token is bound to its issuing token endpoint, and client-fillable FastAPI dependencies are rejected when a component registers instead of appearing as ordinary arguments. Input requests are capability-gated at the server, which requires declared \`elicitation\`, \`sampling\` or \`roots\` support before sending one.

**「改了什么」** Relative to 4.2.11: \`Depends\(function\)\`-only parameters from FastAPI now cause a registration error, and inside a \`FileSystemProvider\` drop the whole file with a logged warning; empty tag or component filters passed to \`enable\(\)\`, \`disable\(\)\`, \`ctx.enable\_components\(\)\` or \`ctx.disable\_components\(\)\` now match nothing instead of everything; and stopping an HTTP server waits for lifespan cleanup rather than ending the process first.

**Tags**: `#mcp`, `#permissions`, `#tools`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [microsoft/agent-lightning trends on GitHub](https://github.com/microsoft/agent-lightning) ⭐️ 5.0/10

microsoft/agent-lightning showed up on GitHub Trending, described in its README as a roughly 3,500-line lightweight agentic RL framework for training agents against real harnesses, under MIT License, with links to documentation and a technical report. The README states the project was completely refactored in v1.0, with releases earlier than v1.0 kept on a separate legacy branch. A dated news entry \(2026/11\) announces a score centering example for math reasoning that ships GRPO and score centering presets, INT8 inference, and an INT4 attention path, but the item text is cut off there. No changelog, PR links, release notes, or architecture detail accompany the listing, so the scope of the v1.0 refactor and what changed from earlier versions cannot be verified from this source.

rss · GitHub Trending Daily · Dec 29, 04:32

**Tags**: `#eval`, `#runtime`, `#tools`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [SteerGen: policy-checked feedback for LLM agents](https://huggingface.co/papers/2612.39241) ⭐️ 6.0/10

Hugging Face Daily Papers 收录了一篇论文（arXiv 2612.39241，2026-12-29 发布，16 个赞），提出用声明式策略语言 WO-TDL（write-once temporal data logic）约束 LLM agent 的多步工具调用。该语言描述动作顺序与动作数据值之间的关系；策略检查失败时，系统给出纠正性反馈，而不是直接拒绝。作者称现有护栏看不到提议动作的未来后果，拒绝后也几乎不给指导，模型容易放弃任务或重复犯错。目前可见的只有截断后的摘要，没有代码、完整评测数据或可复现的基准结果。

rss · Hugging Face Daily Papers · Dec 29, 04:32

**「为什么重要」** 对 agent harness 和权限设计而言，把策略检查从单步校验扩展到多步调用序列与数据关系，并且用反馈代替简单拒绝，是一个具体的设计方向。这一方向是否成立，取决于论文尚未公开的评测结果。

**「可关注」** 可关注：WO-TDL 如何表达动作顺序与数据值约束，以及纠正性反馈在重复错误和任务放弃上的实测效果；当前缺少可复现数据，暂不足以作为选型依据。

**Tags**: `#harness`, `#permissions`, `#orchestration`, `#guardrails`, `#agents`

---

<a id="item-agent-engineer-2"></a>
### [Anthropic removes Claude Desktop fraud-prevention test](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) ⭐️ 5.5/10

Anthropic published a support note on removing a fraud-prevention test from Claude Desktop. The note says the test ran on fewer than 10% of Free, Pro, Max and Ultra accounts using Claude Desktop between December 15 and 27, and that data collected during the test is being deleted. The FAQ anticipates the question &quot;Was my account included?&quot; but answers with that aggregate share instead of telling users whether their own account was affected. The note does not describe what data was collected, how the check ran, or how it was removed.

hackernews · matthieu\_bl · Dec 29, 01:18 · [Discussion](https://news.ycombinator.com/item?id=51097445)

**「Why it matters」** It is a first-party statement that a client-side check ran on a slice of Claude Desktop accounts for 13 days, which touches permission and telemetry trust for anyone shipping an agent client. What is confirmed is the scope and the deletion claim; the conduct question raised in the comments is not resolved by the note.

**「What to watch」** Watch whether Anthropic adds per-account disclosure or implementation detail: the note offers only an aggregate &quot;fewer than 10%&quot; figure, so an affected user has no way to verify inclusion from the published text alone.

**「Comments」** Commenters converged on criticism of the disclosure: the self-posed &quot;Was my account included?&quot; question is left unanswered per user, and &quot;fewer than 10%&quot; reads to several as a large population rather than reassurance. Some objected that no apology or admission accompanied the removal, with one alleging the data collection exceeded its stated purpose \(an unverified claim\), while another said the episode prompted a cancellation and a move to local models. One commenter pointed to two prior threads, one reporting that an Anthropic engineer confirmed placing a trojan in Claude Desktop \(768 comments\) and another on checking for a hidden device check \(245 comments\).

**Tags**: `#permissions`, `#observability`, `#coding-agent`

---

<a id="item-agent-engineer-3"></a>
### [与 LLM 下棋实验：非法落子与推理状态](https://alexandershov.github.io/playing-chess-with-astra-and-fable/) ⭐️ 5.5/10

An HN-linked personal experiment playing chess against LLMs \(title: &quot;Playing chess with Astra and Fable&quot;\) drew commenters who disputed what the results measure. No write-up text was supplied here, so the harness setup, model versions and move counts are not verifiable from this item. Critics argued the models made illegal moves at a high rate, while one commenter attributed the weak play to not preserving the model&\#x27;s reasoning state between turns, pointing to OpenAI&\#x27;s Responses API cookbook. Others noted LLM chess leaderboards listing ELO above 2000 and GothamChess chatbot tournaments run in 2025 and 2026, where a few entrants played well.

hackernews · NigelTufnel · Dec 28, 08:31 · [Discussion](https://news.ycombinator.com/item?id=51083908)

**「为什么重要」** The disagreement separates two claims still unresolved: whether low chess strength reflects the model, or reflects a harness that drops reasoning state between turns and fails to check move legality. Leaderboard and tournament reports cited in comments suggest the gap is at least partly setup-dependent.

**「可关注」** 可关注：check whether turn-to-turn state handling and move validation are logged before reading a low score as a model limit — the same two failure modes show up in tool-using agent loops.

**「评论」** Commenters split between reading the result as a limit on learning efficiency \(seen far more games than a grandmaster, still plays worse and moves illegally more often than a beginner\) and reading it as an artifact of the setup. One commenter proposed a variant where the model must also judge the legality of its opponent&\#x27;s moves.

**Tags**: `#eval`, `#harness`, `#memory`

---

<a id="item-agent-engineer-4"></a>
### [Chronicle 双脑语音评测框架](https://huggingface.co/papers/2612.41890) ⭐️ 5.5/10

Hugging Face Daily Papers 收录 Chronicle：一个面向双脑语音 agent 的数据合成、后训练与评测框架。它把实时全双工前脑与异步通用后脑配在一起，配套 WavAgentBench 含 1,007 个实时沙箱实例，其中 749 个单轮快照、258 个端到端任务，覆盖代码与通用领域。评测采用 harness 无关设计，可分别测独立前脑、单 harness 跨模型泛化，以及直接对话、本地工具调用、异步委派下的整系统表现。数据侧提到实时执行闭环采集管线，把离线用户行为规格按任务约束、知识边界与依赖门控拆分，原文在此处截断，资料中未见实测结果、代码仓库或复现实验。

rss · Hugging Face Daily Papers · Dec 29, 00:00

**「为什么重要」** 它把「前脑、harness、整系统」三层评测切开，对应了语音 agent 里常见的归属难题：失败到底出在实时层、模型还是编排。目前只有框架与数据构造的描述，缺结果和开源信号，影响范围仍待验证；HF 页面当前为 2 个赞。

**「可关注」** 可关注：harness 无关的三档评测切口（独立前脑、单 harness 跨模型、整系统），以及用 1,007 个沙箱实例混编单轮快照与端到端任务的做法，可作为自建语音 agent 评测集时的切分参考。

**Tags**: `#eval`, `#orchestration`, `#harness`, `#voice-agents`, `#benchmark`

---

<a id="item-agent-engineer-5"></a>
### [NumericBridge 诊断 GPU 与 NPU 数值差异](https://huggingface.co/papers/2612.41334) ⭐️ 5.5/10

Hugging Face Daily Papers 收录了 NumericBridge 的预印本摘要：这是一个开源框架，针对 LLM 从 GPU 栈迁移到 NPU 栈时预测结果与参数更新发生变化的问题，覆盖推理、SFT 和 RL 三类负载。摘要称，用户给出单条自然语言请求后，agent 可自行适配两个环境、跑实验、定位原因、实现并验证修复，最后起草上游 pull request，作者同时提出建设社区共享扩展。当前只有摘要，未给出基准数据、仓库链接和作者机构，条目在 HF 上有 15 次 upvote。

rss · Hugging Face Daily Papers · Dec 29, 04:32

**「为什么重要」** 跨栈数值差异会直接影响 eval 可复现性，是 harness 与基础设施工程师的日常痛点；摘要把“诊断到提交 PR”整条链路交给 agent，思路接近把调试知识做成可复用资产。修复效果与自动化程度目前没有可核验数据。

**「可关注」** 可关注：摘要提到 agent 需自行适配 GPU 与 NPU 两套环境并复现实验，这类任务对运行环境可控性和失败重试的要求，往往比推理本身更决定成败。

**Tags**: `#eval`, `#coding-agent`, `#orchestration`, `#harness`, `#observability`

---

<a id="item-agent-engineer-6"></a>
### [GLM-5.4 登上 HF 趋势榜：新模型发布，技术细节尚待核实](https://huggingface.co/zai-org/GLM-5.4) ⭐️ 5.5/10

The zai-org/GLM-5.4 model repo appeared on Hugging Face&\#x27;s trending list on 2026-12-29 with a trendingScore of 968 and 1230 likes. The listing tags include transformers, safetensors, a non-standard glm\_loop architecture tag, text-generation, conversational, and the languages en, zh, ar, along with the arXiv reference 2602.15763. This indicates that a new GLM text-generation release has entered the trending list, but the feed item gives no benchmarks, context length, license, or pricing. The tags on the repo point to the model card and the arXiv paper for any substantive evaluation.

rss · Hugging Face Trending Models · Dec 29, 04:32

**「为什么重要」** The primary source here is the official zai-org repository, not a secondhand report. The arXiv reference suggests a published technical description behind the release. None of the supplied metadata mentions coding, agent, or harness claims, so it cannot yet be counted as a change relevant to coding-agent work.

**「可关注」** Worth tracking: the glm\_loop tag, which is not a standard transformers architecture name, and arXiv:2602.15763 should be checked in the model card before treating GLM-5.4 as relevant to your stack. The trending-listing numbers alone do not measure capability.

**Tags**: `#coding-agent`, `#open-weights`, `#model-release`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [ICLR 2027: DRBench Pro benchmark for deep research agents](https://mp.weixin.qq.com/s?__biz=MzIwMTc4ODE0Mw==&amp;mid=2247724953&amp;idx=2&amp;sn=fd696973e1847679cff8ccfcebfc9376) ⭐️ 5.0/10

A Zhejiang University and Tencent team introduced DRBench Pro, a knowledge-centric benchmark for professional deep research agents, accepted at ICLR 2027. It is built from Wikipedia knowledge subtrees and covers 24 domains, 144 research tasks, and 44,102 rubrics, and was used to evaluate 16 deep research agents. The authors argue that equal rubric-hit counts can hide the difference between broad coverage and deep investigation. Code and the dataset are public, but the PaperWeekly post is truncated, so detailed result tables and rankings are not visible in the supplied material.

rss · PaperWeekly · Dec 28, 10:07

**「为什么重要」** For teams building or evaluating deep research agents, rubric-hit counts alone can mask whether an agent surveyed many branches or followed a few lines of inquiry further. Mapping rubrics back onto a knowledge tree gives a way to separate breadth from depth.

**「可关注」** Watch how DRBench Pro maps Wikipedia knowledge relations to evidence-backed rubrics; that construction is the key to diagnosing whether a research agent fails by missing branches or by stopping too early.

**Tags**: `#eval`, `#product`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Free zero-auth MCP server for SEC filings](https://fizland.com/docs/ai) ⭐️ 5.0/10

Show HN 帖子（作者 Kos\_fizland）介绍一个免费、零认证的 MCP server，文档在 fizland.com/docs/ai，覆盖 SEC 13F 持仓、Form 4 内部人交易与国会议员交易披露三类数据。帖子未给出配额、速率限制、使用资格或到期时间。HN 上该贴为 1 分、0 评论。

rss · HN Free API / Credits · Dec 28, 16:40

**「为什么重要」** 零认证意味着接入时不需申请 key 或注册，可以直接把披露数据挂进 MCP 客户端试用。三类监管披露数据集中在同一入口，适合先跑通工具调用链路再谈规模化。

**「可关注」** 可关注：材料里没有配额、速率限制或服务期限，适合原型验证，不建议直接用于生产依赖。

**Tags**: `#free-tier`, `#api`, `#mcp`, `#data`

---
{% endraw %}
