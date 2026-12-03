---
layout: default
title: "Horizon Summary: 2026-12-04 (ZH)"
date: 2026-12-04
lang: zh
---

> 从 211 条内容中筛选出 20 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">9条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">5条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">2条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [mastra/core 1.87.0 发布](#item-harness-arch-1) ⭐️ 8.8/10
2. [ADK Python v2.16.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [langchain-anthropic 1.8.0 发布](#item-harness-arch-3) ⭐️ 7.8/10
4. [mini-swe-agent 登上 GitHub Trending](#item-harness-arch-4) ⭐️ 5.0/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [OpenEuroLLM 发布 9B Prelude 开源模型](#item-agent-engineer-1) ⭐️ 7.0/10
2. [MiniMax-M4 开源多模态 MoE 发布](#item-agent-engineer-2) ⭐️ 7.0/10
3. [MemRSI 递归策略-工具演化框架](#item-agent-engineer-3) ⭐️ 7.0/10
4. [datasette-graphql 3.1a0 发布](#item-agent-engineer-4) ⭐️ 6.8/10
5. [Molmo 3 开放权重视觉语言模型发布](#item-agent-engineer-5) ⭐️ 6.8/10
6. [EmbodiVerse 具身智能基准发布](#item-agent-engineer-6) ⭐️ 6.0/10
7. [3AGameFactory-GameBench 基准发布](#item-agent-engineer-7) ⭐️ 6.0/10
8. [DriveBlox 论文：代码块世界驾驶视频生成](#item-agent-engineer-8) ⭐️ 6.0/10
9. [Cognition 完成 30 亿美元融资 估值 780 亿美元](#item-agent-engineer-9) ⭐️ 5.8/10

**[AI 日报](#sec-ai-daily)**
1. [Anthropic 发布 Claude Code 企业价值研究](#item-ai-daily-1) ⭐️ 7.8/10
2. [Gemini 代理异常检测新增 Token 滥用识别](#item-ai-daily-2) ⭐️ 7.8/10
3. [Google Antigravity 支持 Eclipse IDE](#item-ai-daily-3) ⭐️ 7.8/10
4. [OpenAI 对齐测量方法论公开](#item-ai-daily-4) ⭐️ 6.8/10
5. [OpenAI、Intuit 发布 NightFalcon 方案](#item-ai-daily-5) ⭐️ 5.8/10

**[AI 羊毛](#sec-ai-deals)**
1. [豆包工作 AI 同事 14 天免费试用开放](#item-ai-deals-1) ⭐️ 8.0/10
2. [免费 MCP 服务器开放美国房产记录查询](#item-ai-deals-2) ⭐️ 7.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [mastra/core 1.87.0 发布](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.87.0) ⭐️ 8.8/10

mastra/core 1.87.0 发布，引入多租户调度与外部 tick 驱动、知识存储批量读写、跨进程 agent 信号持久化三大核心改进。新增 Channels reply mode、TimeSignalProvider 等运行时能力。包含多项破坏性变更，如 \`Agent.cancelQueuedMessages\(\)\` 改为返回 promise、\`createSkill\(\)\` 严格校验路径键。

github · PaulieScanlon · 12月3日 01:00

**「设计要点」** 调度与信号机制依赖共享存储（Postgres、LibSQL、in-memory）实现多租户隔离与跨进程协调，其中 in-memory 后端仅限单进程。知识导入器通过批量读/写/锁/存将 PostgreSQL 20 页 flush 的数据库语句从 ~950 条压缩至 &lt;60 条。

**「改了什么」** 新增多租户调度（\`runScheduleTick\`、\`SchedulesStorage.forTenant\`）、知识存储批量 API（PostgreSQL 20 页 flush 从 ~950 条语句降至 &lt;60 条）、跨进程 agent 信号持久化（pending/queued signals，in-memory 仅限单进程）。Channels 新增 reply mode 与 thread linking，TimeSignalProvider 自动注入时间上下文；\`Agent.cancelQueuedMessages\(\)\` 改为返回 promise，\`createSkill\(\)\` 严格校验 references/scripts/assets 路径。

**标签**: `#runtime`, `#memory`, `#planning`

---

<a id="item-harness-arch-2"></a>
### [ADK Python v2.16.0 发布](https://github.com/google/adk-python/releases/tag/v2.16.0) ⭐️ 7.8/10

Google ADK Python v2.16.0 正式发布，引入 GroundingPlugin 响应验证、GridSearchAgentOptimizer 多目标优化、GeminiDecisionsClassifier 分类路由及 Markdown skill 加载能力。核心运行时强化远程沙箱路径校验与 A2A 任务存储的边界与用户隔离，Eventarc 工具集晋升稳定版，同时兼容 google-genai 3.x。破坏性变更冻结 Workflow.retry\_config 的构造后赋值，子节点重试策略不再回退至工作流级配置。

github · i-yliu · 12月3日 19:30

**「设计要点」** 默认内存 A2A 任务存储实现 1 小时/10,000 任务上限的自动清理与用户级作用域隔离，远程沙箱通过拒绝 workspace-escaping 路径强化执行边界。Live 模式下 before\_model\_callback 对请求配置的就地修改被丢弃，强制配置前置到 agent 层。

**「改了什么」** 新增 GroundingPlugin、GridSearchAgentOptimizer、GeminiDecisionsClassifier 与 load\_skill\_from\_markdown 接口；Eventarc 工具集稳定化；远程沙箱与 A2A 任务存储安全加固。Workflow.retry\_config 构造后赋值触发 ValidationError，子节点重试配置覆盖父级回退逻辑。

**标签**: `#tools`, `#sandbox`, `#a2a`, `#memory`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [langchain-anthropic 1.8.0 发布](https://github.com/langchain-ai/langchain/releases/tag/langchain-anthropic%3D%3D1.8.0) ⭐️ 7.8/10

langchain-anthropic 1.8.0 发布，新增 \`AnthropicPauseTurnMiddleware\` 中间件处理暂停轮次，并在模型配置中暴露 prompt-cache 策略。该版本同时替换已退役的 Claude 4.5 模型并刷新测试数据。对 agent harness 而言，prompt-cache 策略影响运行时性能优化，暂停轮次中间件影响流程控制。

github · github-actions\[bot\] · 12月3日 17:02

**「设计要点」** prompt-cache 策略通过模型配置暴露，直接作用于 Anthropic 调用链路的缓存行为。\`AnthropicPauseTurnMiddleware\` 作为中间件插入 agent 流程，处理工具调用或人类干预导致的轮次暂停恢复。

**「改了什么」** 新增 \`AnthropicPauseTurnMiddleware\` 中间件处理暂停轮次，在模型配置中暴露 prompt-cache 策略。替换 retiring Claude 4.5 模型并刷新测试数据。

**标签**: `#runtime`, `#prefix-cache`

---

<a id="item-harness-arch-4"></a>
### [mini-swe-agent 登上 GitHub Trending](https://github.com/SWE-agent/mini-swe-agent) ⭐️ 5.0/10

本次 GitHub Trending 推介的是 mini-swe-agent 项目，这是一款主打 100 行代码实现的极简 AI 软件工程代理，无复杂配置与大型单体仓库，官方声称其在 SWE-bench verified 基准上得分超过 74%。项目还提及已支撑 Ramp SWE-Bench、在 DeepSWE 基准上表现超过 Claude Code 与 Codex，同时开放了构建极简 AI 代理的新教程，但未披露完整版本号与详细技术实现细节。

rss · GitHub Trending Daily · 12月3日 22:46

**标签**: `#eval`, `#runtime`, `#tools`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [OpenEuroLLM 发布 9B Prelude 开源模型](https://openeurollm.eu/blog/prelude-announcement) ⭐️ 7.0/10

2026 年 12 月 3 日，OpenEuroLLM 官方发布 9B 参数 Prelude 大模型，采用 Apache 2.0 许可，实现全链路训练透明。已公开资产包含基础模型、pre-anneal 与 post-anneal 检查点、中间检查点、训练数据、训练配置与代码、W&amp;B 训练日志、评估结果，instruct 版本尚未发布；同时公开了正在开发的 32B 后续模型的训练进度跟踪页面。该模型面向需要可审计、可微调开源权重模型的 agent 工程师，以及从事 agent harness 与评估工作的开发者；当前未披露具体性能基准，也未提及对现有 agent 工具链的冲击。

hackernews · magru · 12月3日 17:32 · [社区讨论](https://news.ycombinator.com/item?id=50749376)

**「为什么重要」** 这是欧洲官方主导的罕见全开源大模型发布，训练全链路可观测性为 agent 开发与评估提供了可复用的参考材料，公开的 32B 后续模型进度跟踪也为后续模型选型提供了观测窗口；目前实际性能表现与落地影响尚未验证。

**「可关注」** 可关注：OpenEuroLLM 公开的全套训练日志、评估结果与开源训练代码，可作为 agent harness 与评估流程的参考实现，同时可跟踪 32B 后续模型的训练进度以评估后续可用性。

**「评论」** 社区普遍认可全开源与训练透明度的价值，部分用户对欧洲 AI 项目的实际落地效果存疑，认为项目动机可能是获取欧盟 funding；另有用户补充说明 Leonardo 与 LUMI 超算由欧洲高性能计算联合 undertaking（EuroHPC JU）支持，该项目由欧盟委员会主导，同时关注后续 32B 模型及多模态模型的进展。

**标签**: `#eval`, `#coding-agent`, `#observability`, `#harness`

---

<a id="item-agent-engineer-2"></a>
### [MiniMax-M4 开源多模态 MoE 发布](https://github.com/MiniMax-AI/MiniMax-M4) ⭐️ 7.0/10

2026-12-03，MiniMax 发布开源权重原生多模态混合专家（MoE）模型 MiniMax-M4，附带详细技术报告。官方声明 MiniMax-M4 在华为 950DT 上以 100 TPS 输出速度运行时，吞吐量为部署在 NVIDIA GB300 上的 Kimi K3.1 的 3 倍，尽管 950DT 的 HBM 容量仅为 GB300 的 50%，算力仅为 13%。社区反馈技术报告广度与细节充足，但有用户反馈前代 MiniMax 模型 M2、M3 存在 benchmark 过拟合，实际编码能力弱于 Kimi K2.7、K3/3.1，MiniMax-M4 实际表现待验证。

hackernews · cmrdporcupine · 12月3日 15:52 · [社区讨论](https://news.ycombinator.com/item?id=50747624)

**「为什么重要」** 已发生的是 MiniMax-M4 是少数附带详细技术报告的开源原生多模态 MoE 模型之一，且官方给出国产芯片部署效率的对比声明；尚未证实的是其实际编码能力是否突破前代过拟合问题，以及国产芯片部署效率声明是否可复现。

**「可关注」** 可关注：社区反馈前代 MiniMax 模型存在 benchmark 过拟合，MiniMax-M4 实际编码能力需独立验证，官方国产芯片部署效率声明暂无可复现数据。

**「评论」** 社区共识为 MiniMax-M4 技术报告广度与细节充足，官方国产芯片部署效率声明引发讨论；分歧点为部分用户认为前代 MiniMax 模型实际编码能力弱于 Kimi 对应版本，对 MiniMax-M4 实际表现持谨慎态度，另有用户测试 OpenRouter 上的 MiniMax-M4 不同推理等级表现较好。

**标签**: `#coding-agent`, `#eval`, `#harness`

---

<a id="item-agent-engineer-3"></a>
### [MemRSI 递归策略-工具演化框架](https://huggingface.co/papers/2611.36706) ⭐️ 7.0/10

Hugging Face Daily Papers 于 2026-12-03 收录论文 MemRSI（arXiv 2611.36706），提出一种通过递归策略-工具协同演化实现自改进个人记忆代理的框架。该框架构建多模态记忆环境与结构化记忆库，使记忆策略与其支撑工具共同演化，以突破固定预设计工具导致的性能天花板。对正在设计记忆系统、工具链或自改进代理的工程师有直接参考价值。但论文目前仅为预印本，未提供生产级实现，不代表可立即部署的突破性工具。

rss · Hugging Face Daily Papers · 12月3日 00:00

**「为什么重要」** 该研究指出了一个实际痛点：固定工具会随策略改进而成为瓶颈。对工程师而言，它提供了一种将工具设计本身纳入优化循环的技术思路，但尚未有生产环境验证或公开代码，因此影响仍停留在研究参考层面。

**「可关注」** 可关注：当记忆策略通过强化学习持续改进时，其配套工具的设计可能从静态基础设施演变为动态优化对象，这要求工具接口具备支持策略反馈与自我调整的扩展性。

**标签**: `#memory`, `#harness`, `#eval`

---

<a id="item-agent-engineer-4"></a>
### [datasette-graphql 3.1a0 发布](https://github.com/simonw/datasette-graphql/releases/tag/3.1a0) ⭐️ 6.8/10

2026-12-03，simonw 发布 datasette-graphql 3.1a0 预发布版，要求 Datasette 1.0a47 及以上。本次修复：GraphQL 查询以登录 actor 身份运行，支持需要认证的实例与表，无论 actor 用 cookie 还是 API token 登录；GraphQL API 菜单、数据库与表操作仅对有权查看对应数据库的 actor 显示；指向 hidden: true 的外键不再破坏整个数据库的 GraphQL schema，改为作为普通列暴露；DATETIME、DATE、TIMESTAMP、TIME 类型列由 Float 改为 String 暴露，修复文本日期报错；bundled GraphiQL 从 1.5.1 升级到 4.1.2，支持带 base\_url 的 Datasette（含 Datasette Lite）的正确端点请求；修复主键重命名或以下划线开头的表的 tablename\_row 查询问题；示例查询现在包含表标签模板用到的所有列；README 与示例现在链接到 Datasette Lite 的实时演示。影响使用 datasette-graphql、需要认证的 GraphQL 查询、使用隐藏外键或时间类型列的 Datasette 用户。

github · simonw · 12月3日 19:04

**「为什么重要」** datasette-graphql 是 Datasette 生态的 GraphQL 插件，本次修复了认证上下文传播、隐藏外键破坏 schema 等长期问题，但 Datasette 属于利基数据探索工具，本次变更对通用 AI agent 工程影响有限，仅对使用该工具链的工程师有直接价值。

**「可关注」** 可关注：datasette-graphql 3.1a0 要求 Datasette 1.0a47 及以上，升级前需确认依赖版本兼容。

**标签**: `#permissions`, `#api`

---

<a id="item-agent-engineer-5"></a>
### [Molmo 3 开放权重视觉语言模型发布](https://huggingface.co/blog/allenai/molmo3) ⭐️ 6.8/10

2026 年 12 月 3 日，Allen AI 在 Hugging Face 博客发布 Molmo 3，属于 Beyond the Model 研究包的四弹之一，开放 4B、8B 两个版本的权重、训练数据与训练代码。该模型在保留 Molmo 2 图像、视频理解能力的基础上，新增 3D 几何理解、3D grounding、空间与具身推理能力，评测显示其在点转深度、点转法线预测任务上超过 Gemini 4 Argon、GPT-6 Astra 等闭源模型，在 2D/3D 多视角 pointing 任务上领先同规模开源视觉语言模型，作为视觉-动作策略骨干时 4B 版本在标准机器人操作任务上与同规模 Qwen 模型持平，在空间难度更高的任务上表现更好。当前提供的片段仅为发布公告，缺乏具体架构细节、性能对比基准、工具链适配说明，不足以直接指导 coding agent harness、eval 或工具链改进。

rss · Hugging Face Blog · 12月3日 15:55

**「为什么重要」** 已发生的变化是 Molmo 3 是首个同时开放权重、数据、代码，具备 3D 空间理解与 grounding 能力的视觉语言模型，填补了开源 VLM 在 3D 空间能力上的空白；尚未证实的影响是它对具身智能 agent、机器人操作、AR 等领域的潜在应用价值，还有待后续工具链适配与实际场景验证。

**「可关注」** 可关注：Molmo 3 基于特殊 token 的 pointing 架构与无需单独分割模型的原生分割实现，以及其 2D-to-3D 数据增强方法，或可复用于开源 VLM 的空间能力改进。

**标签**: `#vision-language-model`, `#3d-grounding`, `#open-weights`, `#embodied-ai`

---

<a id="item-agent-engineer-6"></a>
### [EmbodiVerse 具身智能基准发布](https://huggingface.co/papers/2612.04362) ⭐️ 6.0/10

2026 年 12 月 3 日，Hugging Face Daily Papers 发布 EmbodiVerse，这是首个大规模开放世界具身智能基准，包含 1000 个任务、143 种具身形态，基于实到真模拟管线构建，还纳入缺失配置、传感器故障、执行器故障等真实部署故障场景，用于评估智能体的适应能力与通用物理智能。

rss · Hugging Face Daily Papers · 12月3日 00:00

**「为什么重要」** 现有物理 AI 基准多聚焦窄范围机器人平台与活动，该基准填补了开放世界具身场景评估的空白；其将真实部署故障纳入评估的设计思路可迁移至其他智能体的鲁棒性评估场景，尚未得到大规模验证。

**「可关注」** 可关注：将真实部署中常见的配置缺失、传感器/执行器故障等扰动纳入评估的设计模式，可用于提升 coding agent 等软件的鲁棒性测试覆盖度。

**标签**: `#eval`, `#embodied-ai`, `#benchmark`

---

<a id="item-agent-engineer-7"></a>
### [3AGameFactory-GameBench 基准发布](https://huggingface.co/papers/2612.01413) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-03 发布论文，提出 3AGameFactory-GameBench。该基准据称是首个覆盖游戏开发全周期的评估框架，将生产管线分解为 white-box construction、standalone asset generation 与 playtesting with refinement 三个阶段，用于衡量 LLM 端到端真实游戏开发能力。现有基准仅覆盖短或窄范围游戏生成任务，该工作试图填补全周期评估空白。摘要被截断，未提供性能对比数据，且游戏开发领域较 niche，对 agent harness/toolchain 的直接影响未说明。

rss · Hugging Face Daily Papers · 12月3日 00:00

**「为什么重要」** 该基准将复杂生产管线分解为可评估阶段的设计模式，对复杂任务端到端评估有参考价值。但游戏开发领域较 niche，且未提供性能数据或 agent harness 相关结论，对大多数 AI agent 工程师的直接影响有限。

**「可关注」** 可关注：该基准将长生产管线拆分为 white-box construction、standalone asset generation、playtesting with refinement 三阶段，提供了一种复杂任务端到端评估的分解思路。

**标签**: `#eval`

---

<a id="item-agent-engineer-8"></a>
### [DriveBlox 论文：代码块世界驾驶视频生成](https://huggingface.co/papers/2612.04169) ⭐️ 6.0/10

2026 年 12 月 3 日 HF Daily Papers 推送 arXiv 预印本 2612.04169，提出 DriveBlox 驾驶视频扩散模型。该模型采用两项技术提升场景可控性与长序列 rollout 一致性：一是用闭环编码代理从单张图像或视频构建代码定义的块世界作为可控场景抽象，密集指定实例运动与自车轨迹；二是实例级 KV 缓存解决帧级缓存的 token 归属问题。两项技术的核心思路可迁移至代理记忆、世界建模相关系统，当前公开内容截断，无法评估完整实现细节，该论文获 40 次 upvotes。

rss · Hugging Face Daily Papers · 12月3日 00:00

**「为什么重要」** 它提出的代码块世界抽象与实例级 KV 缓存技术可迁移至代理记忆、环境建模相关系统，但核心应用场景为驾驶仿真，受众较 niche，且当前公开内容截断，对专注代理记忆或环境建模的工程师属于低优先级但可参考的阅读材料，无法验证实际效果。

**「可关注」** 代码定义的块世界抽象、实例级 KV 缓存技术可迁移至代理记忆与环境建模系统。

**标签**: `#memory`, `#coding-agent`

---

<a id="item-agent-engineer-9"></a>
### [Cognition 完成 30 亿美元融资 估值 780 亿美元](https://cognition.ai/blog/cognition-at-78b) ⭐️ 5.8/10

2026 年 12 月 3 日，Cognition 官方博客宣布完成超 30 亿美元融资，估值达 780 亿美元，投资方包括 Founders Fund、General Catalyst、Lightspeed、Khosla Ventures、Avenir。自 2026 年 9 月上一轮融资后，Devin 日合并 PR 数增长 95%，年化收入从近 9 亿美元提升至超 14 亿美元；同期推出增长最快的产品 Devin Bots、Devin Security 2.0，所有 Devin 会话成本最高降低 40%。目前约 20%的 Devin 会话涉及安全相关工作，Devin 安全扫描量近两个月增长 5 倍，客户覆盖 NVIDIA、Citi、NASA、美国海军等机构，其中 Citi 已将 Devin 部署至 1.4 万名工程师，实现技术供应商支出 30%的节省，投资回报率超 20 倍，Mercor 工程师称使用 Devin 后工作效率提升至少 10 至 15 倍。该公告未披露 Devin 的技术架构、成本优化具体路径、可复现的性能基准等工程细节。

rss · Cognition Blog · 12月3日 12:00

**「为什么重要」** 头部 AI coding agent 厂商获得大额融资，产品线向团队级协作、软件安全场景扩展，已落地多家大型企业与机构；但公告未公开技术实现细节，暂无法评估其对 agent harness、eval 体系的具体影响。

**「可关注」** 可关注：Devin Bots 的团队级任务维护逻辑、安全场景的会话占比变化，以及官方未公开的成本优化实现路径。

**标签**: `#coding-agent`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Anthropic 发布 Claude Code 企业价值研究](https://claude.com/resources/articles/understanding-the-business-value-of-claude-code) ⭐️ 7.8/10

Anthropic 官方博客披露其赞助 IDC 完成的 Claude Code 企业价值研究，调研了 4 家美国金融、制造、医疗、专业服务领域的企业，覆盖软件开发生命周期。研究显示使用 Claude Code 的团队平均节省 46.7% 的开发时间，相当于每名开发者每周释放 18.7 小时产能，按每家企业平均 1063 名开发者计算，年开发者人力价值约 4960 万美元。需注意调研时多数企业仅投入生产使用数月，样本量仅 4 家美国跨行业企业，结论普适性有限。

rss · Claude Blog · 12月3日 00:00

**「为什么重要」** 这是目前少有的针对 Claude Code 企业落地价值的官方量化研究，为企业评估编码代理的投入产出提供了可参考的基准数据，也可作为团队核算工具价值的对照参考。

**「可关注」** 可关注：Claude Code 已释放的产能多被用于积压工作、技术债偿还、系统现代化与实验，重复编码、调试、测试等重复性环节是主要时间节省来源，企业可通过其分析仪表盘的 Value 标签页核算自身工具价值。

**标签**: `#lab`, `#product`, `#industry`

---

<a id="item-ai-daily-2"></a>
### [Gemini 代理异常检测新增 Token 滥用识别](https://developers.googleblog.com/catch-token-misuse-with-agent-anomaly-detection/) ⭐️ 7.8/10

Google 在 Gemini Enterprise Agent Platform 的 Agent Anomaly Detection（代理异常检测）工具中推出私有预览的 Token Misuse detector，用于识别代理会话中的 token 浪费行为，且不会误伤合法高用量用户。该工具采用两阶段流水线，先通过低成本统计筛查全部流量，再由 LLM 深度评估疑似滥用会话，检测滞后会话约 2 分钟，不增加代理执行延迟。在覆盖 6 个模拟代理、包含 106 个 runaway-token 滥用会话的七小时 A/B 测试中，该工具对 runaway-token 滥用的召回率从 29% 提升至 76%，精确率从 94% 提升至 98%，对合法高用量用户零误报。目前该功能仅对使用 ADK 2.1.0 及以上版本的团队开放私有预览，默认开启。

rss · Google Developers AI · 12月3日 00:00

**「为什么重要」** 传统固定会话 token 上限会同时误伤律师起草长备忘录、尽调团队处理大量文档等合法高用量用户，该工具通过分析会话行为而非单纯统计 token 数量区分滥用与正常使用，可帮助企业降低代理的无效 token 支出。

**「可关注」** 可关注：优先采用单轮输出长度限制、无新增源材料的后续轮次截断等细粒度防护，而非设置固定会话 token 上限；长时长会话可通过 ADK 回调调用检测 API，在下一轮执行前提前终止被判定为滥用的会话。

**标签**: `#product`, `#industry`, `#lab`

---

<a id="item-ai-daily-3"></a>
### [Google Antigravity 支持 Eclipse IDE](https://developers.googleblog.com/bringing-google-antigravity-to-your-eclipse-ide/) ⭐️ 7.8/10

2026 年 12 月 3 日 Google 官方宣布，Gemini 驱动的 Antigravity AI agent 扩展正式上线 Eclipse Marketplace，Eclipse 成为该扩展新支持的 IDE。此前 Antigravity 已支持 VS Code、JetBrains 系列 IDE、Visual Studio、Xcode、Zed。该扩展面向数十年积累的千万级企业 Eclipse 用户，原生集成于 Eclipse 工作区，提供自主 agent 编排、交互式实现方案、后台子 agent 沙箱能力，同时适配 Eclipse 原生对比编辑器、终端调用功能，且严格遵循工作区与文件夹信任控制，不会覆盖未保存的编辑内容。

rss · Google Developers AI · 12月3日 00:00

**「为什么重要」** Eclipse 是数十年企业级开发的核心工具，承载大量企业 Java 代码库、OSGi 插件、C/C++系统及云后端项目，该扩展让存量 Eclipse 用户无需切换熟悉的工作流即可使用 AI agent 能力。

**「可关注」** 可关注：Antigravity for Eclipse 原生适配 Eclipse 工作区信任机制，不会覆盖未保存的编辑内容，还支持通过@terminal 调用终端历史记录辅助修复问题。

**标签**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [OpenAI 对齐测量方法论公开](https://openai.com/index/how-we-measure-alignment) ⭐️ 6.8/10

OpenAI 发布官方博客，公开其 AI 对齐测量框架，包含静态评估、训练与部署阶段持续监控、对抗式审计三类方法，同时明确说明每类方法的优势与局限。

rss · OpenAI Blog · 12月3日 12:00

**「为什么重要」** 该博客系统公开了 OpenAI 对齐测量的完整方法论与各类方法的能力边界，为行业评估 AI 对齐水平提供了可参考的官方说明。

**「可关注」** 可关注：静态评估、持续监控、对抗审计三类方法的互补性与各自局限性，可作为对齐评估方案设计的参考。

**标签**: `#lab`, `#eval`, `#alignment`, `#methodology`

---

<a id="item-ai-daily-5"></a>
### [OpenAI、Intuit 发布 NightFalcon 方案](https://openai.com/business/customer-stories/intuit) ⭐️ 5.8/10

2026 年 12 月 3 日，OpenAI 官方博客发布与 Intuit 的合作成果 NightFalcon。该方案整合 Intuit 的业务上下文与 OpenAI 的网络安全能力，可自动执行安全调查并引导修复流程。目前公开信息未披露具体技术细节与落地范围。

rss · OpenAI Blog · 12月3日 14:00

**标签**: `#industry`, `#product`, `#lab`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [豆包工作 AI 同事 14 天免费试用开放](https://www.ifanr.com/1698035?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 8.0/10

豆包工作正式将「豆包工作 AI 同事」面向所有飞书企业客户全量开放，开通即可获得 14 天免费试用额度。领取该试用需企业管理员先在飞书开放对应权限，完成 AI 同事的入职审批流程后才可使用，材料未提及试用截止时间。

rss · 爱范儿 · 12月3日 04:41

**「为什么重要」** 过去三个月已有上千家企业参与共创试用，该能力已落地到认养一头牛供应链管理、恒安集团售后催办等实际业务场景，并非仅面向个人效率提升的试用福利。

**「可关注」** 可关注：该功能需企业管理员先在飞书开放对应权限并完成入职审批，个人用户无法直接开通使用。

**标签**: `#limited-free`, `#promo`, `#free-tier`, `#enterprise`

---

<a id="item-ai-deals-2"></a>
### [免费 MCP 服务器开放美国房产记录查询](https://github.com/L3R-AI/l3r-mcp) ⭐️ 7.0/10

L3R-AI 发布免费开源 MCP 服务器，支持查询美国房产及城市公共记录，覆盖超 1.23 亿处房产、2200 余县，NYC 与 SF 数据最全，无需账号即可使用，无明确截止时间。

rss · HN Free API / Credits · 12月3日 17:24

**「为什么重要」** 该服务聚合公开公共记录数据，调用无需账号，对需要美国房产、城市公共数据的开发者属于零成本可用资源，暂无明确下架时间。

**「可关注」** 可关注：该服务不同司法管辖区数据厚度差异大，NYC、SF 数据最全，若需其他地区数据可向作者反馈整合需求。

**标签**: `#free-tier`, `#api`, `#open-data`, `#mcp`

---