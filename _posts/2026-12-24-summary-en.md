---
layout: default
title: "Horizon Summary: 2026-12-24 (EN)"
date: 2026-12-24
lang: en
---

{% raw %}
> From 215 items, 15 important content pieces were selected

---

**Agent Harness Architecture**
1. [fastmcp-ts 1.21.0 参数校验错误改为 isError](#item-harness-arch-1) ⭐️ 7.8/10
2. [Cloudflare TEPD Disaggregation for Multimodal LLM Serving](#item-harness-arch-2) ⭐️ 7.3/10
3. [opencode-native preview.9 adds musl and Windows ARM64 targets](#item-harness-arch-3) ⭐️ 6.3/10

**AI Agent Engineer**
1. [MiniSkydive：免训练全双工电脑代理](#item-agent-engineer-1) ⭐️ 6.5/10
2. [Datasette Agent 0.8a0 发布](#item-agent-engineer-2) ⭐️ 6.3/10
3. [Moonshot Kimi K3.2 Flash 上线，HN 追问架构](#item-agent-engineer-3) ⭐️ 6.0/10
4. [Sandswap proposes tinyVM pool for agent sandboxes](#item-agent-engineer-4) ⭐️ 6.0/10
5. [WorkX：本地与云端混合路由的桌面 Agent](#item-agent-engineer-5) ⭐️ 6.0/10
6. [BeyondDRC stress-tests analog layout agents](#item-agent-engineer-6) ⭐️ 6.0/10
7. [Datasette Edit 浏览器内编辑 SQLite](#item-agent-engineer-7) ⭐️ 5.5/10
8. [OpenAI 长时运行 agent 实践访谈](#item-agent-engineer-8) ⭐️ 5.5/10

**AI Daily**
1. [Tsinghua, Shengshu release DexWAM](#item-ai-daily-1) ⭐️ 5.0/10

**AI Deals**
1. [A6API 每日可领 1000 万 token](#item-ai-deals-1) ⭐️ 6.0/10
2. [Peeka 送 20 份 macOS 预览 Pro 兑换码](#item-ai-deals-2) ⭐️ 5.0/10
3. [ipaddress.to 免费 IP 评分](#item-ai-deals-3) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [fastmcp-ts 1.21.0 参数校验错误改为 isError](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.21.0) ⭐️ 7.8/10

PrefectHQ/fastmcp 发布 @prefecthq/fastmcp-ts 1.21.0。工具参数不满足 \`input\` schema 时，不再以 JSON-RPC \`-32602\` 错误失败，而是返回 \`isError\` 结果并点名每个出错字段，模型据此补齐参数重试。这是工具错误模型上的行为变更，涉及客户端、服务端中间件、挂载服务与 OpenTelemetry span 四处调用路径；同一版本还带若干 patch 修复。

github · github-actions\[bot\] · Dec 23, 15:17

**「改了什么」** 客户端方面，原来捕获 \`client.callTool\(\)\` 抛出的 \`ProtocolError\` 的代码现在拿到 \`ToolCallError\`，与其他失败工具调用一致；\`client.callToolRaw\(\)\` 直接返回 \`isError: true\` 的结果，不再抛异常。服务端 \`onCallTool\` 中间件拿到的是不带 \`code\` 的普通 \`Error\`，挂载服务由父级 \`next\(\)\` 返回 \`isError\` 结果。OpenTelemetry span 标记为错误，\`error.type\` 为 \`tool\_error\` 并记录校验信息，Valibot 等 schema 库可能把参数值一并写进消息。patch 部分：被拒 bearer token 的 401 现在所有 token verifier 都带 \`error=&quot;invalid\_token&quot;\`；\`OpenAISamplingAdapter\` 保留全部 assistant 文本块及 tool call 旁的文本；\`/server\` 与 \`/client\` 在无 \`&quot;type&quot;: &quot;module&quot;\` 的项目中可加载；\`fastmcp run\` 收到 SIGTERM/SIGINT 会等待服务退出，\`--reload\` 也先等旧进程结束且无超时上限；类型检查不再要求安装 \`@anthropic-ai/sdk\`、\`openai\`、\`@google/genai\`，向 \`OpenAISamplingAdapter\` 传 \`openai\` 4 客户端成为类型错误。

**Tags**: `#mcp`, `#tools`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [Cloudflare TEPD Disaggregation for Multimodal LLM Serving](https://blog.cloudflare.com/tepd-disaggregation/) ⭐️ 7.3/10

Cloudflare Workers AI describes TEPD \(tokenize-encode-prefill-decode\) disaggregation, extending its existing prefill-decode split by moving tokenization and vision encoding into independently scalable services. Tokenization runs entirely on CPUs; four single-GPU encoder replicas serve the whole production deployment. On the DeepSeek-V4.1-Flash-1214 deployment, Cloudflare reports 51.9% lower p95 TTFT and 24.2% more prompt tokens per second. The source content is truncated, so benchmark methodology and full implementation details are not available.

rss · Cloudflare AI · Dec 23, 20:11

**「设计要点」** A custom Rust load balancer orchestrates tokenization, encoding, prefill, and decode. The tokenizer service runs vLLM&\#x27;s \`launch render\` entrypoint, handling chat templating and tokenization without loading model weights or starting an inference engine. Decoupling the stages enables KV-cache-aware routing without session affinity hints and lets cached requests skip redundant image preprocessing and vision encoding. Mooncake shares KV cache across prefill pods, but image processor and vision encoder caches remain local to individual pods.

**Tags**: `#runtime`, `#inference-serving`, `#multimodal`

---

<a id="item-harness-arch-3"></a>
### [opencode-native preview.9 adds musl and Windows ARM64 targets](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.9) ⭐️ 6.3/10

opencode-native, the Rust terminal client for OpenCode, released \`cli-rs-v0.1.0-preview.9\`. The release expands to eight platforms, adding static Linux musl builds for \`x86\_64\` and \`aarch64\` and signed Windows ARM64. It bundles \`opencode 2.6.7\` and remains a preview: the team has interactively tested Linux x64 only, with the full test suite run on Linux and Windows in CI.

github · github-actions\[bot\] · Dec 23, 17:54

**「Design notes」** The client reuses the same OpenCode server and shares sessions, settings and the background server with the existing TUI. Its media viewer gallery loads lazily from the server&\#x27;s \`session\_asset\` index, with \`503\`/\`404\` fallback for older servers; this release also caches script-plugin read snapshots and fixes \`host.sessions\(\)\` returning empty.

**「What changed」** Since \`0.1.0-preview.8\`, the client adds the musl and Windows ARM64 build targets, \`/restart\`, lazy media-viewer backing, plugin and slash-command fixes, and TUI/Mini/ACP parity work including \`/restart\`, page scrolling, direct \`@skill-id\` attachment and ACP slash-command argument preservation. Windows and unified-install groundwork covers rename retries, compile-time \`OPENCODE\_CHANNEL\`, sibling \`opencode-server\` preference with a self-exec guard, in-TUI update notifications and \`upgrade\`/\`uninstall\` delegation.

**Tags**: `#runtime`, `#tools`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [MiniSkydive：免训练全双工电脑代理](https://huggingface.co/papers/2612.35593) ⭐️ 6.5/10

Hugging Face Daily Papers 收录论文《MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction》，提出免训练的全双工电脑操作代理 MiniSkydive。作者指出，现有开源电脑操作代理仍按轮次交互并依赖重量级推理，难以满足实时要求；而 MiniCPM-o 4.5 等新兴全双工多模态模型主要面向语音对话，在桌面任务上表现不足。该代理有三项核心设计，但摘要写到第二项即截断：第一项把连续音视频感知与动作执行解耦，使代理能在用户说话时主动行动并即时响应打断；第二项在共享上下文上统一快速执行（System 1）与慢速推理（System 2）。截断后的摘要未给出基准结果、实现链接或复现细节，HF 页面显示 87 个赞。

rss · Hugging Face Daily Papers · Dec 24, 02:59

**「为什么重要」** 实时、可被打断的电脑操作是开源代理尚未覆盖的能力，现有方案多为轮次式。MiniSkydive 的感知与执行解耦、System 1 与 System 2 共用上下文两项设计，直接指向这一缺口；但是否达标仍取决于未公开的评测。

**「可关注」** 可关注：把连续音视频感知从动作执行中拆出，并让快慢两层共享同一上下文，是让电脑操作代理具备实时打断能力的可行方向；摘要截断且没有基准，暂无法判断实时性是否真正达成。

**Tags**: `#computer-use-agents`, `#orchestration`, `#real-time-interaction`, `#multimodal`

---

<a id="item-agent-engineer-2"></a>
### [Datasette Agent 0.8a0 发布](https://github.com/datasette/datasette-agent/releases/tag/0.8a0) ⭐️ 6.3/10

simonw released datasette-agent 0.8a0, an alpha, on 2026-12-23. \`datasette agent chat\` now accepts \`--internal path/to/internal.db\` to keep a record of conversations; that file can be the same one used by a running Datasette server, and conversations are then listed at \`/-/agent\` for the actor that started them \(\#64\). The conversation list now shows the model used by each conversation. Background agents are now only offered tools their actor has permission to use; previously they were offered every registered tool, ignoring \`required\_permission\`. Two UI fixes are included: chat titles no longer wrap one letter per line on narrow screens, with long model names truncated instead, and the panel no longer sticks on &quot;Loading...&quot; when the browser&\#x27;s back or forward button returns to a chat \(\#62\).

github · simonw · Dec 23, 11:06

**「为什么重要」** The background-agent change closes a gap where a permission check declared on a tool was not applied to agents running without a user in the loop. Persistent history in a shared database file also makes agent conversations visible to Datasette&\#x27;s own actor model.

**「可关注」** 可关注：后台运行的 agent 也要过一遍 actor 权限，\`required\_permission\` 对它们此前不生效；如果 harness 有类似的后台执行路径，值得检查工具过滤是否走同一处判断。

**Tags**: `#permissions`, `#memory`, `#observability`

---

<a id="item-agent-engineer-3"></a>
### [Moonshot Kimi K3.2 Flash 上线，HN 追问架构](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) ⭐️ 6.0/10

Hacker News 上一条帖子把 Moonshot 的 Kimi K3.2 Flash 指向官方快速上手文档（platform.kimi.ai）和 kimi.ai 发布博客；本材料没有该版本的规格、参数或基准数据，只有讨论串。评论者追问模型规模与架构（MoE、激活参数量、是否用 engram），@kristianp 还问发布博客提到的 browser-use 用的是哪套工具，并把博客里写的 “over-exploring”“scope overreach” 当作限制条件。@andai 指出前一天已有一个大讨论帖（item?id=51000756）。

hackernews · ma2kx · Dec 23, 06:27 · [Discussion](https://news.ycombinator.com/item?id=51019176)

**「为什么重要」** 这条只提供一个入口：Moonshot 的新模型被放进 coding-agent 的候选池，但目前没有一手技术细节可核对。要判断能否替换现有模型，得读官方文档与发布博客，而不是看这串评论。

**「可关注」** 可关注：讨论中提到 K3.2 Flash 的限制里有 “over-exploring” 和 “scope overreach”，这两项如果出自官方博客，就是任务范围控制上的已知弱点，适合纳入 harness 层面的验证项。

**「评论」** @codedokode 举出 Kimi 3.1 Pro 反汇编并热补丁一个简单闭源 key-value C 服务的基准记录作为能力证据，同时承认模型可能事先见过源码。@minraws 认为中国实验室受算力拖累出现放缓，寄望于新芯片与更高带宽的 HBM，并担心后续模型转闭源或许可受限。

**Tags**: `#coding-agent`, `#eval`, `#harness`, `#memory`

---

<a id="item-agent-engineer-4"></a>
### [Sandswap proposes tinyVM pool for agent sandboxes](https://huggingface.co/papers/2612.29884) ⭐️ 6.0/10

Hugging Face Daily Papers lists Sandswap \(December 24, 2026\), a compute-disk decoupled tinyVM pooling architecture for millisecond-scale agent sandboxes. The paper uses a Claude Code trace—54.31 s of LLM calls, 0.30 s of exclusive tool execution, and 1.1–1.3 ms for Python file reads or writes—to argue that resuming a full microVM costs more than the work, citing reference resume latencies of about 570 ms on E2B and under 500 ms on Agent Substrate. The supplied content is a truncated abstract with no code, full evaluation, or independent validation, and the HF entry has 1 upvote.

rss · Hugging Face Daily Papers · Dec 24, 00:00

**「Why it matters」** Sandbox resume latency sits between second-scale LLM waits and millisecond tool calls, and the proposed split targets that gap directly. The architecture is the concrete signal here; the claimed reduction is not independently validated in the supplied material.

**「What to watch」** What to watch: separating persistent disk state from stateless, hardware-isolated execution slots. The key engineering question is whether pooling those slots preserves isolation while avoiding a full VM resume; no code or full evaluation is available yet to check that trade-off.

**Tags**: `#harness`, `#orchestration`, `#coding-agent`, `#permissions`

---

<a id="item-agent-engineer-5"></a>
### [WorkX：本地与云端混合路由的桌面 Agent](https://huggingface.co/papers/2612.36899) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 WorkX，一个把端侧与云端推理结合的桌面 Agent。论文摘要称，它在每一轮按推理复杂度和预期工具调用选择模型，并在共享执行历史上为每个模型维护各自的工作上下文，使模型切换时的上下文增量更新可适配不同 token 预算。桌面客户端基于这份共享历史给出工具调用的统一视图。目前可见内容只有摘要，没有基准结果、实现细节、代码链接或可复现评测，97 个 upvotes 属于社区关注度而非技术证据。

rss · Hugging Face Daily Papers · Dec 24, 02:59

**「为什么重要」** 把本地与云端模型的切换做成每轮决策，并保留按模型划分的上下文，直接对应 Agent harness 里的成本控制与上下文管理问题。已确认的只是设计描述，混合路由在真实长程任务上的成本与成功率尚无数据支撑。

**「可关注」** Worth watching: 共享执行历史加按模型分离的工作上下文，是一种不用重放全部对话就能跨模型切换的上下文组织方式，但需要论文后续给出评测才能判断代价。

**Tags**: `#harness`, `#orchestration`, `#memory`, `#cost-efficiency`

---

<a id="item-agent-engineer-6"></a>
### [BeyondDRC stress-tests analog layout agents](https://huggingface.co/papers/2612.35410) ⭐️ 6.0/10

BeyondDRC, a paper listed on Hugging Face Daily Papers \(35 upvotes\), publishes an open benchmark of 30 SkyWater SKY130A analog circuits anchored by 248 hours of full-custom human-expert reference layouts. The claim: layouts that pass DRC, LVS, parasitic extraction and post-layout SPICE still fail or degrade under layout-dependent and reliability effects, and existing benchmarks miss this because they lack open same-verifier human references and grade visible specs, area or geometric heuristics. Scoring uses Stress-Win%, a Pareto win rate over five deterministic first-order physical stress tests, of which via redundancy and electromigration are named. The excerpt stops mid-list, so the remaining tests, the agent results and any comparison to human baselines are not shown.

rss · Hugging Face Daily Papers · Dec 24, 02:59

**「为什么重要」** The evaluation idea is concrete: keep the existing verification pass as a precondition, then rank verified layouts against human references on stress-induced degradation. Its scope stays narrow. The benchmark covers analog IC layout only. The paper&\#x27;s measured effect on agent scores is not visible in the supplied excerpt.

**「可关注」** 可关注：评估 agent 输出时，把「通过验证」当作准入条件，不当作评分终点；再加一组确定性的压力测试，按与参考解的 Pareto 胜率排序。

**Tags**: `#eval`, `#coding-agent`, `#benchmark`, `#analog-ic-layout`

---

<a id="item-agent-engineer-7"></a>
### [Datasette Edit 浏览器内编辑 SQLite](https://simonwillison.net/2026/Dec/23/datasette-edit/) ⭐️ 5.5/10

Datasette Edit 是 Datasette Advent 第 23 天（2026 年 12 月 23 日）发布的工具，地址为 edit.datasette.io，目标是帮助创建、修改和清洗 SQLite 数据库文件。它从 Datasette Lite —— 用 WebAssembly 和 Pyodide 在浏览器里运行 Datasette —— 演化而来，新目标是让编辑工具完全在浏览器内运行，从而支持私有文件操作。AI 能力的探索和清洗是可选项，依赖 Datasette Agent 后端，并使用你现有的 OpenRouter 账号运行。公告没有给出性能数据、定价或明确的能力边界。

rss · Simon Willison · Dec 23, 23:55

**「为什么重要」** 数据准备是 agent 工作流里绕不开的一步；编辑工具放在浏览器内，等于把数据库文件的本地操作与模型调用分开。需要说明的是，公告只说明 AI 功能是可选的、走远程 Datasette Agent 后端，并未提供精度或成本方面的证据。

**「可关注」** 可关注：AI 辅助的部分是可选项，且依赖外部服务，因此涉及敏感 SQLite 文件时，本地编辑与模型调用需要明确分开；公告没有提供模型输出的可靠性数据，实际效果还需要自行验证。

**Tags**: `#tooling`, `#sqlite`, `#wasm`, `#agent`, `#data-cleaning`

---

<a id="item-agent-engineer-8"></a>
### [OpenAI 长时运行 agent 实践访谈](https://latent.space/p/openai-agentic-modes/) ⭐️ 5.5/10

Latent Space 采访 OpenAI EMEA 开发者体验与社区负责人 Vaibhav Srivastav，谈 GPT-6.3 Astra 的 persistent mode、Computer Use 产品 Skydive 和个人 agent dots。访谈说 persistent mode（Codex 内提供，Responses API 也有）把整个任务收进单个 turn，agent 可连续工作数小时、「有时超过一天」，并在此过程中推断任务进度；它替代的 goal mode 被 Srivastav 称“lossy”，因为 turn 之间会丢上下文。他举的主要用例是代码迁移、升级代码库和安全审计，并称自己用它删掉 OpenAI 开发者文档里 2 万到 3 万行代码。文章只是访谈片段，没有官方文档、trace 或 benchmark；Skydive「比 Computer Use 快 10 倍」是产品方说法，访谈还提到它面向付费套餐、仅在 Mac 和 Windows 版 ChatGPT 桌面端提供，英国与欧洲覆盖更有限，底层模型为 2026 年 10 月发布的 GPT-6.1 Terra。

rss · Latent Space · Dec 23, 15:00

**「为什么重要」** 单 turn 的说法若成立，长时运行 agent 的控制点就从逐轮编排转到事先定义“什么是好输出”：Srivastav 承认重构类任务需要更多前期工作，并建议把约束写进 AGENTS.md，同时让 agent 读到 Slack、GitHub、Linear 上的相关讨论。除文档清理删行数和他自述的冷启动省秒例子外，材料未给出 persistent mode 的时长或成功率数据。

**「可关注」** 长时运行的 harness 需要把验收标准前置：把可测量的目标（例如冷启动时间缩短多少）写清，配合 AGENTS.md 约束与讨论上下文，取代过去靠轮次切分和阶段性检查的做法。

**Tags**: `#orchestration`, `#coding-agent`, `#harness`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Tsinghua, Shengshu release DexWAM](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651082444&amp;idx=3&amp;sn=182b3e35393a3ddcdd4e0d89f9a177b4) ⭐️ 5.0/10

Tsinghua University and Shengshu Technology released DexWAM, a dexterous world action model pretrained on more than 50,000 hours of egocentric human manipulation video and adapted to robot tasks with a small number of real-robot demonstrations. The report describes a three-stage training framework and a data pipeline covering filtering, hand-motion retargeting, alignment and hierarchical language annotation. It says model weights and post-training code are public, with links to arXiv, a project page, GitHub and Hugging Face. The WeChat post is truncated before detailed architecture and evaluation; its claim that DexWAM outperforms VLA and WAM baselines appears in a figure caption and has not been independently verified here.

rss · 机器之心 · Dec 23, 04:11

**「Why it matters」** Dexterous manipulation is constrained by data: simulation struggles to reproduce real object properties, while teleoperated demonstrations are costly to scale. DexWAM tests whether egocentric human video can provide a broader pretraining signal, followed by a small real-robot adaptation step.

**「What to watch」** Watch the released post-training code and model weights to see how the team retargets human hand motion to robot joints, aligns video with actions, and what data and compute the three-stage recipe requires.

**Tags**: `#open-source`, `#model`, `#lab`, `#industry`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [A6API 每日可领 1000 万 token](https://www.v2ex.com/t/1266936#reply291) ⭐️ 6.0/10

A6API&\#x27;s founder posted a self-promotion on V2EX for the API marketplace. Registered users can claim 10M tokens daily through the site&\#x27;s Free Tokens section; those who reply with their A6API user ID receive a one-time extra 10M, limited to one per account and processed in batches rather than instantly. The post lists Claude, GPT, Gemini, DeepSeek, and image/video models with OpenAI-compatible access, but gives no deadline or details on which models the free tokens cover, their expiry, or rate limits.

rss · V2EX Hot · Dec 23, 05:42

**「为什么重要」** Developers can test multiple model sellers through one OpenAI-compatible key before paying. The marketplace claims sellers compete on price, speed, and success rate, with automatic routing when a channel is unstable.

**「可关注」** 可关注：The free credits have no stated model coverage, expiry, or rate limits; verify those terms before building on them.

**Tags**: `#credits`, `#free-tier`, `#promo`, `#api`

---

<a id="item-ai-deals-2"></a>
### [Peeka 送 20 份 macOS 预览 Pro 兑换码](https://www.v2ex.com/t/1266921#reply35) ⭐️ 5.0/10

开发者在 V2EX 分享自研 macOS 快速预览工具 Peeka，称准备了 20 份 Pro 兑换码，先到先得，未写明领取方式和截止时间。Peeka 按空格即可预览 APK、IPA、APP、AAB、AAR、Xcode 工程、Markdown、JSON、YAML、SQLite、ZIP、TAR、7z 以及部分音视频格式，作者称更多格式仍在开发。App 免费下载，Pro 一次性买断、无订阅；要求 macOS 14 及以上，部分媒体解码需 macOS 15 及以上。

rss · V2EX Hot · Dec 23, 04:33

**「为什么重要」** App 免费下载，Pro 为一次性买断、没有订阅；兑换码只有 20 份且先到先得，想用的话需要留意帖子回复。

**「可关注」** 可关注：作者注明系统最低 macOS 14、部分媒体解码需 macOS 15；数据库预览 UI、性能和主题支持仍在优化，尚未支持的文件类型还在补。作者另称代码由 Codex 实现、界面为手工设计。

**Tags**: `#promo`, `#limited-free`, `#coupon`, `#macos`

---

<a id="item-ai-deals-3"></a>
### [ipaddress.to 免费 IP 评分](https://news.ycombinator.com/item?id=51024341) ⭐️ 5.0/10

作者在 Show HN 发布 ipaddress.to 的免费 IP 评分 API，用于识别代理、数据中心 IP、VPN、AI 机器人与爬虫等。服务已运行约一年；帖子给出 ChatGPT、ClaudeBot、VPN、Proxy、Tor 的演示查询地址，并称用户越多结果越准。作者承诺 API 保持开放免费；若现有专用服务器不够，会增设捐赠页。帖子未说明免费配额、限流、注册要求或截止时间。

rss · HN Free API / Credits · Dec 23, 15:26

**「为什么重要」** 演示地址可直接打开，查看不同类别 IP 的评分结果。需要判断来源 IP 时，可先用演示确认返回格式与覆盖情况，再考虑接入。

**「可关注」** 可关注：演示地址可直接查看 ChatGPT、ClaudeBot、VPN、Proxy、Tor 等 IP 的评分；免费额度、限流、注册和商用限制均未说明，接入前需向作者确认。

**Tags**: `#free-tier`, `#api`, `#developer-tool`

---
{% endraw %}
