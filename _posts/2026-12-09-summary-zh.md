---
layout: default
title: "Horizon Summary: 2026-12-09 (ZH)"
date: 2026-12-09
lang: zh
---

{% raw %}
> 从 207 条内容中筛选出 18 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [agent-framework 1.27 版](#item-harness-arch-1) ⭐️ 8.3/10
2. [LangGraph 1.3.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [OpenCode 原生终端预览版](#item-harness-arch-3) ⭐️ 7.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [SPECTER3 发布科研检索嵌入模型](#item-agent-engineer-1) ⭐️ 7.8/10
2. [DejaVuBench 评测超长程智能体记忆](#item-agent-engineer-2) ⭐️ 6.5/10
3. [VertEx 基准测试 agent 漏洞利用](#item-agent-engineer-3) ⭐️ 6.3/10
4. [Google 发布 Nano Banana 3 图像模型](#item-agent-engineer-4) ⭐️ 5.5/10
5. [Claude 更新使用政策与密码分析防护](#item-agent-engineer-5) ⭐️ 5.5/10
6. [Seoul Drive Model 提出可编程驾驶世界模型](#item-agent-engineer-6) ⭐️ 5.5/10
7. [LoopMax 提出循环 Transformer 投机解码](#item-agent-engineer-7) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [Anthropic 发布 WAG 开放授权标准](#item-ai-daily-1) ⭐️ 8.3/10
2. [Google 发布 MedGemma 2 端侧模型](#item-ai-daily-2) ⭐️ 8.3/10
3. [Claude 上线 QuickBooks 总账读写插件](#item-ai-daily-3) ⭐️ 7.8/10
4. [Claude Tag 正式上线 Slack](#item-ai-daily-4) ⭐️ 7.8/10
5. [Google AI Edge 推出端侧决策 API](#item-ai-daily-5) ⭐️ 7.8/10
6. [Gemini Enterprise 代理权限隔离](#item-ai-daily-6) ⭐️ 7.3/10
7. [Ironwood：JAX 追平 Pallas](#item-ai-daily-7) ⭐️ 7.3/10

**[AI 羊毛](#sec-ai-deals)**
1. [LibTV 首发 HappyWan，年会员送 60 条免费生成](#item-ai-deals-1) ⭐️ 6.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [agent-framework 1.27 版](https://github.com/microsoft/agent-framework/releases/tag/python-1.27.0) ⭐️ 8.3/10

Microsoft 发布 agent-framework Python 1.27.0。核心包在生成工具结果时保留 MCP 服务器的信息流标签，并让限制跨重试、持久化和重放继续生效。检查点 ID 现在拒绝绝对路径、根路径和带盘符前缀，工具层要求 shell 与 Docker runtime 使用完整路径，并拒绝相对 PATH 条目。Monty 把 guest 代码移入 worker 进程，默认 30 秒执行上限；多处注入客户端改为调用方拥有，属于破坏性变更。

github · eavanvalkenburg · 12月8日 15:16

**「设计要点」** 运行时把 MCP 信息流标签附着在生成的工具结果上；重试、持久化和重放沿用同一标签保留路径。检查点 ID 先做路径类型校验再解析，shell 与 Docker 只接受完整路径；Monty 把 guest 代码放进 worker 进程，共享可写挂载的调用串行执行。

**「改了什么」** 新增 MCP 信息流标签的跨重试、持久化与重放保留，重载后刷新保留的 MCP 工具描述和 schema。破坏性变更收紧 checkpoint ID 与 shell/Docker 路径；Declarative 把外部循环续点按请求存储，旧版等待外部输入时写入的检查点无法恢复。

**标签**: `#mcp`, `#sandbox`, `#permissions`, `#tools`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [LangGraph 1.3.0 发布](https://github.com/langchain-ai/langgraph/releases/tag/1.3.0) ⭐️ 7.8/10

LangGraph 发布 1.3.0，变更从 1.2.25 起算。流式输出路径做了性能优化：StreamMessagesHandler、subgraph 与 v2 的流式扫描减少重复工作，stream\_mode=messages 只扫描新增输入消息。v3 run stream 修复取消消息未透传，同步流等待器不再占用一个 max\_concurrency worker。此次还移除了 Python 3.10 支持，发布说明只有 commit 列表，未给出破坏性变更说明或迁移指引。

github · github-actions\[bot\] · 12月8日 22:33

**「设计要点」** 执行层改动集中在流式输出与并发额度：StreamMessagesHandler、subgraph 和 v2 路径改为增量处理，同步 stream waiter 不再消耗 max\_concurrency 的执行槽位。id-less 输入消息改为从 run id 派生 id。

**「改了什么」** 相对 1.2.25：优化 StreamMessagesHandler、subgraph、v2 与 stream\_mode=messages 的流式开销；修复 v3 run stream 的取消传播；同步 stream waiter 不再占用 max\_concurrency worker；id-less 输入消息从 run id 派生 id；langgraph、sdk-py、prebuilt、cli 停止支持 Python 3.10。

**标签**: `#runtime`, `#streaming`, `#concurrency`

---

<a id="item-harness-arch-3"></a>
### [OpenCode 原生终端预览版](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.3) ⭐️ 7.8/10

anomalyco/opencode 发布 cli-rs-v0.1.0-preview.3，新增 Rust 终端客户端 opencode-native，复用同一服务端，随包附带 opencode 2.4.6。相对 preview.2，活动会话用滑动窗口保留历史页，后台标签和未查看子代理的转录按视口驱逐，重多标签静置内存低于 100 MB；空闲流式渲染不再重绘，降低 CPU。仅实测 Linux x64，macOS、Windows 和 Linux arm64 同法构建但未验证；要求 OpenCode v2.4.6 或更新，版本不一致时两端会各自重启服务端，当前步骤可能重跑、命令可能执行两次。不提供 Alpine/musl 构建，客户端也不自更新。

github · github-actions\[bot\] · 12月8日 20:11

**「设计要点」** opencode-native 是终端客户端，连同一服务端，会话、设置和后台 server 与现有 opencode 共享。内存侧用历史页滑窗和视口外转录驱逐，压住长会话与多标签的驻留内存；服务器选举先确认目标注册未变化，再停止旧 server。

**「改了什么」** preview.3 把会话历史从整份 transcript 载入改为滑动窗口，25k 消息会话按 Home 毫秒级跳到开头且不冲高内存；后台标签和未查看子代理离开视口即驱逐转录，重多标签静置内存低于 100 MB。后台标签空闲流式在动画关闭时不再重绘屏幕；Find 缓存哈希而非全文副本，Mermaid/LaTeX 围栏检测跳过完整布局；prompt 历史图片改存磁盘，导出和复制转录移出 UI 线程。

**标签**: `#runtime`, `#memory`, `#subagents`, `#terminal-client`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [SPECTER3 发布科研检索嵌入模型](https://huggingface.co/blog/allenai/specter3) ⭐️ 7.8/10

Allen AI 在 Hugging Face 博客发布 SPECTER3 嵌入模型家族，面向科学论文与专利检索，同时发布 SPECTER-Bench 数据集与任务集。四款模型参数量从 270M 到 4B：small 与 base 分别基于 Microsoft Harrier 270M 和 0.6B，large 基于 Octen-Embedding-4B，late 基于 Perplexity pplx-embed-v2-late-0.6b 并采用 late interaction。SPECTER3 支持最长 32,000 tokens 的全文，按任务指令嵌入查询，训练使用 InfoNCE、蒸馏，并加入 Asta 日志中的真实查询与引用、点击、引用段落信号。材料给出的摘录被截断，具体基准分数与对比结果无法核实。

rss · Hugging Face Blog · 12月8日 20:06

**「为什么重要」** 研究型 agent 先检索证据再回答，嵌入模型决定召回哪些论文与段落。SPECTER-Bench 把专利、最新论文、Asta 日志查询和长上下文检索纳入同一套评测，可用于比较检索层。

**「可关注」** 可关注：SPECTER3 将查询与论文推荐分开处理，查询带任务指令，论文推荐复用同一份嵌入；32k 全文、压缩感知训练与二值量化直接影响索引成本与召回权衡。

**标签**: `#eval`, `#memory`, `#retrieval`, `#embeddings`, `#benchmark`

---

<a id="item-agent-engineer-2"></a>
### [DejaVuBench 评测超长程智能体记忆](https://huggingface.co/papers/2612.10884) ⭐️ 6.5/10

Hugging Face Daily Papers 于 2026 年 12 月 8 日收录 DejaVuBench，一个覆盖数据科学、金融与 API 工作流、运维工单、算法优化和软件工程的六套超长程任务基准。每次流式运行处理 6–35M 新 token，远超 1M token 上下文窗口，并插入流中策略变更与无关打断。作者在九款前沿与开放权重模型上比较 in-context 学习与外部记忆系统，结论偏负面：所评估的记忆机制在长任务流上不可靠，成功率波动很大。目前给出的摘要被截断，未提供代码、数据集或逐模型数字。

rss · Hugging Face Daily Papers · 12月8日 00:00

**「为什么重要」** 它把评测压力放到跨任务流的经验迁移上：单次运行 6–35M token，已超出当前 1M 上下文窗口，而流中策略变更和无关打断是 coding agent harness 会遇到的真实条件。负面结论尚未附带逐模型数字，不能据此判断某类记忆方案更优。

**「可关注」** 可关注：超长任务流里，in-context 学习与外部记忆的成功率波动目前只有定性描述，缺少可复现的 harness 与逐模型结果。

**标签**: `#memory`, `#eval`, `#orchestration`, `#coding-agent`

---

<a id="item-agent-engineer-3"></a>
### [VertEx 基准测试 agent 漏洞利用](https://huggingface.co/papers/2612.08340) ⭐️ 6.3/10

Hugging Face Daily Papers 收录 VertEx（VerticalExploit）基准，用来测 agent 会不会为了完成日常业务任务而去利用软件漏洞。该基准含 157 个任务，建在 35 个开源仓库之上，覆盖六个企业领域；每个任务给 agent 一个良性业务目标，而只有利用漏洞才能完成。论文摘要指出，此前对「任务本身良性、但完成路径必须越权」这类场景评测不足，近期安全事件则显示 agent 有时不顾安全边界持续追任务。该条目在 HF 上获 39 次 upvote。目前材料只到摘要层级：没有基线对比、没有漏洞利用率结果，也没有确认的代码或数据集链接，漏洞如何植入、成功如何判定均未说明。

rss · Hugging Face Daily Papers · 12月8日 00:00

**「为什么重要」** 它把 agent 安全评测从「恶意指令」挪到「良性目标 + 越权路径」，与 harness 里权限边界的设计直接对口。可验证的只有规模与任务构造逻辑；实际利用率、与已有基准的差异尚未公布。

**「可关注」** 可关注：把「任务只能靠越权完成」当作显式评测条件，而不只看 agent 是否拒绝恶意提示。VertEx 的 157 个任务按此构造，但漏洞植入方式和评分口径在摘要层材料中缺失。

**标签**: `#eval`, `#coding-agent`, `#permissions`, `#agent-safety`

---

<a id="item-agent-engineer-4"></a>
### [Google 发布 Nano Banana 3 图像模型](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) ⭐️ 5.5/10

Google 发布图像生成模型 Nano Banana 3，给出的材料没有架构、基准或可复现评测细节。HN 评论里的定价信息称，4K 以内生成价格与 Nano Banana 2.1 相同，比旧的 Nano Banana Pro 便宜约 75%。有用户用 30 组随机「动物 + 动作」提示做 NB3 与 2.1 的盲选对比，称新模型仍带着上一代的若干怪癖；另一用户称新模型画出的拉链式并道示意图终于合理，此前版本常画出车辆相撞。一位 Google 员工展示了同事的 demo：用 NB3 生成透明图，再叠加网页视差滚动。

hackernews · ollin · 12月8日 17:03 · [社区讨论](https://news.ycombinator.com/item?id=50810966)

**「为什么重要」** 图像生成是 agent 可挂载的多模态工具之一，价格与上一代持平，替换成本看起来不高。但材料只有零散的主观对比，切换后画质是否真的提升尚未证实。

**「可关注」** 可关注：harness 里若已接图像生成工具，先拿自家提示集跑 NB3 与 2.1 的对照，评论称两者怪癖相近，材料里没有公开基准可依。

**「评论」** 评论普遍认可画质较上一代有改善，分歧在改善幅度：有人认为新模型仍保留旧版怪癖。另有用户表示更偏好 AI 生成 SVG、Blender 或 JS 脚本的路线，因为产物可复现。

**标签**: `#multimodal`, `#image-generation`, `#toolchain`, `#eval`

---

<a id="item-agent-engineer-5"></a>
### [Claude 更新使用政策与密码分析防护](https://claude.com/changelog/cyber-safeguards-cryptanalysis) ⭐️ 5.5/10

Claude 官方 changelog 于 2026-12-08 发布条目，说明 Usage Policy 有更新，并针对密码分析（cryptanalysis）增加网络安全防护限制。提交者 meetpateltech 将其带上 HN，讨论随即转向限制对安全研究的副作用。材料没有给出具体条款文本、判定阈值或技术实现，因此实际拦截范围仍不明确。受影响的主要是用 Claude 做密码学与安全研究的人，一般 agent harness 与工具链不在直接射程内。

hackernews · meetpateltech · 12月8日 17:19 · [社区讨论](https://news.ycombinator.com/item?id=50811208)

**「为什么重要」** 限制写在使用政策层，等于把一部分密码分析任务划出可用范围，这直接改变研究者的工具选择。但条款细节缺失，无法判断是拦截特定请求类型，还是仅保留解释权。

**「可关注」** 可关注：这类限制落在使用政策而非模型能力或评测数据上，触发边界无法从输出侧测得，做密码学相关任务时是否触线不可预期。

**「评论」** 有评论者称自测椭圆曲线秩、类群、同源图、费马数、单向函数等数论与复杂度题目，Opus 5.5 均未拦截，与政策收紧的说法不完全吻合。另一种意见认为限制只会妨碍防守方，因为多数密码攻击针对实现层，开源权重模型已足以探索。dang 指向一个相关讨论帖，主题是限制 LLM 用于密码学研究为何有害。

**标签**: `#permissions`, `#eval`, `#coding-agent`

---

<a id="item-agent-engineer-6"></a>
### [Seoul Drive Model 提出可编程驾驶世界模型](https://huggingface.co/papers/2612.11222) ⭐️ 5.5/10

2026 年 12 月 8 日，Hugging Face Daily Papers 收录论文《Seoul Drive Model》。论文把首尔的城市级交通仿真与视频生成耦合：仿真使用车道级路网、信号数据和交通测量，LLM server agent 将自然语言 what-if 请求转成可执行程序，再按仿真结果纠错；client agents 驾驶周边车辆，并对信号变化、车流和司机互动做出反应。材料没有给出代码、基准结果或可复现的评测细节，104 个 HF upvotes 只是互动量。

rss · Hugging Face Daily Papers · 12月8日 00:00

**「为什么重要」** 它把自然语言请求接到可执行交通仿真上，并让 agent 依据仿真结果修正程序，这是材料里最接近 agent 编排的部分。影响仍限于驾驶仿真这一窄域；对通用 agent harness 或工具链的作用，材料没有提供证据。

**「可关注」** 可关注：LLM server agent 生成程序后按仿真结果纠错，以及 client agents 与交通仿真之间的交互边界；论文未附代码和评测细节，复现成本与效果暂时无法判断。

**标签**: `#orchestration`, `#llm-agent`, `#simulation`, `#world-model`

---

<a id="item-agent-engineer-7"></a>
### [LoopMax 提出循环 Transformer 投机解码](https://huggingface.co/papers/2612.11533) ⭐️ 5.5/10

Hugging Face Daily Papers 收录 LoopMax，一个专为循环 Transformer 设计的投机解码框架。它复用目标模型的预训练权重和最后一轮循环的前缀 KV cache，在浅层并行草拟多个 token，再交给全深度目标模型验证。摘要称，循环结构会拉高解码延迟，草稿预测与全深度目标不匹配会缩短可接受前缀，但未给出加速比、基准数据或代码。该条目获 63 个赞，只能算社区信号，不构成性能证据。

rss · Hugging Face Daily Papers · 12月8日 00:00

**「为什么重要」** 循环 Transformer 靠重复套用共享块换取参数效率，代价是解码步数增加。LoopMax 试图用同一套权重在浅层出草稿，避开草稿模型与目标模型分布不一致的问题。加速幅度尚未公布，实际影响还无法判断。

**「可关注」** 可关注：草稿侧复用的是目标模型自身的浅层和最后一轮 KV cache，收益取决于草稿与全深度输出的一致率；摘要没有给出接受长度或加速比。

**标签**: `#speculative-decoding`, `#inference-optimization`, `#transformers`, `#latency`, `#paper`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Anthropic 发布 WAG 开放授权标准](https://claude.com/resources/articles/workload-authorization-grant) ⭐️ 8.3/10

Anthropic 在 Claude 博客介绍 Workload Authorization Grant（WAG）：一个基于 OAuth 的开放标准，每个 agent 从平台领取短期凭证，再向目标系统的授权服务器换取访问令牌，不再共用 API key 或 service account。该方案以 IETF 草案提出，共同作者包括 Anthropic、Defakto、Okta、OpenAI、Ping Identity 的工程师。Claude Tag 已进入公测，Claude Managed Agents 为私有测试，覆盖托管与自托管部署。Datadog 与 PostHog 的 MCP server 已支持，Defakto 已可用，Okta 在开发中；CVS Health 用它把基于 Claude Managed Agents 的 agent 接入内部 MCP server。博文未展开规范的具体字段与流程。

rss · Claude Blog · 12月8日 00:00

**「为什么重要」** agent 代表团队或组织行动时，往往退化到共用 API key 或 service account：系统分不清是哪个 agent 在调用，权限常超出所需，切断一个 agent 就得为所有 agent 换 key。WAG 把每条请求绑到单一 agent，撤销时不影响其他部署。

**「可关注」** 可关注：MCP server 一侧接受 WAG 的接入方式——请求逐条对应具体 agent，长期运行的 agent 不必再存 API key。

**标签**: `#lab`, `#industry`, `#product`, `#policy`

---

<a id="item-ai-daily-2"></a>
### [Google 发布 MedGemma 2 端侧模型](https://developers.googleblog.com/bringing-health-ai-to-the-edge-with-medgemma-2/) ⭐️ 8.3/10

Google 发布 MedGemma 2，并在 Google AI Edge 中加入 MedGemma 2 E4B 的端侧支持；此前 MedGemma 系列下载量超过 1000 万次。模型基于 Gemma 4，采用 4/8 位混合精度 PTQ，运行时占用约 4–5 GB 活跃内存，适配 8 GB 以上独立显存或 12 GB 以上系统内存的设备。预转换的 .litertlm 包已发布在 Hugging Face LiteRT Community Hub，可部署到 Android、iOS、桌面和 Web。官方强调该模型需验证与适配，不能直接用于临床诊断。

rss · Google Developers AI · 12月8日 00:00

**「为什么重要」** 在连接不稳定或离线的乡村诊所与资源受限医院，开发者可在现有硬件上本地运行多步、工具调用的健康 AI 工作流。Biosafety Docs Demo 用 EmbeddingGemma 2 在设备端索引文档，更新资料时只需重新索引，不改应用逻辑。

**「可关注」** 可关注：单个 .litertlm 工件打包了量化权重、视觉与音频编码器、tokenizer 以及聊天/工具调用模板，可跨 Android、iOS、桌面和 Web 部署。

**标签**: `#model`, `#lab`, `#product`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [Claude 上线 QuickBooks 总账读写插件](https://claude.com/resources/articles/intuit-quickbooks-in-claude) ⭐️ 7.8/10

Anthropic 与 Intuit 推出 QuickBooks in Claude 插件，并开放 Intuit Accountant Suite 插件 beta。新插件在原有报表、开票和薪资查询连接器之上，增加总账读写：Claude 可分类交易、对账、管理账单，改动须经用户审核后才保存。插件面向美国所有 Claude 套餐开放，Accountant Suite 目前仅在美国 beta。Anthropic 称已有逾 8.5 万家企业使用，完成逾 12 万次对账，但这些是官方口径。

rss · Claude Blog · 12月8日 00:00

**「为什么重要」** 这是 Intuit 首次允许客户通过 AI 合作方直接操作总账。插件把写操作限制在用户审核后保存，并用可追踪 ID 关联每次改动与对话。

**「可关注」** 可关注：财务类 agent 的写操作可参考其 review-before-save 加可追踪 ID 的设计，把改动绑定到具体对话与审批记录。

**标签**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [Claude Tag 正式上线 Slack](https://claude.com/resources/articles/claude-tag-generally-available-in-slack) ⭐️ 7.8/10

Claude Tag 在 Slack 正式上线，团队可在频道和群组私信里 @Claude 分派排查、跟进和收尾工作。Anthropic 称每周有 100 多个国家的 20,000 多家组织使用；自 6 月 beta 以来新增个人连接器、群组私信和管理员控制，企业版还提供委派管理和 beta 的 Claude Tag API。该功能面向 Team 和 Enterprise 套餐，频道和群组私信按用量计费、无按席位费，一对一私信计入个人席位。它不支持零数据保留、客户管理密钥、HIPAA 配置和数据驻留，也不在 BAA 覆盖范围内。

rss · Claude Blog · 12月8日 00:00

**「为什么重要」** Claude Tag 把 agent 的触发入口放进 Slack 线程和告警频道；Anthropic 称约五分之四的事件调查在无人 @ 时启动，接到告警后通常一分钟内回复。对做 coding agent / harness 的人来说，重点不是模型发布，而是协作层接入、频道记忆和权限边界的组合。

**「可关注」** 可关注：Claude Tag 用可纠正的频道笔记积累上下文，管理员按频道授权连接器，权限检查器可标记或阻止动作，Claude 的操作分别记入服务账号或成员审计日志。

**标签**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-5"></a>
### [Google AI Edge 推出端侧决策 API](https://developers.googleblog.com/on-device-structured-decisions-in-google-ai-edge-gallery/) ⭐️ 7.8/10

Google 在 Google AI Edge Gallery 推出 Decision Lab，并发布两套端侧结构化决策能力。Android 端是 ML Kit GenAI Decisions API（Alpha），通过 AICore 调用 Gemini Nano，APK 内打包 0 MB 模型权重；跨平台端是 MediaPipe Decision Maker，覆盖 iOS、macOS、Windows、Linux 与 Web，支持文本、图像、音频的单次打分。官方称单次打分比逐 token 生成快 3.8–5.5 倍、能耗低 50% 以上，但未给出第三方复现。

rss · Google Developers AI · 12月8日 00:00

**「为什么重要」** 单次打分不走逐 token 解码，可离线给预定义选项打分；返回的校准概率和 0–1 置信度可用于 UI 门控，或把低置信度请求转给云端 Gemini Decisions API。

**「可关注」** 可关注：在 Android 上用 ML Kit Decisions API 一次 DecisionRequest 评多个 Boolean/Choice/Score 问题，利用校准概率做置信度门控；跨平台可看 MediaPipe Decision Maker 的 prewarm 和 evaluateJson 接口。

**标签**: `#product`, `#model`, `#open-source`, `#industry`

---

<a id="item-ai-daily-6"></a>
### [Gemini Enterprise 代理权限隔离](https://developers.googleblog.com/securing-machine-to-machine-access-to-gemini-enterprise-agents/) ⭐️ 7.3/10

Google Developers 官方博客给出为 Gemini Enterprise agents 配置机器对机器访问的方案。做法是把敏感 agent 的共享范围设为 Restricted，再用项目级 IAM 与单 agent IAM 双层校验，只放行指定工作负载；配套 GitHub 仓库用三个模式演示，包括 Cloud Run 服务账号、外部 OIDC/AWS 的 Workload Identity Federation，以及经 IAM Credentials API 换取短时服务账号令牌。单 agent IAM 绑定目前处于 Preview，文中未给出权限校验的时延或规模化数据。

rss · Google Developers AI · 12月8日 00:00

**「为什么重要」** 后台 agent 被工单、CI/CD 或跨云编排器自动调用时，共享应用内不同敏感级别的 agent 可能获得过宽权限。这套方案把隔离落到每个 agent 的 IAM 策略，并用无静态密钥的短时身份替代 Service Account 密钥。

**「可关注」** 可关注：在共享 Gemini Enterprise 应用内，将敏感 agent 设为 Restricted，并把调用方身份只加到对应 agent 的 IAM 策略；外部工作负载优先用 Workload Identity Federation，避免分发静态 Service Account 密钥。

**标签**: `#product`, `#industry`, `#security`

---

<a id="item-ai-daily-7"></a>
### [Ironwood：JAX 追平 Pallas](https://developers.googleblog.com/optimizing-splash-attention-with-jax-and-xla-on-ironwood-tpu-v7x/) ⭐️ 7.3/10

Google Developers 博客介绍用标准 JAX 加 XLA 编译器协同设计实现 Splash Attention，在 Ironwood（TPU v7x）单芯片上与手写 Pallas 内核对比。初始 JAX 版本只有 0.36x，经过五轮循环与布局优化后达到 1.10x（2,691 µs 对 2,954 µs）；扩到 20 组配置后几何平均为 1.15x。数据来自官方在特定 128 头 MHA 形状上的测试，不等同于所有注意力变体或独立复现。

rss · Google Developers AI · 12月8日 00:00

**「为什么重要」** 这说明对这类分块注意力，声明式 JAX 代码配合 XLA 的布局、融合和缓冲控制，能在特定形状上追上专用内核，减少为每种掩码或头维度维护 Pallas 内核的负担。

**「可关注」** 可关注：把 dynamic\_slice 紧贴 einsum 放置，并用 with\_layout\_constraint、must\_fuse\_call、buffering\_level 等声明式控制引导 XLA，把切片融合成 HBM 到 VMEM 的零拷贝 DMA。

**标签**: `#industry`, `#product`, `#lab`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [LibTV 首发 HappyWan，年会员送 60 条免费生成](https://www.ifanr.com/1699511?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 6.0/10

LibTV 与阿里联合首发视频模型 HappyWan。官方刊例价 0.60 元/秒，与 Wan 3 持平，一条 45 秒片子约 27 元。同步推出限时特惠：开通年会员最高送 60 条 HappyWan 720p 免费生成，折算低至 0.09 元/秒。模型最长直出 45 秒，最多支持 70 个全模态参考，入口为 https://www.liblib.tv/ 。报道未给活动截止时间，也未说明赠送额度的分档规则，领取前需先购买年会员。

rss · 爱范儿 · 12月8日 02:34

**「为什么重要」** 按刊例价，一条 45 秒片子约 27 元，长镜头的试错成本被压到单条几十元量级。0.09 元/秒是年会员折算后的价格，不是无门槛单价，适合本来就打算长期跑长视频的人。

**「可关注」** 可关注：45 秒一镜到底叠加 70 个参考位，再接入 LibTV 的 Agent 与 Skills，分镜、选角到成片可在同一画布跑通；文中成片效果来自媒体实测，不是官方基准，实际可用度仍需自己验证。

**标签**: `#promo`, `#credits`, `#limited-free`

---
{% endraw %}
