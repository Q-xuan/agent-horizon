---
layout: default
title: "Horizon Summary: 2026-12-24 (ZH)"
date: 2026-12-24
lang: zh
---

{% raw %}
> 从 192 条内容中筛选出 13 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">2条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [Codex rust-v0.180.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [Pydantic AI v2.84.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [FastMCP TS 1.21.0 发布](#item-harness-arch-3) ⭐️ 7.8/10
4. [Cloudflare TEPD 拆分推理流水线](#item-harness-arch-4) ⭐️ 7.3/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Anthropic 发布 Lean 形式化数学工具链](#item-agent-engineer-1) ⭐️ 6.8/10
2. [AlienLab 发布反事实定律发现基准](#item-agent-engineer-2) ⭐️ 6.5/10
3. [Datasette Agent 0.8a0 修复后台代理工具权限](#item-agent-engineer-3) ⭐️ 6.3/10
4. [MiniSkydive 提出免训练全双工 CUA 架构](#item-agent-engineer-4) ⭐️ 6.0/10
5. [AuroRUA 用反思微调训练机器人操作 Agent](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Kimi 3.2 Flash 快速入门文档](#item-agent-engineer-6) ⭐️ 5.5/10
7. [Datasette 用 OTel 追踪慢 SQL](#item-agent-engineer-7) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [OpenAI 预告可编辑 AI 动画](#item-ai-daily-1) ⭐️ 5.3/10
2. [清华与生数科技推出灵巧手模型 DexWAM](#item-ai-daily-2) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [Codex rust-v0.180.0 发布](https://github.com/openai/codex/releases/tag/rust-v0.180.0) ⭐️ 7.8/10

OpenAI 发布 Codex \`rust-v0.180.0\`。\`codex exec\` 与 \`codex review\` 新增 \`--effort\`、\`--verbosity\`、\`--reasoning-summary\`，本地执行还可直接控制 service tier、审批 reviewer、web search 与 memory 读取。符合条件的 \`workspace-write\` 会话默认启用自动审批审查，并遵守显式 reviewer 选择与托管策略。Codex 现可跟踪长时间运行的 MCP 任务，并在 TUI 与 \`codex exec\` 展示实时进度；回合进行中也可新建会话、按名称或 ID 恢复线程或打开设置。

github · github-actions\[bot\] · 12月23日 01:47

**「设计要点」** 权限层将自动审批审查设为符合条件 \`workspace-write\` 会话的默认，同时让显式 reviewer 与托管策略优先。MCP 长任务以任务形式跟进，进度同步到 TUI、\`codex exec\` 与 app-server 客户端。

**「改了什么」** 相对 \`rust-v0.179.0\`，新增 MCP 长任务的跟踪与进度显示，并把审批审查默认值扩展到符合条件的 \`workspace-write\` 会话。本地 \`exec\`/\`review\` 的能力开关更细，回合运行中可切换会话，自动上下文压缩会先计入待处理的用户输入。

**标签**: `#runtime`, `#tools`, `#mcp`, `#permissions`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [Pydantic AI v2.84.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.84.0) ⭐️ 7.8/10

pydantic/pydantic-ai 发布 v2.84.0。工具离开当前 run 时，会记录到 \`ToolAvailabilityDeltaPart.tools\_removed\`，通知所有模型并拒绝后续调用；卸载后的 capability 在 compaction 之后仍保持工具撤回。新增 \`CompactionSurvival\(keep\_latest\_by=...\)\`，可按部件类型在 compaction 后保留最新 part；\`lifetime=&\#x27;run&\#x27;\` 把保留范围限制到记录它的 run。状态记录默认放在用户提示之前，可用 \`placement=&\#x27;append&\#x27;\` 改回追加；高于 \`sanitize\_messages\(max\_authority=...\)\` 的已存 \`SystemPromptPart\` 会降为 framed data。

github · dsfaccini · 12月22日 23:46

**「设计要点」** 工具层维护 run 内的可用性增量，并把撤回状态带过 compaction，避免压缩后旧工具重新暴露。权限上沿 authority 分级：capability 可用 \`with\_authority\(\)\` 降低工具定义权限，并通过 gate tool 提供工具；\`RepoContext\` 的嵌套指令文件按自身 authority 发送。

**「改了什么」** 相对上一版，新增工具撤回记录与 compaction 存活策略、状态记录默认位置、\`SystemPromptPart\` 按 authority 降级、capability 工具 gate，以及 Harness 与 Pax 1.0。Peers 改为围绕 \`PeerNetwork\`、\`PeerEndpoint\`、\`SqlitePeerNetwork\` 与持久执行重构；新增 Claude Opus 5.6、Claude Sonnet 5.6 与 Fish Audio 实时及转写模型支持。

**标签**: `#tools`, `#runtime`, `#memory`, `#prefix-cache`

---

<a id="item-harness-arch-3"></a>
### [FastMCP TS 1.21.0 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.21.0) ⭐️ 7.8/10

FastMCP TypeScript 发布 @prefecthq/fastmcp-ts@1.21.0。工具参数不通过 \`input\` schema 校验时，不再返回 JSON-RPC \`-32602\`，改为返回 \`isError\` 结果并逐字段点名出错项，模型能看清该改哪里再重试。\`client.callTool\(\)\` 的调用方改为收到 \`ToolCallError\`，\`callToolRaw\(\)\` 返回 \`isError: true\` 而不是抛错，服务端中间件 \`onCallTool\` 拿到不带 \`code\` 的普通 \`Error\`，OpenTelemetry span 记为 \`error.type=tool\_error\` 并记录校验消息（Valibot 等库可能把参数值带进消息）。

github · github-actions\[bot\] · 12月23日 15:17

**「改了什么」** 401 拒收 bearer token 时，\`WWW-Authenticate\` 一律带 \`error=&quot;invalid\_token&quot;\`，不再只限 \`remoteAuth\`，客户端能区分坏 token 和缺 token。\`OpenAISamplingAdapter\` 在请求与响应中都保留全部 assistant 文本块以及 tool call 旁的文字；类型检查不再依赖 \`@anthropic-ai/sdk\`、\`openai\`、\`@google/genai\`，传 \`openai\` 4 的客户端给该适配器成为类型错误。CLI 侧 \`fastmcp run server.ts\` 收到 SIGTERM/SIGINT 会等服务器退出，\`--reload\` 也等旧进程结束后再起新进程，且这个等待没有超时限制；\`.js\`/\`.mjs\` 服务器因信号崩溃时退出码改为 128 加信号编号。

**标签**: `#mcp`, `#tools`, `#runtime`

---

<a id="item-harness-arch-4"></a>
### [Cloudflare TEPD 拆分推理流水线](https://blog.cloudflare.com/tepd-disaggregation/) ⭐️ 7.3/10

Cloudflare 在 Workers AI 上把 tokenization 与视觉编码从 prefill/decode 中拆出，形成 tokenize-encode-prefill-decode（TEPD）四阶段服务架构，由自研 Rust 负载均衡器统一编排。Tokenizer 服务全部跑在 CPU 上，直接调用 vLLM 的 \`launch render\` 入口做 chat 模板与分词，不加载模型权重；整个生产部署只用 4 个单 GPU encoder 副本。该架构先在 DeepSeek-V4.1-Flash-1214 上实现并做基准，生产数据显示 p95 TTFT 降低 51.9%，每秒 prompt token 吞吐提升 24.2%，后续将推广到全部模型。

rss · Cloudflare AI · 12月23日 20:11

**「设计要点」** 拆分后每个阶段跨 pod 独立扩容，长文本负载可只加 tokenizer 容量，多图高分辨率负载则单独扩 encoder，不必连带扩昂贵的 prefill GPU。KV cache 仍由 Mooncake 跨 prefill pod 共享，配合 KV cache 感知路由，无需 session affinity 即可命中缓存，并顺带跳过已缓存请求的重复图像预处理与视觉编码。故障域也被切开：encoder 崩溃不会把整个 prefill pod 打下线，避免数分钟的权重重载与引擎初始化。

**标签**: `#runtime`, `#prefix-cache`, `#multimodal`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Anthropic 发布 Lean 形式化数学工具链](https://www.anthropic.com/research/tools-for-a-golden-library) ⭐️ 6.8/10

Anthropic 与量子拓扑学家 David Jordan 合作，发布用于大规模构建、测试和审计 Lean 形式化数学的工具链与仓库，先覆盖量子拓扑。仓库覆盖该领域的主要活跃方向，包括此前几乎未在 Lean 中出现的 cobordism hypothesis 与 geometric Langlands 证明。仓库列出 421 个 pinnacle 条目（385 个里程碑定理、36 个高关注猜想），下接 1,819 个已证定理和 58 个相关猜想，落在 24,957 个定义、356,248 个 Lean 文件和约 7,700 万行代码上。项目使用 Claude Opus 5.5、Claude Opus 5.6 和 Claude Fable 5.2 编写 Lean 代码，并在不同阶段让这些模型互相协调。

rss · Anthropic Research · 12月23日 00:00

**「为什么重要」** 作者认为，形式化数学的风险更多落在定义和定理陈述上：Lean 内核能机械检查证明，却查不出翻译时被悄悄加强的前提或被弱化的结论。项目把共享定义库、构建工具和审计记录放在一起，对做形式化数学 Agent 与 eval 的团队有直接参考价值。

**「可关注」** 可关注：把定义和定理陈述从证明中拆出来单独审计；Lean 内核只验证明，无法判断它证的还是不是原题。

**标签**: `#formal-verification`, `#lean`, `#eval`, `#harness`

---

<a id="item-agent-engineer-2"></a>
### [AlienLab 发布反事实定律发现基准](https://huggingface.co/papers/2612.37602) ⭐️ 6.5/10

Hugging Face Daily Papers 收录 AlienLab，一个评测 agent 能否靠自己做实验发现科学定律的基准：用射线追踪搭建 116 个 3D 实验室，覆盖物理、化学、生物、地球科学的大学水平实验，每个实验室 3 个实例，共 348 个。每个实例把 1 到 3 条真实定律替换为 agent 未知、评测方已知的「异星定律」，agent 需要操作仪器，并从图像观测异星定律影响的每个结果。判定不只看预测：摘要称只有当 agent 的假设能预测 held-out 测试时，定律才算 grounded，但提供的内容在此处截断。条目给出 29 个 upvotes，未见成绩、代码或复现数据。

rss · Hugging Face Daily Papers · 12月23日 00:00

**「为什么重要」** 现有 agent 基准多考预测或问答，AlienLab 把「发现」落到操作仪器、读图像、再用留出测试验证假设这条链上。它离 coding agent 的日常工作较远，目前公开信息也缺结果与代码，可参考的只有任务设计。

**「可关注」** 可关注：这类基准要求 harness 支持图像观测和多轮实验操作，且判分要求假设能预测 held-out 测试，比一次性答案匹配更难糊弄。

**标签**: `#eval`, `#agent-benchmark`, `#scientific-discovery`

---

<a id="item-agent-engineer-3"></a>
### [Datasette Agent 0.8a0 修复后台代理工具权限](https://github.com/datasette/datasette-agent/releases/tag/0.8a0) ⭐️ 6.3/10

\`datasette-agent\` 发布 0.8a0。\`datasette agent chat\` 新增 \`--internal path/to/internal.db\`，可以把对话记录写入指定数据库；如果运行中的 Datasette 服务使用同一文件，对话会列在 \`/-/agent\` 下，且只对发起该对话的 actor 可见（\#64），对话列表也显示每条对话所用的模型。后台代理过去会拿到全部已注册工具、忽略 \`required\_permission\`，现在只提供其 actor 有权使用的工具。另修两处界面问题：窄屏下标题逐字母换行改为截断长模型名，浏览器前进或后退回到对话时面板卡在 &quot;Loading...&quot;（\#62）。这是 alpha 版本，影响面集中在 Datasette Agent 用户。

github · simonw · 12月23日 11:06

**「为什么重要」** 后台代理的工具供给从“全量注册”改为按 actor 权限过滤，等于把权限检查落到运行时代理这一层。对话写入数据库并挂到 \`/-/agent\` 后，记录可随 actor 归属检索。该修复和持久化都来自 alpha 版，尚未看到对现有部署的兼容性验证。

**「可关注」** 可关注：给代理后台任务喂工具时，如果直接读注册表、不过 \`required\_permission\`，权限模型就被整层绕过；这是做 harness 时值得自测的一处检查位。

**标签**: `#coding-agent`, `#permissions`, `#memory`

---

<a id="item-agent-engineer-4"></a>
### [MiniSkydive 提出免训练全双工 CUA 架构](https://huggingface.co/papers/2612.35593) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 MiniSkydive，一篇面向实时桌面计算机使用 Agent（CUA）的免训练全双工架构工作，收录页显示 84 次赞同。论文把连续的音视频感知与动作执行解耦，使 Agent 能在用户说话时主动行动，并即时响应打断；同时用共享上下文统一 System 1 快速执行与 System 2 慢速推理。作者指出，现有开源 CUA 仍为回合制且依赖重量级推理，难以满足实时要求，而 MiniCPM-o 4.5 这类全双工多模态模型主要面向语音对话，桌面任务表现不足。摘要在第三项核心设计处被截断，目前没有基准数据、延迟指标或代码链接。

rss · Hugging Face Daily Papers · 12月23日 00:00

**「为什么重要」** 实时桌面协作要求 Agent 边看边听边动手，回合制加重量级推理的路线在结构上撞墙。MiniSkydive 把感知流和动作执行拆开，又让快慢两套推理共享同一份上下文，这是一条不靠再训练改架构的思路；但效果是否成立，还要等完整论文的数据。

**「可关注」** 可关注：解耦连续音视频感知与动作执行、并用共享上下文串起快慢推理，是避开训练成本又不退回回合制的可行切法；在拿到基准与延迟数字前，先把它当作架构参照而非可复现方案。

**标签**: `#orchestration`, `#computer-use-agent`, `#real-time-agent`

---

<a id="item-agent-engineer-5"></a>
### [AuroRUA 用反思微调训练机器人操作 Agent](https://huggingface.co/papers/2612.31345) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026 年 12 月 23 日收录论文 AuroRUA，当前获得 21 个 upvote（点赞）。作者提出一套 harness（任务运行框架），用互补的工具集同时提供感知与执行两条路径，并让工具集保持易学。训练端提出 reflective fine-tuning（ReF^2T），让模型从自身犯错后的恢复轨迹中学习；与从任务开头就无引导探索相比，该方法会引导模型从哪里开始探索，被截断的摘要在此中断。摘要未给出基准数字、对比基线、代码链接或评测协议，也未见它对编码类 agent 的直接评测。

rss · Hugging Face Daily Papers · 12月23日 00:00

**「为什么重要」** 它给出两个可迁移的工程思路：工具集要“互补”，即同一环节留两条可选路径；自训练要学习失败后的恢复轨迹，而不是无引导探索。目前可验证的只有方法描述与 21 个 upvote；论文任务域是机器人操作与 VLM，对 coding agent 与 harness 的实际收益尚未证实。

**「可关注」** 可关注：ReF^2T 的设计要点是从 agent 自己的错误恢复片段里取监督信号，并指定探索起点；如果你的 harness 已经在保存失败重试轨迹，这两点可以对照自己的 trace 数据结构检查一遍。

**标签**: `#harness`, `#eval`, `#orchestration`, `#robotics`, `#self-training`

---

<a id="item-agent-engineer-6"></a>
### [Kimi 3.2 Flash 快速入门文档](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) ⭐️ 5.5/10

Hacker News 出现一条指向 Moonshot Kimi 3.2 Flash 官方快速入门文档的提交，链接路径为 \`kimi-k3-2-flash-quickstart\`，评论还引用了官方博客 \`kimi.ai/blog/kimi-k3-2-flash\`。当前材料只有模型名和讨论，未见基准分数、架构说明、价格或推理成本的公开数字。评论追问参数规模与架构（是否 MoE、激活参数量、是否使用 engram），以及官方公告提到的 browser use 用了哪些工具；这条 Hacker News 提交的作者备注提到，官方限制清单里列有「Scope overreach」。

hackernews · ma2kx · 12月23日 06:27 · [社区讨论](https://news.ycombinator.com/item?id=51019176)

**「为什么重要」** 新的 flash 档模型会进入 harness 的成本敏感路由选项。但在拿到基准、上下文长度和定价之前，无法判断它与现有模型相比处在什么位置。

**「可关注」** 可关注：接入前先读官方博客的完整限制清单，确认「Scope overreach」在 agent 循环里具体指什么，以及是否会增加不必要的工具调用。

**「评论」** 讨论基本是猜测，没有数据。有评论认为中国实验室算力吃紧、靠蒸馏弥补，并推测 2027 年第二、三波模型可能重回 SOTA；也有人认为 flash 档的目标是可负担的快速推理，不必对标前沿。前一天已有更大的讨论串。

**标签**: `#coding-agent`, `#model-release`, `#inference-cost`, `#eval`

---

<a id="item-agent-engineer-7"></a>
### [Datasette 用 OTel 追踪慢 SQL](https://simonwillison.net/2026/Dec/22/opentelemetry-traces/) ⭐️ 5.5/10

Simon Willison 在 2026-12-22 的短文中指向 Alex Garcia 的 Datasette Advent Day 22 视频。Alex Garcia 今年早些时候已为 Datasette 加入 OpenTelemetry 支持，并在视频中用该支持定位一个基于 700 万行航班数据的 dashboard 中的慢 SQL 查询，随后加索引修复。视频还演示三个插件，均由 Alex Garcia 开发：datasette-otel-viewer 用于本地调试 trace，datasette-otel-otlp-exporter 用于发往 OTLP 端点，datasette-otel-file-exporter 用于把 trace 导出为 JSON 或 Parquet，可写入本地或 S3。原文是短文，没有给出查询耗时改动前后的数据。

rss · Simon Willison · 12月22日 23:58

**「为什么重要」** 这次已发生的，是一套 Web 端 SQL 界面的观测接入：本地 viewer、OTLP 上报、文件导出三条路径各有独立插件。同样的做法能否直接搬到 agent 的工具调用与数据库查询追踪，目前还没有公开数据支撑。

**「可关注」** 可关注：把 trace 的本地查看、OTLP 上报、JSON/Parquet 写入磁盘拆成三个小插件，接口边界清晰，可作轻量 harness 接入 OpenTelemetry 的参照。

**标签**: `#observability`, `#opentelemetry`, `#datasette`, `#debugging`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [OpenAI 预告可编辑 AI 动画](https://openai.com/index/animating-worlds) ⭐️ 5.3/10

OpenAI 在官方博客发布「Animating worlds」页面，称内容是对「艺术家如何用 AI 创建并打磨完全可编辑动画」的更深入预览。目前页面只有这一句说明，没有模型名称、发布日期、能力细节和可用范围。可核实的新信息为零，需等正文发布后才能判断。

rss · OpenAI Blog · 12月23日 00:00

**标签**: `#model`, `#product`, `#lab`

---

<a id="item-ai-daily-2"></a>
### [清华与生数科技推出灵巧手模型 DexWAM](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651082444&amp;idx=3&amp;sn=182b3e35393a3ddcdd4e0d89f9a177b4) ⭐️ 5.0/10

清华大学与生数科技联合推出面向灵巧操作的基础模型 DexWAM，使用约 5 万小时第一视角人类操作数据预训练，再以少量真机示范适配目标任务。团队采用三阶段训练框架，把未来视觉预测与灵巧动作生成结合，并将人类视频经筛选、动作重定向、对齐和分层语言标注后转为训练样本。报道给出论文、项目主页、GitHub 和 Hugging Face 链接，称模型权重与后训练代码已公开。

rss · 机器之心 · 12月23日 04:11

**「为什么重要」** 灵巧手训练长期受限于仿真环境难以完整复现真实物体属性，真机示范又面临采集成本高、遥操作复杂的问题。DexWAM 尝试用大规模第一视角人类视频补足操作经验，并公开权重与后训练代码，为这条路径提供可复现的样本。

**「可关注」** 可关注：DexWAM 已公开模型权重与后训练代码，可查看其手部动作重定向、视频对齐和三阶段训练流程。

**标签**: `#model`, `#open-source`, `#lab`

---
{% endraw %}
