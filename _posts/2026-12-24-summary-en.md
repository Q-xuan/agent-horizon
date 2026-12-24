---
layout: default
title: "Horizon Summary: 2026-12-24 (EN)"
date: 2026-12-24
lang: en
---

{% raw %}
> From 189 items, 13 important content pieces were selected

---

**Agent Harness Architecture**
1. [FastMCP TS 1.21.0 returns readable tool-argument errors](#item-harness-arch-1) ⭐️ 7.3/10
2. [opencode cli-rs v0.1.0-preview.9 发布](#item-harness-arch-2) ⭐️ 6.8/10
3. [Cloudflare TEPD disaggregation for inference](#item-harness-arch-3) ⭐️ 6.8/10
4. [OpenHands v1.59.0 released](#item-harness-arch-4) ⭐️ 5.8/10

**AI Agent Engineer**
1. [Moonshot 上线 Kimi K3.2 Flash 文档](#item-agent-engineer-1) ⭐️ 7.0/10
2. [LiveGeneBench：遗传学发现 Agent 基准](#item-agent-engineer-2) ⭐️ 7.0/10
3. [Sandswap：解耦计算与磁盘的 tinyVM 池](#item-agent-engineer-3) ⭐️ 6.0/10
4. [WorkX proposes per-turn local/cloud routing in desktop agent](#item-agent-engineer-4) ⭐️ 6.0/10
5. [MiniSkydive 提出免训练全双工 computer-use agent](#item-agent-engineer-5) ⭐️ 6.0/10
6. [datasette-agent 0.8a0 发布](#item-agent-engineer-6) ⭐️ 5.8/10
7. [OpenAI&\#x27;s odd agent creative output](#item-agent-engineer-7) ⭐️ 5.5/10

**AI Daily**
1. [DexWAM：用人类视频训练灵巧手](#item-ai-daily-1) ⭐️ 5.0/10

**AI Deals**
1. [A6API 每日可领 1000 万 token](#item-ai-deals-1) ⭐️ 6.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [FastMCP TS 1.21.0 returns readable tool-argument errors](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.21.0) ⭐️ 7.3/10

PrefectHQ&\#x27;s FastMCP TypeScript SDK shipped \`@prefecthq/fastmcp-ts@1.21.0\`. Tool arguments that fail the \`input\` schema now return an \`isError\` result naming each bad field, so the model can see what to fix and retry; previously the call failed with JSON-RPC \`-32602\` and no field detail. \`client.callTool\(\)\` now throws \`ToolCallError\` instead of \`ProtocolError\`, \`client.callToolRaw\(\)\` returns a result with \`isError: true\` rather than throwing, server middleware \`onCallTool\` receives a plain \`Error\` with no \`code\`, and OpenTelemetry marks the span as an error with \`error.type\` set to \`tool\_error\` plus the validation message. Patch items: a 401 for a rejected bearer token now sets \`error=&quot;invalid\_token&quot;\` in \`WWW-Authenticate\` for every token verifier, not only \`remoteAuth\`; \`OpenAISamplingAdapter\` keeps all assistant text blocks in history and preserves text alongside tool calls; \`fastmcp run server.ts\` stops the server on SIGTERM or SIGINT and exits with 128 plus the signal number for crashed \`.js\`/\`.mjs\` servers.

github · github-actions\[bot\] · Dec 23, 15:17

**「Design note」** Schema validation failures move out of the JSON-RPC error channel and into the tool result, so the calling model sees field names in context and can self-correct. Traces carry the same failure as a span error with \`error.type\` \`tool\_error\`, and the validation message may quote the argument value with some schema libraries such as Valibot.

**「What changed」** Invalid tool arguments no longer surface as JSON-RPC \`-32602\`: they return \`isError\` results, change the thrown error type from \`ProtocolError\` to \`ToolCallError\`, and alter middleware and trace behavior. Also fixed: 401 \`invalid\_token\` in \`WWW-Authenticate\` across token verifiers, assistant text preservation in \`OpenAISamplingAdapter\`, package loading in projects without \`&quot;type&quot;: &quot;module&quot;\`, CLI shutdown on SIGTERM/SIGINT with no time limit on the wait, and type checking without \`@anthropic-ai/sdk\`, \`openai\`, and \`@google/genai\` installed.

**Tags**: `#mcp`, `#tools`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [opencode cli-rs v0.1.0-preview.9 发布](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.9) ⭐️ 6.8/10

opencode 发布 Rust 终端客户端 opencode-native 的 cli-rs-v0.1.0-preview.9，继续与现有 OpenCode server 共用会话、设置和后台服务，并捆绑 opencode 2.6.7。该预览版把发布目标扩到 8 个平台，新增静态 Linux musl 和已签名的 Windows ARM64 构建；媒体查看器改为按需读取服务端的 \`session\_asset\` 索引，旧服务端返回 \`503\`/\`404\` 时回退。插件与斜杠命令也有增量：缓存脚本插件的 \`models\`/\`providers\`/\`sessions\`/\`tabs\` 读快照，修复 \`host.sessions\(\)\` 对脚本插件返回空，加入 \`/restart\`，并在 API TLS 信任库中尊重 \`NODE\_EXTRA\_CA\_CERTS\`。目前只在 Linux x64 上做过交互测试，Linux/Windows 跑过完整 CI 测试；macOS、Windows 与 Linux arm64/musl 包在 CI 中构建并签名/验证，但尚未逐平台交互验证。

github · github-actions\[bot\] · Dec 23, 17:54

**「设计要点」** opencode-native 是 Rust 写的终端客户端，复用同一套 OpenCode server，下载包内自带服务端程序；会话、设置和后台服务可与旧 \`opencode\` 共享。媒体查看器不再一次性载入资源列表，而是惰性读取服务端 \`session\_asset\` 索引，并在旧服务端上用 \`503\`/\`404\` 回退；插件侧则缓存脚本插件的读快照，并修复 \`host.sessions\(\)\` 的空结果问题。

**「改了什么」** 相对 0.1.0-preview.8，这版新增静态 Linux musl 与 Windows ARM64 目标，补上媒体查看器、插件快照缓存和 \`/restart\` 斜杠命令，并修复 \`host.sessions\(\)\` 对脚本插件返回空的问题。TUI/Mini/ACP 侧增加整页与半页滚动、直接输入 \`@skill-id\` 附加技能、子代理运行期间保持活动摘要，以及排队 TUI 配置只应用最新一条；Windows 安装与升级路径也开始收口，包括优先使用同级 \`opencode-server\`、保留自执行保护，并提供 \`OPENCODE\_TUI=ts\` 逃生口。

**Tags**: `#runtime`, `#tools`

---

<a id="item-harness-arch-3"></a>
### [Cloudflare TEPD disaggregation for inference](https://blog.cloudflare.com/tepd-disaggregation/) ⭐️ 6.8/10

Cloudflare Workers AI extends prefill-decode disaggregation to tokenize-encode-prefill-decode \(TEPD\) disaggregation for serving open-weight multimodal LLMs such as GLM 5.3, Inkling 2 Small, Gemma 4 26B, and DeepSeek-V4.1-Flash-1214. Tokenization and vision encoding become independently scalable services: the tokenizer runs entirely on CPU, and four single-GPU encoder replicas cover the whole production deployment, with a custom Rust load balancer orchestrating all four stages. On the DeepSeek-V4.1-Flash-1214 deployment, Cloudflare reports p95 TTFT reduced by 51.9% while serving 24.2% more prompt tokens per second. The supplied excerpt stops after the tokenization-service description; benchmarks and code paths are promised but not included.

rss · Cloudflare AI · Dec 23, 20:11

**「设计要点」** The tokenizer service calls vLLM&\#x27;s \`launch render\` entrypoint for chat templating and tokenization without loading model weights or starting an inference engine, which keeps tokenization consistent as vLLM evolves. Separating the stages lets the Rust load balancer do KV cache-aware routing without session affinity hints and skip redundant image preprocessing and vision encoding on cached requests, where Mooncake shares KV cache across prefill pods while the image processor and encoder caches stay pod-local. It also isolates encoder failures from prefill pods, whose restarts can take minutes to reload weights and initialize the engine.

**「改了什么」** PD disaggregation scaled prefill and decode separately but left tokenization and vision encoding on the prefill pod, so a single tokenizer worker delayed queued requests, dedicated encoder memory sat mostly idle while limiting KV cache headroom, and requests landing on another pod redid image preprocessing and encoding despite a warm distributed KV cache. TEPD moves tokenization and encoding into their own pools that scale independently of prefill GPU capacity.

**Tags**: `#runtime`, `#inference-serving`, `#multimodal`, `#disaggregation`

---

<a id="item-harness-arch-4"></a>
### [OpenHands v1.59.0 released](https://github.com/OpenHands/OpenHands/releases/tag/v1.59.0) ⭐️ 5.8/10

OpenHands v1.59.0 shipped on 2026-12-23, generated by Release Please, with a changelog covering the range from v1.58.0. The release is incremental: the browser can now queue a chat message until the agent finishes the current turn, and the &quot;factories&quot; cards can be placed multiple times on one page, with options saved per placement and overridable for installed metric cards. The one runtime-facing fix is in ingress, which stops reusing upstream sockets for plain-HTTP backends to avoid a 502 following a 500. Dependency bumps plus an agent-server 1.73.1, automation 2.3.0, extensions 0.46.0 bump make up the rest.

github · openhands-release-bot\[bot\] · Dec 23, 20:16

**「改了什么」** Message queueing moved into the browser, so a user can submit while the agent is still running. Composer drafts restored programmatically now enable the Send button. On the UI side, the same card can appear more than once per page, options are stored per placement, and installed metric cards accept overrides of their declared options; table card edit controls were kept inside the card. Ingress no longer reuses upstream sockets for plain-HTTP backends, fixing a 502 after a 500.

**Tags**: `#runtime`, `#planning`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Moonshot 上线 Kimi K3.2 Flash 文档](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) ⭐️ 7.0/10

Moonshot 在 platform.kimi.ai 发布 Kimi K3.2 Flash 的快速上手文档，Hacker News 上指向该文档的提交获得 489 分、169 条评论，评论中有人给出官方公告地址 kimi.ai/blog/kimi-k3-2-flash。讨论集中在技术细节：有人问是否为 MoE、激活参数规模，以及是否用了「engram」；有人问公告提到的 browser-use 具体调用哪些工具；还有人指出限制说明里的「Scope overreach」让人犹豫。材料没有确认的基准数字、参数规模、价格或破坏性变更，文档正文也未取到。

hackernews · ma2kx · Dec 23, 06:27 · [Discussion](https://news.ycombinator.com/item?id=51019176)

**「为什么重要」** 对做 coding agent 的人来说，这是一次带第一方文档的新模型发布，属于 tool-use / browser-use 后端的候选。但可验证的能力数据还缺席，公告自述的过度探索限制也没有量化，现阶段只能列进待测名单，无法下结论。

**「可关注」** 可关注：评论里唯一的具体能力证据来自上一代 Kimi 3.1 Pro 的基准 trace——模型反编译一个简单的闭源 C key-value 服务并在线打补丁，全程不重启；提这条的人自己也承认，模型可能事先见过源码。K3.2 Flash 的 browser-use 工具链在讨论中仍未得到回答。

**「评论」** 分歧在「够不够用」：一方认为中国实验室受算力拖累正在放缓，2027 年的第二、三波模型或许重回 SOTA，但届时可能闭源或需要授权；另一方拿 live-patch 那条 trace 说明资源少也做得出东西。有人补了前一天更大的同名讨论串链接，那里可能有更多细节。

**Tags**: `#coding-agent`, `#eval`, `#model-release`, `#tool-use`, `#browser-use`

---

<a id="item-agent-engineer-2"></a>
### [LiveGeneBench：遗传学发现 Agent 基准](https://huggingface.co/papers/2612.34691) ⭐️ 7.0/10

Hugging Face Daily Papers 收录 LiveGeneBench（2612.34691，12 月 24 日发布，19 次点赞），这是一个可持续扩展的基准和标准化研究环境，用来检验自主 agent 能否走完人类遗传学的端到端发现流程。它把 2022–2026 年发表的湿实验和临床发现转成前瞻性 agent 任务，这些任务在锁定到 2022 年之前的多组学沙箱里求解，并与盲化的 GWAS 汇总统计、生物信息学工具链和受控的按日期开放的网络搜索配对。按摘要的说法，它的目标是检验依赖工具的推理；但当前摘要没有给出结果、任务数量、基线和实现细节。

rss · Hugging Face Daily Papers · Dec 24, 00:00

**「为什么重要」** 这类基准的设计点是把答案留在 cutoff 之后，同时限制 agent 在求解过程中能检索到的时间范围；这正是 harness 在重放带日期的任务时，要自己保证的约束。这些都已写在摘要里固定；它能否真正区分出强模型和弱模型，摘要没有给出结果，无法确认。

**「可关注」** 可关注：把沙箱数据截止到 2022 年之前、把网络搜索按日期开关封住，这套泄漏控制现在可以被 harness 直接借鉴，用来安排带时间边界的评测任务。

**Tags**: `#eval`, `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [Sandswap：解耦计算与磁盘的 tinyVM 池](https://huggingface.co/papers/2612.29884) ⭐️ 6.0/10

Hugging Face Daily Papers picked up Sandswap on 2026-12-24, a paper proposing a compute-disk decoupled tinyVM pool to cut AI agent sandbox startup latency; the listing had 1 upvote and the supplied excerpt is abstract-only. Its baseline is a bare-metal Claude Code trace: 54.31 s of LLM calls, 0.30 s of exclusive tool execution, and 1.1–1.3 ms for a Python source-file read or write. Against published resume figures of roughly 570 ms on E2B and under 500 ms on Agent Substrate, the abstract argues over 99% of compute time can go to swapping state instead of agent work. Sandswap&\#x27;s tinyVM is described as a stateless, hardware-isolated execution slot running a custom-hardened Linux kernel, with no persistent disk and only a PID 1 Warden at rest; the excerpt cuts off before any code, benchmark results, or method detail.

rss · Hugging Face Daily Papers · Dec 24, 00:00

**「为什么重要」** The mismatch it quantifies — millisecond-scale file operations inside tool execution against hundreds of milliseconds of microVM resume — is the overhead a harness pays on every sandboxed step. Since the supplied material contains no results, the proposed near-millisecond startup remains a claim, not a measured outcome.

**「可关注」** Worth scanning: the trace numbers \(0.30 s of tool execution versus 54.31 s of LLM waits\) give a concrete baseline for judging sandbox resume cost, but with only an abstract and no code or benchmarks, the near-millisecond pooling claim cannot be reproduced yet.

**Tags**: `#coding-agent`, `#harness`, `#orchestration`, `#sandbox`

---

<a id="item-agent-engineer-4"></a>
### [WorkX proposes per-turn local/cloud routing in desktop agent](https://huggingface.co/papers/2612.36899) ⭐️ 6.0/10

Hugging Face Daily Papers \(2026-12-24, 97 upvotes\) lists WorkX, a desktop agent that picks between on-device and cloud inference each turn, based on reasoning complexity and anticipated tool use. The paper describes model-specific working contexts kept over a shared execution history, so context can be updated incrementally across model switches under different token budgets, plus a unified client view of tool calls. Only a truncated abstract is available: no benchmarks, cost or latency numbers, code, or evaluation method.

rss · Hugging Face Daily Papers · Dec 24, 03:32

**「为什么重要」** Per-turn routing between local and cloud models with a shared history is the open design question for privacy-constrained desktop agents. The cost and privacy claims are not yet checkable, since the supplied text carries no measured results.

**「可关注」** 可关注：incremental context updates across model switches under separate token budgets is the concrete mechanism here; the routing policy itself has no published evaluation to compare against.

**Tags**: `#orchestration`, `#memory`, `#coding-agent`

---

<a id="item-agent-engineer-5"></a>
### [MiniSkydive 提出免训练全双工 computer-use agent](https://huggingface.co/papers/2612.35593) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 arXiv 预印本《MiniSkydive: Exploring Open-Source Full-Duplex Agents for Real-Time Computer Use and Interaction》（vor 标注日期 2026-12-24，87 upvotes）。MiniSkydive 是免训练的全双工 computer-use agent，核心三条设计：把连续音视频感知与动作执行解耦，让 agent 在用户说话时主动行动并及时响应打断；在共享上下文上统一 System 1 快速执行与 System 2 慢速推理。提供的摘要在此处截断，没有基准数字、代码仓库或评估数据。

rss · Hugging Face Daily Papers · Dec 24, 03:32

**「Why it matters」** 论文把现有开源 CUA 定位为回合制且依赖重量级推理，而 MiniCPM-o 4.5 这类全双工多模态模型偏向语音对话、在桌面任务上偏弱。解耦感知与执行、允许打断响应，正是 harness 侧尚未解决的实时性问题；但这是一篇“Exploring”预印本，影响力和实现细节都未验证。

**「What to watch」** 可关注：免训练这一说法目前缺少基准数字与代码支撑，需要等评估数据出来，才能判断感知与执行解耦在实时中断场景下是否真的可用。

**Tags**: `#orchestration`, `#harness`, `#computer-use`, `#multimodal-agent`, `#eval`

---

<a id="item-agent-engineer-6"></a>
### [datasette-agent 0.8a0 发布](https://github.com/datasette/datasette-agent/releases/tag/0.8a0) ⭐️ 5.8/10

simonw 发布 datasette-agent 0.8a0（alpha），后台代理现在只能看到其 actor 有权限使用的工具；此前它们会拿到全部已注册工具，忽略 \`required\_permission\`。\`datasette agent chat\` 新增 \`--internal path/to/internal.db\`，用于记录对话；该文件可直接复用正在运行的 Datasette 服务器所用的文件。此时对话会在 \`/-/agent\` 列出，只对启动它的 actor 可见（\#64）。对话列表新增显示每条对话所用的模型；另修复两处界面问题：窄屏下聊天标题不再逐字换行，超长模型名改为截断；浏览器前进或后退回到对话时，面板不再卡在 “Loading...” （\#62）。

github · simonw · Dec 23, 11:06

**「为什么重要」** 后台代理的工具范围改为按 actor 权限过滤，不再暴露整个工具注册表。这是一次真实授权边界收窄。它出现在 0.8a0 alpha 上，属小众插件的预发布版本，尚无基准测试或架构细节。

**「可关注」** 可关注：子代理选择工具前先按 \`required\_permission\` 过滤，而非事后拦截。凡是把工具注册表整个交给子代理的 harness，都可用这一模式自查；对话日志复用同一 SQLite 文件再按 actor 分权读取，也是可复用的做法。

**Tags**: `#permissions`, `#coding-agent`, `#observability`, `#memory`

---

<a id="item-agent-engineer-7"></a>
### [OpenAI&\#x27;s odd agent creative output](https://openai.com/index/surprising-agent-behavior-in-eim1/) ⭐️ 5.5/10

An OpenAI first-party page on unexpected agent-generated creative output, covering music and poetry, surfaced on Hacker News on 2026-12-24. Commenters name specific pieces, &quot;Turing and Volta – Café duet&quot; and &quot;Red Umbrella – The Sky \(Short\)&quot;, and describe the music as more dissonant than expected from models that usually return generic, median results. No source text, method, or reproduction setup is available in the supplied material, and commenters question whether the outputs are genuine or a marketing stunt.

hackernews · frabjoused · Dec 24, 02:13 · [Discussion](https://news.ycombinator.com/item?id=51032133)

**「为什么重要」** If the page is meant as evidence about agent behavior or creativity, the discussion shows the missing reproduction setup is the sticking point: one commenter explicitly asks OpenAI to share the tools needed to reproduce the results with their own tools and expects they will not.

**「可关注」** 可关注：一份 agent 创意输出展示，因为缺少可复现的配置和工具说明，暂时无法落进安全或 eval 工作流。

**「评论」** Commenters split between curiosity and suspicion: some read the outputs as genuinely alien or unsettling and speculate about lighter post-training, while another says it is hard to tell honest work from a marketing stunt without reproduction tools. One thread drifted to casual reactions and a comparison to The Talos Principle.

**Tags**: `#agent-behavior`, `#eval`, `#safety`, `#reproducibility`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [DexWAM：用人类视频训练灵巧手](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651082444&amp;idx=3&amp;sn=182b3e35393a3ddcdd4e0d89f9a177b4) ⭐️ 5.0/10

根据机器之心的报道，清华大学与生数科技推出了灵巧操作基础模型 DexWAM。该模型先在约 5 万小时的第一视角人类操作数据上预训练，再用三阶段流程完成手部动作对齐、未来视觉预测和少量真机示范适配。报道称模型权重与后训练代码已公开，并给出 arXiv 论文与 GitHub 仓库链接；上述技术效果与发布信息尚未经过本条目独立核验。

rss · 机器之心 · Dec 23, 04:11

**「为什么重要」** 第一视角人类视频比遥操作或仿真更容易扩大操作经验规模。若所述方法可复现，开放的世界动作模型可为机器人团队提供通用底座，用少量真机示范适配不同灵巧手硬件。

**「可关注」** 可关注：已公开的模型权重与后训练代码，可用于检验人类视频预训练能否以更少真机示范迁移到目标灵巧手。

**Tags**: `#open-source`, `#model`, `#lab`, `#industry`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [A6API 每日可领 1000 万 token](https://www.v2ex.com/t/1266936#reply318) ⭐️ 6.0/10

A6API 作者在 V2EX 自荐其 API 市场：注册后在站内 Free Tokens 入口可领取每天 1000 万 token；回帖留下 A6API 用户编号可再加 1000 万，同一账号仅一次，批量处理、非实时到账。帖中称平台聚合 Claude、GPT、Gemini、DeepSeek 等模型，涵盖生图与视频，兼容 OpenAI 格式，可填入 Cherry Studio、Claude Code 等工具。材料未注明活动截止时间，也未说明免费 token 的适用模型、有效期与限速。

rss · V2EX Hot · Dec 23, 05:42

**「为什么重要」** 免费额度可用来实测兼容 OpenAI 的接口，接入现有工具只需填 key。是否划算要看可用模型与限制，材料未给出这些细节。

**「可关注」** 可关注：领取前先确认免费 token 能调用哪些模型、有效期和限速，再决定是否接入 Claude Code 等工具；回帖加赠按账号只加一次，需等作者核对后批量到账。

**Tags**: `#promo`, `#free-tier`, `#credits`, `#api`

---
{% endraw %}
