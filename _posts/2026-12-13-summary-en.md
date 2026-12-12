---
layout: default
title: "Horizon Summary: 2026-12-13 (EN)"
date: 2026-12-13
lang: en
---

{% raw %}
> From 156 items, 8 important content pieces were selected

---

**Agent Harness Architecture**
1. [OpenHands v1.54.0 发布](#item-harness-arch-1) ⭐️ 6.3/10
2. [FastMCP v4.2.9 turns on Host/Origin checks](#item-harness-arch-2) ⭐️ 5.5/10
3. [langgraph 1.3.3 补丁版发布](#item-harness-arch-3) ⭐️ 5.3/10
4. [EveryInc Compound Engineering plugin](#item-harness-arch-4) ⭐️ 5.0/10

**AI Agent Engineer**
1. [Search-Engine Bench 发布：47 项搜索栈任务](#item-agent-engineer-1) ⭐️ 7.0/10
2. [datasette-graphql 3.2a0 加入 Agent 支持](#item-agent-engineer-2) ⭐️ 5.5/10
3. [SearchEvo splits search-agent harness into seven layers](#item-agent-engineer-3) ⭐️ 5.5/10

**AI Deals**
1. [GPT-6.3 Astra 发布，Plus 额度提至 3 倍](#item-ai-deals-1) ⭐️ 6.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [OpenHands v1.54.0 发布](https://github.com/OpenHands/OpenHands/releases/tag/v1.54.0) ⭐️ 6.3/10

OpenHands v1.54.0 shipped on 2026-12-12. The release adds a default conversation budget on a new Conversation limits settings page, keeps Projects&\#x27; own profiles out of normal conversation pickers, routes merge requests, issues and links to the self-hosted GitLab host in the git panel and composer chips, and surfaces all SDK ACP providers with generalized model discovery. Bug fixes cover plain webhook URL labeling and long event-source name wrapping in automations, Show Agent Tools &amp; Metadata staying off Home after leaving a conversation, optional integrations dropped from the connect count, and custom OpenAI subscription model IDs preserved in Canvas. It bundles agent-server 1.69.0, automation 1.40.0 and extensions 0.46.0, lists no breaking changes or migration steps, and the macOS build is still unsigned, so a downloaded app needs a one-time \`xattr -dr com.apple.quarantine\` clear.

github · openhands-release-bot\[bot\] · Dec 12, 19:42

**「设计要点」** The conversation budget moves from a per-conversation field to a workspace-level default on a dedicated Conversation limits page. ACP handling is widened so every provider the SDK exposes is surfaced, with model discovery generalized instead of wired per provider, and Projects&\#x27; profiles are scoped so they no longer appear in ordinary conversation pickers.

**「改了什么」** Against v1.53.0: a default conversation budget setting, self-hosted GitLab host wiring for merge requests, issues and links, and SDK-wide ACP provider surfacing. No runtime, sandbox or permission-model rework appears in the notes.

**Tags**: `#tools`, `#permissions`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [FastMCP v4.2.9 turns on Host/Origin checks](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.9) ⭐️ 5.5/10

FastMCP v4.2.9 ships a behavior change: a server started with \`run\(\)\` on \`127.0.0.1\` or \`localhost\` now rejects requests whose \`Host\` or \`Origin\` names another host, returning \`421\`. ngrok tunnels and reverse proxies that forward a public hostname are refused until the hostname is listed in \`FASTMCP\_HTTP\_ALLOWED\_HOSTS\` \(or passed as \`allowed\_hosts\`\), or \`host\_origin\_protection=False\` turns the check off; servers bound to other addresses and apps served through \`http\_app\(\)\` behave as before. The release also carries security fixes: a task submitted to a mounted server now runs through that server&\#x27;s middleware, resource templates reject long non-matching URIs quickly and no longer match a value ending in its own delimiter \(\`a.b.\` against \`\{name\}.\{ext\}\`\), OpenAPI tools reject an object for a parameter whose schema excludes objects, and webhook receiver responses are read only up to a size limit. On auth, ID-JAG principals and task scopes are keyed by the asserting issuer, which changes the task keys of tokens carrying both \`iss\` and \`sub\`, so tasks started before the upgrade cannot be looked up after it; tokens without a subject no longer share session state. It adds an Authplane auth provider and a feedback submission tool, and \`fastmcp-slim\[client\]\` now installs \`pyyaml\`.

github · github-actions\[bot\] · Dec 12, 00:04

**「Design notes」** The guard sits in the HTTP layer of \`run\(\)\`, not in app construction: it applies only when the bind address is loopback, and is escaped by allow-listing hostnames or disabling protection. Task submission to a mounted server is routed through that server&\#x27;s middleware chain instead of bypassing it, and auth principals and session scopes move from subject-only keys to issuer-qualified keys.

**「What changed」** Against the previous patch release: Host/Origin validation is on by default for loopback \`run\(\)\` servers, breaking tunnels and reverse proxies until configured; issuer-qualified ID-JAG principals and task scopes invalidate pre-upgrade task lookups; mounted-server task submission gains middleware; resource-template matching and webhook response reads are both bounded.

**Tags**: `#mcp`, `#permissions`, `#runtime`, `#tools`

---

<a id="item-harness-arch-3"></a>
### [langgraph 1.3.3 补丁版发布](https://github.com/langchain-ai/langgraph/releases/tag/1.3.3) ⭐️ 5.3/10

langgraph 1.3.3 shipped as a patch over 1.3.2. The release deprecates v3 event streaming and lands four runtime/state fixes: two runs on the same TranscriptChannel thread can now both finish; an async run aborts once one of its saves has failed; only finalized AIMessages are projected into \`run.messages\`; the CLI&\#x27;s in-memory extra now requires langgraph-api 0.20.1 or newer. Notes give no migration path for the v3 streaming deprecation and no implementation detail on the concurrency and projection changes.

github · github-actions\[bot\] · Dec 12, 00:30

**「设计要点」** The fixes sit in the runtime/state layer rather than the graph API: TranscriptChannel threads now tolerate concurrent runs, state persistence treats a failed save as terminal for the async run, and the projection of AIMessages into \`run.messages\` is gated on finalization so partial messages do not leak into run state.

**「改了什么」** Against 1.3.2: v3 event streaming is deprecated, concurrent runs on one TranscriptChannel thread no longer block each other from completing, async runs now stop after a save failure instead of continuing, and only finalized AIMessages reach \`run.messages\`. A test was added for rewinding time on a TranscriptChannel thread.

**Tags**: `#runtime`, `#memory`, `#planning`

---

<a id="item-harness-arch-4"></a>
### [EveryInc Compound Engineering plugin](https://github.com/EveryInc/compound-engineering-plugin) ⭐️ 5.0/10

GitHub Trending lists EveryInc&\#x27;s Compound Engineering plugin, a collection of 39 skills for AI coding agents that runs on 14 agent hosts including Claude Code, Codex, and Cursor. It structures work as a loop: brainstorm, plan, build, review, then capture what was learned so the next change can read it. The repository links to every.to/compound-engineering; the supplied material gives no runtime, permission model, or code-path detail.

rss · GitHub Trending Daily · Dec 12, 23:00

**「Design notes」** The tool layer is a cross-host skill pack: the same 39 skills run across 14 agent hosts, with the workflow organized as a five-stage loop rather than a single agent runtime. The stated memory mechanism is written capture from each change, available to later work; implementation details are not provided.

**Tags**: `#tools`, `#planning`, `#memory`, `#runtime`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Search-Engine Bench 发布：47 项搜索栈任务](https://huggingface.co/papers/2612.16984) ⭐️ 7.0/10

Hugging Face Daily Papers 于 2026-12-12 收录论文 2612.16984，提出 Search-Engine Bench。据摘要，这是首个评测编码 agent 搜索引擎开发与优化能力的基准，含 47 项真实任务，覆盖搜索管道搭建与优化、主干模型训练、检索增强生成系统开发。每个任务把公开验证数据上的交互开发与私有留出查询上的隔离评测分开，作者用闭源与开放权重模型搭配常用 coding-agent harness 做对比。摘要在此处截断，完整分数、开源代码与复现产物尚无法确认；HF 页面显示 31 个 upvotes。

rss · Hugging Face Daily Papers · Dec 12, 23:00

**「为什么重要」** 「公开验证集交互开发 + 私有留出集隔离评测」的切分，把 agent 在开发期能看到什么写成显式约束，这正是 coding-agent harness 评测里最容易含糊的一环。已发生的是基准与切分方式的公布；具体结果与可复现性尚未证实。

**「可关注」** 可关注：对照自己 harness 的评测切分，确认开发期可见数据与最终计分集是否真的隔离；任务还要求 agent 训练主干模型、搭 RAG 系统，跨多阶段动作而非单点改码。

**Tags**: `#eval`, `#coding-agent`, `#harness`, `#retrieval`, `#benchmark`

---

<a id="item-agent-engineer-2"></a>
### [datasette-graphql 3.2a0 加入 Agent 支持](https://simonwillison.net/2026/Dec/11/adding-graphql-support-to-datasette/) ⭐️ 5.5/10

datasette-graphql 发布 3.2a0，为这个给 Datasette 挂 GraphQL 端点的插件接入 Datasette Agent，让 AI 协助拼装针对 SQLite 数据的 GraphQL 查询。作者 Simon Willison 在 2026 年 12 月 11 日的 Advent Day 11 帖子里用一段视频演示插件与 Agent 配合，正文没有给出查询耗时、成功率或任何评测数据。帖子提到演示中出现一份被误做反规范化（denormalized）的鹈鹕数据，作者称新的 GPT-6.3 Astra 给出了一个变通写法。这是 alpha 版本，最终行为尚未确认。

rss · Simon Willison · Dec 11, 23:52

**「为什么重要」** 已经发生的变化在插件一侧：查询构造这一步交给 Agent，人不必手写完整 GraphQL 查询。这套辅助是否稳定、在 schema 复杂时表现如何，视频和帖子都没有提供可验证的证据。

**「可关注」** 可关注：演示里 Agent 的亮点是绕开作者自己的建模失误，查询本身并不更难。把 Agent 放进查询构造环节时，先分清它的变通是在修正问题，还是在掩盖问题。

**Tags**: `#coding-agent`, `#tooling`, `#graphql`, `#sqlite`

---

<a id="item-agent-engineer-3"></a>
### [SearchEvo splits search-agent harness into seven layers](https://huggingface.co/papers/2612.15230) ⭐️ 5.5/10

A preprint listed on Hugging Face Daily Papers on 2026-12-12 proposes SearchEvo, a method for test-time &quot;Harness Recursive Self-Improvement&quot; in open-web search agents. The core proposal is a seven-layer decomposition: three Locked Evaluation Layers \(sandbox, zero-cache gateway, judge\) held fixed, and four causally ordered Evolvable Execution Layers \(retrieval tools, evidence memory, loop control, research plan\). The authors motivate the split with three named obstacles to self-improvement — silent retrieval failures and noisy judge scores weakening verification, coupled layers without causal order complicating failure attribution, and long noisy trajectories making edit effects hard to predict. The supplied text is the abstract only and cuts off mid-sentence inside the layer list; it contains no benchmark numbers, ablations, traces, or code link, so none of the claims can be checked yet. The listing shows 33 upvotes, which is community attention, not evidence.

rss · Hugging Face Daily Papers · Dec 12, 23:00

**「Why It Matters」** The framing puts harness structure, not just weights, at the center of open-web capability, and the Locked-versus-Evolvable split is a concrete answer to a real problem: you cannot recursively edit a harness if the scorer moves underneath you. Whether this decomposition actually improves anything is untested in the material available.

**「What to Watch」** 可关注：把 judge、sandbox 和 gateway 冻结在可演化层之外，是这项提案里唯一可以直接搬来对照的设计选择；在拿到全文和实验之前，先把它当作分层假设读，而不是结果。

**Tags**: `#harness`, `#eval`, `#orchestration`, `#memory`, `#coding-agent`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [GPT-6.3 Astra 发布，Plus 额度提至 3 倍](https://www.ifanr.com/1700660?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 6.0/10

OpenAI 发布 GPT-6.3 Astra，ChatGPT 的 Plus、Pro、Business 用户无需额外付费，模型使用额度提升至上一代 3 倍。Codex 一侧的 Plus、Pro、Business、Edu、Enterprise 用户同步逐步开放。API 基础价未调：每百万 token 输入 8 美元、缓存输入 0.4 美元、输出 40 美元；单次请求输入超过 272K token 时，输入与输出分别涨到 16 美元和 60 美元，并按整个请求计费。标准模式与快速模式的 API 速度均提升 25%。原文未给截止时间、地区限制与领取入口。

rss · 爱范儿 · Dec 11, 23:35

**「为什么重要」** 订阅价不动、额度涨到 3 倍，现有 Plus、Pro、Business 用户的每美元可用量直接上升。API 单价保持原样，速度再提 25%，批量任务的成本基线没有被抬高。

**「可关注」** 可关注：Codex 与 Responses API 里的持续模式（Persistent Mode）放宽了 Max 推理的时长上限，但 Artificial Analysis 测得它综合智能指数 63 分，低于 Max 的 64 分，任务成本却是 3 倍。适合需要数小时反复试错的工程与科研任务，不适合当默认档。

**Tags**: `#promo`, `#credits`, `#api`

---
{% endraw %}
