---
layout: default
title: "Horizon Summary: 2026-12-12 (ZH)"
date: 2026-12-12
lang: zh
---

{% raw %}
> 从 188 条内容中筛选出 11 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">5条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [pydantic-ai v2.81.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [OpenCode 终端 preview.6](#item-harness-arch-2) ⭐️ 7.3/10
3. [adk-go v1.11.0 发布](#item-harness-arch-3) ⭐️ 5.8/10
4. [Cloudflare 开源推理引擎 Infire](#item-harness-arch-4) ⭐️ 5.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Cloudflare 开源 Rust 推理引擎 Infire](#item-agent-engineer-1) ⭐️ 6.8/10
2. [GPT-6.3 Astra 24h 持久推理](#item-agent-engineer-2) ⭐️ 6.5/10
3. [SearchEvo 拆分 harness 的评估层与进化层](#item-agent-engineer-3) ⭐️ 6.0/10
4. [Search-Engine Bench 评测编码 Agent](#item-agent-engineer-4) ⭐️ 6.0/10
5. [datasette-graphql 3.2a0 加 Agent 工具](#item-agent-engineer-5) ⭐️ 5.8/10

**[AI 日报](#sec-ai-daily)**
1. [OpenAI 发布 GPT-6.3 Astra](#item-ai-daily-1) ⭐️ 7.8/10

**[AI 羊毛](#sec-ai-deals)**
1. [腾讯云双 12 秒杀：.xyz 域名首年免费、服务器 58 元起](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [pydantic-ai v2.81.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.81.0) ⭐️ 7.8/10

pydantic-ai 发布 v2.81.0，小版本，未见破坏性变更说明。新增 \`BedrockAgentCoreSandbox\`，把 \`Coder\`、\`Shell\`、\`FileSystem\` 等 harness 能力放进 Amazon Bedrock AgentCore Code Interpreter 会话里执行。权限侧加入 \`workspace.untrusted\_paths\`，让 vendored 代码和 git submodule 在可信 Pax 目录内不获得任何权限；harness \`Permissions\` 新增 \`protected\_paths\`，在 \`/permissions full\` 之外改动 Pax 自身设置前先询问。工具层新增 \`ReportToolErrors\`，把工具异常回报给模型，harness 侧放行 \`WorkspaceUnavailableError\`。

github · dsfaccini · 12月11日 18:51

**「设计要点」** 记忆侧把检索权下放：\`ConversationSearch\` 可接 \`SearchableHistorySource\` 查自己的索引，配套 \`SqliteIndexedHistorySource\` 用 FTS5 索引检索 \`SqliteStepStore\` 历史。运行时侧 Pax 公开完整 idle check，让 supervisor 能安全重启会话；\`FileSystem\`、\`Shell\`、\`Coder\` 支持直接传 \`working\_dir=\`，不必再单独建 \`LocalWorkspace\`。

**「改了什么」** 相对上一版，新增的是沙箱后端与权限策略，不是重写：Bedrock AgentCore 执行后端、\`untrusted\_paths\` 撤权、\`protected\_paths\` 保护、可插拔历史源四类。同时 \`/sandbox\` 更名为 \`/workspace\`，\`clai\` 标记为废弃、由 Pax 取代。

**标签**: `#sandbox`, `#permissions`, `#tools`, `#runtime`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [OpenCode 终端 preview.6](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.6) ⭐️ 7.3/10

anomalyco/opencode 发布 \`cli-rs-v0.1.0-preview.6\`，即 Rust 写的终端客户端 \`opencode-native\`。它外观与操作对齐 \`opencode\` TUI，复用同一个 server，随包附带 \`opencode 2.5.1\`。仍是 preview：只在 Linux x64 上实测过，macOS、Windows、Linux arm64 产物同法构建但未验证；不提供 Alpine 等 musl 构建。升级方式为 \`opencode-native update\`，会校验校验和并原地更新客户端与内置 server。

github · github-actions\[bot\] · 12月11日 19:49

**「设计要点」** 客户端与 TUI 共用同一 server，会话、设置与后台服务互通，可在两者之间切换；版本不一致时各自重启 server，可能导致模型重复执行同一步。子会话隐藏输入框，顶部换成 \`Parent › Title\`（\`k/N\`）面包屑，底部状态栏压到半格；任意深度的嵌套 subagent 权限请求与表单都上提到当前会话。

**「改了什么」** 相对 preview.5，内联底部抽屉换成浮动 4 标签弹层（Subagents、Shell、Scripts、Terminals），支持方向键或 Tab 切换、空格折叠、输入即过滤、\`ctrl+f\` 只看失败、两按 \`ctrl+d\` 由最深一层起停止子代理。脚本插件迁到上游 \`psychoscript 0.6.0\`，无 fork；空闲 Bun 插件宿主 10 秒后关闭；\`malloc\_trim\` 移出 UI 线程；关闭流程等满 11.5 秒再 \`SIGKILL\`。

**标签**: `#subagents`, `#permissions`, `#runtime`, `#tools`

---

<a id="item-harness-arch-3"></a>
### [adk-go v1.11.0 发布](https://github.com/google/adk-go/releases/tag/v1.11.0) ⭐️ 5.8/10

google/adk-go 发布 v1.11.0，以回填和修复为主。A2A parts 的文件 URI 按 FileURIPolicy 检查，REST 与 Agent Engine 也检查调用方文件 URI；remoteagent 回填 DisallowEscalate。另含 adkrest create-session 事件校验、agentengine 无内容事件流与 user\_id 必填、telemetry 按 capture 决定是否记录工具内容，以及 Go 1.26.11 与 websocket pin 等回填。

github · adk-go-bot · 12月11日 14:48

**「设计要点」** 文件 URI 校验覆盖 A2A parts、REST 与 Agent Engine 的调用方入口；权限与分支控制上，remoteagent 回填 DisallowEscalate，parallelagent 在子代理 escalate 时停止兄弟分支。

**「改了什么」** 相对 v1.10.0，remoteagent 回填 DisallowEscalate；A2A、REST、Agent Engine 增加调用方文件 URI 检查；parallelagent 在子代理 escalate 时终止兄弟分支。agentengine 要求 session/query 方法带 user\_id，并回填无内容事件流；telemetry 按 capture 设置决定是否记录工具内容。

**标签**: `#runtime`, `#permissions`, `#a2a`

---

<a id="item-harness-arch-4"></a>
### [Cloudflare 开源推理引擎 Infire](https://blog.cloudflare.com/open-sourcing-infire/) ⭐️ 5.8/10

Cloudflare 开源 Rust 推理引擎 Infire，代码在 github.com/cloudflareresearch/infire，定位参考实现。官方承认它在新模型和 serving 特性上落后主流引擎一代；为 Kimi K2.5 实现了 MLA 和多路由专家 MoE，Kimi K2.7 Code 复用同一推理架构。8x H200 上对 Kimi K2.7 Code 压测，高并发下 prefill 比 SGLang 0.5.18 快约 44%，decode 快约 14%，首 token 延迟更低。新增 disaggregated prefill/decode：router、prefill server、decode server 三进程，KV cache 走 RDMA，需私有网络，无应用层认证。

rss · Cloudflare AI · 12月11日 14:00

**「设计要点」** router 接收 OpenAI 兼容补全请求，生成 request ID 和采样种子，再转发给 prefill 与 decode 服务器；prefill 算完 KV cache 和首 token 后，decode 独立 tokenize 并下发目标页地址，KV 通过 RDMA 迁移。prefill/decode 分别跑在 8x H200 机器上，拓扑为 TP4/PP2 与 TP8/PP1；启动时预分配 KV cache 页并注册 RDMA。

**标签**: `#runtime`, `#inference-engine`, `#rust`, `#gpu`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Cloudflare 开源 Rust 推理引擎 Infire](https://blog.cloudflare.com/open-sourcing-infire/) ⭐️ 6.8/10

Cloudflare 开源了自研 Rust 推理引擎 Infire，仓库在 \`cloudflareresearch/infire\`，定位是参考实现而非生产引擎。官方承认 Infire 在新模型与 serving 特性上落后主流引擎一代，开源目的是分享经验。文中给出的数据：在 8x H200、接近生产的隔离环境中跑 Kimi K2.7 Code，高并发下 prefill 比 SGLang 0.5.18 快约 44%，decode 快约 14%。Infire 新增了 prefill/decode 分离部署，由 router、prefill server、decode server 三个进程组成，KV cache 走 RDMA 传输；文档明确该模式没有应用层鉴权，必须放在私有网络。

rss · Cloudflare Engineering · 12月11日 14:00

**「为什么重要」** PD 分离在 Cloudflare 内部已有结果：Workers AI 把生产流量切到分离式 serving 后，p90 单 token 时间降到约三分之一，这是 Workers AI 的数据，不是 Infire 的。Infire 把 router 分发、KV cache 页预分配与 RDMA 注册、跨机传输协议这些环节写成可读的 Rust 代码，并附上 \`PUT /prefills/&lt;request-id&gt;/destination\` 的报文格式。

**「可关注」** 可关注：Infire 的分离式部署要求 prefill 与 decode 机器具备 RDMA 网卡，且鉴权只在网络层，拆开做多租户或跨机房部署前需要自己补认证与隔离。

**标签**: `#inference-engine`, `#rust`, `#gpu-serving`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-2"></a>
### [GPT-6.3 Astra 24h 持久推理](https://openai.com/index/introducing-gpt-6-3-astra/) ⭐️ 6.5/10

据博客摘录的 OpenAI 页面与开发者文档，OpenAI 发布 GPT-6.3 Astra，ChatGPT Plus、Pro、Business 的用量额度提高到 GPT-6.2 Astra 的 3 倍，API 标准与快速模式提速 25%。OpenAI 自报 Terminal-Bench 4.1 成绩高于 Gemini 4 Neon 和 Claude Fable 5.2，单任务成本为 Fable 5.2 的十分之一；Artificial Analysis 仍将 Claude Fable 5.2 Max 排高 1 分，并称其领先 1 分多花约 23 万输出 token。Responses API 新增直接音频输入、视频理解工具 \`video\_read\_call\` 和实验性持久推理，后者可把 \`deadline\` 设为 \`24h\`，让模型跨多次工具调用推进目标。上述基准与能力来自厂商自报或博客摘录，未见独立复现。

hackernews · sfkgtbor · 12月11日 18:57 · [社区讨论](https://news.ycombinator.com/item?id=50857431)

**「为什么重要」** 对做 coding agent 的人，持久推理把单次目标推进拉长到 24 小时，音频与视频输入也进入 Responses API；但评价仍依赖厂商自报基准，成本与推理轨迹可见性尚未解决。

**「可关注」** 可关注：\`persistent.deadline\` 把 agent 的目标推进从单轮扩展到跨工具调用，评论提醒它较贵且不总更好；长任务接入前要单独核算 token 预算，并保留退回普通模式的路径。

**「评论」** 评论普遍认可写作、视频与音频能力、意图理解的提升，\`senko\` 用单文件小游戏测试称今年进步明显；分歧集中在推理轨迹可见性，\`glub\` 认为只给 3 词标题、每 40 秒一次，无法及时纠偏，是弃用理由。\`tedsanders\` 还提醒 24 小时持久模式较贵且不总更好。

**标签**: `#eval`, `#orchestration`, `#coding-agent`, `#observability`

---

<a id="item-agent-engineer-3"></a>
### [SearchEvo 拆分 harness 的评估层与进化层](https://huggingface.co/papers/2612.15230) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-12 收录论文 SearchEvo（页面编号 2612.15230），提出面向开放网络搜索 agent 的 Harness 递归自改进（Harness RSI）。方法把搜索 agent 拆成七层：三层锁定评估层（sandbox、zero-cache gateway、judge）与四层按因果排序的可进化执行层（retrieval tools、evidence memory、loop control、research plan）。摘要点出三类难点：静默检索失败与带噪 judge 分数削弱验证；层间耦合缺少因果顺序，失败难以归因；执行轨迹又长又嘈杂，改动效果难以预测。目前只有截断的摘要，没有基准数字、对比基线、代码链接或复现细节；HF 页面显示 33 个赞。

rss · Hugging Face Daily Papers · 12月12日 12:04

**「为什么重要」** 它把 harness 本身当成被优化的对象，并把评估侧（sandbox、零缓存网关、judge）锁死，只放开执行侧，这是一个可以直接借到 eval 与 harness 工程里的分层做法。验证与归因是否真被解决，材料里还没有证据。

**「可关注」** 可关注：给评估层加锁、只让执行层按因果顺序改动，这个约束可以用来对照现有 harness 的改动流程；论文尚未给出该方法有效的实测结果。

**标签**: `#harness`, `#eval`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-4"></a>
### [Search-Engine Bench 评测编码 Agent](https://huggingface.co/papers/2612.16984) ⭐️ 6.0/10

Hugging Face 每日论文收录 Search-Engine Bench，作者称这是首个评测编码 agent 开发与优化搜索引擎能力的基准，共 47 项任务，覆盖搭建与调优搜索流水线、训练骨干模型、开发检索增强生成系统。每个任务把在公开验证数据上的交互式开发，与在私有留出查询上的隔离评测分开。实验用多个常用 coding-agent harness 搭配闭源与开放权重 LLM 做对比。提供的摘要在描述实验结果处被截断，没有具体分数、代码链接或复现材料；HF 页面显示 31 个赞。

rss · Hugging Face Daily Papers · 12月12日 12:04

**「为什么重要」** 公开验证集与私有留出查询分离，是这份基准最可借用的结构，直接对应 agent 在可见反馈上过拟合的问题。但结果细节缺失，目前只能确认评测设计存在，无法确认各家 harness 的实际差距。

**「可关注」** 可关注：把「公开验证数据上迭代、私有留出查询上打分」的两段式切分搬进自己的 agent 评测，看它能否暴露 harness 在可见反馈上的调优空间。

**标签**: `#eval`, `#coding-agent`, `#harness`, `#benchmark`

---

<a id="item-agent-engineer-5"></a>
### [datasette-graphql 3.2a0 加 Agent 工具](https://github.com/simonw/datasette-graphql/releases/tag/3.2a0) ⭐️ 5.8/10

simonw 于 2026 年 12 月 11 日发布 datasette-graphql 3.2a0。该插件为 Datasette 增加 GraphQL 端点，可对 SQLite 数据执行 GraphQL 查询。新版提供可选的 Datasette Agent 集成：两者同时安装后，Agent 获得帮助编写并测试 GraphQL 查询的工具（\#110）。发布说明未披露工具接口、权限边界或基准数据。

github · simonw · 12月11日 21:16

**「为什么重要」** 这次变化把 GraphQL 查询的编写与测试放进 Agent 的工具集，而不只是暴露一个查询端点。对做 agent harness 的人，可观察插件如何向 Agent 提供可调用工具；实际效果与通用性尚无证据。

**「可关注」** 可关注：Datasette Agent 同时安装后获得的 GraphQL 工具如何定义输入、执行测试并回传错误；材料未披露这些接口和权限边界。

**标签**: `#coding-agent`, `#tooling`, `#graphql`, `#datasette`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [OpenAI 发布 GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra) ⭐️ 7.8/10

OpenAI 在官方博客发文，介绍新旗舰模型 GPT-6.3 Astra，定位是处理「最难的工作」。整篇可获取的内容只有这一句介绍，没有基准分数、能力细节、上下文长度、定价或上线时间，也没有与上一代旗舰的明确对比。因此目前只能确认这是一次旗舰型号的换代宣布，模型实际改动幅度无法从材料中判断。

rss · OpenAI Blog · 12月11日 19:00

**「为什么重要」** 旗舰型号更替会影响下游工具链的默认模型选择与评测基线。但这次公告没有给出任何可核对的规格，值得先记下发布时间点，等基准和可用性信息补齐后再评估。

**「可关注」** 可关注：官方仅称其为面向高难度任务的旗舰模型，未披露基准、上下文长度与定价，接入或切换默认模型前需要等具体规格公布。

**标签**: `#model`, `#lab`, `#product`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [腾讯云双 12 秒杀：.xyz 域名首年免费、服务器 58 元起](https://www.appinn.com/tencent-cloud-261212/) ⭐️ 5.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/tencent-cloud-261212/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br /&gt;&lt;br /&gt;腾讯云开启 12.12 秒杀，.xyz 域名为首年免费，轻量应用服务器 58 元/年起，作者折算每月不到 5 元；另一台 4 核 8G 12M 轻量服务器标价 298 元/年，作者称不好抢。活动截止 2026 年 12 月 31 日 23:59:59，部分产品需蹲点抢购，多数可直接下单。新购优惠每人限 1 次，7 个活动配置只能任选其一；同价续费也限 1 次，且要求实例未到期、未开自动续费，调整配置后不再享受该优惠。原文称活动链接由腾讯云后台生成，应有返利；领取细则未在文中展开。

rss · 小众软件 · 12月12日 08:55

**「为什么重要」** 首年免费的域名和 58 元/年的轻量服务器，成本足以覆盖自托管博客、RSS 阅读器或内网穿透节点这类小规模用途。续费同价一次，意味着按两年 116 元估算使用周期。

**「可关注」** 可关注：新购每人限 1 次、7 个配置任选其一，同价续费仅 1 次且要求实例未到期、未开自动续费，调配置即失去资格。适合愿意自己运维轻量服务的人；来源为带货链接的导购文，领取门槛与库存需到活动页核对。

**标签**: `#promo`, `#limited-free`, `#cloud`, `#developer`

---
{% endraw %}
