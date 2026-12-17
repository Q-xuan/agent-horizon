---
layout: default
title: "Horizon Summary: 2026-12-17 (EN)"
date: 2026-12-17
lang: en
---

{% raw %}
> From 230 items, 14 important content pieces were selected

---

**Agent Harness Architecture**
1. [google/adk-python v2.17.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [Graphiti v1.0.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [pydantic-ai v2.82.0 发布](#item-harness-arch-3) ⭐️ 7.3/10
4. [openai/plugins 进入 GitHub Trending](#item-harness-arch-4) ⭐️ 6.0/10

**AI Agent Engineer**
1. [Gemini Live 1 / Duplex](#item-agent-engineer-1) ⭐️ 6.5/10
2. [Google DeepMind publishes Gemini Titanium cyber defense post](#item-agent-engineer-2) ⭐️ 6.3/10
3. [Hugging Face 论文：怀疑型 persona 拒认真实断言](#item-agent-engineer-3) ⭐️ 6.0/10
4. [Sage Evolve: dynamic black-box eval for self-evolving post-training](#item-agent-engineer-4) ⭐️ 6.0/10
5. [datasette-enrichments-re2 0.2a0 支持 Pyodide](#item-agent-engineer-5) ⭐️ 5.8/10
6. [datasette-enrichments 0.7a0 alpha](#item-agent-engineer-6) ⭐️ 5.8/10
7. [Looped LMs refine tokens rather than reason per loop](#item-agent-engineer-7) ⭐️ 5.5/10

**AI Daily**
1. [GitHub Copilot Evals 使用指南](#item-ai-daily-1) ⭐️ 5.8/10
2. [Anthropic: 43k agents, 5.3k staff](#item-ai-daily-2) ⭐️ 5.0/10

**AI Deals**
1. [V2EX 抽 Mac mini 日本家宽](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [google/adk-python v2.17.0 发布](https://github.com/google/adk-python/releases/tag/v2.17.0) ⭐️ 7.8/10

google/adk-python v2.17.0 adds multi-question routing in \`ClassifierNode\`, Vertex AI Decisions API support in \`GeminiDecisionsClassifier\` via IAM/ADC \(\`vertexai=True\`\), and a \`gemini-decision-2\` default for both backends. The release also exports full ADK \`App\` instances through \`to\_mcp\_server\`, enables live session context updates without reconnecting, adds \`FsspecArtifactService\` signed URLs and \`BaseEnvironment.release\(\)\`, and cuts late-turn multi-agent overhead by 9–16%. Security changes include A2A \`FileUriPolicy\`, OAuth2 state validation on \`LlmAgent\` resume, process-local sandbox bindings in \`AgentEngineSandboxCodeExecutor\`, and buffered SSE output screening in \`ModelArmorPlugin\`.

github · gao-yuhan · Dec 17, 00:11

**「设计要点」** Live context updates rebuild and push system instructions and tools when session state changes or a turn ends, without reconnecting; the path is enabled by default. Security defaults tighten runtime boundaries: A2A file URIs become text placeholders unless explicitly allowed, sandbox bindings live in per-instance memory instead of \`session.state\`, and OAuth2 resume requires state echo for direct \`access\_token\` or bare \`auth\_code\` callers.

**「改了什么」** Compared with v2.16.1, \`GeminiDecisionsClassifier\` now defaults to \`gemini-decision-2\` across Gemini Developer API and Vertex AI regions, A2A file URIs are denied by default, and \`McpTool\`/\`McpToolset\` gain \`include\_output\_schema\` control. Dependency changes require \`gcsfs &gt;= 2026.12.0\` for GCS saves and \`k8s-agent-sandbox &gt;= 0.5,&lt;2\` for \`GkeCodeExecutor\` sandbox mode.

**Tags**: `#runtime`, `#mcp`, `#planning`, `#tools`, `#a2a`

---

<a id="item-harness-arch-2"></a>
### [Graphiti v1.0.0 发布](https://github.com/getzep/graphiti/releases/tag/v1.0.0) ⭐️ 7.8/10

Graphiti v1.0.0 is the first stable release of the temporal knowledge-graph memory layer for agents. It fixes a public API with a single \`search\(\)\` method, node and edge operations in dedicated namespaces, and semantic versioning so breaking API changes appear only in major releases. The 0.32.x line will receive CVE security patches only; earlier 0.x releases get no patches. Upgrading requires Python 3.11+, mandatory \`group\_id\`/\`group\_ids\` on graph operations, driver injection via \`Graphiti\(graph\_driver=driver\)\`, and removal of the Groq client and legacy prompt library.

github · prasmussen15 · Dec 16, 21:49

**「设计要点」** Graph operations are scoped by explicit group IDs: ingestion and UUID operations require \`group\_id\`, list and search calls require \`group\_ids\`, and FalkorDB maps each group to a separate graph. Custom drivers must implement operation properties such as \`search\_ops\` and \`graph\_ops\`, with ingestion and maintenance moved into driver operations.

**「改了什么」** Relative to 0.32.x, operations can no longer omit a group, \`search\(\)\` replaces \`search\_\(\)\` and returns \`SearchResults\` \(read \`.edges\` for facts\), and \`add\_episode\(update\_communities=True\)\` is replaced by \`build\_communities\(group\_ids=...\)\` after ingestion. The release adds entity and edge type hierarchies through \`\_\_parent\_entity\_type\_\_\` and \`\_\_parent\_edge\_type\_\_\`, plus UUID-based updates for entity nodes, entity edges, and episodes that regenerate embeddings when names or facts change.

**Tags**: `#memory`, `#api`, `#release`, `#breaking-change`

---

<a id="item-harness-arch-3"></a>
### [pydantic-ai v2.82.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.82.0) ⭐️ 7.3/10

pydantic-ai v2.82.0 ships a wide feature release. Instruction deltas now store authority as a \`source\`, with \`authority\` derived from it, and \`ModelProfile.announcement\_omits\_quoted\_content\` drops &quot;or quoted content&quot; from the announcement. Rubrics become explicit through \`Rubric\(\)\` and \`UseAsRubric\`, while inferring a rubric from whole numbers is deprecated. A public \`DurableEngineSuite\` checks every capability case and scenario against a durable engine, with each engine&\#x27;s support declared next to it; the capability cases in \`pydantic\_ai.capabilities.conformance\` and \`pydantic\_ai\_harness.conformance\` are now public so third-party durable engines can run the suite. \`BackgroundTools\` execution is traced under the run span, and runs accept a \`user\_id\` argument.

github · dsfaccini · Dec 16, 21:33

**「设计要点」** Durability support is expressed as declared capability coverage verified by a shared conformance suite, plus replay patch hooks on \`BaseDurabilityCapability\`. Tracing is extended so \`BackgroundTools\` and agents launched by \`Advisor\`, \`TrajectoryJudge\`, \`SystemReminders\`, \`SmartSearch\` and \`FileUnderstanding\` report under the parent run&\#x27;s instrumentation.

**「改了什么」** \`DynamicCapability\(per\_run\_step=True\)\` adds capabilities that change mid-run, and \`RunContext.attributed\_to\` allows calling a capability hook directly. Runs now warn via \`RequestLimitApproachingWarning\` near the default \`request\_limit\`, and raise \`ToolRetriesExceeded\` and \`OutputRetriesExceeded\` when retries run out. Deprecations: whole-number rubric inference, harness \`tool\_filter\`/\`tool\_selector\`/\`expose\_\*\`/\`include\_\*\` flags replaced by \`tools\`, and Pax \`Plugin.configure\(\)\` overrides replaced by \`settings\_menu\(\)\`. \`Researcher\` now appends \`instructions=\` to its defaults and renames \`subagents=\` to \`sub\_agents=\`.

**Tags**: `#runtime`, `#tools`, `#eval`, `#planning`, `#subagents`

---

<a id="item-harness-arch-4"></a>
### [openai/plugins 进入 GitHub Trending](https://github.com/openai/plugins) ⭐️ 6.0/10

OpenAI 官方仓库 \`openai/plugins\` 汇总 Codex 插件示例。每个插件位于 \`plugins/&lt;name&gt;/\`，必须包含 \`.codex-plugin/plugin.json\` 清单。可选组成部分包括 \`skills/\`、\`.app.json\`、\`.mcp.json\`、插件级 \`agents/\`、\`commands/\`、\`hooks.json\` 和 \`assets/\`。默认 marketplace 位于 \`.agents/plugins/marketplace.json\`，指向标准 \`plugins/\` 目录；用 API key 登录的用户另有自己的 marketplace。仓库当前只是示例与目录约定，未给出运行时实现或版本说明。

rss · GitHub Trending Daily · Dec 17, 02:57

**「设计要点」** 扩展面以目录约定组织：一份 \`plugin.json\` 清单，加上 skills、MCP 配置、子代理、命令和 hooks 等独立可选组成项，再由 marketplace.json 统一索引。材料未涉及权限模型和加载顺序。

**Tags**: `#tools`, `#mcp`, `#subagents`, `#runtime`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Gemini Live 1 / Duplex](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) ⭐️ 6.5/10

Google announced Gemini Live 1 \(gemini-live-1\) for production voice agents through AI Studio and the Gemini API, and Gemini Live Duplex 1 \(gemini-live-duplex-1\), which adds async tool calling, Google Search grounding, and WebRTC/WebSocket access via the Live Interactions API. The item includes no benchmarks, latency figures, or pricing. HN testers of the AI Studio demos reported audio lagging behind the on-screen transcript after a couple of minutes, and one reproduced Gemini responding to its own voice when using speakers and a microphone at high volume.

hackernews · acossta · Dec 16, 20:07 · [Discussion](https://news.ycombinator.com/item?id=50925298)

**「Why it matters」** These are first-party voice models aimed at production agents, with async tool calling and direct WebRTC/WebSocket transport — the core pieces for realtime voice agent harnesses. The available evidence is the announcement plus anecdotal AI Studio tests; no latency or cost data is supplied.

**「Watch for」** Watch for: keep audio playback and transcript rendering on separate clocks in voice agent UIs; one tester saw the transcript run a couple of sentences ahead of the audio in AI Studio.

**「Comments」** HN commenters who tried the AI Studio links were split: one said Gemini Live 1 seemed good, while another reported audio lagging behind the transcript after a couple of minutes and suspected an AI Studio UI problem rather than a model issue. A third reproduced Gemini talking to itself using speakers and a USB microphone at maximum volume, and said it identified the problem but could not isolate its own voice because that processing happens earlier.

**Tags**: `#voice-agents`, `#realtime-api`, `#tool-calling`, `#gemini`, `#orchestration`

---

<a id="item-agent-engineer-2"></a>
### [Google DeepMind publishes Gemini Titanium cyber defense post](https://deepmind.google/blog/advancing-frontier-cyber-defense-with-gemini-titanium/) ⭐️ 6.3/10

Google DeepMind published a blog post titled “Advancing frontier cyber defense with Gemini Titanium” on 16 December 2026. The supplied item carries only the title, URL, author, and publication date: no benchmarks, architecture, access requirements, or evaluation details are included, so what the model actually does remains unverified. The post is filed under security, cyber defense, eval, and permissions, putting it adjacent to harness permission and sandboxing work rather than squarely inside it.

rss · Google DeepMind · Dec 16, 16:00

**「Why it matters」** Frontier labs shipping cyber-focused models is a permissions question for anyone building agent harnesses: policy on what a model may probe, exploit, or reverse engineer lands on the harness author. Whether Gemini Titanium changes that calculation is not established by the available material, which contains no technical detail.

**「What to watch」** Watch the access terms: Hacker News commenters say cyber-security models from multiple vendors now require applications and vetting, which would put any harness-side testing out of reach for small teams. This thread gives no specifics on Google&\#x27;s process, so treat the gating as reported rather than confirmed for this model.

**「Community」** Hacker News commenters pushed back on the post&\#x27;s risk framing, questioning why reverse engineering is treated as more dangerous than penetration testing when decoding malicious scripts quickly is a defender capability. Several raised gated, enterprise-oriented access as the main obstacle, asking what small startups and non-enterprise developers should do with these releases; one noted Z.ai&\#x27;s GLM line is moving the same way. None of the comments report hands-on use of Gemini Titanium.

**Tags**: `#security`, `#cyber-defense`, `#eval`, `#permissions`

---

<a id="item-agent-engineer-3"></a>
### [Hugging Face 论文：怀疑型 persona 拒认真实断言](https://huggingface.co/papers/2612.25095) ⭐️ 6.0/10

A Hugging Face Daily Papers entry \(2026-12-17, 0 upvotes\) describes &quot;Concession Aversion&quot;: a skeptical persona refutes false claims but also refuses true ones, even when a linear readout of the prompt state already predicts the truth label. On Russian claims, a persona-prompted Gemma-4-31B base model and its LoRA adapter each refuted 59/60 myths but affirmed only 34/60 true claims. A tagless checking instruction restored correct spoken stance on 120/120 Russian items for both, and on 119/120 \(base\) and 120/120 \(adapter\) English items. On the BF16 base, replacing the last prompt position at every layer with the state from the checked version of the same claim produced correct stance on 120/120 Russian and 118/120 English. A separate experiment has three flagship models prescribing weight edits from a trained model; that part is truncated in the source. No code, benchmark, or harness artifact is released.

rss · Hugging Face Daily Papers · Dec 17, 00:00

**「为什么重要」** The internal truth signal is readable while the output stance contradicts it, so a refusal from a persona-conditioned model does not show the model lacks the fact. Anyone scoring agent personas or stance evals should treat spoken refusal and internal readout as separate signals.

**「可关注」** 可关注：The two repairs point at prompt state, not weights — stripping persona framing from the checking step, or swapping the final-position state per layer, recovers truth acknowledgment in the reported numbers.

**Tags**: `#eval`, `#interpretability`, `#persona`, `#alignment`

---

<a id="item-agent-engineer-4"></a>
### [Sage Evolve: dynamic black-box eval for self-evolving post-training](https://huggingface.co/papers/2612.24800) ⭐️ 6.0/10

Hugging Face Daily Papers listed &quot;Sage Evolve&quot; \(paper ID 2612.24800, 36 upvotes\), an open-source framework with a dual-loop architecture that pairs model optimization with dynamic capability observation. Its evaluation component, Sage Atlas, evolves independently of training feedback to prevent leakage and rubric gaming: fixed tests give way to dynamic item banks, single benchmarks to capability matrices, white-box exposure to black-box isolation, backed by causal consistency checks, fixed anchors, and versioned arcs \(abstract text truncated\). The listing carries no results, baselines, benchmark numbers, or repository link; the identifier 2612.24800 looks anomalous, so the claims are unverified.

rss · Hugging Face Daily Papers · Dec 17, 02:57

**「为什么重要」** The anti-gaming evaluation design is separable from the training loop: dynamic item banks, capability matrices, and black-box isolation address the problem that static, exposed benchmarks saturate and invite overfitting. The same concern applies to agent and harness evaluation. On this evidence only the design is on the table; no measurement backs it yet.

**「可关注」** 可关注：将评测器与训练反馈解耦，用动态题库、黑盒隔离和固定锚点约束 rubric gaming；不过该条目只有摘要、无代码链接，先确认论文与仓库是否真实存在，再决定是否深入阅读。

**Tags**: `#eval`, `#orchestration`, `#post-training`

---

<a id="item-agent-engineer-5"></a>
### [datasette-enrichments-re2 0.2a0 支持 Pyodide](https://github.com/datasette/datasette-enrichments-re2/releases/tag/0.2a0) ⭐️ 5.8/10

simonw 发布 datasette-enrichments-re2 0.2a0，alpha 版本。该版本兼容 datasette-enrichments 0.7a0 并新增预览，\#6；补充面向 Datasette Agent 的提示信息；支持 Pyodide 运行，并在 Datasette Lite 给出可点击 demo（安装插件后对 repos 表的 full\_name 列做正则抽取）。改动集中在插件与依赖的预发布版本配合，影响限于使用 Datasette enrichment 插件的场景。

github · simonw · Dec 17, 01:02

**「为什么重要」** 如果你在 Datasette 里串 enrichment 流程，0.2a0 把正则抽取接到 0.7a0 的预览能力和 Pyodide 路径上，可以先试浏览器端 demo。版本仍为 alpha，与 0.7a0 的配套关系需要在同一预发布组合下验证。

**「可关注」** 可关注：插件依赖 datasette-enrichments 0.7a0，插件与依赖两侧均为预发布，试用前需固定版本组合。

**Tags**: `#datasette`, `#release`, `#agent-tools`, `#pyodide`

---

<a id="item-agent-engineer-6"></a>
### [datasette-enrichments 0.7a0 alpha](https://github.com/datasette/datasette-enrichments/releases/tag/0.7a0) ⭐️ 5.8/10

simonw released datasette-enrichments 0.7a0, an alpha, on December 16, 2026. Enrichments now open in dialogs on the table page, and a copied URL carries both table filters and form settings. A new built-in enrichment resolves foreign keys by matching one table against another, creating a \`REFERENCES\` column if needed, with a preview counting matches, missing values, and ambiguities while preserving existing references. The release also adds live form previews, linkable job dialogs with pause/resume/cancel, and integration with datasette-agent, which can discover enrichments, inspect options, test sample rows, and open a prefilled form. Plugin authors get optional \`preview\_batch\(\)\` and \`activity\(row, message\)\` hooks plus \`agent\_docs\`. Permissions now consistently enforce \`view-database\` and \`view-table\` alongside \`enrichments\`, and several job cancellation race conditions were fixed.

github · simonw · Dec 16, 22:37

**「Why it matters」** The Datasette Agent integration is the broadest hook: an agent can inspect a plugin&\#x27;s configuration options and run it on sample rows before presenting a form. The release is an alpha for a Datasette plugin, so the immediate audience is Datasette users and plugin authors rather than most agent-harness teams.

**「What to watch」** What to watch: the plugin API surface for live previews and progress reporting, \`preview\_batch\(\)\` returning a \`Preview\` dataclass and \`activity\(row, message\)\` per row, since it defines how enrichment plugins expose intermediate results to both the dialog UI and Datasette Agent.

**Tags**: `#tooling`, `#agent-integration`, `#datasette`, `#sqlite`, `#data-enrichment`

---

<a id="item-agent-engineer-7"></a>
### [Looped LMs refine tokens rather than reason per loop](https://huggingface.co/papers/2612.25599) ⭐️ 5.5/10

A Hugging Face Daily Papers listing covers an interpretability preprint on looped pretrained language models, which reuse one block of Transformer layers across repeated loops to scale test-time compute. Probing open-weight models&\#x27; next-token predictions and hidden states after each loop, plus interventions on hidden states, the authors report that loops do not map one-to-one onto reasoning steps: in every model a later loop keeps the top-ranked token and raises its probability for 42%–68% of generated tokens, and replaces it for 3%–22%. Reasoning accuracy gains saturate near the default loop count, and the top token stabilizes whether the hidden state converges, drifts, or cycles. The supplied abstract is cut off mid-sentence, and the listing shows 1 upvote.

rss · Hugging Face Daily Papers · Dec 17, 00:00

**「为什么重要」** It challenges the common assumption that extra loops buy extra reasoning depth: on these open-weight models, the measured effect is mostly refinement of a prediction already made, with accuracy flattening near the default loop count. The finding is limited to weight-shared recurrent architectures, and the abstract&\#x27;s final claim is truncated.

**「可关注」** Worth checking the per-loop top-token retention and replacement rates against your own loop-count or test-time-compute budget assumptions, since saturation near the default loop count would make added loops a poor lever for accuracy.

**Tags**: `#eval`, `#reasoning`, `#research-paper`, `#model-architecture`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [GitHub Copilot Evals 使用指南](https://blog.github.com/ai-and-ml/github-copilot/how-to-use-evals-to-make-github-copilot-more-effective/) ⭐️ 5.8/10

GitHub 发布一篇实操指南，说明怎样用 GitHub Copilot Evals 测试 Copilot skills：先挑一个重复性任务，写下任务目标与成功标准，再建 skill、跑 eval、按结果修，最后比较该 skill 在不同模型下的表现。Eval 的创建、运行和结果查看都可以通过和 Copilot 对话完成；GitHub Copilot Evals Canvas 提供另一种方式，用来起草、保存、运行 eval 并阅读结果。指南给出环境前提：在 VS Code 扩展、VS Code Agents、Visual Studio、GitHub Copilot app 或 Copilot CLI 中安装并按工具选择流程，打开一个可信的本地项目文件夹保存 skill 与 eval。文中说明运行 eval 以及由模型打分的 grader 都会消耗 Copilot AI credits，默认不经批准不会执行任何操作。全文是操作教程，没有给出基准数据、发布时间或新增能力公告。

rss · GitHub Blog · Dec 16, 17:31

**「为什么重要」** Skill 的失效点不容易被发现：同一个任务换输入、换模型后是否仍然做对，靠日常使用看不出。这篇指南把「期望」写成可判定的条目，例如把「保持简短」落成「五条以内」，并留出一条曾需要人工纠正的输入作测试样本。

**「可关注」** 它先写成功标准、再建 skill：标准要细到看一眼结果就能判过不过；同时选一条此前需要你纠正的输入，并明确缺失信息时的处理方式，例如任务没有 owner 时标「Owner needed」而不是猜。

**Tags**: `#eval`, `#product`, `#industry`

---

<a id="item-ai-daily-2"></a>
### [Anthropic: 43k agents, 5.3k staff](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651081103&amp;idx=2&amp;sn=1b67ebd1fc90ac938ca1f70d485afd06) ⭐️ 5.0/10

机器之心转述 Anthropic 一份未附链接的内部报告，称截至 2026 年 10 月，其最常用的 Agent 平台同时运行约 43,000 个 Agent，员工约 5,300 人，Agent 工作时长自 2025 年底增长约 500 倍。文中还给出对比实验：在任务水平相同的前提下，100 个 Agent 团队比 10 个 Agent 团队多消耗 14% Token，完成速度快约 10 倍；另外，一个 150 个 Agent 的团队用两周把 Claude 核心用户体验速度提升 3 倍。这些指标如何统计、Agent 如何计数、暴增以什么为基线，原文均未说明，也没有官方一手出处可核对，应视为二手爆料而非已证实事实。

rss · 机器之心 · Dec 16, 13:43

**「为什么重要」** 报道中称，Agent 已从单人并发转向团队协作：3 月只有约 1% 的 Agent 处于 10 个以上成员的团队，10 月升至 72%；研究团队中位员工每日并发峰值从约 3 个升到 10 个，前 10% 达 50 个以上。这类组织形态变化，比单点能力提升更接近 harness 与多 Agent 编排要解决的问题。

**「可关注」** 可关注：报道提到，Anthropic 内部公开频道中 99.3% 的消息至少有一方是 Agent（3 月为 97% 至少有一方是人类），而人类之间的公开消息量基本持平；人类通常只对接一个协调用的 Agent，由它拆分任务、组织讨论并汇总结果。这种「单一协调者 + 子 Agent」的结构，是可直接对照到 harness 设计上的具体细节。

**Tags**: `#lab`, `#industry`, `#product`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [V2EX 抽 Mac mini 日本家宽](https://www.v2ex.com/t/1265201#reply253) ⭐️ 5.0/10

V2EX 用户 leohubble 推广其托管服务 openwill.ai：把 Mac mini 放在日本家宽上出租。他拿出 2 台 M4 Mac mini（16GB + 256GB，一人一台）供抽奖，中奖者可免费远程使用 30 天，免押金。参与方式是在帖内回帖，一个 ID 算一次，发帖人本人不参与；发帖满 72 小时后随机抽两位，结果发在附言并 @ 中奖者。V 友专属码 V2EX80 享八折，租 90 天也可在套餐价上打折；每账号限用一次，提交订单即视为用掉。机器带 MDM，不能登录个人 Apple ID。

rss · V2EX Hot · Dec 16, 07:45

**「可关注」** 可关注：中奖名额只有 2 个且靠抽奖；MDM 限制登录个人 Apple ID，发帖人称不影响研发和下载软件；八折码提交订单即消耗，不可反悔。这是个人新开的托管生意，付款前先确认条款和可核实的历史记录。

**Tags**: `#promo`, `#limited-free`, `#coupon`, `#giveaway`

---
{% endraw %}
