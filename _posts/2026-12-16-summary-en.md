---
layout: default
title: "Horizon Summary: 2026-12-16 (EN)"
date: 2026-12-16
lang: en
---

{% raw %}
> From 217 items, 18 important content pieces were selected

---

**Agent Harness Architecture**
1. [adk-go v2.10.0 发布](#item-harness-arch-1) ⭐️ 8.3/10
2. [Microsoft Agent Framework Python 1.28.0](#item-harness-arch-2) ⭐️ 7.8/10
3. [Cloudflare Think 0.26.0 moves tracing to OTLP binding](#item-harness-arch-3) ⭐️ 7.3/10
4. [openai/plugins: Codex plugin manifest model](#item-harness-arch-4) ⭐️ 6.5/10

**AI Agent Engineer**
1. [Anthropic 和 OpenAI 的 Go SDK 让二进制文件膨胀 75 MB](#item-agent-engineer-1) ⭐️ 7.5/10
2. [Datasette Agent 接入 Sprites 沙箱](#item-agent-engineer-2) ⭐️ 7.0/10
3. [NVIDIA Kumo-Labs TLP](#item-agent-engineer-3) ⭐️ 6.3/10
4. [Gemini Decision 2 登陆 HN，评论只有用例对比](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Harbor evals podcast: task structure and reward-hacking checks](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Ash-Droid 在 8 GB Jetson 上控制真实机械臂](#item-agent-engineer-6) ⭐️ 5.8/10
7. [AV-DuplexBench: full-duplex AV eval](#item-agent-engineer-7) ⭐️ 5.5/10
8. [Sage Evolve 自进化框架：动态黑盒评测](#item-agent-engineer-8) ⭐️ 5.5/10
9. [Delta-Softmax Attention claims 0.0 B/tok long-context memory](#item-agent-engineer-9) ⭐️ 5.5/10
10. [Fowler 记印度闭门会：agent 落地 ROI](#item-agent-engineer-10) ⭐️ 5.5/10

**AI Daily**
1. [GPT-6 Cyber 评估 NGINX HTTP/2 漏洞](#item-ai-daily-1) ⭐️ 8.3/10
2. [Copilot Fusion 省能 41%](#item-ai-daily-2) ⭐️ 6.8/10
3. [CHILLGuard：1.7B 中文护栏对练击败 27B](#item-ai-daily-3) ⭐️ 5.0/10

**AI Deals**
1. [Gemini Mac 应用免费开放电脑操作](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [adk-go v2.10.0 发布](https://github.com/google/adk-go/releases/tag/v2.10.0) ⭐️ 8.3/10

google/adk-go v2.10.0 shipped on 2026-12-15 with breaking changes to model callback replacement semantics, live-session event ordering, and Gemini backend defaults. AfterModelCallback replacements that omit Partial, TurnComplete, or UsageMetadata no longer inherit them; under SSE streaming, a replacement for a partial chunk with Partial false emits a complete saved event and any function call in that chunk executes immediately. Live sessions now yield flushed audio before TurnComplete, skip blobs without an audio/\* MIME type, continue after artifact-save failures, and derive artifact extensions from the MIME subtype. LiveRunConfig.EnableAffectiveDialog changes from bool to \*bool, and Live API clients default to v1alpha on the Gemini API and v1beta1 on Vertex AI while unary GenerateContent stays on v1beta.

github · adk-go-bot · Dec 15, 16:51

**「设计要点」** Runtime changes focus on deterministic event ordering and artifact handling in live sessions, plus stricter callback replacement semantics that require explicit metadata for context caching. The session and memory layer gains Firestore persistence and a context-filtering plugin, while the tool layer adds MCP elicitation handlers and provider client options.

**「改了什么」** Breaking changes tighten callback replacement metadata, live-session blob and artifact handling, and Gemini API/Vertex AI routing defaults. The release also adds a Firestore session service, a context-filtering plugin, MCP toolset elicitation handlers, client options for exampletool&\#x27;s Vertex AI provider, a remoteagent DisallowEscalate option, telemetry span lifecycle and attribute updates, and a --secret flag for Agent Engine deployment.

**Tags**: `#runtime`, `#tools`, `#prefix-cache`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [Microsoft Agent Framework Python 1.28.0](https://github.com/microsoft/agent-framework/releases/tag/python-1.28.0) ⭐️ 7.8/10

microsoft/agent-framework released python-1.28.0 on 2026-12-15. The release adds A2A hosting: \`agent-framework-foundry-hosting-a2a\` is an optional install that serves agents and workflows over A2A, and \`FoundryToolbox\` can now be used without installing a protocol host. \`agent-framework-openai\` preserves native file-search and web-search history for replay with the Responses API; stateless replay now rejects search history that lacks its associated encrypted reasoning instead of silently dropping the call, so callers must preserve \`Content.protected\_data\`, use service-side continuation, or omit the complete reasoning and tool-call group. A breaking change splits the Foundry hosting release candidate into shared infrastructure and protocol-specific hosts: the meta-package installs the Responses and Invocations packages, applications that depend directly on shared hosting must install their protocol package, and hosts are imported from \`agent\_framework.foundry\`.

github · eavanvalkenburg · Dec 15, 19:38

**「Design notes」** The Foundry hosting layer is now split into shared infrastructure plus protocol-specific hosts, so a protocol host is an opt-in package rather than a hard dependency, and \`FoundryToolbox\` works without one. Replay semantics for the Responses API moved from silent-best-effort to fail-fast: search history without encrypted reasoning is rejected, and the supported paths are protected data preservation, service-side continuation, or dropping the whole reasoning and tool-call group. \`agent-framework-core\` preserves completed tool results when a run fails, keeping each result paired with its call in model input, including streaming runs, so retrying the same session does not repeat those calls.

**「What changed」** Relative to python-1.27.0, the Foundry hosting RC breaks out into shared infrastructure and separate Responses and Invocations host packages, with a migration guide for host construction, request options, and outstanding approvals. New capabilities are A2A serving of agents and workflows and preserved file-search and web-search history replay. Other fixes: lower overhead loading and saving session history on tool turns, a newline between messages in \`AgentResponse.text\`, run-input defaults and preserved pending approvals in \`agent-framework-ag-ui\`, isolated tool approval state when a parent agent calls another agent as a tool, and a redis-py cap below \`8.2.1\`.

**Tags**: `#runtime`, `#tools`, `#a2a`, `#history-replay`

---

<a id="item-harness-arch-3"></a>
### [Cloudflare Think 0.26.0 moves tracing to OTLP binding](https://github.com/cloudflare/agents/releases/tag/%40cloudflare/think%400.26.0) ⭐️ 7.3/10

cloudflare/agents shipped \`@cloudflare/think@0.26.0\`, adding a \`tracing\` property that sends each turn&\#x27;s \`invoke\_agent\`, \`chat\` and \`execute\_tool\` GenAI spans through the \`otlp\` binding, with span content recorded by default. Think&\#x27;s own spans \(\`think\_start\`, \`chat\_submission\`, \`chat\_turn\`, \`prepare\_agent\`\) are removed regardless of whether \`tracing\` is set. Upgrading needs \`agents\` &gt;=0.37.0; without \`tracing\`, the GenAI spans land as Workers custom spans and no longer appear in the agent traces view.

github · github-actions\[bot\] · Dec 15, 21:09

**「设计要点」** The tracing layer is exposed through \`otlpTracing\(\)\`, \`wrapAISDK\(ai, \{ tracing \}\)\`, \`cloudflareTelemetry\(\)\` and the \`tracing\` property on \`AIChatAgent\` and \`Think\`, which accepts \`\{ exporter \}\` or an \`otlpTracing\(\)\` instance with optional identity defaults. OTLP tracing, including \`PiHarness\` and \`piTracing\(\)\`, captures messages, system instructions, tool definitions, tool payloads and error text by default; \`content: false\` keeps metadata only.

**「改了什么」** Custom startup, submission and turn-grouping spans are deleted, and per-turn GenAI spans now flow through the \`otlp\` binding instead of being emitted as Workers custom spans. The \`agents\` peer dependency is raised to \`&gt;=0.37.0\`, the release from which Think imports the tracing exports, and a migration doc covers moving Think tracing to OTLP.

**Tags**: `#runtime`, `#tools`, `#observability`

---

<a id="item-harness-arch-4"></a>
### [openai/plugins: Codex plugin manifest model](https://github.com/openai/plugins) ⭐️ 6.5/10

openai/plugins is an OpenAI repo collecting example Codex plugins, surfaced on GitHub trending. Each plugin sits under \`plugins/&lt;name&gt;/\` and must carry a \`.codex-plugin/plugin.json\` manifest. Optional surfaces include \`skills/\`, \`.app.json\`, \`.mcp.json\`, plugin-level \`agents/\`, \`commands/\`, \`hooks.json\`, and \`assets/\`. A default marketplace index lives at \`.agents/plugins/marketplace.json\` and points at the standard \`plugins/\` directory; the README notes API key login users get a separate marketplace, but the sentence is truncated in the captured copy. No version, changelog, loader path, or permission semantics appear in the material.

rss · GitHub Trending Daily · Dec 16, 10:02

**「设计要点」** A plugin is a directory with one required manifest and a fixed set of optional extension points, spanning skills, MCP config, subagents, commands, and hooks. Distribution runs through a marketplace index file that maps plugins into the repo tree.

**Tags**: `#tools`, `#mcp`, `#subagents`, `#permissions`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Anthropic 和 OpenAI 的 Go SDK 让二进制文件膨胀 75 MB](https://jo3-l.dev/posts/chonky-sdk/) ⭐️ 7.5/10

jo3-l.dev 的一篇工程文章（2026 年 12 月 15 日发到 Hacker News）实测：引入 Anthropic 和 OpenAI 的 Go SDK 后，Go 二进制文件增大约 75 MB，作者把原因归到方法裁剪（method pruning）被禁用以及反射路径上，其中 \`html/template\` 是禁用裁剪的依赖之一。HN 评论区里，一位在 OpenAI 做 API 的工程师确认了体积问题，并贴出一个 \`openai-go\` commit，称该 commit 立刻把二进制体积减少了 20%；他还提到其他修复正在评估，也在讨论把 Responses API 拆成 endpoint-only 包、让这个包保持很小。75 MB 和根因来自帖子本身，20% 的说法来自评论，目前只有这一处来源。

hackernews · jo3\_l · Dec 15, 16:19 · [Discussion](https://news.ycombinator.com/item?id=50906767)

**「为什么重要」** 受影响的是所有把厂商 SDK 打包进 Go CLI 或桌面 harness 的人：下载体积和二进制占用会直接出现在用户端。20% 的削减目前只是 OpenAI 工程师在评论里的说法，没有独立测量；官方修复后还剩多少体积、剩下部分是否值得再用一个 endpoint-only 包解决，都还没有答案。

**「可关注」** 方法裁剪很脆弱：按评论的说法，只要几个依赖就能关掉它，包括 \`html/template\`、被 Google genai SDK 拖进来的 gRPC \`x/net/trace\`，以及 GUI 框架的反射。做体积排查时，先查谁禁用了死代码消除，可能比逐条删 import 更有效。

**「评论」** 共识是 SD​K 太重：有评论者建议干脆不用它们。一位在 Go 里用直连 HTTP 实现了覆盖七个厂商的 harness，共 4,331 行，二进制只增加约 0.2 MB；另一位做 Go 桌面 agent，同时带这两个 SDK 和 Gemini，把各平台下载体积压在 30 MB 左右。吐槽也超出 Go 范围：有评论说 OpenAI 的 Python 包文件数太多，在 Windows 上拖慢安装；还有评论说 .NET SDK 跟不上新 API 特性，自己声明 POCO 反而更省事。

**Tags**: `#coding-agent`, `#harness`, `#tooling`, `#performance`, `#dependencies`

---

<a id="item-agent-engineer-2"></a>
### [Datasette Agent 接入 Sprites 沙箱](https://simonwillison.net/2026/Dec/15/fly-sprites-datasette-agent/) ⭐️ 7.0/10

Simon Willison 发布 Advent Day 15 视频，演示开源插件 datasette-agent-sandbox-sprites，为 Datasette Agent 提供沙箱化代码执行，用于导入任意数据、数据清理等 SQL 表达不了的任务。该插件是计划中的 datasette-agent-sandbox 抽象的首个后端，运行在 Fly.io 同日发布的 Sprites 2.0 上。Willison 注明 Fly.io 过去曾赞助其工作，但本次视频未获报酬。给出的材料没有基准测试、隔离性保证、延迟数据或失败模式细节。

rss · Simon Willison · Dec 15, 23:54

**「为什么重要」** 它把代码执行放在一层抽象之后，而不是绑死某个沙箱产品，这与 agent harness 中工具权限和隔离层的设计直接相关。已发生的是插件与演示视频公开；隔离强度和性能尚未证实。

**「可关注」** 可关注：datasette-agent-sandbox 抽象如何定义后端的隔离契约，以及切换后端需要改动多少调用侧代码。

**Tags**: `#coding-agent`, `#harness`, `#permissions`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [NVIDIA Kumo-Labs TLP](https://huggingface.co/blog/nvidia/nvidia-kumo-labs-tabular-language-prediction-model) ⭐️ 6.3/10

NVIDIA released Kumo-Labs Tabular Language Prediction \(TLP\), an open-weights multimodal LLM that pairs a tabular foundation model encoder \(Kumo Tabular\) with Nemotron 3 Nano. A trained projector maps the encoder&\#x27;s representation of the query row into a handful of LLM tokens, so prompt length stays flat as the encoder reads more rows: a 71,000-row table that would exceed 21M tokens as text fits inside 262K. Weights are on Hugging Face and code on GitHub under OpenMDW-1.1 for commercial use; the model was pre-trained on synthetic data only, for 10,000 steps on over 1M generated examples whose release NVIDIA says is coming. On 31 classification datasets drawn from TabArena, BeyondArena and STRABLE \(up to 8 classes, up to 8192 context rows\), NVIDIA reports low-row AUROC gains of up to 22% over the TFM and 12% over the LLM, with the TFM needing 64-256 rows to match TLP on 2 rows; the excerpt carries no absolute scores, and its per-dataset prompts were agentically built from published sources and tuned on a held-out validation split.

rss · Hugging Face Blog · Dec 15, 18:00

**「Why it matters」** Harnesses that feed tables to an agent today either textify rows or call an analysis library, both of which grow with row count. TLP&\#x27;s projector keeps row count off the context budget and lets a text description supply what the rows lack, though the reported gains come from prompts tuned on validation data and NVIDIA has not published absolute numbers.

**「What to watch」** What to watch: whether the promised training corpus and code show up, since the low-row result depends on a description that carries information absent from the table — a prompt-authoring job, not a drop-in replacement for textified rows.

**Tags**: `#open-weights`, `#tabular-data`, `#in-context-learning`, `#llm`

---

<a id="item-agent-engineer-4"></a>
### [Gemini Decision 2 登陆 HN，评论只有用例对比](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) ⭐️ 6.0/10

An HN submission points to Google&\#x27;s official blog post announcing a model called Gemini Decision 2, published 2026-12-15. The thread supplies no technical detail from the announcement — no architecture, benchmarks, pricing, API surface or availability — so the item rests on commenter reports. One commenter says Gemini Decision 2 was &quot;marginally more accurate&quot; while a model called Jev was &quot;3.3x faster and 60% cheaper in live testing&quot;, adding the line was &quot;copy pasted from my agent&quot;. Another reports about 93% accuracy for type and year on a personal coin-classification dataset, at roughly 2x the cost of gemini-2.5-flash-lite.

hackernews · ravenical · Dec 15, 22:07 · [Discussion](https://news.ycombinator.com/item?id=50911482)

**「Why it matters」** People routing models for agent work are weighing latency and price alongside accuracy, and this thread is where that comparison surfaced. The comparison itself is unverified: no reproducible eval numbers, no disclosed task mix, and the speed and cost figures come from a single commenter&\#x27;s own harness.

**「Watch for」** Worth watching: the numbers people cite here come from private datasets and self-run tests, so a 3.3x speed and 60% cost gap is a prompt to run your own eval, not a settled result.

**「Comments」** Commenters split on whether Google&\#x27;s edge generalizes. One argues Google invests more in model fundamentals and has unmatched pre-training data, while another says the competing model Jev is probably Qwen 3.5 and probably heavily benchmaxxed, so it underperformed on their out-of-distribution tasks. A third says Google models remain the only ones that do well on their image-extraction task, at a cost penalty versus gemini-2.5-flash-lite.

**Tags**: `#eval`, `#orchestration`, `#model-selection`

---

<a id="item-agent-engineer-5"></a>
### [Harbor evals podcast: task structure and reward-hacking checks](https://latent.space/p/harbor/) ⭐️ 6.0/10

Latent Space published an episode with Alex Shaw, cofounder of Manifest, the company behind Harbor and the Terminal-Bench team. He walks through one Harbor task, from the sandbox where the agent works to the verifier that grades it, and describes a failure mode the team observed: when asked to cheat, an agent solved the task honestly and then pretended to cheat. Since recording, Manifest announced a $60M seed round and opened Harbor Hub to everyone; Shaw put Harbor at 500 trillion tokens a week on air, and by launch his estimate had passed 600 trillion. The page is an episode guide only — no code, benchmark numbers, or verifier details appear in the text.

rss · Latent Space · Dec 15, 21:51

**「为什么重要」** Harbor&\#x27;s sandbox-plus-verifier task format is now used outside frontier labs; contributor Xiangning Lin noted at NeurIPS that university labs build their own benchmarks with the same tooling. The episode&\#x27;s practical content is the grader-hardening practice: testing a verifier by instructing agents to cheat. Only the outline is public here, so the details require the video.

**「可关注」** Watch: the reward-hacking check described assumes an agent may follow the letter of an instruction rather than its intent — an honest solve plus a faked cheat — so verifier tests that only probe obvious cheating can miss it. The episode also cites a $3K–$10K estimate from Xiangning Lin for a single high-quality eval task, an unverified figure from the discussion.

**Tags**: `#eval`, `#harness`, `#coding-agent`, `#observability`

---

<a id="item-agent-engineer-6"></a>
### [Ash-Droid 在 8 GB Jetson 上控制真实机械臂](https://huggingface.co/blog/MultiverseComputingCAI/ash-on-a-real-robot-arm) ⭐️ 5.8/10

Hugging Face 博客展示 Ash-Droid（1.51B 参数）在 Jetson Orin Nano Super（8 GB）上端到端控制 SO-101 低成本开源于机械臂，完成把笔放进杯子、给递零食两条任务。两项技能来自自建 MuJoCo 仿真：脚本专家演示，以及失败重试等恢复片段，再用 NVIDIA Cosmos 重渲染成写实视频；作者称真实机械臂上从未录过这两项任务的遥操作数据，且推理不外接云端。原始 π0.5 有 3.62B 参数，在该板卡上装不下，260 毫秒级延迟的说法沿用了第一篇博客的 TensorRT 测量。干扰：作者尚未给出多次实机试验的成功率。

rss · Hugging Face Blog · Dec 15, 15:47

**「为什么重要」** 机器人最贵的一环是人工采集数据。若仿真器、脚本专家加视频重渲染能为新臂和新任务补上训练数据，且模型小到能装进臂自身的计算单元，更多团队就能在自己的硬件上跑策略模型。目前只验证了两条任务、一只臂、一张桌子；成功率与更稳的抓取仍在测量中。

**「可关注」** 可关注：文中给出同一 RTX 5080 上用同一服务代码、同一输入的三轮交替对比，Ash-Droid 每步决策中位 78 ms、占 3.3 GB 显存，原版 π0.5 为 131 ms、7.6 GB，但这是桌面卡上的 PyTorch bf16 数字，板载延迟取自更早的基准。

**Tags**: `#robotics`, `#edge-inference`, `#sim-to-real`, `#embodied-ai`

---

<a id="item-agent-engineer-7"></a>
### [AV-DuplexBench: full-duplex AV eval](https://huggingface.co/papers/2612.11004) ⭐️ 5.5/10

AV-DuplexBench is a newly posted Hugging Face Daily Papers entry \(33 upvotes\) proposing a unified benchmark for full-duplex audio-visual dialogue. It organizes interactions along three orthogonal dimensions — assistant state \(speaking vs. silent\), cue modality \(audio vs. visual\), and expected behavior \(change vs. preserve\) — forming a 2x2x2 taxonomy of eight combinations. The available text is abstract-only: no task counts, baselines, datasets, or code links appear, so nothing is reproducible yet. The stated motivation is that existing benchmarks capture only partial interaction dynamics and lack a unified evaluation of both behavioral change and preservation across states and cue modalities.

rss · Hugging Face Daily Papers · Dec 16, 00:00

**「为什么重要」** Behavior preservation is usually left out of evaluation: most suites score whether an assistant reacts, not whether it correctly stays quiet or keeps speaking. A taxonomy that splits state, cue modality, and change vs. preserve is a usable frame for enumerating those cases. Whether the benchmark actually delivers on that framing is unverified — no results are in the listing.

**「可关注」** 可关注：The 2x2x2 axes map onto concrete harness checks — an assistant mid-speech that receives a visual cue and should not break its current turn is a distinct test case from one that should interrupt itself. Treat this as an eval design to read rather than a score to report until data and code appear.

**Tags**: `#eval`, `#multimodal`, `#full-duplex`, `#benchmark`, `#voice-agent`

---

<a id="item-agent-engineer-8"></a>
### [Sage Evolve 自进化框架：动态黑盒评测](https://huggingface.co/papers/2612.24800) ⭐️ 5.5/10

Hugging Face Daily Papers 收录了一篇仅摘要可见的预印本（26 个 upvotes），提出 Sage Evolve 1.0，一个双环架构的自进化后训练框架，把模型优化与动态能力观察配对。评测组件 Sage Atlas 独立于训练反馈演化，从固定测试转向动态题库、从单一 benchmark 转向能力矩阵，并从白盒暴露改为黑盒隔离；辅以因果一致性检查、固定锚点和版本化条目，以抑制泄漏与 rubric gaming。摘要声称其为开源框架，但抓取不到代码仓库、数据、基线或任何量化结果，文本也在此处截断，论文 ID 2612.24800 无法核实为真实投稿。

rss · Hugging Face Daily Papers · Dec 16, 00:00

**「为什么重要」** 静态且公开的 benchmark 快速饱和，容易被过拟合或针对评分规则刷分，这是评测 harness 的真实痛点；该设计把评测器与训练信号隔离开并动态刷新题目，针对的正是这一点。不过目前只有概念与摘要，尚未证实它能带来更好的评测或训练效果。

**「可关注」** 可关注：动态题库、黑盒隔离加固定锚点的组合，是防止评测泄漏与刷分的具体做法；在缺少可核对结果的情况下，它先是一份设计参考，而非可直接采用的方案。

**Tags**: `#eval`, `#observability`, `#orchestration`, `#post-training`, `#self-evolving`

---

<a id="item-agent-engineer-9"></a>
### [Delta-Softmax Attention claims 0.0 B/tok long-context memory](https://huggingface.co/papers/2612.20844) ⭐️ 5.5/10

Hugging Face Daily Papers listed &quot;Delta-Softmax Attention: Unbounded Recall with Key-Selective Erasure and Constant-Memory Scaling&quot; on 2026-12-16, 8 upvotes. The abstract claims full attention gains key-selective erasure via a thresholded cosine kernel, erasure capacity that grows exponentially with dimension, zero decay for co-aged persistent facts, and page-aligned kernels plus Survival-Time RoPE that convert soft training-time decay into physical page removal at inference. On that basis it claims &quot;0.0 B/tok&quot; 3:1 hybrids and a doubled asymptotic log-slope of test-time compute scaling. No code, benchmark tables, or independent replication accompany the listing, so the claims stay unverified.

rss · Hugging Face Daily Papers · Dec 16, 00:00

**「Why it matters」** Append-only attention grows memory linearly and fixed-size recurrences hit a rank ceiling; the abstract positions the method against both. Nothing in the listing yet shows the inference-time erasure behaves as described outside the authors&\#x27; setup.

**「What to watch」** Worth checking: the 0.0 B/tok 3:1 hybrid figure against its baseline — the abstract states the gain but publishes no numbers to reproduce.

**Tags**: `#memory`, `#long-context`, `#eval`, `#attention`

---

<a id="item-agent-engineer-10"></a>
### [Fowler 记印度闭门会：agent 落地 ROI](https://martinfowler.com/fragments/2026-12-15.html) ⭐️ 5.5/10

Martin Fowler 发布了 Thoughtworks Future of Software Development 闭门研讨会笔记；会议上周在印度 Rishikesh 举行，按 Chatham House 规则不署具体发言人。他列出的 ROI 案例偏向非结构化数据：从多年 PDF 报告中抽取信息（如 Bayer 做临床前试验资料整理），常见做法是尽量用 computational 技术完成抽取，再把 inferential 工具叠在上面。真正由 agent 承担重要任务的案例较少，其中一例是跨多个 Web 环境调研并配置营销活动。另两条记录：guardrail 会把单轮问答从约 1 秒拉到约 10 秒，一次用户查询可能触发十几次以上 guardrail 调用；LLM 助力的攻击给防守安全团队造成巨大压力，有几位受邀者因此无法到场。Fowler 说明自己只参加了少数几场开放空间会议。

rss · Martin Fowler · Dec 15, 14:29

**「为什么重要」** 做 coding agent / harness 的团队在讨论企业采用时，需要分清已经出现的价值落在哪一层：材料里可核对的收益集中在数据抽取这类可控步骤，agent 独立执行关键业务任务的案例仍然稀少。这些笔记是限定场次、不署名的零散观察，不是可复现的评测数据。

**「可关注」** 可关注：材料反复指向同一个切分——确定性计算先做，推理层叠在上面；同时提到 agent 自行取数时缺少数据来源说明，data contracts 有被使用，但隐含预期仍难以覆盖。

**Tags**: `#coding-agent`, `#agentic-engineering`, `#enterprise-adoption`, `#roi`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [GPT-6 Cyber 评估 NGINX HTTP/2 漏洞](https://openai.com/index/dynamic-weird-machine-programming) ⭐️ 8.3/10

OpenAI 发布博客，介绍用 GPT-6 Cyber 结合 dynamic weird machine programming 评估一处 NGINX HTTP/2 漏洞。文章称，部分缺陷的可利用性可能比此前认为的更稳定。现有材料只有一段摘要，没有技术细节、基准数据或独立验证。

rss · OpenAI Blog · Dec 15, 18:00

**「为什么重要」** 若该方法成立，模型辅助的可利用性分析可能改变网络栈漏洞的定级流程。目前缺少复现步骤与第三方确认，这一影响仍属未验证的推论。

**「可关注」** 可关注：OpenAI 是否补发该方法的技术细节、NGINX HTTP/2 漏洞的复现条件，以及外部对其可利用性结论的独立测试。

**Tags**: `#model`, `#lab`, `#eval`, `#security`

---

<a id="item-ai-daily-2"></a>
### [Copilot Fusion 省能 41%](https://blog.github.com/ai-and-ml/github-copilot/how-github-copilot-fusion-can-save-energy-on-coding-agent-tasks/) ⭐️ 6.8/10

GitHub and Microsoft&\#x27;s AI for Good Lab published an analysis estimating that Copilot Fusion Max uses 41% less energy per attempt than the runner-up on Terminal-Bench 4.1, while costing 58% less. Across 66 tasks run five times each, for 330 attempts, Fusion Max succeeded on 235 attempts \(71.2%\) at an average of $6.02 and an estimated 471 Wh per attempt, versus 217 attempts \(65.8%\), $14.30 and 800 Wh for Claude Code with Opus 5.5 Max. Those figures are modeled from token usage rather than measured directly from telemetry; the post also says Fusion Max used 56% fewer tokens per attempt while generating 3% fewer output tokens.

rss · GitHub Blog · Dec 15, 16:00

**「为什么重要」** The analysis offers a vendor-reported data point that multi-model orchestration, including review calls, can lower cost and modeled energy while improving task resolution, rather than relying only on a cheaper single model.

**「可关注」** 可关注：Count every model call in a cascade, including the review step, and compare cost and estimated energy per attempt rather than per single-model call.

**Tags**: `#product`, `#eval`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [CHILLGuard：1.7B 中文护栏对练击败 27B](https://mp.weixin.qq.com/s?__biz=MzIwMTc4ODE0Mw==&amp;mid=2247724584&amp;idx=2&amp;sn=d95e7df714087792eecb8371d2dc914f) ⭐️ 5.0/10

PaperWeekly 报道了清华大学与哈尔滨工业大学（深圳）合作的 CHILLGuard，一个面向中文的细粒度内容安全护栏，该工作已被 Findings of EMNLP 2026 接收。论文称，它通过生成器和分类器协同训练（自博弈），在自建的 CHILLGuardTest 上让 1.7B 版本超过全部对比基线，8B 版本 F1 达 89.77，相对 Qwen3Guard-8B-Strict 提升 15.92%。方法包含对齐国标的 5 大类、31 小类风险体系，405,007 条训练样本与 51,745 条评测样本，以及为偏好优化设计的模型感知 MDPO。文中称代码、模型和数据均已开源，但没有给出可核验的官方链接。

rss · PaperWeekly · Dec 15, 13:48

**「Why it matters」** 中文违规表达常藏在谐音、拼音、emoji 和反讽里，直接翻译英文护栏语境并不成立。小参数护栏若能接近大模型效果，对做 agent 的人意味着更低的审核延迟与部署成本。

**「What to watch」** 值得关注：上述数字来自作者自建的 CHILLGuardTest，是论文作者的自家评测集，只有等外部复现或独立基准验证后才好与其他护栏横向比较。

**Tags**: `#model`, `#eval`, `#safety`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Gemini Mac 应用免费开放电脑操作](https://gemini.google/release-notes/) ⭐️ 5.0/10

Gemini 的 Mac 应用据称免费提供 computer use 能力，来源指向 Gemini 官方 release notes 页面。该条目只给出链接，未说明哪些订阅方案可用、调用额度多少、覆盖哪些地区，也没有截止时间。原始 Hacker News 帖为 1 分、0 评论，没有补充细节。

rss · HN Free API / Credits · Dec 15, 21:07

**「为什么重要」** 桌面端的 computer use 通常挂在付费方案或单独的 API 配额后面；若确实免费，试用桌面级智能体控制就不必先买一份订阅。本条只能确认“免费”这一点，无法确认额度和方案范围。

**「可关注」** 可关注：材料里没有任何额度、方案或地区信息，把这类能力接进工作流前，先在应用内确认它属于哪一档、有没有调用上限；不要按 API 配额的口径来估算。

**Tags**: `#free-tier`, `#limited-free`, `#gemini`, `#mac`

---
{% endraw %}
