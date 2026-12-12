---
layout: default
title: "Horizon Summary: 2026-12-12 (EN)"
date: 2026-12-12
lang: en
---

{% raw %}
> From 189 items, 10 important content pieces were selected

---

**Agent Harness Architecture**
1. [pydantic-ai v2.81.0 Release](#item-harness-arch-1) ⭐️ 7.3/10
2. [OpenCode native Rust CLI preview.6 adds subagent popup](#item-harness-arch-2) ⭐️ 6.8/10
3. [google/adk-go v1.11.0 发布](#item-harness-arch-3) ⭐️ 6.3/10
4. [Cloudflare open-sources Infire, a Rust inference engine](#item-harness-arch-4) ⭐️ 5.8/10

**AI Agent Engineer**
1. [OpenAI 发布 GPT-6.3 Astra](#item-agent-engineer-1) ⭐️ 7.0/10
2. [Cloudflare open-sources Infire, a Rust inference engine](#item-agent-engineer-2) ⭐️ 6.8/10
3. [Search-Engine Bench：47 项任务评测编程智能体](#item-agent-engineer-3) ⭐️ 6.5/10
4. [SearchEvo 拆七层搜索 harness](#item-agent-engineer-4) ⭐️ 6.0/10
5. [datasette-graphql 3.2a0 adds Datasette Agent tools](#item-agent-engineer-5) ⭐️ 5.8/10

**AI Daily**
1. [MInfoVisQA：24 语种图表题考 25 个模型](#item-ai-daily-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [pydantic-ai v2.81.0 Release](https://github.com/pydantic/pydantic-ai/releases/tag/v2.81.0) ⭐️ 7.3/10

pydantic-ai v2.81.0 ships harness and runtime changes: \`ReportToolErrors\` reports tool exceptions to the model, Pax publishes an idle check so a supervisor can restart a session safely, and \`ConversationSearch\` accepts a \`SearchableHistorySource\` that queries its own index. The release adds \`workspace.untrusted\_paths\`, which strips authority from vendored code and git submodules inside a trusted Pax folder, and a \`BedrockAgentCoreSandbox\` workspace that runs \`Coder\`, \`Shell\`, \`FileSystem\`, and other harness capabilities inside an Amazon Bedrock AgentCore Code Interpreter session. The release notes do not include a breaking-change section.

github · dsfaccini · Dec 11, 18:51

**「Design Notes」** Harness capabilities can now avoid a separate \`LocalWorkspace\`: \`FileSystem\`, \`Shell\`, and \`Coder\` accept \`working\_dir=\`, while \`BedrockAgentCoreSandbox\` hosts the same capability set in a remote Code Interpreter session. Permissions split trusted project roots from \`workspace.untrusted\_paths\`, and \`protected\_paths\` on harness \`Permissions\` asks before the agent changes Pax&\#x27;s own settings outside \`/permissions full\`.

**「What Changed」** v2.81.0 adds model-visible tool-error reporting, a published idle-check hook for supervisor-driven session restarts, index-backed conversation search, an untrusted-path permission boundary, and a Bedrock AgentCore sandbox workspace. It also adds \`SqliteIndexedHistorySource\` over an FTS5 index, a disabled Playwright-backed \`browser\` built-in, and \`session\_scope=&\#x27;agent&\#x27;\` for reusing one \`CDPBrowser\` Chrome across runs.

**Tags**: `#sandbox`, `#permissions`, `#tools`, `#runtime`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [OpenCode native Rust CLI preview.6 adds subagent popup](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.6) ⭐️ 6.8/10

\`opencode-native\` is a Rust terminal client for OpenCode that mimics the existing TUI and runs against the same bundled server \(\`opencode 2.5.1\`, unchanged from \`0.1.0-preview.5\`\). Preview.6 replaces the inline bottom drawer with a floating four-tab popup \(\`Subagents\`, \`Shell\`, \`Scripts\`, \`Terminals\`\) with arrow/Tab switching, space-to-fold, live type-to-filter, \`ctrl+f\` failed / \`ctrl+a\` all views, and two-press \`ctrl+d\` deepest-first stop. Child sessions now swap the prompt for a \`Parent › Title\` \(\`k/N\`\) breadcrumb plus a half-cell padded status/model bar, and permission prompts and forms hoist requests out of nested subagents at any depth. It is a preview: only Linux x64 was actually run, macOS/Windows/arm64 builds are signed but untested, and there is no musl/Alpine build. Upgrade in place with \`opencode-native update\`.

github · github-actions\[bot\] · Dec 11, 19:49

**「Design notes」** The client keeps a single server shared with the classic TUI, so both can be used on the same sessions and settings; version skew between the two binaries makes each restart the server on start, which can replay the step a session was on. Nested subagent activity is surfaced by hoisting permission requests upward rather than rendering them in place, and the footer collapses background work into one priority pill.

**「What changed」** Since preview.5: the subagent drawer became a unified floating popup with tab switching, filtering, and deepest-first stop; child sessions gained breadcrumb and status-bar chrome; script plugins moved to upstream \`psychoscript 0.6.0\` with no forks; an idle Bun plugin host shuts down after 10 seconds; \`malloc\_trim\` moved off the UI thread; shutdown now waits the full 11.5-second deadline before \`SIGKILL\`; unsupported CPUs report an explanation instead of a bare \`Illegal instruction\`.

**Tags**: `#subagents`, `#permissions`, `#tools`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [google/adk-go v1.11.0 发布](https://github.com/google/adk-go/releases/tag/v1.11.0) ⭐️ 6.3/10

google/adk-go v1.11.0 was released on 2026-12-11. The release backports remoteagent DisallowEscalate and adds A2A file URI checks against a FileURIPolicy. It also validates REST create-session events, requires user\_id on Agent Engine session and query methods, and fixes content-less event streaming. Much of the release is backports and bug fixes rather than new architecture.

github · adk-go-bot · Dec 11, 14:48

**「设计要点」** Remote-agent escalation is now bounded: DisallowEscalate is backported, and parallelagent stops sibling branches when a sub-agent escalates. Caller file URIs are checked against FileURIPolicy in A2A parts, REST, and Agent Engine.

**「改了什么」** Against v1.10.0, remoteagent gains the DisallowEscalate backport; A2A parts and REST/Agent Engine paths now check file URIs against FileURIPolicy. Agent Engine session and query methods require user\_id, and content-less event streaming is backported.

**Tags**: `#permissions`, `#a2a`, `#runtime`, `#validation`

---

<a id="item-harness-arch-4"></a>
### [Cloudflare open-sources Infire, a Rust inference engine](https://blog.cloudflare.com/open-sourcing-infire/) ⭐️ 5.8/10

Cloudflare open-sourced Infire, its Rust inference engine, as a reference implementation at \`github.com/cloudflareresearch/infire\`. Infire was built to raise throughput per GPU so the same workload needs fewer GPUs; writing it in Rust gave the team control over batching, KV cache memory, and CUDA kernels. Cloudflare says the engine is now a generation behind popular engines on newer-model support and serving features, and that it served mainly as a research project. Measured against SGLang 0.5.18 on 8x H200 nodes in an isolated setup, Infire reached up to ~44% faster prefill and ~14% faster decode at higher concurrency. It also gained disaggregated prefill/decode serving, which Workers AI already runs in production.

rss · Cloudflare AI · Dec 11, 14:00

**「Design notes」** Disaggregation splits into three servers: a router \(\`infire-server-router\`\) that takes OpenAI-compatible completion requests, mints a request ID and sampling seed, and fans out to both; a prefill server \(\`--execution-mode=prefill\`\) on TP4/PP2; and a decode server on TP8/PP1, each on dedicated 8x H200 machines. GPU memory for KV cache pages is preallocated and RDMA-registered at startup; the decode server re-tokenizes the prompt, computes page requirements, and PUTs destination layout to \`/prefills/&lt;request-id&gt;/destination\`, after which prefill ships the cache over RDMA. Model support tracks attention and MoE differences: Llama 4 Scout routes one expert per token, Kimi K2.5 combines several and uses MLA, caching a compact latent KV vector plus a positional key per token instead of full K/V per head.

**Tags**: `#runtime`, `#memory`, `#open-source`, `#performance`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [OpenAI 发布 GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) ⭐️ 7.0/10

OpenAI 发布 GPT-6.3 Astra：ChatGPT Plus、Pro、Business 的用量提到 6.2 的 3 倍，API 标准与 fast 模式提速 25%。官方自报 Terminal-Bench 4.1 高于 Gemini 4 Neon 和 Claude Fable 5.2，单任务成本为后者的十分之一；Artificial Analysis 仍把 Fable 5.2 Max 排高 1 分，并称 Astra 相对 6.2 的 2 分提升只多花约 4k 输出 token。Responses API 新增原生音频输入、\`video\_read\_call\` 客户端取帧工具，以及可设 \`deadline: 24h\` 的 persistent 推理模式。上述评测与能力描述多为厂商自报与二手转述，官方正文未随材料提供。

hackernews · sfkgtbor · Dec 11, 18:57 · [Discussion](https://news.ycombinator.com/item?id=50857431)

**「为什么重要」** 长时推理与客户端取帧把会话拉长到跨多次工具调用，harness 要管住 deadline、token 预算和帧数据回调，这些接口今天就能验证。排名是否真的易主，第三方数据还没给出结论。

**「可关注」** 可关注：\`persistent\` 必须显式写 deadline，24h 档更贵且评论称并非总是更好，先在长探索任务上做对比再决定是否进默认链路。

**「评论」** 评论称写作清晰度、影音生成、意图理解和「偷懒」都有改善，也有人用一个 HTML 小游戏测试说各家用例已饱和，只能看年内进度。分歧最大的是可观测性：有人抱怨每 40 秒只给三个词的推理标题，看不出模型为何走偏，并称 Anthropic 侧能更快介入。

**Tags**: `#coding-agent`, `#eval`, `#harness`, `#observability`, `#orchestration`

---

<a id="item-agent-engineer-2"></a>
### [Cloudflare open-sources Infire, a Rust inference engine](https://blog.cloudflare.com/open-sourcing-infire/) ⭐️ 6.8/10

Cloudflare open-sourced Infire, its Rust inference engine, as a reference implementation at github.com/cloudflareresearch/infire. The post states plainly that Infire is &quot;a generation behind other popular inference engines in its support for newer models and serving features&quot;; it began as a research project aimed at raising throughput per GPU so the same workload needs fewer GPUs. Cloudflare reports that on 8x H200 nodes, using its internal Workers AI benchmark suite in an isolated environment, Infire reached up to ~44% faster prefill and ~14% faster decode than SGLang 0.5.18 at higher concurrency levels on Kimi K2.7 Code. The engine now supports disaggregated prefill/decode across three servers \(router, prefill, decode\), with prefill at TP4/PP2 and decode at TP8/PP1, and requires RDMA-capable interfaces; the post warns the disaggregated setup has no application-layer authentication and should stay on a private network.

rss · Cloudflare Engineering · Dec 11, 14:00

**「Why it matters」** Most of the detail sits in the disaggregated path rather than in the engine itself: the decode server independently tokenizes the prompt to compute page needs and sends a destination document to the prefill server over \`PUT /prefills/&lt;request-id&gt;/destination\`, including a layout block \(architecture, cache dtype, tokens per page, layer count, page bytes, TP/PP size\) and per-rank RDMA addresses. Cloudflare says Workers AI production traffic moved to disaggregated serving and p90 time per token fell roughly 3x, but it does not claim Infire runs that production traffic — the Llama 4 Scout deployment explicitly did not use Infire.

**「Watch for」** Worth noting: the KV cache transfer contract is fully specified in the published example, including \`page\_bytes: 2248704\`, \`tokens\_per\_page: 64\`, \`layer\_count: 61\` and per-rank physical page addresses, which makes the prefill/decode split reproducible; the same document also shows the setup ships without application-layer authentication.

**Tags**: `#inference-engine`, `#rust`, `#gpu-efficiency`, `#open-source`, `#model-serving`

---

<a id="item-agent-engineer-3"></a>
### [Search-Engine Bench：47 项任务评测编程智能体](https://huggingface.co/papers/2612.16984) ⭐️ 6.5/10

Hugging Face Daily Papers 收录了一篇论文，该论文提出了 Search-Engine Bench，并称其为第一个评测编程智能体开发与优化搜索引擎能力的基准。它包含 47 项贴近真实场景的任务，覆盖搭建与优化搜索流水线、训练骨干模型、开发检索增强生成系统。每项任务都把在公开验证数据上的交互式开发，与在私有留出查询上的隔离评测分开。作者还评测了具有代表性的闭源与开放权重 LLM，并将它们与常用编程智能体 harness 配对。HF 页面显示 31 个赞、发布日为 2026-12-12；所提供的摘要文本在「although coding ag…」处截断，因此没有具体分数、代码链接或实现细节。

rss · Hugging Face Daily Papers · Dec 12, 12:26

**「为什么重要」** 公开验证集与私有留出集的设计针对一个具体缺口：智能体可以反复针对可见数据调整系统，但只有未公开的查询才能检验它是否真正泛化。该基准还把模型与 harness 搭配评测，这正是做 harness 对比的人需要的设置。论文尚未公布结果，因此现在还无法判断区分度有多大。

**「可关注」** 可关注：摘要只说明了公开集与私有留出集的划分，没有说明隔离如何执行、由谁执行，以及 harness 的差异是否能与模型差异分开报告。

**Tags**: `#coding-agent`, `#eval`, `#harness`, `#rag`

---

<a id="item-agent-engineer-4"></a>
### [SearchEvo 拆七层搜索 harness](https://huggingface.co/papers/2612.15230) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 2612.15230，提出搜索 agent harness SearchEvo。它把 harness 拆成七层：三个锁定评估层（sandbox、zero-cache gateway、judge），四个按因果顺序演化的执行层（检索工具、证据记忆、循环控制、研究计划）。作者列出的动机是开放网页检索的三个难点：静默检索失败与噪声 judge 分数让验证不可靠，层间耦合缺因果顺序让失败难以归因，长而嘈杂的执行轨迹让编辑效果难以预判。目前只有摘要，没有基准结果、代码或性能数据；HF 页面显示 33 次点赞。

rss · Hugging Face Daily Papers · Dec 12, 12:26

**「为什么重要」** 把评估层固定、只让执行层按依赖顺序演化，是 test-time harness 自改进在开放检索场景里的一种具体拆法；它点出的验证、归因、编辑三个问题，做自改 harness 的人都会撞上。这套分层能否带来更好的自改进效果，材料里没有证据。

**「可关注」** 可关注：评估层（sandbox、gateway、judge）与执行层之间的边界怎么划，以及「编辑效果要可归因」这一约束如何落到分层接口和轨迹日志上。论文尚未给出该分层优于整体改动的证据。

**Tags**: `#harness`, `#eval`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-5"></a>
### [datasette-graphql 3.2a0 adds Datasette Agent tools](https://github.com/simonw/datasette-graphql/releases/tag/3.2a0) ⭐️ 5.8/10

simonw published datasette-graphql 3.2a0 on 2026-12-11. The alpha adds an optional Datasette Agent integration: installing the plugin alongside the agent gives the agent tools to help compose and test GraphQL queries \(\#110\). The release note lists no benchmarks, architecture details, or breaking changes, and the integration is opt-in.

github · simonw · Dec 11, 21:16

**「Why it matters」** It is a small, concrete example of exposing a query language to an agent as tools, not just as a schema. The note does not establish whether the tools improve query correctness or latency.

**「What to watch」** What to watch: the agent path is described only as query composition and testing aids; no accuracy or latency baseline is provided, so treat it as an alpha interface to evaluate.

**Tags**: `#tools`, `#graphql`, `#datasette`, `#agent-integration`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [MInfoVisQA：24 语种图表题考 25 个模型](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652748459&amp;idx=3&amp;sn=9fe3e6e0c6a761930d470f0af25f0127) ⭐️ 5.0/10

New Zhiyuan reports a benchmark, MInfoVisQA, that renders 128 chart and table questions into 24 languages and tests 25 multimodal models. With the English question and answer fixed, the report says average accuracy on each of the other 23 chart languages was lower than on English charts, with drops of 1.5 to 18.4 percentage points. One cited case has GPT-5.6-Luna answer “winter” for an English chart and “autumn” after the same chart is translated into Japanese. The post is secondary and mostly image-based; the linked paper \(arXiv 2611.21644\) and leaderboard were not independently checked here.

rss · 新智元 · Dec 11, 23:40

**「为什么重要」** The reported spread is a concrete reason to separate chart language from chart-reading ability: if the same data and English prompt produce different answers after localization, single-language chart benchmarks can overstate reliability.

**「可关注」** 可关注：Add chart language as an explicit evaluation axis, then compare per-question outputs across localized versions of the same data instead of relying only on average scores.

**Tags**: `#eval`, `#model`, `#multimodal`

---
{% endraw %}
