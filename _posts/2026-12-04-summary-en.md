---
layout: default
title: "Horizon Summary: 2026-12-04 (EN)"
date: 2026-12-04
lang: en
---

> From 211 items, 20 important content pieces were selected

---

**Agent Harness Architecture**
1. [@mastra/core 1.87.0 发布](#item-harness-arch-1) ⭐️ 8.8/10
2. [ADK Python v2.16.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [langchain-anthropic 1.8.0 发布](#item-harness-arch-3) ⭐️ 7.8/10
4. [mini-swe-agent 趋势公告](#item-harness-arch-4) ⭐️ 5.0/10

**AI Agent Engineer**
1. [Prelude 9B 全开源模型发布](#item-agent-engineer-1) ⭐️ 7.0/10
2. [MiniMax-M4 开源多模态MoE模型发布](#item-agent-engineer-2) ⭐️ 7.0/10
3. [HF 每日论文：MemRSI 自改进记忆框架](#item-agent-engineer-3) ⭐️ 7.0/10
4. [datasette-graphql 3.1a0 发布](#item-agent-engineer-4) ⭐️ 6.8/10
5. [Molmo 3 发布 3D 开放权重 VLM](#item-agent-engineer-5) ⭐️ 6.8/10
6. [EmbodiVerse 具身智能基准发布](#item-agent-engineer-6) ⭐️ 6.0/10
7. [HF 论文：GameBench 基准发布](#item-agent-engineer-7) ⭐️ 6.0/10
8. [DriveBlox 代码积木世界与实例级 KV 缓存](#item-agent-engineer-8) ⭐️ 6.0/10
9. [Cognition 完成 $3B 融资](#item-agent-engineer-9) ⭐️ 5.8/10

**AI Daily**
1. [Claude Code 企业价值研究发布](#item-ai-daily-1) ⭐️ 7.8/10
2. [Gemini 代理平台 Token 滥用检测预览](#item-ai-daily-2) ⭐️ 7.8/10
3. [Antigravity 支持 Eclipse](#item-ai-daily-3) ⭐️ 7.8/10
4. [OpenAI 对齐测量方法论发布](#item-ai-daily-4) ⭐️ 6.8/10
5. [OpenAI、Intuit 合作推出 NightFalcon](#item-ai-daily-5) ⭐️ 5.8/10

**AI Deals**
1. [豆包工作 AI 同事 飞书企业开放试用](#item-ai-deals-1) ⭐️ 8.0/10
2. [免费 MCP 服务器 查美国房产城市记录](#item-ai-deals-2) ⭐️ 7.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [@mastra/core 1.87.0 发布](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.87.0) ⭐️ 8.8/10

@mastra/core 1.87.0 正式发布，核心改进为多租户调度、批量知识存储与跨进程 agent 信号。调度器支持外部 tick 驱动及租户隔离存储（Postgres、LibSQL、内存）。知识适配器批量接口将 PostgreSQL 20 页 flush 从约 950 条 SQL 压至 60 条以内。跨进程信号通过 Memory 域持久化，配合保留队列线程 ID 实现分布式可靠执行。

github · PaulieScanlon · Dec 3, 01:00

**「设计要点」** 运行时依赖共享持久化存储（Postgres、LibSQL、内存）实现多租户调度状态隔离与跨进程信号传递；知识层通过适配器批量接口压缩数据库往返，将导入 flush 的语句数从数百降至数十条。

**「改了什么」** 新增多租户调度（\`runScheduleTick\`、\`SchedulesStorage.forTenant\`）、知识批量存储接口（\`getPageChains\`、\`applyPageWrites\`）及跨进程持久化信号。频道适配器增加 \`replyMode: &\#x27;tool&\#x27;\` 与 \`threadLink\`，新增 \`TimeSignalProvider\` 时间感知注入。破坏性变更：\`Agent.cancelQueuedMessages\(\)\` 返回 Promise 必须 await；\`@mastra/connect\` 类型重命名并收紧事件过滤；\`createSkill\(\)\` 路径校验收紧；\`@mastra/playground-ui\` 的 \`TracesExplorer.Panel\` 强制要求 \`spans\` 属性。

**Tags**: `#runtime`, `#memory`, `#planning`

---

<a id="item-harness-arch-2"></a>
### [ADK Python v2.16.0 发布](https://github.com/google/adk-python/releases/tag/v2.16.0) ⭐️ 7.8/10

Google ADK Python v2.16.0 正式发布。新增实验性 GroundingPlugin 验证响应事实一致性，支持 session/turn 级过滤与 agent\_names 筛选。GridSearchAgentOptimizer 支持多目标 agent 树参数搜索，GeminiDecisionsClassifier 接入 Gemini Decisions API，load\_skill\_from\_markdown 支持 Markdown 技能构建。Eventarc 工具集升至稳定，远程沙箱与 A2A 任务存储完成安全加固，Workflow 子节点失败改为就地重试。

github · i-yliu · Dec 3, 19:30

**「设计要点」** 默认内存 A2A 任务存储增加 1 小时过期与 10,000 条上限，并按认证用户隔离。远程沙箱的 read\_file、write\_file 等工具拒绝包含 &quot;..&quot; 的 workspace 逃逸路径，EditFileTool 对 ValueError 返回错误字典而非抛出异常。

**「改了什么」** Workflow.retry\_config 冻结，构造后修改触发 pydantic.ValidationError，子节点重试配置覆盖工作流级回退。Live 模式下 before\_model\_callback 对请求配置和工具的原地修改被丢弃。FsspecArtifactService 新增 Azure 工件元数据支持，google-genai 兼容范围扩展至 3.x。

**Tags**: `#tools`, `#sandbox`, `#a2a`, `#memory`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [langchain-anthropic 1.8.0 发布](https://github.com/langchain-ai/langchain/releases/tag/langchain-anthropic%3D%3D1.8.0) ⭐️ 7.8/10

langchain-ai/langchain 发布 langchain-anthropic 1.8.0。本次更新在模型配置中暴露 Anthropic prompt-cache 策略，并新增 \`AnthropicPauseTurnMiddleware\` 处理暂停轮次。其余变更包括替换已退役的 Claude 4.5 模型、刷新模型配置数据及测试录像，无重大架构调整。

github · github-actions\[bot\] · Dec 3, 17:02

**「改了什么」** 相对 1.7.13，langchain-anthropic 1.8.0 新增 \`AnthropicPauseTurnMiddleware\` 用于完成暂停的 Anthropic 轮次；在模型配置中暴露 prompt-cache 策略，供运行时缓存优化使用。维护性更新包括替换已退役的 Claude 4.5 模型、刷新模型配置数据及测试录像。

**Tags**: `#runtime`, `#prefix-cache`

---

<a id="item-harness-arch-4"></a>
### [mini-swe-agent 趋势公告](https://github.com/SWE-agent/mini-swe-agent) ⭐️ 5.0/10

mini-swe-agent is a minimal AI software engineering agent featured in GitHub Trending on 2026-12-03. The project claims &gt;74% performance on SWE-bench Verified while comprising roughly 100 lines of code, with no heavy configuration files or monorepo. Additional announcements include powering Ramp SWE-Bench, claimed performance on DeepSWE versus Claude Code and Codex, a new ProgramBench benchmark, and a tutorial on building minimal agents. The provided source contains only high-level promotional blurbs; no detailed technical implementation, architecture breakdown, or changelog is available.

rss · GitHub Trending Daily · Dec 3, 22:46

**Tags**: `#eval`, `#runtime`, `#tools`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Prelude 9B 全开源模型发布](https://openeurollm.eu/blog/prelude-announcement) ⭐️ 7.0/10

OpenEuroLLM 于 2026-12-03 官方发布 9B 参数 Prelude 模型，全部训练产物（基础权重、pre-anneal 与 post-anneal 检查点、中间检查点、训练数据、配置代码、W&amp;B 训练日志、评估结果）以 Apache 2.0 协议公开，instruct 版本仍待发布。该模型训练全链路透明，其 32B 参数后续模型的训练进度在 Hugging Face 空间公开追踪。影响对象为寻求可审计、可微调开源权重的 agent 工程师，以及需要开放评估与训练管线的 harness 开发者。现有材料未提供具体性能基准数字，也未引用对现有 agent 工具链的 disruptive 变更。

hackernews · magru · Dec 3, 17:32 · [Discussion](https://news.ycombinator.com/item?id=50749376)

**「为什么重要」** 该发布提供了可完整审计的训练管线与评估材料，为 agent 开发与 harness 评估提供了可复用的开源基线。欧洲主权技术需求与 EuroHPC JU 资助背景可能放大其信号意义，但实际模型性能与生态影响尚待社区验证。

**「可关注」** 可关注：Apache 2.0 下的全训练产物公开（含 W&amp;B 日志与评估结果）为 agent harness 的评测可复现性提供了可直接引用的开源基线。

**「评论」** 社区共识认为这是真正的全开源模型，训练与数据准备代码完全开放且具备完整可观测性。部分评论对欧洲类似项目能否产生实际影响持怀疑态度，担忧其动机可能偏向获取欧盟 funding，而非技术主权。

**Tags**: `#eval`, `#coding-agent`, `#observability`, `#harness`

---

<a id="item-agent-engineer-2"></a>
### [MiniMax-M4 开源多模态MoE模型发布](https://github.com/MiniMax-AI/MiniMax-M4) ⭐️ 7.0/10

2026-12-03，MiniMax发布开源权重的原生多模态MoE模型MiniMax-M4，官方GitHub仓库已上线，附带详细技术报告。官方声称该模型在华为950DT上部署时，输出速度达100 TPS的情况下，吞吐量为NVIDIA GB300上Kimi K3.1的3倍，尽管950DT的HBM容量仅为GB300的50%，算力仅为13%。社区有 anecdotal 反馈称前代MiniMax M2、M3模型存在过拟合基准的问题，实际编码能力弱于Kimi K2.7、K3/3.1，M4的实际表现待验证。

hackernews · cmrdporcupine · Dec 3, 15:52 · [Discussion](https://news.ycombinator.com/item?id=50747624)

**「为什么重要」** 该模型是近期发布的开源多模态MoE模型，技术报告覆盖强化学习等细节，且官方提出国产芯片部署的效率 claims，对coding agent工程师有参考价值，但前代模型的过拟合问题提示需区分官方 claims 和实际表现。

**「可关注」** 可关注：MiniMax-M4的实际编码能力是否解决前代M2、M3过拟合基准、实际表现弱于Kimi K3.1的问题，以及其国产芯片部署效率 claims 的可复现性。

**「评论」** 社区对MiniMax-M4技术报告的广度给予正面评价，部分用户反馈前代MiniMax模型实际编码能力弱于Kimi K3.1，对M4的实际表现持谨慎态度，也有用户关注其国产芯片部署的效率优势。

**Tags**: `#coding-agent`, `#eval`, `#harness`

---

<a id="item-agent-engineer-3"></a>
### [HF 每日论文：MemRSI 自改进记忆框架](https://huggingface.co/papers/2611.36706) ⭐️ 7.0/10

2026年12月3日，Hugging Face Daily Papers收录了预印本研究《MemRSI: Learning Self-Improving Memory Agents via Recursive Policy-Harness Evolution》。该研究提出MemRSI框架，针对记忆策略学习依赖预设计固定harness、策略提升后固定harness会限制进一步改进的痛点，通过递归共同演化记忆策略与harness突破性能上限，同时构建了多模态记忆环境与结构化记忆库。该研究面向从事记忆系统、harness设计、自改进代理研发的AI agent工程师，目前仍为预印本，未经过生产环境验证。

rss · Hugging Face Daily Papers · Dec 3, 00:00

**「为什么重要」** 该研究系统提出了记忆策略与harness递归共演化的技术路径，直击当前记忆代理迭代的核心瓶颈，为相关研发提供了新的思路参考。但该方案尚未经过生产环境复现验证，实际效果与落地可行性仍待观察。

**「可关注」** 可关注：固定预设计的harness可能成为记忆策略迭代的性能天花板，可评估现有记忆代理架构是否支持策略与harness的协同迭代空间。

**Tags**: `#memory`, `#harness`, `#eval`

---

<a id="item-agent-engineer-4"></a>
### [datasette-graphql 3.1a0 发布](https://github.com/simonw/datasette-graphql/releases/tag/3.1a0) ⭐️ 6.8/10

datasette-graphql 3.1a0 发布。GraphQL 查询现在以已登录 actor 身份运行，支持需要认证的实例和表（cookie 或 API token）。GraphQL API 菜单链接、数据库操作和表操作仅对拥有查看权限的 actor 显示。指向 \`hidden: true\` 表的外键不再破坏整个数据库的 GraphQL 模式，改为暴露为普通列。\`DATETIME\`、\`DATE\`、\`TIMESTAMP\`、\`TIME\` 列现在暴露为 String 而非 Float，修复 \`&\#x27;2021-09-01 15:43:00.000&\#x27;\` 等文本日期错误。捆绑 GraphiQL 从 1.5.1 升级到 4.1.2，修复 \`base\_url\` 下的查询端点。修复主键重命名（如 \`\_key\`）或以下划线开头的表的 \`tablename\_row\` 查询。现在要求 Datasette 1.0a47 或更高版本。影响使用 datasette-graphql 的 Datasette 实例，特别是启用认证、隐藏表或日期列的部署。

github · simonw · Dec 3, 19:04

**「为什么重要」** Datasette 是利基数据探索工具，本次更新对通用 AI agent 工程影响窄。但对依赖 datasette-graphql 的 Datasette 部署，修复了身份验证传播和模式稳定性等实际阻塞问题。

**「可关注」** 可关注：GraphQL 查询现在以已登录 actor 身份运行，自定义解析器中的数据库访问会继承真实权限，需要审查是否存在意外的权限提升或拒绝。

**Tags**: `#permissions`, `#api`

---

<a id="item-agent-engineer-5"></a>
### [Molmo 3 发布 3D 开放权重 VLM](https://huggingface.co/blog/allenai/molmo3) ⭐️ 6.8/10

Molmo 3 发布，Allen AI 推出具备 3D 几何理解、3D grounding 与空间/具身推理能力的开放权重视觉语言模型，包含 4B 与 8B 两个版本，附带训练数据、代码与权重。该模型属于 Beyond the Model 研究包的最后一项发布，在 point-to-depth、point-to-normal 预测及 2D/3D pointing 基准上优于 Gemini 4 Argon、GPT-6 Astra 等闭源模型，并在开放权重模型中领先 Qwen3-VL 等。作为机器人操控策略的视觉 backbone，4B 版本在标准基准上匹配同尺寸 Qwen 模型，在空间难度更高的任务上表现更好。训练使用 22.32 百万独立示例，构建 11 个新数据集，其中 surface-normal 估计的中值角误差为 0.79°。当前发布内容未包含具体推理时延、部署限制或完整评测基准对比。

rss · Hugging Face Blog · Dec 3, 15:55

**「为什么重要」** 这是目前少数同时开放权重、训练数据与代码的 3D 视觉语言模型，对具身智能 agent 的感知与 grounding 模块有直接参考价值。但材料未提供在真实机器人硬件上的端到端验证，实际 harness 集成效果仍不确定。

**「可关注」** 基于 special token 的 pointing 架构优于文本生成坐标，且 human-annotated 的 points/motions 在运动方向预测上更优，说明空间数据质量仍是具身策略的关键瓶颈。

**Tags**: `#vision-language-model`, `#3d-grounding`, `#open-weights`, `#embodied-ai`

---

<a id="item-agent-engineer-6"></a>
### [EmbodiVerse 具身智能基准发布](https://huggingface.co/papers/2612.04362) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-03 发布 EmbodiVerse 基准测试论文，当前获 174 次赞同。论文称其为首个大规模开放世界具身智能评估基准，覆盖 1,000 个任务与 143 种具身形态，采用真实到模拟流程构建，并纳入缺失配置、传感器故障、执行器故障等真实部署故障场景，用于评估智能体适应能力与通用物理智能。其核心聚焦具身智能领域，对大多数软件与编码代理工程师的直接应用价值有限。

rss · Hugging Face Daily Papers · Dec 3, 00:00

**「为什么重要」** 该工作试图解决现有物理 AI 评估局限于窄范围机器人平台与理想工况的问题。其将真实部署干扰纳入评估的设计模式，对构建鲁棒软件代理测试框架具有潜在迁移参考价值。

**「可关注」** 可关注：其将缺失配置、传感器与执行器故障等真实部署干扰纳入评估的设计，可迁移至软件代理的鲁棒性测试框架设计。

**Tags**: `#eval`, `#embodied-ai`, `#benchmark`

---

<a id="item-agent-engineer-7"></a>
### [HF 论文：GameBench 基准发布](https://huggingface.co/papers/2612.01413) ⭐️ 6.0/10

2026年12月3日Hugging Face Daily Papers发布相关论文，该论文获得55次点赞；研究者提出3AGameFactory-GameBench（简称GameBench），据称是首个面向大模型全周期真实游戏开发能力的评测基准，将游戏生产管线拆解为白盒构建、独立资源生成、测试与优化三个阶段，用于端到端评估模型构建完整复杂游戏的能力；当前公开内容存在截断，未披露性能对比数据，也未说明对AI agent工具链的直接影响。

rss · Hugging Face Daily Papers · Dec 3, 00:00

**「为什么重要」** 该基准是首个覆盖游戏开发全生产管线的LLM评测方案，其将长链路复杂任务拆分为多阶段单元评估的设计模式，对复杂任务评测设计有参考价值；但游戏开发领域相对垂直，当前公开内容未包含性能数据，也未明确与AI agent工程的关联，对多数AI agent工程师的即时参考价值有限。

**「可关注」** 可关注：长链路复杂任务的端到端评测，可通过拆分为多阶段可独立评估的单元降低评估难度，是当前复杂任务评测设计的可参考模式。

**Tags**: `#eval`

---

<a id="item-agent-engineer-8"></a>
### [DriveBlox 代码积木世界与实例级 KV 缓存](https://huggingface.co/papers/2612.04169) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-03 推介 arXiv 预印本 DriveBlox（论文编号 2612.04169）。该驾驶视频扩散模型采用代码定义的积木世界作为可控场景抽象，由闭环编码代理从单张图像或视频构建；同时引入实例级 KV 缓存，将缓存单元从帧级细化到实例级，解决长视频 rollout 中 token 归属不清的问题。论文核心记忆与 world modeling 技术可迁移，但当前内容被截断，无法全面评估实现细节，且驾驶仿真属利基应用领域。

rss · Hugging Face Daily Papers · Dec 3, 00:00

**「为什么重要」** 论文提出的实例级 KV 缓存与代码定义世界建模技术，对 agent 记忆系统和环境建模有潜在迁移价值。但当前仅停留在预印本阶段，其他场景下的实际效果尚未验证。

**「可关注」** 可关注：实例级 KV 缓存将缓存粒度从帧级提升到实例级，为长序列生成中的 token 归属问题提供了可迁移的设计思路。

**Tags**: `#memory`, `#coding-agent`

---

<a id="item-agent-engineer-9"></a>
### [Cognition 完成 $3B 融资](https://cognition.ai/blog/cognition-at-78b) ⭐️ 5.8/10

Cognition 宣布完成 $3B 融资，估值 $78B，由 Founders Fund、General Catalyst、Lightspeed、Khosla Ventures 与 Avenir 领投。自 9 月上一轮以来，Devin 每日合并 PR 数增长 95%，收入年化从近 $900M 增至超 $1.4B，会话成本降低最多 40%。公司同步推出 Devin Bots 与 Devin Security 2.0；Devin Bots 已用于保持 Android 与 iOS 应用 parity、将 bug report 转为已发布修复，并维持 P99 延迟低于 150ms。约 20% 的 Devin 会话涉及安全相关工作，安全扫描量近两月增长 5 倍；客户包括 NVIDIA、Citi、NASA 等，其中 Citi 在 14,000 名工程师中部署 Devin，技术供应商支出节省 30%，ROI 超 20 倍。

rss · Cognition Blog · Dec 3, 12:00

**「为什么重要」** 这则公告未披露架构细节或可复现 benchmark，但确认了 Devin 在商业上的规模化落地，并将产品重心明确指向「长期自主运行的 Bots」与「安全扫描」。对 coding agent 工程师而言，值得留意的是安全场景占比升至 20% 以及客户侧对 ROI 与延迟的表述，但具体实现仍不可见。

**「可关注」** 可关注：Devin 安全扫描量两个月增长 5 倍，且 20% 会话涉及安全工作，显示安全已成为 coding agent 的高频场景，但公告未提供扫描覆盖率、误报率或模型选型等可复用的工程细节。

**Tags**: `#coding-agent`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Claude Code 企业价值研究发布](https://claude.com/resources/articles/understanding-the-business-value-of-claude-code) ⭐️ 7.8/10

Anthropic 官方博客披露其赞助 IDC 完成的 Claude Code 企业价值研究，调研了 4 家美国金融、制造、医疗、专业服务领域的企业，这些企业当时仅投入 Claude Code 生产使用数月，从开发时间节省、软件交付速度、代码现代化三个维度评估工具价值。IDC 调研显示，4 家企业使用 Claude Code 的开发团队平均节省 46.7% 的开发时间，相当于每名开发者每周在 40 小时工作制下释放 18.7 小时产能，按每家企业平均 1063 名开发者计算，每年开发者人力成本价值节省约 4960 万美元，其中代码现代化与迁移相关项目平均快 50% 以上完成。企业将释放的产能投入待办事项、技术债处理、系统现代化与实验性工作，产品方向、优先级、合规等关键决策仍由人类负责。

rss · Claude Blog · Dec 3, 00:00

**「为什么重要」** 该研究为正在评估智能编码工具落地的技术、工程、财务负责人提供了可参考的企业价值衡量维度与落地场景依据。

**「可关注」** 可关注：企业将 Claude Code 用于常规 SDLC 工作，释放的开发者产能多被投入待办项、技术债、系统现代化与实验性工作。

**Tags**: `#lab`, `#product`, `#industry`

---

<a id="item-ai-daily-2"></a>
### [Gemini 代理平台 Token 滥用检测预览](https://developers.googleblog.com/catch-token-misuse-with-agent-anomaly-detection/) ⭐️ 7.8/10

Google在Gemini Enterprise Agent Platform的Agent Anomaly Detection工具中上线私有预览的Token Misuse detector，用于识别代理会话中的token浪费行为，不会误判合法高用量用户。该工具采用两阶段流水线，先通过统计规则初筛所有流量，再对疑似滥用会话用LLM深度判定，检测延迟约2分钟，不影响代理正常执行。目前该功能面向使用ADK 2.1.0或更高版本部署代理的团队开放私有预览，文档已提供访问申请、前提条件与一键设置说明。在七小时A/B测试中，该检测对runaway-token滥用的召回率从29%提升至76%，精确率从94%提升至98%，对合法高用量用户零误报。

rss · Google Developers AI · Dec 3, 00:00

**「为什么重要」** 企业开放代理给外部用户时，常面临滥用导致的token浪费问题，传统固定token上限方案会误伤需要大量token的合法高价值用户，该工具通过行为分析区分滥用与正常高用量，可在不干扰正常业务的前提下降低企业token成本。

**「可关注」** 可关注：该检测默认开启，可配合ADK回调通过API查询检测结果，在滥用会话下一轮对话发起前将其终止，进一步减少无效token消耗。

**Tags**: `#product`, `#industry`, `#lab`

---

<a id="item-ai-daily-3"></a>
### [Antigravity 支持 Eclipse](https://developers.googleblog.com/bringing-google-antigravity-to-your-eclipse-ide/) ⭐️ 7.8/10

Google 官方宣布其 Gemini 驱动的 Antigravity AI agent 扩展正式上线 Eclipse Marketplace，将 Eclipse 加入此前已支持的 IDE 列表，覆盖数千万企业级开发者。该扩展原生停靠于 Eclipse 编辑器侧边栏，自动同步 IDE 主题，严格受工作区与文件夹信任控制，提供自主 agent 编排、交互式实现方案、后台子代理沙箱能力，支持与 Eclipse 原生对比编辑器联动，具备单步撤销、内联接受/拒绝功能，且不会覆盖未保存的编辑内容与待审核项，待审核内容可跨 IDE 重启持久化。用户还可通过 @terminal 拉取近期终端命令、退出码、构建失败信息实现快速修复，也可通过扩展视图提交一键反馈或崩溃报告。

rss · Google Developers AI · Dec 3, 00:00

**「为什么重要」** Eclipse 是数十年企业级开发的核心工作环境，承载大量企业 Java 代码库、OSGi 插件、C/C++ 系统及云后端项目，此次扩展让存量 Eclipse 用户无需切换已调优的工作区布局、构建路径和快捷键即可使用 AI agent 能力，降低了 AI 工具的接入成本。

**「可关注」** 可关注：Antigravity for Eclipse 原生适配 Eclipse 主题与工作区/文件夹信任控制，不覆盖未保存的编辑内容，支持通过 @terminal 拉取终端上下文实现快速修复。

**Tags**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [OpenAI 对齐测量方法论发布](https://openai.com/index/how-we-measure-alignment) ⭐️ 6.8/10

OpenAI 发布官方博客，阐述其测量 AI 对齐的三种方法：静态评估、训练与部署期间监控、对抗性审计。文章解释了每种方法能揭示的信息及其局限性。该博客为解释性内容，未宣布新模型或政策变更。

rss · OpenAI Blog · Dec 3, 12:00

**「为什么重要」** 该博客提供了行业对齐评估实践的透明度，展示了大型实验室如何系统性衡量模型安全性。这有助于研究社区理解当前评估框架的能力边界。

**「可关注」** 可关注：静态评估、训练与部署监控、对抗性审计三者的互补性及各自盲区。

**Tags**: `#lab`, `#eval`, `#alignment`, `#methodology`

---

<a id="item-ai-daily-5"></a>
### [OpenAI、Intuit 合作推出 NightFalcon](https://openai.com/business/customer-stories/intuit) ⭐️ 5.8/10

2026年12月3日，OpenAI 官方博客发布与 Intuit 的合作内容，双方推出安全自动化方案 NightFalcon。该方案整合 Intuit 的业务上下文与 OpenAI 的网络安全能力，目标为自动化安全调查并引导修复流程。当前公开材料未披露该方案的具体技术实现、落地范围与效果数据。

rss · OpenAI Blog · Dec 3, 14:00

**「可关注」** 可关注：结合企业业务上下文与网络安全能力的安全调查自动化方案 NightFalcon 的相关进展。

**Tags**: `#industry`, `#product`, `#lab`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [豆包工作 AI 同事 飞书企业开放试用](https://www.ifanr.com/1698035?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 8.0/10

豆包工作宣布原「豆包工作伙伴」升级为「豆包工作 AI 同事」，面向所有飞书企业客户全量开放，开通即可获得14天免费试用额度。领取需飞书企业管理员开放相应权限并完成AI同事入职审批，材料未提及试用截止时间。

rss · 爱范儿 · Dec 3, 04:41

**「为什么重要」** 过去三个月已有上千家企业参与共创，落地供应链管理、售后催办等实际业务场景，本次全量开放后飞书企业客户可直接接入使用。

**「可关注」** 可关注：飞书企业客户需管理员开放权限并完成AI同事入职审批，支持通过API插件或Computer Use接入自有业务系统，团队可共同维护AI的工作记忆与Skill。

**Tags**: `#limited-free`, `#promo`, `#free-tier`, `#enterprise`

---

<a id="item-ai-deals-2"></a>
### [免费 MCP 服务器 查美国房产城市记录](https://github.com/L3R-AI/l3r-mcp) ⭐️ 7.0/10

Show HN 用户 danekveton 开源免费 L3R MCP 服务器，无需账号即可查询美国房产及城市公共记录，覆盖超 1.23 亿处房产、2200 余个县，纽约市与旧金山数据最完整，无明确失效时间。

rss · HN Free API / Credits · Dec 3, 17:24

**「为什么重要」** 该服务聚合公开公共记录，零注册成本即可调用，对需要美国房产、城市 ordinance 相关数据的 coding agent 场景是可用免费资源，目前无明确下架通知。

**「可关注」** 可关注：该 MCP 服务器未公布调用额度限制，不同县市数据覆盖厚度差异大，NYC 与 SF 数据完整度最高。

**Tags**: `#free-tier`, `#api`, `#open-data`, `#mcp`

---