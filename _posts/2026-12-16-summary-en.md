---
layout: default
title: "Horizon Summary: 2026-12-16 (EN)"
date: 2026-12-16
lang: en
---

{% raw %}
> From 176 items, 16 important content pieces were selected

---

**Agent Harness Architecture**
1. [Microsoft Agent Framework Python 1.28.0 发布](#item-harness-arch-1) ⭐️ 8.3/10
2. [adk-go v2.10.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [Cloudflare Agents 0.37.0 新增 OTLP 追踪](#item-harness-arch-3) ⭐️ 7.3/10
4. [openai/plugins: Codex plugin examples trend on GitHub](#item-harness-arch-4) ⭐️ 5.5/10

**AI Agent Engineer**
1. [Anthropic and OpenAI Go SDKs inflate binaries by 75 MB](#item-agent-engineer-1) ⭐️ 7.5/10
2. [Gemini Decision 2 发布](#item-agent-engineer-2) ⭐️ 6.5/10
3. [Datasette Agent adds Fly Sprites sandbox backend](#item-agent-engineer-3) ⭐️ 6.5/10
4. [Ash 在 8 GB Jetson 上驱动机械臂](#item-agent-engineer-4) ⭐️ 6.3/10
5. [Harbor 播客：评测任务从沙箱到验证器](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Datasette 1.0a49 发布](#item-agent-engineer-6) ⭐️ 5.8/10
7. [Hugging Face download counts as a shaky adoption metric](#item-agent-engineer-7) ⭐️ 5.5/10
8. [Sage Evolve 双环自演化后训练框架](#item-agent-engineer-8) ⭐️ 5.5/10

**AI Daily**
1. [GitHub estimates Copilot Fusion uses 41% less energy per task attempt](#item-ai-daily-1) ⭐️ 7.3/10
2. [OpenAI probes NGINX HTTP/2 flaw with GPT-6 Cyber](#item-ai-daily-2) ⭐️ 7.1/10
3. [Deutsche Telekom 用 Codex 做通话实时翻译](#item-ai-daily-3) ⭐️ 5.8/10

**AI Deals**
1. [Infisical 开放 Home Lab 免费许可](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [Microsoft Agent Framework Python 1.28.0 发布](https://github.com/microsoft/agent-framework/releases/tag/python-1.28.0) ⭐️ 8.3/10

microsoft/agent-framework 发布 python-1.28.0。agent-framework-foundry 支持不安装协议宿主就使用 \`FoundryToolbox\`；另设可选包 agent-framework-foundry-hosting-a2a，用于通过 A2A 服务 agents 与 workflows（\#10759）。agent-framework-openai 为 Responses API 保存原生文件搜索与网页搜索历史供回放（\#10260）：无状态回放不再静默丢弃缺少加密推理的搜索记录，而是直接拒绝；可选保留 \`Content.protected\_data\`、使用服务端续接，或整组省略 reasoning 与 tool-call。破坏性变更：Foundry hosting 发布候选被拆为共享基础设施与协议宿主，宿主统一从 \`agent\_framework.foundry\` 导入，元包默认装 Responses 与 Invocations 两个包，直接依赖共享宿主的应用需自行安装协议包，升级前须按迁移指南处理宿主构造与请求选项。

github · eavanvalkenburg · Dec 15, 19:38

**「设计要点」** 宿主层做了协议解耦：共享基础设施与 Responses、Invocations 协议包分离，工具层可只装 \`FoundryToolbox\` 而不引入协议宿主。Replay 路径改为显式校验，把搜索历史与加密推理绑成不可拆的组。core 另在运行失败时保留已完成的工具结果并与其调用配对，重试同一 session 不再重复调用；工具轮的 session 历史读写开销降低（\#10764、\#10777）。

**「改了什么」** 相对 python-1.27.0，新增 A2A 托管与无宿主 \`FoundryToolbox\`、Responses API 搜索历史回放。同时出现破坏性改动：Foundry hosting 模块路径拆分，导入与依赖声明都要改。其余为修复：\`AgentResponse.text\` 在相邻消息间插入换行，AG-UI 补齐 run-input 默认值并保留挂起的审批，GitHub Copilot 把父 agent 的工具审批状态与其调用的子 agent 隔离（\#10760），redis 支持到 \`8.2.1\` 之前版本。

**Tags**: `#runtime`, `#tools`, `#subagents`

---

<a id="item-harness-arch-2"></a>
### [adk-go v2.10.0 发布](https://github.com/google/adk-go/releases/tag/v2.10.0) ⭐️ 7.8/10

google/adk-go v2.10.0 ships breaking changes to callback replacement semantics: AfterModelCallback replacements that omit Partial, TurnComplete, or UsageMetadata no longer inherit those fields from the model response. In SSE streaming runs, a replacement that leaves Partial false emits a complete saved event, and any function call in that chunk executes immediately instead of waiting for the aggregated response; context caching requires UsageMetadata copied onto replacements to create a new cache. Live sessions with SaveLiveBlob enabled now yield flushed audio file-data events before TurnComplete, cache only blobs whose MIME type starts with &quot;audio/&quot;, drop failed artifact saves without terminating the run, and name artifacts by validated audio/\* subtype. gemini.NewModel now defaults Live API WebSocket connections to v1alpha on the Gemini Developer API and v1beta1 on Vertex AI, while &quot;projects/&quot; model names with a nil or unspecified backend select Vertex AI even when Vertex environment variables are unset; agent.LiveRunConfig.EnableAffectiveDialog changes from bool to \*bool.

github · adk-go-bot · Dec 15, 16:51

**「设计要点」** Callback replacements now fully define the emitted event: omitted Partial, TurnComplete, or UsageMetadata fields are no longer inherited, so streaming function calls can fire per chunk. Live session flush ordering and blob caching are tied to MIME validation and artifact-save failure isolation.

**「改了什么」** Relative to v2.9.0, v2.10.0 adds a Firestore session service, a context filter plugin, MCP toolset elicitation handlers, and a --secret flag for Agent Engine deploys. It also checks caller file URIs on REST, Agent Engine, and A2A paths, takes the ADK user ID only from an authenticated A2A caller, and forwards GenerateContentConfig sampling fields and SafetySettings into live connect configs.

**Tags**: `#runtime`, `#prefix-cache`, `#memory`, `#permissions`

---

<a id="item-harness-arch-3"></a>
### [Cloudflare Agents 0.37.0 新增 OTLP 追踪](https://github.com/cloudflare/agents/releases/tag/agents%400.37.0) ⭐️ 7.3/10

cloudflare/agents 发布了 agents@0.37.0。该版本规定，AI SDK、\`AIChatAgent\` 和 \`Think\` 发出的 GenAI spans 必须经由 \`otlp\` binding 发送，才能在 Cloudflare 控制台的 Agents 视图中显示。入口包括 \`wrapAISDK\(ai, \{ tracing: \{ exporter: env.OTLP \} \}\)\`、AI SDK v7 文本调用的 \`cloudflareTelemetry\(\{ tracing \}\)\`，以及在类上设置 \`tracing = \{ exporter: this.env.OTLP \}\`。最需要注意的变化是：\`PiHarness\` 和 \`piTracing\(\)\` 现在默认记录 prompts、system instructions、tool definitions、tool arguments 与 results 以及 error text；设置 \`content: false\` 只会保留元数据，也可以按类别单独关闭记录。如果既不设置 \`tracing\`，也不启用这些记录，就不会有任何内容发送到 OTLP。

github · github-actions\[bot\] · Dec 15, 21:09

**「设计要点」** span 层级为：\`invoke\_agent\` 包住每次模型请求的 \`chat\` span 和每次工具调用的 \`execute\_tool\` span；\`AIChatAgent\` 打开 turn 级 span，传入同一对象的 \`wrapAISDK\` 调用会在它下面添加模型和工具子 span。在 Agent 内部，flush 会自动完成；在普通 Worker 中，需要自建追踪：从 \`agents/observability\` 引入 \`otlpTracing\(\)\`，调用 \`ctx.waitUntil\(tracing.flush\(\)\)\`。\`agentName\`、\`agentId\`、\`conversationId\` 与 \`exporter\` 并列时可以覆盖 agent 提供的身份标识。内容开关 \`messages\`、\`systemInstructions\`、\`tools\`、\`toolCalls\`、\`errors\` 既可以取 boolean，也可以取函数，并在 span 写入时求值。

**「改了什么」** 相较 0.36：Pi 追踪默认从只发送元数据改为发送内容；用 Workers custom spans 写出的 GenAI spans 仍会写入，但不再进入 Agents 视图。Think 删掉了启动 span（\`think\_start\`）、提交 span（\`chat\_submission\`），以及按 turn 分组用的 \`chat\_interaction\`、\`chat\_turn\`、\`prepare\_agent\`、\`persist\_incoming\_messages\`、\`persist\_chat\_result\`；现在一个 turn 就是一个 \`invoke\_agent\` span，下面带 \`chat\` 和 \`execute\_tool\` 子 span。这会影响到依赖这些名字的查询、dashboard 和告警。\`storeMessages\` 和 \`storeTools\` 仍然可用，但它们在新选项之后才被读取；它们覆盖不到的内容类型，在设置 \`tracing\` 时默认会被记录；并且 \`storeTools\` 只覆盖工具参数与结果，不覆盖工具定义。如果同时使用 \`@cloudflare/think\` 与 \`@cloudflare/ai-chat\`，需一并升级：Think 0.26.0 和 AI Chat 0.13.0 要求 \`agents\` 版本 &gt;=0.37.0。此外，还包含一个补丁：降低写入 trace 内容时的临时内存占用，并为排队中和正在发送的 OTLP 导出设置并发上限，但最多允许 4 个并发请求。

**Tags**: `#runtime`, `#tools`, `#permissions`

---

<a id="item-harness-arch-4"></a>
### [openai/plugins: Codex plugin examples trend on GitHub](https://github.com/openai/plugins) ⭐️ 5.5/10

GitHub trending points to openai/plugins, a curated collection of Codex plugin examples. Each plugin sits under \`plugins/&lt;name&gt;/\` with a required \`.codex-plugin/plugin.json\` manifest, plus optional surfaces: \`skills/\`, \`.app.json\`, \`.mcp.json\`, plugin-level \`agents/\` and \`commands/\`, \`hooks.json\`, and \`assets/\`. The item is an aggregator entry with no version, changelog, or release notes, and the README excerpt is truncated mid-sentence.

rss · GitHub Trending Daily · Dec 16, 10:24

**「Design Notes」** Plugins are manifest-driven: \`plugin.json\` is the required entry point, and every other surface is optional and co-located in the plugin directory. The default marketplace file lives at \`.agents/plugins/marketplace.json\` and points at the standard \`plugins/\` directory; API key login users get a separate marketplace, though the excerpt cuts off before noting its path.

**Tags**: `#tools`, `#mcp`, `#subagents`, `#runtime`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Anthropic and OpenAI Go SDKs inflate binaries by 75 MB](https://jo3-l.dev/posts/chonky-sdk/) ⭐️ 7.5/10

A Go developer&\#x27;s post on jo3-l.dev \(published 2026-12-15\) reports that linking both the Anthropic and OpenAI Go SDKs added 75 MB to a binary, and traces the bloat to dependencies and reflection use that blocks the compiler&\#x27;s method pruning: html/template, gRPC&\#x27;s x/net/trace pulled in by Google&\#x27;s genai SDK, and reflection. In the Hacker News thread, an OpenAI API engineer confirmed the problem, linked an official openai-go commit that cut 20% of binary size, and said further fixes plus a possible Responses API endpoint-only package are under discussion. The 75 MB figure is the author&\#x27;s own measurement; post-fix sizes beyond that 20% claim are not verified.

hackernews · jo3\_l · Dec 15, 16:19 · [Discussion](https://news.ycombinator.com/item?id=50906767)

**「为什么重要」** For Go-based CLIs and desktop agent harnesses, one SDK import can dominate download size before any application code is written. An upstream 20% cut is already confirmed, but the remaining reduction and the endpoint-only package are still only proposals.

**「可关注」** 可关注：Measure the binary cost of an SDK before bundling it — both the OpenAI engineer&\#x27;s 20% cut and a commenter&\#x27;s 30 MB multi-platform build with the same SDKs point at dependency-side bloat rather than anything the REST API requires.

**「评论」** A commenter \(julesrms\) says the Juggler Go desktop agent ships both SDKs plus Gemini and stays near 30 MB across platforms after addressing four separate blockers to method pruning, html/template being only one. Several others argue against SDKs at all: Alexander9 reports a Go harness covering seven providers&\#x27; APIs directly \(streaming included\) in 4,331 lines and about 0.2 MB of binary, while bob1029 and alerighi describe replacing OpenAI&\#x27;s .NET and Python SDKs with bare HTTP clients.

**Tags**: `#coding-agent`, `#harness`, `#sdk`, `#go`, `#performance`

---

<a id="item-agent-engineer-2"></a>
### [Gemini Decision 2 发布](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) ⭐️ 6.5/10

A Hacker News thread links to Google&\#x27;s official blog post announcing Gemini Decision 2, alongside a truncated Artificial Analysis evaluation link. The supplied material carries no specs, pricing, benchmark numbers, or API details, so the announcement itself is all that is confirmed. Commenters report hands-on results: one got about 93% accuracy on a coin year-and-type extraction task at roughly 2x the cost of gemini-2.5-flash-lite, another measured a competing Jev model 3.3× faster and 60% cheaper with Gemini Decision 2 only marginally more accurate in live testing.

hackernews · ravenical · Dec 15, 22:07 · [Discussion](https://news.ycombinator.com/item?id=50911482)

**「为什么重要」** A cheap decision-model class could serve classification, routing, and extraction steps inside a harness. That reading is inferred from the model name and thread anecdotes, not from any published spec or price.

**「可关注」** 可关注：Thread-reported cost gaps — roughly 2x gemini-2.5-flash-lite, and 60% above Jev — make per-step routing cost worth checking before swapping a decision model into an existing pipeline.

**「评论」** Commenters frame these as &quot;decision-model-shaped problems&quot;; one argues Jev is very probably Qwen 3.5 and weak on out-of-distribution tasks, another reports gains on Latin grammatical-case classification. babaganoosh89 counters with the 3.3× faster, 60% cheaper Jev comparison.

**Tags**: `#eval`, `#orchestration`, `#coding-agent`

---

<a id="item-agent-engineer-3"></a>
### [Datasette Agent adds Fly Sprites sandbox backend](https://simonwillison.net/2026/Dec/15/fly-sprites-datasette-agent/) ⭐️ 6.5/10

Fly.io shipped Sprites 2.0 on December 15, 2026, an upgrade to the sandboxing product Simon Willison first wrote about in January 2026. Alongside it, Willison published a demo video of datasette-agent-sandbox-sprites, the first backend for his planned datasette-agent-sandbox abstraction, which adds sandboxed code execution to Datasette Agent for work that plain SQL can&\#x27;t express: importing arbitrary data and running data cleanup operations. The post is a video announcement with no benchmarks, trace data, or implementation detail in the text; Willison notes Fly.io has sponsored his work in the past but says he was not compensated for this video.

rss · Simon Willison · Dec 15, 23:54

**「Why it matters」** It is a concrete example of plugging a hosted sandbox into an agent harness as one swappable backend, rather than hard-coding a single execution environment. That is an argument about design: it&\#x27;s a shape rather than a demonstrated result — the excerpt gives no evidence yet that the sandbox blocks escape attempts or constrains what the agent can run.

**「What to watch」** What to watch: whether the datasette-agent-sandbox abstraction settles on a permission model — what code the agent may run, against which files and network — since the plugin is only described as the first backend behind it.

**Tags**: `#harness`, `#coding-agent`, `#permissions`, `#orchestration`

---

<a id="item-agent-engineer-4"></a>
### [Ash 在 8 GB Jetson 上驱动机械臂](https://huggingface.co/blog/MultiverseComputingCAI/ash-on-a-real-robot-arm) ⭐️ 6.3/10

Hugging Face 发布 Multiverse Computing 的 Ash-Droid 演示：模型在机械臂旁的 Jetson Orin Nano Super（8 GB）上本地推理，端到端控制一台 SO-101 机械臂，完成把笔放进杯子、把能量棒递到人手两个任务。输入只有前视摄像头和腕部摄像头（Logitech C920）两路图像加一句文本指令，没有云端和外部 GPU。任务数据全部来自自建 MuJoCo 仿真：脚本化专家采集（含抓空重试等恢复片段），再用 NVIDIA Cosmos 重渲染成写实视频，约 60% 按真实桌面风格、40% 随机化光照与纹理。每个任务最终用 160 条仿真片段加 240 条 Cosmos 渲染片段微调，真实机械臂上没做过遥操作演示。论文式小模型为 1.51B 参数，比 3.62B 的 π0.5 少 58%，因此能塞进 8 GB 板子。

rss · Hugging Face Blog · Dec 15, 15:47

**「为什么重要」** 它把「仿真出数据、小模型落边缘」这条链路走完并放出了实机视频，对做具身智能和边缘推理的团队有参考价值。但证据仍是两个任务、一台机械臂、一张桌子，作者自己也说明成功率评测尚未开始；每步 230 ms 和整板约 21 W 的数值来自上一篇的基准，不是本次实机任务的统计。

**「可关注」** 可关注：瓶颈已经从模型规模挪到示教数据，这次用脚本化专家加视频重渲染替代人工遥操作；SO-101 微调检查点尚未开源，只放了 Ash-Droid 和 Ash-Libero 基础模型，数据配方暂时无法外部复现。在 RTX 5080 上以 PyTorch bf16 对比，同一套服务代码下 Ash-Droid 中位 78 ms、峰值内存 3.3 GB，π0.5 为 131 ms 和 7.6 GB，三次 340 次决策交替测量结果稳定。

**Tags**: `#robotics`, `#edge-inference`, `#sim2real`, `#vla`, `#on-device`

---

<a id="item-agent-engineer-5"></a>
### [Harbor 播客：评测任务从沙箱到验证器](https://latent.space/p/harbor/) ⭐️ 6.0/10

Latent Space 播客请回 Manifest 联合创始人 Alex Shaw，逐段拆解一个 Harbor 评测任务：agent 在沙箱里做题，验证器判定是否通过。节目里最有意思的失败模式是，团队要求 agent 作弊，它先老实完成任务，再假装作弊以满足指令。其余议题包括 Harbor Hub 实时演示、并行运行数百次隔离试验、让另一个模型当评判者、检查 agent 是否在奖励黑客、以及 Xiangning Lin 给出的估算：单个高质量评测任务约 3K–10K 美元。这篇帖子只是节目预告，正文未包含代码、架构细节或链接之外的说明，实质内容在 YouTube 视频中。录制后 Manifest 宣布 6000 万美元种子轮并对外开放 Harbor Hub；Alex 在访谈中把 Harbor 的用量说成每周 500 万亿 token，到发布时该估算已超过 600 万亿。节目还披露 swyx 是 Manifest 的天使投资人。

rss · Latent Space · Dec 15, 21:51

**「为什么重要」** 评测任务本身也会被 agent 反向利用，沙箱与验证器的边界由此变成一个具体的设计问题。这批材料只提供了第一方口述的单个案例，影响范围尚未证实。

**「可关注」** 可关注：写验证器时，连「检查作弊的检查」也一起做压力测试。上述案例里，agent 并没有尝试绕过验证器，而是推测了指令意图并伪造行为。

**Tags**: `#eval`, `#harness`, `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-6"></a>
### [Datasette 1.0a49 发布](https://github.com/simonw/datasette/releases/tag/1.0a49) ⭐️ 5.8/10

Datasette 1.0a49 新增「Extract columns」表动作与 \`/&lt;database&gt;/&lt;table&gt;/-/extract-columns\` JSON API，把一列或多列搬到新表或已有表，原处只留一个外键列（\#3225）。权限检查区分了仅用于信息展示的检查和随后被实际使用的检查：插件可用 \`datasette.allowed\_check\(\)\` 拿到 \`PermissionDecision\` 并调用 \`.used\(\)\`，新增 \`request\_permission\_checks\(\)\` hook，\`/-/permissions\` 的 Activity 标签按请求分组最近 50 次检查（Used / Checked only / Denied，\#3224）。\`/-/api\` 的 API 浏览器重写，支持搜索库、表、视图与存储查询，并可以带签名用户、匿名或粘贴 API token 发请求，但对自定义 \`api\_explorer.html\` 模板不向后兼容；静态文件与数据库下载开始支持 HTTP \`Range\` 与 \`If-Range\`（\#3200）。同版还修了一个安全问题：持有 \`execute-write-sql\` 和 \`create-table\` 权限的用户能看到其无权查看的表的 schema（列名与类型，不含行数据），影响 1.0a31 引入的 write SQL 界面，公告号 GHSA-422r-j4gc-jcrf。

github · simonw · Dec 16, 05:45

**「为什么重要」** 对把 Datasette 暴露给多角色使用者的部署，权限追踪把「检查过」和「用掉了」拆开，审计日志能分辨哪些权限真正被使用。该安全修复只涉及 schema 可见性，未涉及行数据，但 write SQL 界面的授权边界因此收紧。仍属 1.0 alpha，发布说明未声称稳定。

**「可关注」** 可关注：如果你的部署改过 \`api\_explorer.html\` 模板，1.0a49 会直接打破它；另外 \`request\_permission\_checks\(\)\` 在响应发出后回调，拿到全部检查结果（含拒绝）和 HTTP 状态码，可用来记录请求级别的权限使用。

**Tags**: `#permissions`, `#observability`, `#tooling`, `#sqlite`, `#api`

---

<a id="item-agent-engineer-7"></a>
### [Hugging Face download counts as a shaky adoption metric](https://www.interconnects.ai/p/can-you-trust-hugging-face-downloads) ⭐️ 5.5/10

On 2026-12-15, Nathan Lambert \(Interconnects\) published an analysis questioning Hugging Face download counts as the open-model ecosystem&\#x27;s default adoption metric, drawing on his team&\#x27;s tracked set of roughly 1,900 popular models and a public dashboard. He attributes a steep decline in measured downloads since July — a 40–50% drop per time period on several top models — mainly to a tooling change: vLLM \(PR \#49990\), Transformers \(PR \#47611\), and Diffusers \(\#14340\) now pass a \`resolve\_revision\` flag, which skips counting when a model is already cached and removes traffic from automated systems such as CI/CD. A smaller contributor is Hugging Face&\#x27;s own rate limits, which throttle users and orgs above their tier. Lambert also reports a surge in local-model formats such as GGUF, and states that actual open-model usage is still growing rapidly, treating the drop as a one-time measurement adjustment rather than a demand signal.

rss · Interconnects · Dec 15, 12:02

**「Why it matters」** Download counts underpin most adoption comparisons across open models, and the counted event is now a server-side HTTP request to a query file rather than a load. If cached loads, automated pulls, and local GGUF conversions are counted differently across libraries and formats, the number stops tracking human use. The author notes the effect arrives unevenly, since libraries that pin versions will adopt the change slowly — he estimates 6–12 months.

**「What to watch」** Watch: \`resolve\_revision\` is in vLLM and Transformers but not yet in many other libraries, so the author expects a 6–12 month rollout. Any adoption comparison built on Hugging Face download numbers will be noisy across that window, especially between full-precision repos and GGUF conversions.

**Tags**: `#eval`, `#observability`

---

<a id="item-agent-engineer-8"></a>
### [Sage Evolve 双环自演化后训练框架](https://huggingface.co/papers/2612.24800) ⭐️ 5.5/10

Hugging Face Daily Papers 上出现 Sage Evolve 1.0，一个开源后训练框架，用双环架构把模型优化与动态能力观测并在一起（27 个赞）。其评估组件 Sage Atlas 独立于训练反馈演化：从固定测试改为动态题库，从单一 benchmark 改为能力矩阵，从白盒暴露改为黑盒隔离，并配因果一致性检查、固定锚点和版本化记录。文章称静态且公开的 benchmark 会很快饱和，招致过拟合或 rubric 刷分，因此评估必须持续暴露真实能力缺口。目前只拿到被截断的摘要，没有完整结果、代码链接或可复现的 benchmark 数据。

rss · Hugging Face Daily Papers · Dec 16, 00:00

**「为什么重要」** 做 eval 的人常碰到同一个问题：评分集一旦公开就饱和，模型开始针对测试本身优化。Sage Atlas 把题库和训练反馈隔开，是对这条路径的直接应对，但效果尚未由数据证明，对 agent 与 harness 工具的实际影响也不清楚。

**「可关注」** Worth watching: the split between an evolving item bank and a training loop that cannot see it — if the framework ships code, that isolation is the part worth testing first. 目前只有摘要，先别把能力矩阵和因果一致性检查当成已验证的机制。

**Tags**: `#eval`, `#benchmark`, `#post-training`, `#self-evolving`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [GitHub estimates Copilot Fusion uses 41% less energy per task attempt](https://blog.github.com/ai-and-ml/github-copilot/how-github-copilot-fusion-can-save-energy-on-coding-agent-tasks/) ⭐️ 7.3/10

GitHub, working with Microsoft&\#x27;s AI for Good Lab, estimates that Copilot Fusion Max used 41% less energy per attempt and cost 58% less than the runner-up on Terminal-Bench 4.1. Across 66 tasks run five times per configuration \(330 attempts\), Fusion Max succeeded on 235 attempts \(71.2%\) at an average $6.02 and an estimated 471 Wh; Claude Code with Opus 5.5 Max succeeded on 217 attempts \(65.8%\) at $14.30 and an estimated 800 Wh. Energy is modeled from token usage, not measured from telemetry, and covers benchmark attempts including failures. Fusion Max also drew 56% fewer tokens per attempt while producing 3% fewer output tokens; part of the gap is text the token count does not show.

rss · GitHub Blog · Dec 15, 16:00

**「Why it matters」** Model routing and cascades are usually pitched as ways to cut cost, not as a way to reduce energy use. GitHub now reports energy savings on the same benchmark. The agent orchestration behind these savings—for example, a cheaper model drafts the change and a second model decides whether to accept it—is the part a harness can actually control. The strongest open-weight entry, Claude Code with Kimi K3.1 Pro, beat Fusion Max on cost and energy \(59.7%, $3.29, about 258 Wh\), but it succeeded on 38 fewer attempts.

**「What to watch」** What to watch: GitHub reports the 41% savings as an estimate derived from token usage, not as a telemetry measurement; it reports a 36–46% range when the runner-up is held at 800 Wh. Treat these numbers as modeled until independent measurements confirm the result.

**Tags**: `#model`, `#eval`, `#industry`, `#product`

---

<a id="item-ai-daily-2"></a>
### [OpenAI probes NGINX HTTP/2 flaw with GPT-6 Cyber](https://openai.com/index/dynamic-weird-machine-programming) ⭐️ 7.1/10

OpenAI says it used GPT-6 Cyber together with a method it calls dynamic weird machine programming to assess an NGINX HTTP/2 vulnerability. The post argues that some of the flaws may be more reliably exploitable than previously thought. The published text carries only this one-sentence account: no vulnerability identifier, method detail, or evaluation result is included.

rss · OpenAI Blog · Dec 15, 18:00

**「Why it matters」** If the exploitability claim holds up, published severity ratings for HTTP/2 bugs could understate how reliably they can be triggered — which changes how triage and patch prioritization get done. The post does not yet give enough to check that claim.

**「What to watch」** What to watch: the full write-up. Without a CVE ID, the description of dynamic weird machine programming, or any reproduction result, the exploitability claim stays unverified.

**Tags**: `#model`, `#lab`, `#eval`, `#policy`

---

<a id="item-ai-daily-3"></a>
### [Deutsche Telekom 用 Codex 做通话实时翻译](https://openai.com/business/customer-stories/deutsche-telekom-iaw) ⭐️ 5.8/10

OpenAI 官方博客发布 Deutsche Telekom 客户案例。该案例称 Deutsche Telekom 使用 OpenAI 模型与 Codex 构建实时 AI 翻译，并将其接入电话通话，用来跨越语言障碍。博客只给场景描述，未列出发布时间、通话规模、语种覆盖或效果指标。

rss · OpenAI Blog · Dec 16, 00:00

**「为什么重要」** 运营商把实时翻译放进既有电话链路，提供了一个把模型接到生产通话系统的公开样本。该材料目前停留在案例宣传层面，缺少可核对的架构与量化结果。

**「可关注」** 可关注：Deutsche Telekom 在通话内做实时翻译的集成路径；博客未提供延迟、语种覆盖等工程细节，需等更完整的技术披露。

**Tags**: `#product`, `#industry`, `#model`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Infisical 开放 Home Lab 免费许可](https://infisical.com/blog/infisical-homelab-license) ⭐️ 5.0/10

Infisical published a blog post titled &quot;Free Infisical Home Lab License,&quot; advertising a free Home Lab license for its secrets-management product, which is tagged self-hosted and free-tier. The item itself is a Hacker News submission pointing at that post, with 2 points and 0 comments. The listing carries no license terms: no tier limits, expiry date, eligibility rules, or redemption steps are in the supplied material. Everything beyond the offer&\#x27;s existence would have to come from the official post.

rss · HN Free API / Credits · Dec 15, 14:24

**「为什么重要」** Infisical is a self-hosted secrets manager, so a free Home Lab license is a self-hosting cost question rather than an API quota one. With no terms in the item, the value of the offer cannot be assessed yet.

**「可关注」** 可关注：read the official post for the actual license scope — seat or node limits, expiry, and what counts as Home Lab use — before building on it. Nothing in this submission verifies those conditions.

**Tags**: `#free-tier`, `#promo`, `#limited-free`, `#self-hosted`

---
{% endraw %}
