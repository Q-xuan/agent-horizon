---
layout: default
title: "Horizon Summary: 2026-12-24 (EN)"
date: 2026-12-24
lang: en
---

{% raw %}
> From 192 items, 13 important content pieces were selected

---

**Agent Harness Architecture**
1. [Codex v0.180.0 发布 MCP 长任务与 exec 控制增强](#item-harness-arch-1) ⭐️ 7.8/10
2. [pydantic-ai v2.84.0 released](#item-harness-arch-2) ⭐️ 7.8/10
3. [FastMCP TS 1.21.0: per-field tool argument errors](#item-harness-arch-3) ⭐️ 7.8/10
4. [Cloudflare TEPD 解耦多模态推理](#item-harness-arch-4) ⭐️ 7.3/10

**AI Agent Engineer**
1. [Lean toolkit for a golden math library](#item-agent-engineer-1) ⭐️ 6.8/10
2. [AlienLab: visual experiments for counterfactual law discovery](#item-agent-engineer-2) ⭐️ 6.5/10
3. [Datasette Agent 0.8a0 修正后台代理权限](#item-agent-engineer-3) ⭐️ 6.3/10
4. [MiniSkydive 免训练全双工桌面 Agent](#item-agent-engineer-4) ⭐️ 6.0/10
5. [AuroRUA: open-source VLM robot-use agent with reflective fine-tuning](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Moonshot Kimi K3.2 Flash quickstart thread](#item-agent-engineer-6) ⭐️ 5.5/10
7. [Datasette 用 OpenTelemetry 追踪慢 SQL](#item-agent-engineer-7) ⭐️ 5.5/10

**AI Daily**
1. [OpenAI teases editable AI animation preview](#item-ai-daily-1) ⭐️ 5.3/10
2. [Tsinghua, Shengshu Release DexWAM Dexterous Hand Model](#item-ai-daily-2) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [Codex v0.180.0 发布 MCP 长任务与 exec 控制增强](https://github.com/openai/codex/releases/tag/rust-v0.180.0) ⭐️ 7.8/10

openai/codex 发布 rust-v0.180.0（对比 rust-v0.179.0）。Codex 可以跟踪长时间运行的 MCP 任务直到完成，并在 TUI 与 \`codex exec\` 中显示实时进度。对于符合条件的 \`workspace-write\` 会话（允许写入工作区），现在默认启用自动审批复核，同时仍尊重用户显式指定的审批者和托管策略。本地 \`codex exec\` 新增 \`--effort\`、\`--verbosity\`、\`--reasoning-summary\`（\`codex review\` 也支持 \`--effort\` 与 \`--verbosity\`），并且可以直接控制服务档位、审批复核者、网页搜索和记忆读取。对话轮次进行中，可以新开会话、按名称或 ID 恢复线程，或打开设置。

github · github-actions\[bot\] · Dec 23, 01:47

**「Design notes」** MCP 工具调用现在可以返回任务对象，客户端据此持续获取进度更新，app-server 客户端也有对应文档。自动审批复核作为 \`workspace-write\` 会话的默认值，受显式复核者选择与托管策略约束。开始一轮之前，自动上下文压缩会把未处理的用户输入计入，以减少溢出。

**「What changed」** 相对 rust-v0.179.0，能力增量集中在三类：MCP 长任务进度可见性；把审批复核默认开启到符合条件的 \`workspace-write\` 会话；本地 \`codex exec\` 的推理力度、冗余度、服务档位、工具与记忆开关。修复方面包括：\`/export\` 在历史仅部分加载时会漏消息；重开断连的 Cloud 线程不再重发已确认消息，并保留被中断的输入供审阅；Linux 沙箱在符号链接与 bind mount 上的权限执行，以及并发运行时误删挂载点的问题。

**Tags**: `#runtime`, `#tools`, `#mcp`, `#permissions`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [pydantic-ai v2.84.0 released](https://github.com/pydantic/pydantic-ai/releases/tag/v2.84.0) ⭐️ 7.8/10

pydantic-ai v2.84.0 ships runtime and tool-layer changes. A run records tools that leave availability in \`ToolAvailabilityDeltaPart.tools\_removed\`, tells every model, refuses calls to them, and keeps a withdrawn tool withdrawn after compaction. Capability parts can survive compaction with \`compaction\_survival=CompactionSurvival\(keep\_latest\_by=...\)\`, and \`CompactionSurvival\(lifetime=&\#x27;run&\#x27;\)\` limits the kept part to the run that recorded it. The release also names Pydantic AI Harness and Pax 1.0 and adds authority lowering for stored system prompts and capability tool definitions.

github · dsfaccini · Dec 22, 23:46

**「Design Notes」** Authority is enforced at message and tool boundaries: \`sanitize\_messages\(max\_authority=...\)\` demotes a stored \`SystemPromptPart\` above that authority to framed data, \`with\_authority\(\)\` lowers a capability&\#x27;s tool definitions behind a gate tool, and \`RepoContext\` sends nested instruction files at their own authority. State is recorded before the user prompt by default, with \`placement=&\#x27;append&\#x27;\` as the option.

**「What Changed」** Tool removal is now represented in \`ToolAvailabilityDeltaPart.tools\_removed\` and enforced across compaction, while compaction survival can be scoped to the recording run. Stored system prompts and capability tools can be lowered by authority, and state placement now defaults to before the prompt.

**Tags**: `#tools`, `#runtime`, `#memory`, `#prefix-cache`

---

<a id="item-harness-arch-3"></a>
### [FastMCP TS 1.21.0: per-field tool argument errors](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.21.0) ⭐️ 7.8/10

The \`@prefecthq/fastmcp-ts@1.21.0\` release changes what happens when tool arguments fail the \`input\` schema. Instead of a JSON-RPC \`-32602\` error with no field detail, the call now returns an \`isError\` result naming each bad field, so the model can see what to fix and retry. Callers see the shift in four places: \`client.callTool\(\)\` now surfaces a \`ToolCallError\` for this case, same as any other failed tool call; \`client.callToolRaw\(\)\` returns a result with \`isError: true\` rather than throwing; server middleware catching the error in \`onCallTool\` receives a plain \`Error\` with no \`code\`, and for a mounted server&\#x27;s tool the parent&\#x27;s \`next\(\)\` returns the \`isError\` result; OpenTelemetry marks the span as an error with \`error.type\` set to \`tool\_error\` and records the validation message, which some schema libraries such as Valibot can render with the argument&\#x27;s value quoted.

github · github-actions\[bot\] · Dec 23, 15:17

**「What changed」** Schema validation failures on tool arguments now return an actionable per-field \`isError\` result instead of throwing a \`ProtocolError\` \(\`-32602\`\), with the corresponding client, raw-call, middleware, and telemetry behavior updated. Patches also cover a 401 for a rejected bearer token now emitting \`error=&quot;invalid\_token&quot;\` in \`WWW-Authenticate\` with every token verifier, not only \`remoteAuth\`; \`OpenAISamplingAdapter\` keeping all assistant text blocks and preserving text alongside tool calls; \`@prefecthq/fastmcp-ts/server\` and \`/client\` loading without \`&quot;type&quot;: &quot;module&quot;\`, fixing \`ERR\_PACKAGE\_PATH\_NOT\_EXPORTED\` on \`fastmcp run server.ts\`; the CLI stopping the server on SIGTERM or SIGINT and waiting, without a time limit, for it to exit, including before \`--reload\` starts a new one; signal-crashed \`.js\` or \`.mjs\` servers exiting with 128 plus the signal number; and type checking no longer requiring \`@anthropic-ai/sdk\`, \`openai\`, and \`@google/genai\` installed. Passing an \`openai\` 4 client to \`OpenAISamplingAdapter\` is now a type error, since the adapter calls \`chat.completions.stream\(\)\`, added in \`openai\` 5.

**Tags**: `#mcp`, `#tools`, `#runtime`

---

<a id="item-harness-arch-4"></a>
### [Cloudflare TEPD 解耦多模态推理](https://blog.cloudflare.com/tepd-disaggregation/) ⭐️ 7.3/10

Cloudflare Workers AI extends prefill-decode \(PD\) disaggregation into a four-stage tokenize-encode-prefill-decode \(TEPD\) pipeline, splitting CPU tokenization and GPU vision encoding off the prefill pod into independently scalable services. The tokenizer service runs entirely on CPUs and uses vLLM&\#x27;s \`launch render\` entrypoint, while four single-GPU encoder replicas cover the whole production deployment. The architecture was rolled out first on the DeepSeek-V4.1-Flash-1214 deployment, and Cloudflare says it will apply TEPD to all models on the service. Reported production results for that model: p95 TTFT down 51.9% while serving 24.2% more prompt tokens per second. The tokenizer service and the wider TEPD stack address four issues listed in the post: CPU tokenization queueing that leaves GPUs idle, encoder weights and cached embeddings consuming KV cache memory, encoder failures taking down a prefill pod, and coupled scaling that forced text-only and image-heavy workloads to share capacity.

rss · Cloudflare AI · Dec 23, 20:11

**「设计要点」** A custom Rust load balancer orchestrates tokenization, encoding, prefill and decode across separate pods, so each pool scales against live traffic. The tokenizer service calls vLLM&\#x27;s own preprocessing pipeline without loading weights or starting an inference engine, keeping tokenization consistent with vLLM as it evolves. KV cache is shared across prefill pods with Mooncake, but image metadata and image embedding caches were local to each pod before this change. Separating the stages also enables KV cache-aware routing without session affinity hints and lets cached requests skip image preprocessing and vision encoding.

**Tags**: `#runtime`, `#prefix-cache`, `#multimodal`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Lean toolkit for a golden math library](https://www.anthropic.com/research/tools-for-a-golden-library) ⭐️ 6.8/10

David Jordan, a quantum topologist, describes in an Anthropic guest post a collaboration with Anthropic engineers on a Lean toolkit for building, testing, and auditing formal mathematics at scale. The repository targets quantum topology and includes formalizations of the cobordism hypothesis and geometric Langlands; stating the cobordism hypothesis alone took 15,661 lines of Lean. The library holds 421 pinnacles \(385 theorems plus statements of 36 conjectures\), sitting on 1,819 proven supporting theorems and 58 related conjectures, which rest on 24,957 definitions across 356,248 Lean files, roughly 77 million lines. Claude Opus 5.5, Claude Opus 5.6, and Claude Fable 5.2 wrote Lean code and coordinated with one another at various points. A prototype wiki in the spirit of nLab and the Stacks Project ships with the repository; the post lists no benchmark, comparison baseline, or independent audit of the definitions.

rss · Anthropic Research · Dec 23, 00:00

**「为什么重要」** The Lean kernel mechanically checks proofs, so an LLM-authored proof that is wrong gets caught. Definitions and the statements built from them get no such check, and most contemporary definitions are not in Mathlib. Jordan reports three observed failure modes in natural-language proofs — widened or misattributed citations, small fatal errors buried under correct deductions, and unproven claims asserted as fact — and argues a model asked to formalize a statement can weaken it to make the proof go through. Whether this toolkit changes coding-agent practice is not established by the post.

**「可关注」** 可关注：proof checking is solved, statement fidelity is not, so a formal-math harness needs a review layer at the definition level and an audit record — which is what this project pairs with its library.

**Tags**: `#formal-verification`, `#lean`, `#eval`, `#harness`

---

<a id="item-agent-engineer-2"></a>
### [AlienLab: visual experiments for counterfactual law discovery](https://huggingface.co/papers/2612.37602) ⭐️ 6.5/10

AlienLab is a new benchmark that tests whether AI agents can discover counterfactual scientific laws by running their own experiments. It contains 116 ray-traced 3D laboratories built from university-level physics, chemistry, biology and earth science, with three instances each and 348 in total; each instance replaces one to three real-world laws with alien laws known to the evaluator. Agents operate lab instruments and observe outcomes as images, and a law counts as grounded only when the agent&\#x27;s hypothesis predicts held-out test data. The supplied excerpt gives no results or code, and the paper has 29 upvotes on Hugging Face Daily Papers.

rss · Hugging Face Daily Papers · Dec 23, 00:00

**「Why it matters」** The benchmark targets experimental scientific discovery grounded in visual outcomes, which sits outside the usual coding-agent loop; its relevance to coding-agent and harness work is indirect and depends on results not included in the excerpt.

**「What to watch」** What to watch: whether results and code appear, and how the 348 instances separate law discovery from image prediction; the excerpt currently offers no performance evidence.

**Tags**: `#eval`, `#agent-benchmark`, `#scientific-discovery`

---

<a id="item-agent-engineer-3"></a>
### [Datasette Agent 0.8a0 修正后台代理权限](https://github.com/datasette/datasette-agent/releases/tag/0.8a0) ⭐️ 6.3/10

simonw 于 2026-12-23 发布 datasette/datasette-agent 0.8a0。\`datasette agent chat\` 新增 \`--internal path/to/internal.db\` 参数，用于保存对话记录（\#64）；该文件可与运行中的 Datasette 服务共用，此时对话会在 \`/-/agent\` 列出，且只对发起对话的 actor 可见。对话列表同时显示每条对话使用的模型。后台代理（background agents）此前会拿到全部已注册工具，忽略 \`required\_permission\`；现在只提供其 actor 有权限使用的工具。另有两项界面修复：窄屏下聊天标题不再逐字母换行，过长的模型名改为截断；浏览器前进/后退返回对话时，面板不再卡在“Loading...”（\#62）。

github · simonw · Dec 23, 11:06

**「为什么重要」** 后台代理的权限范围现在由 actor 决定，而非由工具注册表决定；此前这类代理可能拿到超出其 actor 权限的工具。对话持久化后，历史记录可写入同一个内部数据库，并与 \`/-/agent\` 视图对接。该版本是 alpha，实际部署中的权限边界是否完全生效还需验证。

**「可关注」** 可关注：如果后台代理此前依赖「拿到全部注册工具」的行为，0.8a0 会按 actor 权限裁剪工具集，需要确认所选 actor 具备 \`required\_permission\` 对应的权限。

**Tags**: `#coding-agent`, `#permissions`, `#memory`

---

<a id="item-agent-engineer-4"></a>
### [MiniSkydive 免训练全双工桌面 Agent](https://huggingface.co/papers/2612.35593) ⭐️ 6.0/10

Hugging Face Daily Papers（2026-12-23）收录 MiniSkydive，一条免训练的全双工实时桌面 computer-use agent 路线，页面显示 84 个 upvote。作者称现有开源 CUA 仍是回合制、依赖重型推理，而 MiniCPM-o 4.5 一类全双工多模态模型主要为语音对话设计，在桌面任务上表现不足。论文列出三项设计：把连续的音频-视觉感知与动作执行解耦，使 agent 能在用户说话时主动行动并即时响应打断；在共享上下文上统一快速执行（System 1）与慢速推理（System 2）；第三项在给出的摘要中被截断。材料只有截断的摘要，没有基准分数、时延数据、代码链接或完整架构，因此这些主张尚未可验证。

rss · Hugging Face Daily Papers · Dec 23, 00:00

**「为什么重要」** 主流开源 CUA 仍按回合推进，感知与执行绑在一起；若感知-执行解耦成立，这是一条让 agent 在指令中途就能动手的具体路径。但材料未给出任何对比基线或数值，是否优于回合制方案目前没有证据。

**「可关注」** 可关注：完整论文是否补上时延、桌面任务基准与可复现代码——仅凭架构描述还不足以判断其实时性主张。

**Tags**: `#orchestration`, `#computer-use-agent`, `#real-time-agent`

---

<a id="item-agent-engineer-5"></a>
### [AuroRUA: open-source VLM robot-use agent with reflective fine-tuning](https://huggingface.co/papers/2612.31345) ⭐️ 6.0/10

Hugging Face Daily Papers listed AuroRUA \(2026-12-23\), a paper that trains open-source vision-language models into robot-use agents. Two components are proposed: a harness with a complementary toolset that supplies alternative perception and execution paths on hard tasks while staying simple to learn, and reflective fine-tuning \(ReF^2T\), a self-training method that improves the agent from its own mistake-recovery trajectories and, unlike unguided self-exploration from step one, directs where to explore by resuming exploration. The abstract is truncated mid-sentence, and no benchmark numbers, baselines, evaluation protocol, or code link are visible. The listing had 21 upvotes.

rss · Hugging Face Daily Papers · Dec 23, 00:00

**「为什么重要」** The paper names two things agent builders already juggle: a task harness with redundant tools, and self-training that reuses failure traces instead of fresh exploration. Whether either claim holds up is unverified here — the domain is robot manipulation and the truncated abstract carries no results.

**「可关注」** Worth watching: ReF^2T&\#x27;s premise that recovery trajectories are the training signal — resume exploration at the failure point rather than rerun the task — is a harness-level idea that transfers beyond robotics, but it needs the missing eval numbers before it counts as a method.

**Tags**: `#harness`, `#eval`, `#orchestration`, `#robotics`, `#self-training`

---

<a id="item-agent-engineer-6"></a>
### [Moonshot Kimi K3.2 Flash quickstart thread](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) ⭐️ 5.5/10

A Hacker News submission links to Moonshot&\#x27;s official quickstart documentation for Kimi K3.2 Flash \(the item title writes it as &quot;Kimi 3.2 Flash&quot;\) plus a linked Kimi blog post. The supplied material carries no benchmarks, parameter counts, architecture details, pricing, or harness-relevant specifics — only the model name and reader questions. In comments, one reader asks whether size and architecture are known \(MoE, active parameters\), another asks which tools the documented browser-use feature relies on, and a third points out that the blog&\#x27;s limitations section lists &quot;scope overreach.&quot;

hackernews · ma2kx · Dec 23, 06:27 · [Discussion](https://news.ycombinator.com/item?id=51019176)

**「为什么重要」** A new flash-tier model from a major lab is a candidate for cost-sensitive routing, but nothing in the supplied material shows quality, latency, or price against any baseline. One commenter also links a larger thread on the same model from the previous day.

**「可关注」** 可关注：若评估它做低成本路由，先读官方 quickstart 和 blog 的限制段落——评论里唯一被点名的限制是 scope overreach，其余指标目前无数据。

**「评论」** 讨论以猜测为主：一位读者认为中国实验室算力受限、靠蒸馏补足，预计 2027 年第二或第三波模型才重返 SOTA；另一位认为 flash 档定位就是低价快推理，不必冲着前沿。对参数规模和浏览器工具的具体问题，评论区无人回答。

**Tags**: `#coding-agent`, `#model-release`, `#inference-cost`, `#eval`

---

<a id="item-agent-engineer-7"></a>
### [Datasette 用 OpenTelemetry 追踪慢 SQL](https://simonwillison.net/2026/Dec/22/opentelemetry-traces/) ⭐️ 5.5/10

Simon Willison 指向 Datasette Advent 的第 22 日视频：Alex Garcia 用 OpenTelemetry 追踪定位了一个慢 SQL 查询，该查询出现在基于 700 万行航班数据的仪表盘里，之后他用索引修复。OpenTelemetry 支持是 Garcia 今年早些时候加进 Datasette 的。视频里还用到他写的三个插件：datasette-otel-viewer 本地调试追踪，datasette-otel-otlp-exporter 把追踪发到 OTLP 端点，datasette-otel-file-exporter 把追踪导出为 JSON 或 Parquet，可落本地也可落 S3。帖子本身只是指向视频和插件仓库，没有给查询耗时、索引前后对比或基准数据。

rss · Simon Willison · Dec 22, 23:58

**「为什么重要」** 把数据库调用做成 OpenTelemetry span，再用追踪定位慢查询，这个做法不限于 Datasette，对做 agent 工具链和可观测性的人同样适用。此处已发生的变化是 Datasette 侧多了追踪能力和三个导出插件；对性能的实际改善幅度，材料里没有证据。

**「可关注」** 可关注：三个插件把本地调试、OTLP 上报、文件/对象存储导出分开，做追踪时可以先在本地看，再把同一批 span 导到别处分析。

**Tags**: `#observability`, `#opentelemetry`, `#datasette`, `#debugging`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [OpenAI teases editable AI animation preview](https://openai.com/index/animating-worlds) ⭐️ 5.3/10

OpenAI published a blog post, &quot;Animating worlds,&quot; dated Dec 23, 2026, framed as a deeper preview of how artists can use AI to create and refine fully editable animations. The supplied excerpt is a single sentence: it names no model, no availability date, and no capability details. Treat the post as a first-party teaser until the full text is available.

rss · OpenAI Blog · Dec 23, 00:00

**「为什么重要」** The phrasing points at editable animation output rather than one-shot generated clips, a direction relevant to anyone building asset pipelines on top of models. Nothing in the excerpt confirms what is actually shipping.

**「可关注」** Watch whether the full post names a model or API surface for editable animation output; the excerpt provides neither.

**Tags**: `#model`, `#product`, `#lab`

---

<a id="item-ai-daily-2"></a>
### [Tsinghua, Shengshu Release DexWAM Dexterous Hand Model](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651082444&amp;idx=3&amp;sn=182b3e35393a3ddcdd4e0d89f9a177b4) ⭐️ 5.0/10

Tsinghua University and Shengshu Technology released DexWAM \(Dexterous World Action Model\), a foundation model for dexterous manipulation built with a three-stage training framework. It is pretrained on roughly 50,000 hours of egocentric human manipulation video, then adapted to target tasks with a small number of real-robot demonstrations; the model learns hand motion together with the visual outcome that follows. The team released model weights and post-training code, with a paper \(arXiv 2612.09718\), project page, GitHub repository and Hugging Face checkpoint linked in the article. The excerpt gives no quantitative results beyond a figure caption stating DexWAM outperforms VLA and WAM baselines across several manipulation tasks and unseen environments.

rss · 机器之心 · Dec 23, 04:11

**「为什么重要」** Dexterous manipulation needs large amounts of interaction data: simulation struggles to reproduce real object properties and scenes, while collecting real-robot demonstrations is costly and hard to scale. Egocentric human video offers a cheaper source, and DexWAM tests whether that data can be transferred to a multi-finger robot hand.

**「可关注」** Worth checking: the released weights and post-training code let others test how far large-scale egocentric human video plus a few real-robot demonstrations transfers to a different hand or task.

**Tags**: `#model`, `#open-source`, `#lab`

---
{% endraw %}
