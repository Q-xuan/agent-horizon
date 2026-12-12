---
layout: default
title: "Horizon Summary: 2026-12-12 (ZH)"
date: 2026-12-12
lang: zh
---

{% raw %}
> 从 189 条内容中筛选出 10 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">5条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [pydantic-ai v2.81.0 发布](#item-harness-arch-1) ⭐️ 7.3/10
2. [OpenCode Rust 客户端 preview.6 发布](#item-harness-arch-2) ⭐️ 6.8/10
3. [adk-go v1.11.0 发布](#item-harness-arch-3) ⭐️ 6.3/10
4. [Cloudflare 开源 Infire](#item-harness-arch-4) ⭐️ 5.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [OpenAI GPT-6.3 Astra 发布](#item-agent-engineer-1) ⭐️ 7.0/10
2. [开源 Infire：Rust 推理引擎](#item-agent-engineer-2) ⭐️ 6.8/10
3. [Search-Engine Bench：47 项搜索开发任务评测 Coding Agent](#item-agent-engineer-3) ⭐️ 6.5/10
4. [SearchEvo 提出七层搜索 agent harness](#item-agent-engineer-4) ⭐️ 6.0/10
5. [datasette-graphql 3.2a0 加入 Datasette Agent 工具](#item-agent-engineer-5) ⭐️ 5.8/10

**[AI 日报](#sec-ai-daily)**
1. [多语言图表评测：25 个模型 24 种语言](#item-ai-daily-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [pydantic-ai v2.81.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.81.0) ⭐️ 7.3/10

pydantic-ai 发布 v2.81.0，新增 \`ReportToolErrors\`，把工具异常回报给模型；Pax 公开完整 idle check，供 supervisor 安全重启会话。\`ConversationSearch\` 可接 \`SearchableHistorySource\` 搜索自身索引，另有 \`SqliteIndexedHistorySource\` 用 FTS5 检索 \`SqliteStepStore\` 历史。权限边界新增 \`workspace.untrusted\_paths\`，让 vendored 代码和 git submodule 在受信目录内没有权限；\`BedrockAgentCoreSandbox\` 把 \`Coder\`、\`Shell\`、\`FileSystem\` 等 harness 能力放进 Amazon Bedrock AgentCore Code Interpreter 会话运行。

github · dsfaccini · 12月11日 18:51

**「设计要点」** harness 的 \`Coder\`、\`Shell\`、\`FileSystem\` 等能力可挂到不同 workspace 后端，\`BedrockAgentCoreSandbox\` 走 AgentCore Code Interpreter 会话。\`workspace.untrusted\_paths\` 与 \`protected\_paths\` 构成信任/权限边界：前者剥夺 vendored 代码与 submodule 的权限，后者在非 \`/permissions full\` 下要求确认修改 Pax 自身设置。

**「改了什么」** 相对上一版，新增工具错误上报、公开完整 idle check、可搜索会话历史、\`untrusted\_paths\` 权限边界和 Bedrock AgentCore 沙箱工作区；同时增加 \`protected\_paths\`、compact transcript、Sqlite FTS5 历史索引等选项。

**标签**: `#sandbox`, `#permissions`, `#tools`, `#runtime`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [OpenCode Rust 客户端 preview.6 发布](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.6) ⭐️ 6.8/10

anomalyco/opencode 发布 \`cli-rs-v0.1.0-preview.6\`，这是 Rust 编写的 OpenCode 终端客户端 \`opencode-native\` 的预览版，外观和操作贴近原 TUI，复用同一个服务器，下载包内自带该服务器。相对 preview.5，变化集中在子会话界面：底部内嵌抽屉换成浮动四标签弹窗（Subagents、Shell、Scripts、Terminals），子会话隐藏输入框，顶部显示 \`Parent › Title\`（\`k/N\`）面包屑，底部加半格留白的状态/模型栏；嵌套子代理的权限提示和表单会逐层上提。仅实测 Linux x64，macOS、Windows 和 Linux arm64 的构建产物同法构建但本版未验证；内置服务器仍为 \`opencode 2.5.1\`。

github · github-actions\[bot\] · 12月11日 19:49

**「设计要点」** Rust 客户端复用既有 OpenCode 服务器、会话和设置，替换的是终端前端；子会话把输入框让给面包屑和状态栏，权限提示与表单从任意深度的嵌套子代理上提，底部把后台任务折叠成一个优先级胶囊。插件侧改用上游 \`psychoscript 0.6.0\`、不再维护 fork，空闲 Bun 插件宿主 10 秒后关闭，\`malloc\_trim\` 移出 UI 线程。

**「改了什么」** 相对 \`0.1.0-preview.5\`：子代理弹窗与子会话界面重做，增加四标签切换、输入即筛选、失败/全部过滤和两按 \`ctrl+d\` 最深优先停止；修复底部幻影空行、滚轮粘滞滚动和 \`tok/s\` 尖峰。插件运行时、登录提示和 OpenCode Go 提示有更新，内置服务器保持 \`opencode 2.5.1\`。

**标签**: `#subagents`, `#permissions`, `#tools`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [adk-go v1.11.0 发布](https://github.com/google/adk-go/releases/tag/v1.11.0) ⭐️ 6.3/10

google/adk-go v1.11.0 发布，对比基线为 v1.10.0，改动以回迁和缺陷修复为主。新增 remoteagent 的 DisallowEscalate 回迁；A2A parts 中的文件 URI 需按 FileURIPolicy 校验。agentengine 要求 session 与查询方法携带 user\_id，并修复无 content 事件流；REST 创建 session 增加事件校验。构建侧回迁 Go 1.26.11 和 websocket pin。

github · adk-go-bot · 12月11日 14:48

**「设计要点」** 权限控制落在运行时路径：remoteagent 引入 DisallowEscalate，parallelagent 在子 agent 发起 escalate 时停止兄弟分支。A2A 文件 URI 策略同时覆盖 adka2a 与 REST/Agent Engine 的服务端检查。

**「改了什么」** 相对 v1.10.0，新增 remoteagent 的 DisallowEscalate 回迁，并在 A2A parts 中按 FileURIPolicy 校验文件 URI。agentengine 的 session 与查询接口要求 user\_id；修复 content-less 事件流。其余多为 backport。

**标签**: `#permissions`, `#a2a`, `#runtime`, `#validation`

---

<a id="item-harness-arch-4"></a>
### [Cloudflare 开源 Infire](https://blog.cloudflare.com/open-sourcing-infire/) ⭐️ 5.8/10

Cloudflare 开源 Infire，一个用 Rust 写的推理引擎，定位为参考实现而非生产主力。它支持 Llama 4 Scout 的多 GPU 切分，也为 Kimi K2.5 实现了 MoE 路由与 MLA KV 缓存；在 8x H200 上跑 Kimi K2.7 Code，预填最高比 SGLang 0.5.18 快约 44%，解码快约 14%。Cloudflare 同时承认 Infire 在新模型和 serving 功能上落后主流引擎一代，代码放在 github.com/cloudflareresearch/infire。

rss · Cloudflare AI · 12月11日 14:00

**「设计要点」** 分离式部署拆成 router、prefill、decode 三个独立服务：router 收 OpenAI 兼容的 HTTP 请求并协调事务，prefill 与 decode 各跑 8x H200，分别用 TP4/PP2 和 TP8/PP1。启动时预分配 KV cache 页并注册 RDMA，prefill 算完首 token 后把缓存直接传到 decode；源码明确提示这套分离式部署没有应用层认证，必须放在私网。

**标签**: `#runtime`, `#memory`, `#open-source`, `#performance`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [OpenAI GPT-6.3 Astra 发布](https://openai.com/index/introducing-gpt-6-3-astra/) ⭐️ 7.0/10

OpenAI 发布 GPT-6.3 Astra，2026 年 12 月 11 日引发 Hacker News 讨论。转载的官方段落称，Terminal-Bench 4.1 上 Astra 分数高于 Gemini 4 Neon 与 Claude Fable 5.2，单任务成本约为 Fable 的十分之一；ChatGPT Plus、Pro、Business 用量提升至 6.2 Astra 的 3 倍，API 标准与快速模式提速 25%。新接口包括 Responses API 直接送音频、走工具的 video\_read\_call 视频理解，以及 experimental persistent reasoning，deadline 可设 24 小时。材料未含官方原文，评测与成本数字均为二手转述，社区讨论另有分歧。

hackernews · sfkgtbor · 12月11日 18:57 · [社区讨论](https://news.ycombinator.com/item?id=50857431)

**「为什么重要」** 长时限 persistent 模式与工具式视频理解，直接影响 agent 的编排粒度与单次任务预算。但官方文档正文不在材料内，接口边界和计费方式尚未证实。

**「可关注」** 可关注：评论者称推理轨迹只暴露每 40 秒 3 个词的标题，看到方向跑偏却无法判断原因，并认为这是弃用理由。harness 侧的可见性设计由此仍是瓶颈，而非模型能力本身。

**「评论」** 多数反馈认为 6.3 Astra 相比 6.2 Astra 可用性提升明显，写作、音视频生成与意图理解都更好，懒于动手的情况减少。分歧在 persistent 模式：有人称其昂贵且不总更好，只适合特定问题；也有实践者称单文件小游戏测试已被各家模型打满，真正的跃升体现在 2D 动画生成上。

**标签**: `#coding-agent`, `#eval`, `#harness`, `#observability`, `#orchestration`

---

<a id="item-agent-engineer-2"></a>
### [开源 Infire：Rust 推理引擎](https://blog.cloudflare.com/open-sourcing-infire/) ⭐️ 6.8/10

Cloudflare 开源 Rust 推理引擎 Infire，明确定位为参考实现，官方承认它在新模型和 serving 特性上落后主流引擎一代。团队在 8x H200 机器上跑内部基准，Kimi K2.7 Code 在高并发下 prefill 比 SGLang 0.5.18 快约 44%，decode 快约 14%。此前 Infire 已支持 Llama 4 Scout（首个需要多卡、权重与计算都要切分的模型）和 Kimi K2.5（多专家路由、MLA 只缓存紧凑 latent KV）。新加的 PD 分离拆成 router、prefill、decode 三个服务，KV cache 走 RDMA 传输，应用层没有认证。

rss · Cloudflare Engineering · 12月11日 14:00

**「为什么重要」** 这篇文章的价值在于把取舍写清楚了：PD 分离的拓扑（TP4/PP2 与 TP8/PP1）、KV cache 页布局、RDMA 传输握手协议都有具体描述，可以直接对照读。但基准只对比 SGLang 0.5.18 一个基线，且跑在接近生产配置的隔离环境里，不能外推成普遍优势。

**「可关注」** 可关注：Infire 的 PD 分离在应用层没有认证，KV cache 靠 RDMA 直传，部署时必须放进私有网络；这条限制比吞吐数字更容易踩坑。

**标签**: `#inference-engine`, `#rust`, `#gpu-efficiency`, `#open-source`, `#model-serving`

---

<a id="item-agent-engineer-3"></a>
### [Search-Engine Bench：47 项搜索开发任务评测 Coding Agent](https://huggingface.co/papers/2612.16984) ⭐️ 6.5/10

Hugging Face Daily Papers 收录论文 Search-Engine Bench，论文自称是首个评测 coding agent 搜索引擎开发与优化能力的基准，共 47 项任务，覆盖搭建与优化搜索流水线、训练骨干模型、开发 RAG 系统。每项任务把在公开验证数据上的交互式开发，与在私有 held-out 查询上的隔离评测分开。论文同时用主流 coding agent harness 搭配闭源与开放权重 LLM 做对比实验。目前公布的摘要被截断，没有具体分数、代码链接与实现细节，影响力与可复现性尚无法判断。该条目在 HF Daily Papers 获得 31 个 upvote，无评论。

rss · Hugging Face Daily Papers · 12月12日 12:26

**「为什么重要」** 公开验证集上迭代、私有查询集上打分，这一划分直接针对 agent 反复试错后对验证集过拟合的老问题。任务跨度从搜索流水线到骨干模型训练，属于长程、多步骤、可执行验证的工程类评测，与只看单文件补丁的基准不同。具体能否区分不同 harness 的差异，要等完整结果公布。

**「可关注」** 可关注：把「可交互的公开验证数据」与「隔离的私有评测集」写进任务定义的做法，能否成为 harness 评测的通用模板——它要求 agent 在看不到最终判分依据的前提下自行收敛。

**标签**: `#coding-agent`, `#eval`, `#harness`, `#rag`

---

<a id="item-agent-engineer-4"></a>
### [SearchEvo 提出七层搜索 agent harness](https://huggingface.co/papers/2612.15230) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-12 收录 SearchEvo，主题是搜索 agent 的 harness 递归自我改进（Harness RSI）。方法把 harness 拆成七层：三层锁定评测层，包括 sandbox、zero-cache gateway 和 judge；四层按因果排序的可演化执行层，包括检索工具、证据记忆、循环控制和研究规划。作者把开放网络搜索的难点归为验证、归因、编辑三类，并称静默检索失败与带噪 judge 分数会削弱验证。当前材料只有摘要，没有基准结果、代码或可验证性能数据；条目获 33 次点赞。

rss · Hugging Face Daily Papers · 12月12日 12:26

**「为什么重要」** 把评测层锁死、只让执行层演化，是 harness 自改进里少见的结构化约束，直接指向失败归因问题。该设计能否在检索噪声和 judge 波动下成立，尚未由基准结果证实。

**「可关注」** 可关注：锁定评测层与因果排序执行层的划分，能否让检索失败和 judge 噪声下的改动归因变得可检验。

**标签**: `#harness`, `#eval`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-5"></a>
### [datasette-graphql 3.2a0 加入 Datasette Agent 工具](https://github.com/simonw/datasette-graphql/releases/tag/3.2a0) ⭐️ 5.8/10

simonw 发布 \`simonw/datasette-graphql\` 3.2a0，属 alpha 版本。新增可选集成（\#110）：把 \`datasette-graphql\` 与 Datasette Agent 装在一起时，agent 会获得若干工具，用来辅助编写和测试 GraphQL 查询。该集成不装即不生效，发布说明未给出性能数据、架构细节或破坏性变更。

github · simonw · 12月11日 21:16

**「为什么重要」** 它把一门查询语言直接暴露成 agent 可调用的工具集，而不是让模型凭空构造查询串。这一模式对做 agent 工具设计的人有参考价值；实际效果尚无数据支撑。

**「可关注」** 可关注：工具颗粒度落在「编写」和「测试」两步而非单次执行，测试一步给 agent 留了自校验入口，但发布说明没写工具清单与返回结构，需读代码确认。

**标签**: `#tools`, `#graphql`, `#datasette`, `#agent-integration`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [多语言图表评测：25 个模型 24 种语言](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652748459&amp;idx=3&amp;sn=9fe3e6e0c6a761930d470f0af25f0127) ⭐️ 5.0/10

新智元报道了一项多语言图表问答基准 MInfoVisQA。据称该基准由 MBZUAI、佐治亚理工学院、东京大学和 UIUC 的研究团队构建：从六个已有数据集中选出 128 道统计图与表格题，每题保留同一份数值和结构，再做成 24 种语言版本。评测固定用英语提问和作答，测试 25 个多模态模型；在其余 23 种图表语言上，平均正确率全部低于英文图表，降幅 1.5 至 18.4 个百分点。原文正文几乎只有图片，给出的 arXiv、项目主页与 Hugging Face 链接未在材料内核实，具体模型名单与逐项分数无法确认。

rss · 新智元 · 12月11日 23:40

**「为什么重要」** 数据点和图形结构不变，只换横轴、图例的标注语言，模型答案就可能翻转。这说明图表理解的稳健性仍依附于文字表面形式，只看英文基准分数会高估实际能力。

**「可关注」** 可关注：文中给出 MInfoVisQA 的数据集、代码与排行榜入口，可据此做逐题跨语言对照，而不是只比平均分。链接与结论均转引自二手报道，使用前需回到一手材料核对。

**标签**: `#eval`, `#model`, `#multimodal`

---
{% endraw %}
