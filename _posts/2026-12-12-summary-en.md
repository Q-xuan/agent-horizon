---
layout: default
title: "Horizon Summary: 2026-12-12 (EN)"
date: 2026-12-12
lang: en
---

{% raw %}
> From 188 items, 11 important content pieces were selected

---

**Agent Harness Architecture**
1. [pydantic-ai v2.81.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [OpenCode cli-rs-v0.1.0-preview.6 preview ships subagent popup](#item-harness-arch-2) ⭐️ 7.3/10
3. [google/adk-go v1.11.0 发布](#item-harness-arch-3) ⭐️ 5.8/10
4. [Cloudflare open-sources Infire inference engine](#item-harness-arch-4) ⭐️ 5.8/10

**AI Agent Engineer**
1. [Cloudflare open-sources Infire, a Rust inference engine](#item-agent-engineer-1) ⭐️ 6.8/10
2. [OpenAI 发布 GPT-6.3 Astra](#item-agent-engineer-2) ⭐️ 6.5/10
3. [SearchEvo 拆七层 harness 做递归自改进](#item-agent-engineer-3) ⭐️ 6.0/10
4. [Search-Engine Bench：47 项搜索任务评测编程 Agent](#item-agent-engineer-4) ⭐️ 6.0/10
5. [datasette-graphql 3.2a0 adds Datasette Agent tools](#item-agent-engineer-5) ⭐️ 5.8/10

**AI Daily**
1. [OpenAI announces GPT-6.3 Astra as flagship](#item-ai-daily-1) ⭐️ 7.8/10

**AI Deals**
1. [腾讯云双 12：.xyz 域名与 58 元轻量服务器](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [pydantic-ai v2.81.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.81.0) ⭐️ 7.8/10

pydantic-ai 发布 v2.81.0（2026-12-11）。新增 \`BedrockAgentCoreSandbox\`，在 Amazon Bedrock AgentCore Code Interpreter 会话中运行 \`Coder\`、\`Shell\`、\`FileSystem\` 等 harness 能力；加入 \`workspace.untrusted\_paths\`，让 vendored 代码和 git submodule 在可信 Pax 目录中不具权限。\`ReportToolErrors\` 把工具异常报告给模型，Pax 公开完整 idle check 供 supervisor 安全重启会话，\`ConversationSearch\` 可接 \`SearchableHistorySource\` 搜索自建索引。版本为常规 minor，release notes 未列 breaking change。

github · dsfaccini · Dec 11, 18:51

**「设计要点」** 沙箱后端统一到 \`Workspace\` 抽象，\`BedrockAgentCoreSandbox\` 复用同一套 harness 能力；权限层用 \`untrusted\_paths\` 按路径收回信任，\`protected\_paths\` 则在 \`/permissions full\` 之外要求确认。历史检索从内置索引解耦为 \`SearchableHistorySource\`，\`SqliteIndexedHistorySource\` 通过 FTS5 查询 \`SqliteStepStore\`。

**「改了什么」** 本版新增 Bedrock AgentCore 沙箱后端、\`untrusted\_paths\` 权限策略、工具异常回传模型、supervisor 可用的 idle check，以及可插拔的会话搜索历史源。\`FileSystem\`、\`Shell\`、\`Coder\` 可直接接收 \`working\_dir=\`，不再强制单独建 \`LocalWorkspace\`；Pax 的 \`/sandbox\` 改名为 \`/workspace\`。

**Tags**: `#sandbox`, `#permissions`, `#tools`, `#runtime`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [OpenCode cli-rs-v0.1.0-preview.6 preview ships subagent popup](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.6) ⭐️ 7.3/10

anomalyco/opencode released cli-rs-v0.1.0-preview.6, a preview of \`opencode-native\` — a Rust terminal client that reuses the \`opencode\` TUI layout and talks to the same server, bundled here at \`opencode 2.5.1\` \(unchanged from preview.5\). The release replaces the inline subagent bottom drawer with a floating 4-tab popup \(\`Subagents\`, \`Shell\`, \`Scripts\`, \`Terminals\`\), adds live type-to-filter, \`space\` fold and a two-press \`ctrl+d\` deepest-first stop, and hoists permission prompts and forms from nested subagents at any depth. Only Linux x64 was tested; macOS, Windows and Linux arm64 artifacts are built the same way but untested, and there is no musl/Alpine build. Upgrades from preview.1–preview.4 need one manual unpack to get the built-in updater.

github · github-actions\[bot\] · Dec 11, 19:49

**「设计要点」** The client shares sessions, settings and a background server with the standard \`opencode\`, so both front ends can run against one process; version mismatch makes each restart the server with its own build, and an in-flight step may repeat. Script plugins now sit on upstream \`psychoscript 0.6.0\` with no forks, an idle Bun plugin host shuts down after 10 seconds, \`malloc\_trim\` runs off the UI thread, and \`Mount::draw\` no longer clones unchanged frames. Shutdown waits the full 11.5-second deadline before \`SIGKILL\`.

**「改了什么」** Versus 0.1.0-preview.5: the subagent drawer becomes a floating 4-tab popup with keyboard tab switching, folding, filtering \(\`ctrl+f\` failed, \`ctrl+a\` all\) and deepest-first stop; child sessions drop the prompt for a \`Parent › Title\` \(\`k/N\`\) breadcrumb plus a padded status/model bar, and the footer folds background work into one priority pill. Scroll and throughput fixes move footers to the terminal&\#x27;s last row, kill phantom blank bottom rows and \`tok/s\` spikes on burst delivery or hidden reasoning, and add a \`ctrl+b\` hint for running Code Mode script jobs. \`/connect\` now shows \`Connected &lt;name&gt; as &lt;label&gt;\` and unsupported CPUs get an explanation instead of a bare \`Illegal instruction\`.

**Tags**: `#subagents`, `#permissions`, `#runtime`, `#tools`

---

<a id="item-harness-arch-3"></a>
### [google/adk-go v1.11.0 发布](https://github.com/google/adk-go/releases/tag/v1.11.0) ⭐️ 5.8/10

google/adk-go v1.11.0 shipped on 2026-12-11 against v1.10.0, mostly backports with one feature: a \`remoteagent\` backport of \`DisallowEscalate\` \(\#2925\). Fixes include checking file URIs in A2A parts against a \`FileURIPolicy\` \(\#2903\), REST create-session event validation \(\#2482\), content-less event streaming on Agent Engine \(\#2870\), and a required \`user\_id\` on Agent Engine session and query methods \(\#2872\). \`parallelagent\` now stops sibling branches when a sub-agent escalates \(\#2858\), and the server checks caller file URIs on both REST and Agent Engine \(\#2924\). Toolchain moves to Go 1.26.11, and \`mcptoolset\` backports 401/403 response bodies on go-sdk v1.6.0.

github · adk-go-bot · Dec 11, 14:48

**「设计要点」** File URI checks now sit on two entry points, the A2A part parser and the REST/Agent Engine server, both gated by a \`FileURIPolicy\`. Escalation is constrained per agent type: \`remoteagent\` can be told to disallow it, while \`parallelagent\` cancels sibling branches once a sub-agent escalates. Telemetry only emits tool content when capture is enabled.

**「改了什么」** Relative to v1.10.0: remote agents gain the \`DisallowEscalate\` restriction, A2A parts and server-side caller URIs are validated against a \`FileURIPolicy\`, and Agent Engine session/query calls now require \`user\_id\`. The module also pins Go 1.26.11 and pulls \`mcptoolset\` onto go-sdk v1.6.0.

**Tags**: `#runtime`, `#permissions`, `#a2a`

---

<a id="item-harness-arch-4"></a>
### [Cloudflare open-sources Infire inference engine](https://blog.cloudflare.com/open-sourcing-infire/) ⭐️ 5.8/10

Cloudflare open-sourced Infire, the Rust inference engine it built last year to raise throughput per GPU and cut the number of GPUs needed for the same workload without adding latency. The code is published as a reference implementation at github.com/cloudflareresearch/infire; Cloudflare states Infire is now a generation behind popular engines on newer-model and serving-feature support, and that it served its purpose as a research project. It supports Llama 4 Scout \(one routed expert per token, weights and compute spread across GPUs\) and Kimi K2.5 \(several routed experts combined per token, MLA attention caching a compact latent KV vector plus positional key per token\); Kimi K2.7 Code ran after weight loading alone because the architecture matched. On 8x H200 machines in an isolated setup, Cloudflare reports Infire reaching up to ~44% faster prefill and ~14% faster decode than SGLang 0.5.18 at higher concurrency levels.

rss · Cloudflare AI · Dec 11, 14:00

**「Design points」** Disaggregated prefill/decode splits into three servers: a router \(\`infire-server-router\`\), a prefill server \(\`infire-server --execution-mode=prefill\`\), and a decode server, with prefill on TP4/PP2 and decode on TP8/PP1 across dedicated 8x H200 nodes. The router takes OpenAI-compatible completion requests over HTTP, mints a request ID and a sampling seed unless the client supplies one, then forwards to both backends; the decode server independently tokenizes the prompt and sends destination info via \`PUT /prefills/&lt;request-id&gt;/destination\`, carrying the cache layout \(61 layers, 64 tokens per page, fp8\_e4m3, 2248704 bytes per page\) and Mooncake endpoints with per-rank physical page addresses. KV cache pages are preallocated and registered for RDMA at startup, then transferred over RDMA after prefill samples the first token. RDMA-capable NICs are required, and there is no application-layer authentication, so the prefill and decode servers must stay on a private network.

**Tags**: `#runtime`, `#inference-engine`, `#rust`, `#gpu`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Cloudflare open-sources Infire, a Rust inference engine](https://blog.cloudflare.com/open-sourcing-infire/) ⭐️ 6.8/10

Cloudflare published a post on 2026-12-11 announcing that Infire, its Rust-based inference engine, is open-source at github.com/cloudflareresearch/infire as a reference implementation. Cloudflare says Infire is a generation behind popular engines on newer models and serving features, but reports internal benchmarks on Kimi K2.7 Code with 8x H200 GPUs: up to ~44% faster prefill and ~14% faster decode than SGLang 0.5.18 at higher concurrency, plus lower time to first token. The post details a disaggregated prefill/decode design with a router, prefill server, and decode server, RDMA transfer of preallocated KV-cache pages, and an explicit warning that disaggregation has no application-layer authentication and should stay on a private network. It also says engineers guided AI agents to tune GPU kernels by alternating code changes and benchmark runs; the benchmarks are Cloudflare&\#x27;s internal comparisons, and the excerpt does not show independent reproduction.

rss · Cloudflare Engineering · Dec 11, 14:00

**「为什么重要」** It exposes concrete design choices for agent and harness engineers to inspect: multi-GPU MoE and MLA support, KV-cache page layout, RDMA transfer, and prefill/decode disaggregation. The post also says the Workers AI Llama 4 deployment did not use Infire and that Infire lags on newer models, so the release is a research reference, not evidence of production adoption.

**「可关注」** 可关注：Infire&\#x27;s disaggregated design preallocates KV-cache pages and registers them for RDMA, and the post explicitly says there is no application-layer authentication; private-network isolation is part of the serving contract.

**Tags**: `#inference-engine`, `#rust`, `#gpu-serving`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-2"></a>
### [OpenAI 发布 GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) ⭐️ 6.5/10

OpenAI 于 2026 年 12 月 11 日发布 GPT-6.3 Astra。官方自报在 Terminal-Bench 4.1 上超过 Gemini 4 Neon 与 Claude Fable 5.2，单任务成本为 Fable 的十分之一；Artificial Analysis 仍把 Fable 5.2 Max 排在 GPT 6 Astra Max 前一分，并称 Astra 相对 6.2 的两分提升每任务只多约 4k 输出 token，Fable 5.2 为这一分领先多花约 230k。Responses API 新增音频直传、\`video\_read\_call\` 视频理解工具，以及可传 \`reasoning=\{&quot;experimental&quot;: \{&quot;persistent&quot;: \{&quot;deadline&quot;: &quot;24h&quot;\}\}\}\` 的 persistent reasoning。ChatGPT Plus、Pro、Business 用量提到 3 倍，API 标准与 fast 模式服务速度提升 25%。上述基准为厂商自报或第三方评分，未见可复现数据。

hackernews · sfkgtbor · Dec 11, 18:57 · [Discussion](https://news.ycombinator.com/item?id=50857431)

**「为什么重要」** 对做 agent harness 的人，变化落在两处：一是 persistent reasoning 允许单个目标跨多次工具调用跑满 24 小时，二是同类任务间的成本差被明确量化到输出 token 数量级。前者的实际稳定性尚无独立数据。

**「可关注」** 可关注：\`persistent\` 挂在 \`experimental\` 下，评论称其昂贵且并非总是更好；harness 侧需要按任务决定是否开启，并单独计量这部分输出 token。

**「评论」** 多位早期用户称可用性、写作清晰度与音视频生成较 6.2 明显提升，懒散问题改善。分歧集中在推理轨迹可见性：有人抱怨每 40 秒只给三个词的标题、无法判断模型走错方向的原因，称这是 dealbreaker，并认为 Anthropic 侧更好。另有反馈默认输出过长，需显式要求才变短。

**Tags**: `#eval`, `#orchestration`, `#coding-agent`, `#observability`

---

<a id="item-agent-engineer-3"></a>
### [SearchEvo 拆七层 harness 做递归自改进](https://huggingface.co/papers/2612.15230) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-12 收录论文 SearchEvo（页面标注编号 2612.15230，33 个 upvote），主张开放网页检索 agent 的能力不只来自模型权重，还取决于 harness，因此提出测试时的 Harness 递归自改进（Harness RSI）。方法把一个七层栈切开：三个 Locked Evaluation Layers 锁定不动，分别是 sandbox、zero-cache gateway 和 judge；四个 Evolvable Execution Layers 按因果顺序演化，依次是 retrieval tools、evidence memory、loop control、research plan。作者给出的动机是三个具体障碍：静默的检索失败与带噪声的 judge 分数削弱验证，耦合层之间缺少因果顺序让失败归因变难，长而嘈杂的执行轨迹让编辑效果难以预判。目前只有截断的摘要，没有基准数字、对比基线、代码链接或复现细节，论文编号也不像当前 arXiv 的常规格式，尚无法核实。

rss · Hugging Face Daily Papers · Dec 12, 12:04

**「为什么重要」** 它把 harness（检索工具、证据记忆、循环控制、研究计划）本身当作可演化对象，同时把沙箱、零缓存网关、judge 三层锁死，这是做 eval 与 harness 工程可以直接借用的一种分层做法。已经发生的只是这套分解被提出；它能否真的降低验证与归因噪声，材料里还没有证据。

**「可关注」** 可关注：把 judge、沙箱和网关从可演化层剥出去，再给执行层定一个明确的因果顺序，是压低归因噪声的一种组织方式；摘要未给出该方法的效果数据，先当作设计参考而非结论。

**Tags**: `#harness`, `#eval`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-4"></a>
### [Search-Engine Bench：47 项搜索任务评测编程 Agent](https://huggingface.co/papers/2612.16984) ⭐️ 6.0/10

Hugging Face Daily Papers 在 2026-12-12 收录了一篇基准论文，提出 Search-Engine Bench：作者称这是首个评测编程 Agent 开发与优化搜索引擎能力的基准，共含 47 项贴近真实场景的任务，覆盖现代搜索技术栈的构建与调优、骨干模型训练，以及检索增强生成系统的开发。每个任务都把在公开验证数据上的交互式开发，与在私有留出查询上的隔离评测分开。作者用多家闭源与开放权重模型，搭配常用的编程 Agent harness（运行框架）进行了评测，但提供的只是被截断的摘要：结果段落停在 &\#x27;although coding ag&\#x27;，没有具体数字、代码链接或可复现性证据。该条目在 Hugging Face 上获得 31 个赞。

rss · Hugging Face Daily Papers · Dec 12, 12:04

**「为什么重要」** 值得今天浏览，是因为它把评测对象从单轮代码生成推到多步开发与优化任务，并用公开验证集与私有留出查询做隔离，这正是 harness 与评测设计者关心的结构。至于编程 Agent 在这 47 项任务上究竟表现如何，现有材料没有给出可核对的结果。

**「可关注」** 可关注：把「公开验证数据上可反复迭代」与「私有留出查询上一次性评测」分开，是防止 Agent 在测试集上过拟合的一种评测切分方式；但摘要结果被截断，尚无数据支撑该基准的区分度。

**Tags**: `#eval`, `#coding-agent`, `#harness`, `#benchmark`

---

<a id="item-agent-engineer-5"></a>
### [datasette-graphql 3.2a0 adds Datasette Agent tools](https://github.com/simonw/datasette-graphql/releases/tag/3.2a0) ⭐️ 5.8/10

simonw released datasette-graphql 3.2a0, an alpha, adding an optional Datasette Agent integration \(issue \#110\). When the plugin is installed alongside Datasette Agent, the agent gains tools to help compose and test GraphQL queries against data in SQLite. The release note gives no architecture detail, no benchmarks, and no stated limits beyond the opt-in nature of the integration. In an accompanying Advent Day 11 video, simonw demonstrates the plugin with Datasette Agent, including a case where the model works around his mistakenly denormalized pelican data.

github · simonw · Dec 11, 21:16

**「Why it matters」** It is a concrete example of a data-access plugin exposing query authoring and testing as agent tools rather than only an HTTP endpoint. The change is shipped; how much it improves query correctness is not shown — no evaluation or failure cases are reported.

**「Watch」** Watch: the release does not say whether the agent&\#x27;s testing tools execute queries against live SQLite data or a separate check path, so the blast radius of an agent-authored GraphQL query stays unspecified.

**Tags**: `#coding-agent`, `#tooling`, `#graphql`, `#datasette`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [OpenAI announces GPT-6.3 Astra as flagship](https://openai.com/index/introducing-gpt-6-3-astra) ⭐️ 7.8/10

OpenAI&\#x27;s blog on 2026-12-11 introduced GPT-6.3 Astra, described as the company&\#x27;s &quot;new flagship model for your hardest work.&quot; The post excerpt stops there: it carries no benchmarks, capability breakdown, context or pricing figures, and no explicit comparison against the model it succeeds. Availability details are also absent from the supplied text, so the version number 6.3 and the flagship label are the only concrete facts. Treat the release as confirmed and the capability claims as unverified.

rss · OpenAI Blog · Dec 11, 19:00

**「Why it matters」** A flagship designation from OpenAI sets the default model that agent and coding harnesses get pointed at, so a version bump here tends to propagate into tooling choices quickly. Whether the change is capability or positioning cannot be judged yet, because the announcement shipped without evals or a model card.

**「Watch for」** Watch for the system card, benchmark numbers, and API pricing and limits, none of which appear in this post; those are what determine if a harness migration is warranted.

**Tags**: `#model`, `#lab`, `#product`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [腾讯云双 12：.xyz 域名与 58 元轻量服务器](https://www.appinn.com/tencent-cloud-261212/) ⭐️ 5.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/tencent-cloud-261212/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br /&gt;&lt;br /&gt;腾讯云开启 12.12 秒杀：.xyz 域名首年免费，轻量应用服务器 58 元/年起，平均每月不到 5 元。活动截止 2026 年 12 月 31 日 23:59:59，部分产品要蹲点抢，多数可直接买。新购优惠每人限 1 次，7 个活动配置只能任选其一；同价续费也限 1 次，且必须是符合活动要求、尚未到期的实例，已开启自动续费或调整过配置的实例不参与。原文另列 4 核 8G12M 轻量服务器 298 元/年，并称不好抢；活动链接由腾讯云后台生成，作者自述应该有返利。

rss · 小众软件 · Dec 12, 08:55

**「为什么重要」** .xyz 属年抛：首年免费，第二年按正价；想自定义前缀仍需正价购买。低价轻量服务器可当临时执行环境、RSS 阅读器或内网穿透节点，试错成本低。

**「可关注」** 可关注：58 元档适合跑定时任务、Docker 小应用与内网穿透，但同价续费只有 1 次，能用两年；第三年及以后按届时续费价，长期部署要按正价估算成本。

**Tags**: `#promo`, `#limited-free`, `#cloud`, `#developer`

---
{% endraw %}
