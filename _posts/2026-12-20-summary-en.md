---
layout: default
title: "Horizon Summary: 2026-12-20 (EN)"
date: 2026-12-20
lang: en
---

{% raw %}
> From 137 items, 7 important content pieces were selected

---

**Agent Harness Architecture**
1. [MCP Python SDK v2.4.0](#item-harness-arch-1) ⭐️ 8.8/10
2. [Pydantic AI v2.83.0 released](#item-harness-arch-2) ⭐️ 6.8/10

**AI Agent Engineer**
1. [ARC-AGI-3D：3D 抽象目标执行基准](#item-agent-engineer-1) ⭐️ 7.0/10
2. [AutoCV-Bench 测 46 项视觉工程任务](#item-agent-engineer-2) ⭐️ 6.5/10
3. [GPT-Live-1.2 双工扩到视频](#item-agent-engineer-3) ⭐️ 6.0/10
4. [FEAL：自主实验室代理测评基准](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Recurva: nested loops for recursive self-improvement](#item-agent-engineer-5) ⭐️ 5.5/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [MCP Python SDK v2.4.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0) ⭐️ 8.8/10

The \`mcp\` Python SDK ships v2.4.0 with a built-in client OAuth layer in \`mcp.client.oauth\`: \`BrowserAuth\`, \`OAuthApp\`, \`ClientCredentialsAuth\`, and \`BearerAuth\` passed via \`auth=\` on \`Client\`, plus token storage \(\`FileOAuthStore\` or a custom \`OAuthStore\`\), browser login, token refresh, and scope step-up. The release also adds a provisional Agent Skills extension \(SEP-2640\) served through \`mcp\[skills\]\` and \`Skills\`, consumed by \`SkillsClientExtension\` with file-size and SHA-256 verification, and provisional public extension points \(SEP-3371\) for custom JSON-RPC methods, middleware, and lifespan hooks. Middleware becomes public on both ends: \`middleware=\[...\]\` on \`Client\` and typed \`MethodMiddleware\` / \`OutgoingMiddleware\` subclasses such as \`on\_call\_tool\` and \`on\_list\_tools\` on the server. Python 3.15 is supported and Python 3.10 is dropped; \`OAuthClientProvider\` in \`mcp.client.auth\` is deprecated, and Windows and macOS users need \`truststore&gt;=0.10.5\`.

github · maxisbey · Dec 18, 23:33

**「Design points」** Extensions declare required extensions and capabilities, and mount onto a low-level \`Server\` with \`apply\_extensions\(\)\`, so protocol additions no longer require forking the SDK. Transport failures now surface as dedicated \`MCPError\` subclasses — \`RequestTimeoutError\`, \`ConnectionClosedError\`, \`SessionNotFoundError\` — and \`Client\(keep\_open\_on\_network\_error=True\)\` raises \`ConnectionClosedError\` on a failed request instead of tearing down a Streamable HTTP client, letting callers retry.

**「What changed」** Relative to the prior line, Python 3.10 support is removed and \`OAuthClientProvider\` is marked deprecated in favor of the new client OAuth entry points. \`Client\` gains \`middleware=\[...\]\`, \`elicitation\_capabilities=\`, \`validate\_tool\_results=False\`, and \`keep\_open\_on\_network\_error=\`; the server gains typed per-method middleware and \`apply\_extensions\(\)\`. Host and Origin validation is stricter: wildcard \`:\*\` entries require a numeric port, allowlist matching ignores case, and duplicate \`Host\` \(421\) or \`Origin\` \(403\) headers are rejected. The upstream notes are truncated mid-sentence in the stdio/HTTP tool-handling section, so that part of the changelog is incomplete here.

**Tags**: `#mcp`, `#permissions`, `#tools`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [Pydantic AI v2.83.0 released](https://github.com/pydantic/pydantic-ai/releases/tag/v2.83.0) ⭐️ 6.8/10

Pydantic AI shipped v2.83.0, a large incremental release spread across the agent runtime, prompt handling, model interop, and permissions. Notable items: \`InstructionPart\(on\_change=&\#x27;append&\#x27;\)\` lets a \`ManagedPrompt\` append changes instead of rewriting its prefix; \`CodeMode\` now warns when \`max\_duration\_seconds\` is ignored under a durable engine that replays orchestrator code; mid-conversation system prompts go to Gemini 4 as \`system\_input\` steps on \`GoogleInteractionsModel\`. Pax \`auto\` permissions can ask the run&\#x27;s model about calls the rules leave undecided via harness \`Permissions\(review=...\)\`, and \`ClaudeAgentModel\` runs Pydantic AI agents through Claude Code. Also added: \`Workspace.read\_file\` returning \`BinaryContent\`, \`Transcriber\` / \`TranscriptionModel\` for batch speech-to-text, \`Agent37Sandbox\` for persistent Harness workspaces, \`CapabilityState\` for typed per-run state, and \`gemini-decision-2\` plus \`gemini-helium\` support. Decision spans for guardrails, \`Permissions\`, \`PlanMode\`, \`ToolOutputLimits\`, \`Memory\`, \`Skills\` and others are now recorded through shared telemetry helpers and \`ctx.instrumentation\`. The release notes are truncated before the bug-fix list ends, and no breaking-change section is visible.

github · dsfaccini · Dec 19, 13:25

**「设计要点」** Several changes push toward a capability-centric runtime: \`on\_activate\` / \`on\_deactivate\` hooks fire for capabilities loaded mid-run, plugins enabled mid-conversation load as deferred capability groups so instructions append rather than rewrite the prompt prefix, and \`AbstractAgent.effective\_root\_capability\` exposes the capability tree an \`override\(\)\` puts in force. Tooling below operator authority is gated behind one tool per toolset with the catalog passed as data, MCP servers at \`&\#x27;none&\#x27;\` authority get one bridge tool per server, and durable tasks can now wait on \`AskUser\` and \`HandleDeferredToolCalls\` inside a Hatchet durable task.

**「改了什么」** Mostly additive capability and observability work, not a redesign. \`authority\` on \`AuthorityWorkspace\`, \`LocalWorkspace\` and the harness workspace capabilities now accepts a path-to-level mapping, with \`path\_authority\` deprecated. \`pax sessions compact\` gained handling for pre-v2.58 inline step snapshots and stores long instructions of older step snapshots once.

**Tags**: `#runtime`, `#tools`, `#permissions`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [ARC-AGI-3D：3D 抽象目标执行基准](https://huggingface.co/papers/2612.28817) ⭐️ 7.0/10

Hugging Face Daily Papers 收录 ARC-AGI-3D：一个基于物理模拟的基准，考察 agent 在 3D 环境中通过视觉交互执行抽象目标。它覆盖 12 个场景、五个领域、48 个任务（L1–L4），设计上交叉两条轴：两级指令抽象度和两级机器人控制。每个任务用同一初始状态和判定谓词配对标准提示与抽象提示，共 96 个变体，用来探查规则发现、规划、记忆和突发情况处理。High-Level 轨道提供双视角、离散导航和在能量预算下按位姿交互，试图隔出认知决策；Native 轨道给出统一开放接口，暴露五个模拟机器人的基座、关节、夹爪和传感器控制。所给摘要在 Native 轨道控制描述处被截断，未列出实验结果、对比基线或代码发布，因此该基准的实际区分度尚无法验证；HF 每日论文页显示 82 个赞。

rss · Hugging Face Daily Papers · Dec 19, 23:00

**「为什么重要」** 它把「提示抽象层级」和「控制接口层级」分开设计，且用同一初始状态与同一判定谓词对齐两种提示，便于把抽象理解带来的失败和低层控制带来的失败分开归因。这是基准设计层面的变化；目前没有任何结果能说明这种分离是否真的测得出来。

**「可关注」** 可关注：当你在评估中需要做「同一任务、不同提示粒度」的对照时，可直接参考 ARC-AGI-3D 的控制方式：匹配初始状态和判定谓词，只改变提示抽象度；但这套配对是否有效，仍要等第一批公开数字出来再说。

**Tags**: `#eval`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-2"></a>
### [AutoCV-Bench 测 46 项视觉工程任务](https://huggingface.co/papers/2612.29408) ⭐️ 6.5/10

A Hugging Face daily paper introduces AutoCV-Bench, an agentic eval covering 46 application-level computer vision problems across six domains, each with a human expert reference and a compute budget. Four frontier models were run two ways: as an independent CV agent doing end-to-end development, and as a CV expert guiding a fixed coding agent. The authors report that the models beat the coding-agent baseline and match human references on average, but rankings shift between the two settings. The abstract excerpt is truncated mid-sentence on which model leads, so per-task margins and the full leaderboard are not visible. The paper had 47 upvotes on Hugging Face.

rss · Hugging Face Daily Papers · Dec 19, 23:00

**「Why it matters」** It moves the eval question from direct visual inference to whether a model can build a deployable vision system, and it treats harness role \(independent agent vs. expert advisor\) as a tested variable rather than a fixed setup. That framing matters for anyone measuring coding agents on engineering work with real compute limits.

**「What to watch」** Worth watching: the same model ranks differently depending on whether it drives the loop or advises a fixed coding agent. The truncated excerpt gives no margins, so how large that harness effect is remains open.

**Tags**: `#eval`, `#coding-agent`, `#benchmark`

---

<a id="item-agent-engineer-3"></a>
### [GPT-Live-1.2 双工扩到视频](https://latent.space/p/ainews-gpt-live-1-2/) ⭐️ 6.0/10

12 月 19 日 AINews 汇总实时双工进展：OpenAI GPT-Live-1.2 把 GPT-Live-1 的连续音频架构扩到视频，系统卡称前端看、听、说，并把请求交给后端推理模型，前端无直接工具权限；\`speech\_eagerness\` 控制模型介入频率。API 可接入现有 agent harness，委派可带最多 8 帧采样视频和 15 秒最近音频（后者需开启）；128K 上下文用到 90% 时同会话换声引擎，只留最多 8,192 tokens，视频帧丢失。Google 12 月 2 日发 Gemini 4 Live，称首音频 0.39 秒、比 3.8 Live 快 3 倍以上；12 月 16 日 Gemini Live Duplex 1 在 Artificial Analysis 语音到语音指数拿 90.9 排第一。Artificial Analysis 估算 GPT-Live-1.2（Astra High）每小时输入音频 $7.50，Gemini Live 1 为 $3.59、Gemini 4 Live 为 $4.15、Gemini Live Duplex 1 为 $8.12；Inkling Interaction API 价格未披露，条目称 GPT-Live-1.2 可能是 Skydive 的 API 版，属推测。

rss · Latent Space · Dec 19, 06:17

**「为什么重要」** 连续视频和音频开始进入双工模型，前端负责对话、后端负责工具执行的分工已写进系统卡。对做语音 agent 和 computer-use harness 的人，委派载荷、上下文压缩和按小时计费会直接影响会话设计。

**「可关注」** 可关注：GPT-Live 在 128K 上下文用到 90% 时会换声引擎并丢掉视频帧，长会话的 computer-use 状态最好由外部 harness 保存。

**Tags**: `#computer-use`, `#multimodal`, `#api`, `#coding-agent`, `#eval`

---

<a id="item-agent-engineer-4"></a>
### [FEAL：自主实验室代理测评基准](https://huggingface.co/papers/2612.25628) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-19 收录论文 FEAL（First Exam for Agentic Laboratories），提出一个面向自主实验室代理的测评基准。据摘要，FEAL 考察通用科学能力与安全能力，而不考察对某个仪器接口的熟练度，具体测三件事：代理是否会挑有信息量的测量、能否识别失败的测量、能否维护有证据支撑的实验状态。摘要里的例子是：代理可能对着空白的显微镜图像报出「零个细胞」，而不检查染色是否成功。当前可得的正文只有截断的摘要，没有任务清单、基线、结果或代码链接；HF 页面显示 51 个赞，这只是互动数据。

rss · Hugging Face Daily Papers · Dec 19, 23:00

**「为什么重要」** 「识别失败测量」与「维护证据支撑的实验状态」是评测设计里少见的打分维度，与 coding agent 的 harness 设计有相通之处。领域落在湿实验室自动化，与编码代理工具链只是邻近，能否迁移还没有验证。

**「可关注」** 可关注：把「代理是否发现自己的工具调用失败、并检查到输入异常」写成可评分的评测项，这种做法早于 FEAL 已有讨论，但 FEAL 给出了具体表述；由于摘要未给任务与基线，暂无法判断该基准能否区分不同代理。

**Tags**: `#eval`, `#safety`, `#agent-benchmarks`, `#scientific-agents`

---

<a id="item-agent-engineer-5"></a>
### [Recurva: nested loops for recursive self-improvement](https://huggingface.co/papers/2612.29132) ⭐️ 5.5/10

Hugging Face Daily Papers listed Recurva on 2026-12-19 \(49 upvotes\). The paper proposes infrastructure for designing, executing, debugging, and auditing recursive self-improvement \(RSI\) algorithms, built around an algorithm-independent nested-loops protocol: each layer holds a self-contained self-improvement loop, while an outer layer optimizes the improvement mechanism beneath it and evaluates each candidate by running that inner loop. The abstract frames three problems: task gains alone cannot separate a better system from a better improver, gains are hard to attribute when system states, tasks, and budgets vary, and feedback consumed during optimization can mask poor generalization. The supplied abstract excerpt is truncated and contains no benchmark numbers, results, or code link.

rss · Hugging Face Daily Papers · Dec 19, 23:00

**「为什么重要」** Most RSI claims are measured only by end-task scores, which conflates a stronger model with a stronger improvement mechanism. Recurva&\#x27;s contribution is a protocol that makes that distinction explicit and auditable. No empirical evidence is available yet, so any impact on eval or harness practice is still unproven.

**「可关注」** 可关注：把内层任务循环与外层“改进机制”的评估分开，并把状态、任务、预算当作需记录的变量——这与 agent harness 里的实验追踪和可归因性设计直接相关，但目前只能当作一套设计词汇，没有可复现的数字。

**Tags**: `#eval`, `#orchestration`, `#harness`, `#observability`

---
{% endraw %}
