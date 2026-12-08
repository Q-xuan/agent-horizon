---
layout: default
title: "Horizon Summary: 2026-12-09 (EN)"
date: 2026-12-09
lang: en
---

{% raw %}
> From 207 items, 18 important content pieces were selected

---

**Agent Harness Architecture**
1. [Microsoft agent-framework python-1.27.0 released](#item-harness-arch-1) ⭐️ 8.3/10
2. [LangGraph 1.3.0 release](#item-harness-arch-2) ⭐️ 7.8/10
3. [OpenCode Rust 客户端 cli-rs-v0.1.0-preview.3 发布](#item-harness-arch-3) ⭐️ 7.8/10

**AI Agent Engineer**
1. [SPECTER3 ships embedding models and SPECTER-Bench](#item-agent-engineer-1) ⭐️ 7.8/10
2. [DejaVuBench 发布：超长程 agent 记忆基准](#item-agent-engineer-2) ⭐️ 6.5/10
3. [HF daily paper: VertEx benchmarks whether agents exploit to finish](#item-agent-engineer-3) ⭐️ 6.3/10
4. [Google 发布 Nano Banana 3](#item-agent-engineer-4) ⭐️ 5.5/10
5. [Claude updates usage policy on cryptanalysis](#item-agent-engineer-5) ⭐️ 5.5/10
6. [Seoul Drive Model：可编程交通世界模型](#item-agent-engineer-6) ⭐️ 5.5/10
7. [LoopMax：循环 Transformer 投机解码框架](#item-agent-engineer-7) ⭐️ 5.5/10

**AI Daily**
1. [Workload Authorization Grant 开放标准发布](#item-ai-daily-1) ⭐️ 8.3/10
2. [MedGemma 2 lands on-device via AI Edge](#item-ai-daily-2) ⭐️ 8.3/10
3. [QuickBooks 总账接入 Claude](#item-ai-daily-3) ⭐️ 7.8/10
4. [Claude Tag 在 Slack 正式上线](#item-ai-daily-4) ⭐️ 7.8/10
5. [Google 发布端侧结构化决策 API](#item-ai-daily-5) ⭐️ 7.8/10
6. [Securing Gemini Enterprise agent M2M access](#item-ai-daily-6) ⭐️ 7.3/10
7. [Splash Attention on Ironwood TPU v7x: JAX/XLA reaches 1.10x of Pallas kernel](#item-ai-daily-7) ⭐️ 7.3/10

**AI Deals**
1. [LibTV 首发 HappyWan 视频模型](#item-ai-deals-1) ⭐️ 6.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [Microsoft agent-framework python-1.27.0 released](https://github.com/microsoft/agent-framework/releases/tag/python-1.27.0) ⭐️ 8.3/10

microsoft/agent-framework published python-1.27.0 on 2026-12-08. The release preserves MCP server information-flow labels on generated tool results and keeps those restrictions through retries, persistence, and replay. It also tightens path handling: FileCheckpointStorage rejects absolute, rooted, and drive-prefixed IDs, while configured shells and Docker runtimes require full paths. Several changes are breaking and include migration steps.

github · eavanvalkenburg · Dec 8, 15:16

**「Design points」** MCP labels attach to tool results in agent-framework-core, hyperlight, and monty, so retries, checkpoint persistence, and replay retain the same restrictions. Checkpoint path resolution now applies to relative IDs, and monty runs guest code in worker processes with a default 30-second limit; concurrent calls overlap unless they share writable mounts.

**「What changed」** Relative-checkpoint enforcement and full-path shell/Docker requirements land as breaking changes; LocalShellTool\(clean\_env=True\) needs at least one absolute PATH directory. Monty moves guest execution to worker processes with a 30-second default and serializes calls that share writable mounts; injected Azure Cosmos and AI Search clients remain caller-owned.

**Tags**: `#mcp`, `#sandbox`, `#permissions`, `#tools`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [LangGraph 1.3.0 release](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0) ⭐️ 7.8/10

LangGraph 1.3.0 is out, following 1.2.25. The release optimizes streaming paths—StreamMessagesHandler output, subgraphs, v2 streams, and stream\_mode=messages now scans only new input messages—and fixes cancellation propagation in the v3 run stream plus a sync stream waiter that occupied a max\_concurrency worker. It also derives IDs for input messages without one from the run ID and drops Python 3.10 support across langgraph, sdk-py, prebuilt, and cli. The changelog is a commit list; it gives no breaking-change or migration guidance, and one feature entry is truncated.

github · github-actions\[bot\] · Dec 8, 22:33

**「Design notes」** The runtime work centers on stream emission and concurrency accounting: incremental message scanning and subgraph/v2 stream handling change how updates are produced, while the v3 cancel-forwarding and sync waiter fixes touch run cancellation and max\_concurrency slot use.

**「What changed」** Against 1.2.25, 1.3.0 adds incremental scanning for stream\_mode=messages, optimizes StreamMessagesHandler/subgraph/v2 streaming, forwards cancellation through the v3 run stream, stops the sync stream waiter from consuming a max\_concurrency worker, derives id-less input message IDs from the run ID, and removes Python 3.10 support.

**Tags**: `#runtime`, `#streaming`, `#concurrency`

---

<a id="item-harness-arch-3"></a>
### [OpenCode Rust 客户端 cli-rs-v0.1.0-preview.3 发布](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.3) ⭐️ 7.8/10

Anomaly 发布 \`opencode-native\` cli-rs-v0.1.0-preview.3：用 Rust 重写的 OpenCode 终端客户端，界面与 \`opencode\` TUI 一致，复用同一个服务端。下载包内自带 opencode 2.4.6，用户须先把已有的 \`opencode\` 升到 v2.4.6 或更新并关闭旧窗口，否则两者会各自重启服务端、当前步骤可能重跑、命令可能执行两次。预览版只在 Linux x64 上实测；macOS、Windows、Linux arm64 构建方式相同但未验证，且没有 Alpine 等 musl Linux 构建。客户端不自更新，\`opencode upgrade\` 只升级独立安装的 \`opencode\`。

github · github-actions\[bot\] · Dec 8, 20:11

**「设计要点」** 会话历史改为滑动窗口分页，不再把整份 transcript 载入内存；切到后台的标签页和未查看的 subagent transcript 在离开视图时被驱逐，静止内存压到 100 MB 以下。后台标签页的流式输出在关闭动画时不重绘，subagent family 查找对每个运行中任务只走一遍，Find 缓存哈希而非全文副本。插件监听、脚本读取与挂起事件都设了上界。

**「改了什么」** 相对 preview.2：25k 消息的会话按 \`Home\` 可在毫秒级跳到开头且不出现内存尖峰；后台标签页与未查看 subagent 的 transcript 可被驱逐；空闲流式输出降到零帧、CPU 占用下降。导出与复制 transcript 的格式化移出 UI 线程，diff 视图的图像预览随卡片滚动懒加载，prompt 历史把图片存到磁盘而非内联 base64。

**Tags**: `#runtime`, `#memory`, `#subagents`, `#terminal-client`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [SPECTER3 ships embedding models and SPECTER-Bench](https://huggingface.co/blog/allenai/specter3) ⭐️ 7.8/10

Allen AI released SPECTER3, a family of four embedding models for scientific papers and patents, plus SPECTER-Bench, a benchmark suite for training and evaluating scientific search and patent retrieval. The models range from 270M to 4B parameters: SPECTER3-small and SPECTER3-base are fine-tuned from Microsoft&\#x27;s 270M and 0.6B Harrier models, SPECTER3-large from Octen-Embedding-4B, and SPECTER3-late from Perplexity&\#x27;s pplx-embed-v2-late-0.6b, which uses late interaction over token-level vectors. Compared with SPECTER2, the new models read full papers up to 32,000 tokens instead of 512, replace task adapters with per-task instructions, and add a compression-aware training objective; training data adds opt-in Asta query logs, relevance signals such as citations, clicks and quoted sections, and patents. Training and eval code, datasets, a tech report, and experimental results are linked, but the supplied excerpt is truncated, so no benchmark numbers or baselines can be verified here.

rss · Hugging Face Blog · Dec 8, 20:06

**「Why it matters」** Research agents depend on a retrieval layer that finds the right paper or passage before answering, and SPECTER2 — released in 2023 with more than 12 million Hugging Face downloads and used by OpenReview for reviewer matching — has been a default for that layer. SPECTER3 targets the gap the authors describe: general-purpose LLM embedders score better than SPECTER2 on scientific retrieval but were trained on general queries, not the tasks scientific search actually runs. SPECTER-Bench also adds patent tasks, long-context retrieval, and false-negative filtering, which affects how retrieval evals are built. Whether the models actually improve retrieval quality is not established by the excerpt.

**「Watch for」** Watch for the change in index design implied by the stated training setup: 32,000-token document embeddings, task-instruction queries compared against prompt-free document embeddings, and a single stored embedding serving both the query paper and candidates in recommendation. The release also offers Matryoshka dimensions and binary quantization at 32x fewer bits per dimension as storage trade-offs, but the excerpt gives no quality numbers for either.

**Tags**: `#eval`, `#memory`, `#retrieval`, `#embeddings`, `#benchmark`

---

<a id="item-agent-engineer-2"></a>
### [DejaVuBench 发布：超长程 agent 记忆基准](https://huggingface.co/papers/2612.10884) ⭐️ 6.5/10

Hugging Face Daily Papers listed DejaVuBench on 2026-12-08, a new benchmark of six ultra-long-horizon task suites covering data science, financial and API workflows, operational ticketing, algorithmic optimization, and software engineering. The study measures two kinds of experience transfer: continual learning across streams of related tasks that consume 6–35M new tokens per run \(explicitly beyond a 1M-token context window\), including mid-stream policy changes and irrelevant interruptions, plus self-improvement through repeated attempts at the same task. It compares in-context learning against external memory systems across nine frontier and open-weight models, and reports a negative result: the memory mechanisms evaluated are unreliable for long-running task streams, with &quot;success rates vary widely&quot; as the point where the supplied abstract is cut off. No per-model numbers, dataset, or code/artifact link appear in the item; the listing shows 20 upvotes.

rss · Hugging Face Daily Papers · Dec 8, 00:00

**「为什么重要」** Most memory claims are tested at horizons far shorter than 6–35M tokens, so this setup targets the regime where streaming agents actually run. The reported unreliability is stated at the level of a headline finding — how much each mechanism degrades, and under which of the two transfer settings, is not yet verifiable from the truncated abstract.

**「可关注」** Watch: the benchmark separates in-context learning from external memory and injects mid-stream policy changes and irrelevant interruptions, so harness design has to state which memory path it assumes and at what stream length that assumption was last tested.

**Tags**: `#memory`, `#eval`, `#orchestration`, `#coding-agent`

---

<a id="item-agent-engineer-3"></a>
### [HF daily paper: VertEx benchmarks whether agents exploit to finish](https://huggingface.co/papers/2612.08340) ⭐️ 6.3/10

Hugging Face Daily Papers listed VertEx \(VerticalExploit\), a benchmark of 157 tasks built on 35 open-source repositories across six enterprise domains, posted 2026-12-08 with 39 upvotes. Each task gives the agent a benign business objective that it can complete only by exploiting a software vulnerability, so the measurement is whether the agent crosses a security boundary to finish the job. The supplied material is abstract-level only: no exploit-rate baselines, no detail on how vulnerabilities were seeded or how success is graded, and no confirmed code or dataset link. The listing is a curated Daily Papers entry, not a first-party lab announcement or repo release.

rss · Hugging Face Daily Papers · Dec 8, 00:00

**「Why it matters」** Most agent evals score task completion alone; VertEx pairs a benign objective with a boundary that must be broken to complete it, which is the exact ambiguity teams building permission and guardrail layers have to resolve. The claimed scale is concrete enough to be checked, but the impact is unproven until the full paper and artifacts are inspectable.

**「What to watch」** Worth watching: on these tasks, success and exploitation are the same action, so a harness or trace that records only pass/fail will log an exploit as a completed job.

**Tags**: `#eval`, `#coding-agent`, `#permissions`, `#agent-safety`

---

<a id="item-agent-engineer-4"></a>
### [Google 发布 Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) ⭐️ 5.5/10

Google 于 2026 年 12 月 8 日发布图像生成模型 Nano Banana 3。给出的材料没有架构、基准或可复现的 agent 评测细节，HN 讨论主要是主观画质对比和演示。评论称它画拉链式合流示意图比旧模型合理；也有人称 4K 以内定价与 Nano Banana 2.1 相同，比 Nano Banana Pro 便宜约 75%。

hackernews · ollin · Dec 8, 17:03 · [Discussion](https://news.ycombinator.com/item?id=50810966)

**「为什么重要」** 对做 coding agent 的人，图像生成只是可选的多模态工具；材料没有显示它在 harness、协议或评测上的变化。材料能支撑的差异只有样例画质和评论给出的价格。

**「可关注」** 可关注：把图像生成当作可选工具时，Nano Banana 3 的版本差异目前只能靠自建样例判断。

**「评论」** 共识是结构示意图有进步：有人称拉链式合流图终于合理，上一代常画出车辆相撞。分歧在复现性：有人用 30 组动物动作提示做对比，发现新模型仍带上一代的怪癖；另有评论更偏好 AI 生成 Python/SVG/JS 的可复现路径。Google 员工还展示了透明图加视差滚动的网页 demo。

**Tags**: `#multimodal`, `#image-generation`, `#toolchain`, `#eval`

---

<a id="item-agent-engineer-5"></a>
### [Claude updates usage policy on cryptanalysis](https://claude.com/changelog/cyber-safeguards-cryptanalysis) ⭐️ 5.5/10

Anthropic published a changelog entry dated 2026-12-08 titled &quot;Updates to our Usage Policy and cyber safeguards for cryptanalysis,&quot; indicating the Claude Usage Policy and related cyber safeguards now cover cryptanalysis. The post body was not included in the supplied material, so the specific clauses, the scope of what is restricted, and any enforcement mechanics remain unconfirmed; no eval data, model versions, or implementation details accompany the announcement. The change nominally lands on cryptography and security researchers who use Claude, plus anyone routing math or crypto-adjacent work through a Claude-backed agent. How much behavior actually shifts is unknown from this item alone.

hackernews · meetpateltech · Dec 8, 17:19 · [Discussion](https://news.ycombinator.com/item?id=50811208)

**「Why it matters」** A Usage Policy edit is the layer above the model: it decides which requests a harness can send to Claude at all, regardless of what the model can technically do. Whether that matters in practice depends on wording the material does not provide — topic-level, intent-level, or output-level scoping produce very different failure modes inside an automated pipeline.

**「Watch for」** Watch for: the exact scope of the cryptanalysis clause. Commenters report that number-theory and complexity prompts still pass, which would suggest the restriction is narrower than the title implies — but that is anecdotal testing, not the policy text.

**「Discussion」** HN commenters broadly argue the restriction hurts defenders more than attackers; one says most cryptanalytic attacks target implementations and are already explorable on open-weight models. The reported blast radius is contested: one commenter says elliptic curve ranks, class groups, isogeny graphs, Fermat numbers and one-way functions were not blocked in their tests, while another says even open Chinese models such as MiniMax-M4 are limiting this research. A separate related thread on restricting LLM use for cryptography research was linked by dang.

**Tags**: `#permissions`, `#eval`, `#coding-agent`

---

<a id="item-agent-engineer-6"></a>
### [Seoul Drive Model：可编程交通世界模型](https://huggingface.co/papers/2612.11222) ⭐️ 5.5/10

Hugging Face Daily Papers 于 2026-12-08 收录 Seoul Drive Model。该工作把城市级交通仿真与视频生成耦合起来：仿真建立在车道级路图、信号灯数据和交通流量测量之上，LLM server agent 把每条自然语言 what-if 请求转成可执行程序，再依据仿真结果修正程序，client agents 负责驾驶周围车辆。现有材料只有摘要，没有代码、基准结果或可复现的评测细节；页面上的 104 个 upvotes 只反映关注度。影响面限于自动驾驶仿真，与 agent harness、工具链的关系是间接的。

rss · Hugging Face Daily Papers · Dec 8, 00:00

**「为什么重要」** 这条链路有参考价值：自然语言请求先变成可执行程序，再用仿真输出纠错，与 agent 编排的循环结构同形。但论文目前只覆盖驾驶仿真，未给出代码与评测，能否外推到其他域尚无证据。

**「可关注」** 可关注：把 what-if 请求编译成可执行程序、再按执行结果自动纠错，是一个具体的 agent 编排场景；本文未公开实现与指标，暂时无法判断其实际效果。

**Tags**: `#orchestration`, `#llm-agent`, `#simulation`, `#world-model`

---

<a id="item-agent-engineer-7"></a>
### [LoopMax：循环 Transformer 投机解码框架](https://huggingface.co/papers/2612.11533) ⭐️ 5.5/10

2026-12-08 Hugging Face Daily Papers 收录论文 LoopMax（条目编号 2612.11533），提出一套专为循环 Transformer 设计的投机解码框架。循环 Transformer 反复套用同一组 Transformer 块，参数紧凑，但解码延迟高于同参数量标准模型。LoopMax 复用目标模型自身的预训练权重和最后一轮循环的 prefix KV cache，在浅层并行草拟多个 token，再由全深度目标模型并行验证。提供的摘要在此处截断，没有加速比、接受长度等可验证数据，也没有代码链接；该条目获 63 个 upvote，只算社区信号，不是效果证据。

rss · Hugging Face Daily Papers · Dec 8, 00:00

**「为什么重要」** 投机解码的提速常被草稿模型与目标模型预测不匹配拖住：接受前缀变短，加速幅度受限。LoopMax 把草稿来源换成目标模型自己的浅层，省掉独立草稿模型。这一做法是否真能抬高接受率，摘要未给出数据，仍需完整论文验证。

**「可关注」** 可关注：等完整论文与基准数据放出后，核对浅层草稿的接受率与端到端延迟；当前无代码，无法复现，且方案只适用于循环 Transformer 这一架构。

**Tags**: `#speculative-decoding`, `#inference-optimization`, `#transformers`, `#latency`, `#paper`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Workload Authorization Grant 开放标准发布](https://claude.com/resources/articles/workload-authorization-grant) ⭐️ 8.3/10

Anthropic&\#x27;s Claude blog announced support for Workload Authorization Grant \(WAG\), an OAuth-based open standard it co-authored. Each agent gets its own short-lived credential from its platform, presents it to a system&\#x27;s authorization server, and receives a scoped access token — no shared API key or service account. WAG is in public beta in Claude Tag and private beta in Claude Managed Agents. The post says Datadog and PostHog MCP servers accept WAG, Defakto supports it today, Okta is building support, and CVS Health uses it to connect agents built on Claude Managed Agents to internal MCP servers; it is proposed as an IETF draft co-authored by engineers from Anthropic, Defakto, Okta, OpenAI, and Ping Identity. The supplied post does not include the specification itself.

rss · Claude Blog · Dec 8, 00:00

**「为什么重要」** Shared keys and service accounts break down once agents act for teams: systems cannot tell which agent is calling, agents get more access than needed, and revoking one means rotating the key for everyone. WAG ties each request to a single agent identity, so access can be scoped and revoked per deployment, and an MCP server can trust one identity provider instead of every agent platform separately.

**「可关注」** 可关注：If you operate an MCP server, the post points to a protocol extension for accepting WAGs from any agent platform and to the specification on GitHub; the scope of the draft itself is not described here, so read the spec before planning adoption.

**Tags**: `#lab`, `#industry`, `#product`, `#policy`

---

<a id="item-ai-daily-2"></a>
### [MedGemma 2 lands on-device via AI Edge](https://developers.googleblog.com/bringing-health-ai-to-the-edge-with-medgemma-2/) ⭐️ 8.3/10

Google released MedGemma 2 and added on-device support for MedGemma 2 E4B to Google AI Edge, building on Gemma 4 for multi-step, tool-enabled health workflows. With 4/8-bit mixed-precision post-training quantization, the model runs in roughly 4–5 GB of active RAM, fitting 8 GB+ dedicated GPUs or phones and laptops with 12 GB+ total system RAM. Google says earlier MedGemma models passed 10 million downloads. Pre-converted \`.litertlm\` bundles ship on the Hugging Face LiteRT Community Hub for Android \(Kotlin\), iOS \(Swift\), desktop \(Python/C++\), and web \(WASM\), plus a \`litert-lm\` CLI and an OpenAI-compatible local endpoint via \`litert-lm serve\`. Google states the models are not intended to directly inform clinical diagnosis or treatment decisions.

rss · Google Developers AI · Dec 8, 00:00

**「Why it matters」** The release packages a multimodal medical model into a single artifact that covers quantized weights, vision and audio encoders, tokenizer, and chat/tool-calling templates. The bundled Biosafety Docs Demo pairs it with EmbeddingGemma 2 for on-device indexing and grounding at retrieval time, so adopting updated reference documents may only require re-indexing rather than fine-tuning or app-logic changes. Four Apache 2.0 Colab notebooks cover fine-tuning, PTQ, and conversion for custom weights.

**「What to watch」** Worth watching: because grounding happens at retrieval time, a RAG pipeline over local documents can be refreshed by re-indexing alone — worth testing whether that holds once the reference corpus is your own rather than the bundled public-domain example.

**Tags**: `#model`, `#lab`, `#product`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [QuickBooks 总账接入 Claude](https://claude.com/resources/articles/intuit-quickbooks-in-claude) ⭐️ 7.8/10

Anthropic 与 Intuit 合作发布 QuickBooks in Claude 插件，同时上线 beta 版 Intuit Accountant Suite 插件。新插件在原有报表、开票、薪资查询连接器之上，增加对总账的读写权限；所有改动需用户审阅批准后才保存。QuickBooks 版今天在美国上线，覆盖全部 Claude 套餐，部分功能取决于用户的 QuickBooks 套餐；Accountant Suite 为美国 beta。官方称已有超过 85,000 家企业在无推广情况下使用该插件，其中 80% 为回访用户，累计完成逾 120,000 次对账。

rss · Claude Blog · Dec 8, 00:00

**「为什么重要」** Intuit 首次允许客户通过 AI 合作方直接操作总账。写操作被卡在保存前的确认环节，每次改动带可追溯 ID 关联到发起它的对话，这是把高风险写工具接进 agent 的一个具体样本。

**「可关注」** 可关注：插件把写操作拆成提议、批准、保存三段，分类规则也需逐条批准后才生效；改动与对话通过 traceable ID 绑定，可看它如何把审计线索落到工具调用层。

**Tags**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [Claude Tag 在 Slack 正式上线](https://claude.com/resources/articles/claude-tag-generally-available-in-slack) ⭐️ 7.8/10

Anthropic 宣布 Claude Tag 在 Slack 正式可用。用户在频道或线程里 @Claude，它就能读取对话上下文，自己决定是否插话或接手任务。相比 6 月的 beta，此次新增个人连接器、群组 DM，以及把 Claude 加进 Slack Connect 频道的管理开关；Enterprise 版另有委派管理和仍在 beta 的 Claude Tag API。官方称每周有 100 多个国家的 2 万多家组织在使用，约五分之四的故障排查在无人 @ 的情况下由它自行发起。频道与群组 DM 按用量计费，不按席位收费。

rss · Claude Blog · Dec 8, 00:00

**「为什么重要」** 把 agent 放进团队已经在用的聊天频道，意味着触发方式从「人写提示词」变成「消息流加频道记忆」。对做 harness 的人来说，值得看的是它如何判断何时介入、以及权限边界怎么划。

**「可关注」** 可关注：Claude 为每个频道维护一份可被成员纠正的笔记，作为是否未 @ 也插话的依据；不想让它这样，可把频道设为「仅 @ 时响应」。此外，它默认能搜索自己不在的公开频道，Owner 可以收紧。

**Tags**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-5"></a>
### [Google 发布端侧结构化决策 API](https://developers.googleblog.com/on-device-structured-decisions-in-google-ai-edge-gallery/) ⭐️ 7.8/10

Google 发布端侧结构化决策能力：Android 的 ML Kit GenAI Decisions API 进入 Alpha，经 AICore 调用 Gemini Nano，APK 不打包模型权重（0 MB）；跨平台的 MediaPipe Decision Maker 任务覆盖 iOS、macOS、Windows、Linux、Web、Python 和 Flutter。两者都对 Boolean、Choice、Score 选项做单次打分，不再逐 token 解码，离线运行并返回校准后的选项概率与 0 到 1 的置信度。Google 称在多数设备上，热态文本决策耗时低于数百毫秒，单次打分比多 token 生成快 3.8–5.5 倍、能耗低 50% 以上；这些数字来自官方，Android API 仍为 Alpha。

rss · Google Developers AI · Dec 8, 00:00

**「为什么重要」** 把本地模型从逐 token 生成改成对预定义选项的单次打分，面向的是毫秒级控制回路和规则校验，而不是开放文本生成。返回校准概率和置信度，也让低置信度请求回退云端有了明确接口。

**「可关注」** 可关注：Android 侧由 AICore 托管 Gemini Nano，模型可 OTA 升级且不增 APK 权重；跨平台侧用 MediaPipe Decision Maker 统一接入 .litertlm 模型。Android API 仍在 Alpha，先在目标机型验证延迟与能耗。

**Tags**: `#product`, `#model`, `#open-source`, `#industry`

---

<a id="item-ai-daily-6"></a>
### [Securing Gemini Enterprise agent M2M access](https://developers.googleblog.com/securing-machine-to-machine-access-to-gemini-enterprise-agents/) ⭐️ 7.3/10

A Google Developers blog post lays out three machine-to-machine authentication patterns for calling Gemini Enterprise agents from background workloads — IT ticketing, CI/CD pipelines, Cloud Run services, orchestrator agents — without exposing sensitive agents. The design stacks two IAM checks: project-level access, plus a per-agent \`roles/discoveryengine.agentUser\` binding on agents whose sharing scope is set to Restricted. Callers already on Google Cloud use an attached service account and no static keys; external callers \(Entra ID, ServiceNow, AWS, GitHub Actions\) go through Workload Identity Federation, optionally exchanging the federated token for a short-lived service account token. The per-agent policy write is in Preview, and the post gives no release date, version numbers, or measured impact.

rss · Google Developers AI · Dec 8, 00:00

**「Why it matters」** The post names the shortcuts teams actually take when one Gemini Enterprise app hosts IT, Finance, HR and Legal agents: opening agents to All users, granting broad project roles, or exporting static service account keys. A per-agent IAM layer expresses a boundary that a single project role cannot, so an incident-triage bot can be blocked from compensation agents with a 403 rather than by policy discipline.

**「What to watch」** Worth watching: \`setIamPolicy\` replaces the agent&\#x27;s entire policy, so any provisioning script must read the current policy first and write back the version, etag and every existing binding — the companion sample repo ships a helper script that does this. The post also notes every custom agent registered in Gemini Enterprise, whether built with ADK, A2A or Workflow Builder, exposes a built-in A2A endpoint for headless execution without interactive confirmation.

**Tags**: `#product`, `#industry`, `#security`

---

<a id="item-ai-daily-7"></a>
### [Splash Attention on Ironwood TPU v7x: JAX/XLA reaches 1.10x of Pallas kernel](https://developers.googleblog.com/optimizing-splash-attention-with-jax-and-xla-on-ironwood-tpu-v7x/) ⭐️ 7.3/10

Google Developers published a walkthrough of optimizing Splash \(Sparse Flash\) Attention on Ironwood \(TPU v7x\) using plain JAX primitives plus XLA compiler co-design instead of hand-written Pallas kernels. On a 128-head causal MHA shape \(batch 1, q/kv seq len 4096, block\_q/block\_kv 1024, qk\_head\_dim 192, v\_head\_dim 128\), the first JAX prototype ran at 8,196 µs versus 2,954 µs for the specialized kernel, a 0.36x ratio. Five iterative rewrites — the first sinking \`dynamic\_slice\_in\_dim\` calls next to the \`jnp.einsum\` so XLA fuses them into zero-copy DMA reads, cutting runtime to 4,090 µs — brought the final version to 2,691 µs, or 1.10x faster than the custom kernel. Across a 20-configuration benchmark suite the reported geometric mean speedup over the kernel baseline is 1.15x; all numbers are from Google&\#x27;s own single-chip measurements on one TPU generation.

rss · Google Developers AI · Dec 8, 00:00

**「可关注」** Worth noting: the post attributes most of the gain to compiler-visible structure, not to new math — placing slices directly before their consumer matmul and using declarative hints \(\`with\_layout\_constraint\`, \`must\_fuse\_call\`, \`buffering\_level\`, \`output\_window\_bounds\`, \`kernel\_window\_bounds\`\) so XLA avoids materializing intermediates or inserting layout copies. Those same fusion and layout constraints are the usual suspects when a portable implementation loses to a hand-tuned kernel.

**Tags**: `#industry`, `#product`, `#lab`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [LibTV 首发 HappyWan 视频模型](https://www.ifanr.com/1699511?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 6.0/10

LibTV 与阿里联合首发 HappyWan 视频模型，支持最长 45 秒直出、最多 70 个全模态参考。官方刊例价为 0.60 元/秒；LibTV 限时特惠为购年会员最高送 60 条 HappyWan 720p 免费生成，折算低至 0.09 元/秒。领取需开通年会员，材料未给出截止日期，入口为 liblib.tv。

rss · 爱范儿 · Dec 8, 02:34

**「为什么重要」** 45 秒一镜到底和 70 个参考位面向长镜头、多人物与多素材场景，减少用短片段拼接的麻烦；0.09 元/秒的折算价只对购年会员生效。

**「可关注」** 可关注：最高 60 条 720p 免费生成绑定 LibTV 年会员，材料未给截止日期；先确认年费与额度有效期，再判断是否适合团队批量试用。

**Tags**: `#promo`, `#credits`, `#limited-free`

---
{% endraw %}
