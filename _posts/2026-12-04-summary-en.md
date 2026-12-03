---
layout: default
title: "Horizon Summary: 2026-12-04 (EN)"
date: 2026-12-04
lang: en
---

> From 187 items, 16 important content pieces were selected

---

**Agent Harness Architecture**
1. [mastra-ai/mastra @mastra/core@1.87.0 发布](#item-harness-arch-1) ⭐️ 8.8/10
2. [adk-python v2.16.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [langchain-anthropic 1.8.0 发布](#item-harness-arch-3) ⭐️ 7.8/10

**AI Agent Engineer**
1. [Prelude 9B 开源欧洲模型发布](#item-agent-engineer-1) ⭐️ 7.0/10
2. [MiniMax-M4 开源原生多模态 MoE 模型](#item-agent-engineer-2) ⭐️ 7.0/10
3. [datasette-graphql 3.1a0 发布](#item-agent-engineer-3) ⭐️ 6.8/10
4. [Molmo 3 发布 开源3D视觉语言模型](#item-agent-engineer-4) ⭐️ 6.8/10
5. [EmbodiVerse 基准 1k 任务 143 种具身形态](#item-agent-engineer-5) ⭐️ 6.0/10
6. [DriveBlox 代码定义积木世界](#item-agent-engineer-6) ⭐️ 6.0/10
7. [MemRSI 提出记忆策略-Harness 递归进化](#item-agent-engineer-7) ⭐️ 6.0/10
8. [VisionPsy2 亚1B端侧VLM发布](#item-agent-engineer-8) ⭐️ 5.8/10
9. [2026 中期选举 Claude 使用报告](#item-agent-engineer-9) ⭐️ 5.8/10

**AI Daily**
1. [OpenAI 详解对齐测量三方法](#item-ai-daily-1) ⭐️ 7.8/10
2. [Google Antigravity Eclipse 扩展发布](#item-ai-daily-2) ⭐️ 7.8/10
3. [Claude Code 企业价值报告发布](#item-ai-daily-3) ⭐️ 6.8/10
4. [Intuit 与 OpenAI 推出 NightFalcon](#item-ai-daily-4) ⭐️ 6.3/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [mastra-ai/mastra @mastra/core@1.87.0 发布](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.87.0) ⭐️ 8.8/10

mastra-ai/mastra 发布 @mastra/core@1.87.0。核心变更包括：多租户调度支持外部 tick 驱动（\`runScheduleTick\`、\`SchedulesStorage.forTenant\`），知识存储批量操作将 PostgreSQL 20 页刷新的 SQL 语句从约 950 条降至 60 条以下。跨进程 agent 信号通过 Memory 域持久化，新增频道回复模式工具链与 TimeSignalProvider 时间注入，同时包含多项破坏性变更。

github · PaulieScanlon · Dec 3, 01:00

**「设计要点」** 跨进程信号机制在 Memory 存储的 messages 表中使用保留线程 ID（\`mastra-queue:pending:&lt;threadId&gt;\`、\`mastra-queue:taken:&lt;threadId&gt;\`）持久化待处理信号，依赖 PostgreSQL 或 LibSQL 等共享存储实现进程间传递。多租户调度在存储层通过 \`forTenant\(tenantId\)\` 隔离数据，外部 tick runner 将调度触发与进程生命周期解耦。

**「改了什么」** 新增 \`runScheduleTick\` 与 \`SchedulesStorage.forTenant\(tenantId\)\` 实现多租户外部调度；知识存储批量 API 将 PostgreSQL 20 页刷新的 SQL 语句从约 950 条降至 60 条以下。evented agent 现在通过 Memory 域持久化待处理信号，支持跨进程接收；频道适配器新增 \`replyMode: &\#x27;tool&\#x27;\`、\`threadLink\` 和 \`createChannelAttachFileTool\(\)\`，TimeSignalProvider 自动注入当前时间与用户时区。

**Tags**: `#runtime`, `#memory`, `#agents`, `#permissions`

---

<a id="item-harness-arch-2"></a>
### [adk-python v2.16.0 发布](https://github.com/google/adk-python/releases/tag/v2.16.0) ⭐️ 7.8/10

adk-python v2.16.0 于 2026-12-03 发布。新增实验性 GroundingPlugin 做会话与轮次级事实校验，GridSearchAgentOptimizer 支持多目标 agent 参数搜索。GeminiDecisionsClassifier 通过 Gemini Decisions API 路由工作流，Eventarc 工具集升至稳定。远程沙箱与默认 A2A 任务存储完成安全加固，兼容 google-genai 3.x（&lt;4）。

github · i-yliu · Dec 3, 19:30

**「设计要点」** 默认内存 A2A 任务存储按用户隔离，保留上限 1 小时或 10,000 条。远程沙箱拒绝工作区逃逸路径，Workflow.retry\_config 冻结且子节点重试策略不再回退到工作流级配置。

**「改了什么」** 新增 GroundingPlugin、GridSearchAgentOptimizer、GeminiDecisionsClassifier 与 load\_skill\_from\_markdown，Eventarc 工具集升至稳定。远程沙箱路径校验收紧，默认 A2A 任务存储增加用户作用域与容量上限，Workflow.retry\_config 冻结且子节点重试策略覆盖父级回退。

**Tags**: `#sandbox`, `#a2a`, `#tools`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [langchain-anthropic 1.8.0 发布](https://github.com/langchain-ai/langchain/releases/tag/langchain-anthropic%3D%3D1.8.0) ⭐️ 7.8/10

langchain-ai/langchain 发布 langchain-anthropic 1.8.0。该版本新增 \`AnthropicPauseTurnMiddleware\` 用于处理工具调用场景下的暂停 API 轮次，并在模型配置文件中暴露 prompt-cache 策略以支持运行时前缀缓存调优。此外完成 retiring Claude 4.5 模型替换及模型档案数据刷新。

github · github-actions\[bot\] · Dec 3, 17:02

**「设计要点」** \`AnthropicPauseTurnMiddleware\` 以中间件形式插入 Anthropic 调用链路，处理 agent 工作流中的暂停轮次恢复。模型配置文件新增 prompt-cache 策略字段，允许运行时按模型配置前缀缓存行为。

**「改了什么」** 新增 \`AnthropicPauseTurnMiddleware\` 处理暂停 API 轮次，模型配置文件暴露 prompt-cache 策略以支持运行时前缀缓存调优。 retiring Claude 4.5 模型完成替换，模型档案数据同步刷新。

**Tags**: `#runtime`, `#prefix-cache`, `#tools`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Prelude 9B 开源欧洲模型发布](https://openeurollm.eu/blog/prelude-announcement) ⭐️ 7.0/10

OpenEuroLLM 于 2026 年 12 月 3 日发布 9B 参数全开源 Prelude 大模型，采用 Apache 2.0 许可，公开全部训练检查点、训练数据、代码、配置、W&amp;B 日志与评估结果。32B 参数 successor 版本正在训练，可通过 Hugging Face Space 公开追踪进度。该模型为 coding agent 工程师提供可复现、可审计的基础模型，可用于微调或部署，目前未披露 agent 专属性能基准。

hackernews · magru · Dec 3, 17:32 · [Discussion](https://news.ycombinator.com/item?id=50749376)

**「为什么重要」** 该模型是欧洲少有的全栈开源大模型尝试，训练全链路公开可审计，32B 版本训练进度公开追踪；但目前未披露 agent 专属性能基准，实际效果尚未验证。

**「可关注」** 可关注：Prelude 9B 全栈开源且训练日志公开，适合需要可审计、可复现基础模型的微调或部署场景；32B 训练进度可通过 Hugging Face Space 公开追踪。

**「评论」** 社区评论普遍肯定 Prelude 全栈开源与训练全链路可观测的透明度；部分用户质疑此类欧洲项目实际影响有限，存在获取欧盟资金的动机猜测；也有声音认为其象征意义大于实际性能，期待后续视觉模型跟进。另有评论指出该项目由欧洲委员会主导的 EuroHPC JU 相关超算设施支持。

**Tags**: `#eval`, `#observability`, `#coding-agent`

---

<a id="item-agent-engineer-2"></a>
### [MiniMax-M4 开源原生多模态 MoE 模型](https://github.com/MiniMax-AI/MiniMax-M4) ⭐️ 7.0/10

2026年12月3日，MiniMax发布开源原生多模态MoE模型MiniMax-M4，配套公开技术报告。社区用户引用的官方博客内容显示，M4在华为950DT芯片上以100 TPS输出速度部署时，吞吐量是部署在英伟达GB300上的Kimi K3.1的3倍，尽管950DT的HBM容量仅为GB300的50%、算力仅为13%。该模型可供AI Agent工程师评估集成、适配及服务端部署价值，但社区有过往MiniMax模型存在benchmark过拟合、编码能力弱于同代Kimi 的 anecdotal 反馈，实际表现需结合场景验证。

hackernews · cmrdporcupine · Dec 3, 15:52 · [Discussion](https://news.ycombinator.com/item?id=50747624)

**「为什么重要」** 该模型开源且技术报告覆盖架构、训练、强化学习等细节，为AI Agent工程师提供了新的模型选型参考；其公布的国产芯片部署性能数据，对服务端harness的异构部署优化有参考价值，但实际场景表现及过往代际问题是否延续仍未证实。

**「可关注」** 可关注：MiniMax-M4技术报告中关于MoE架构、强化学习训练的细节，以及其国产芯片部署的吞吐量数据，可结合自身Agent场景做适配验证，同时需留意社区反馈的过往代际模型benchmark过拟合的anecdotal问题。

**「评论」** 社区对M4技术报告的广度与细节给予正面评价，有用户将其细节程度与DeepSeek V4.1技术报告对比并给予肯定，也有用户分享过往MiniMax M2、M3存在benchmark过拟合、实际编码能力弱于同代Kimi的anecdotal体验，另有用户关注其国产芯片部署的成本效率优势。

**Tags**: `#eval`, `#coding-agent`, `#harness`

---

<a id="item-agent-engineer-3"></a>
### [datasette-graphql 3.1a0 发布](https://github.com/simonw/datasette-graphql/releases/tag/3.1a0) ⭐️ 6.8/10

2026年12月3日，simonw 官方发布 datasette-graphql 3.1a0 alpha 版本，要求最低依赖 Datasette 1.0a47 或更高版本。本次更新核心包括：GraphQL 查询以登录 actor 身份运行，支持需认证的实例与表；GraphQL 相关 UI 元素仅向有数据库查看权限的 actor 展示；修复隐藏表外键、日期列类型、下划线开头主键导致的 schema 错误，同时升级 bundled GraphiQL 至 4.1.2 并修复 base\_url 场景下的端点问题。该版本面向使用 Datasette 构建带权限 GraphQL 接口的开发者，以及基于该插件设计 agent 工具链的团队。

github · simonw · Dec 3, 19:04

**「为什么重要」** 该版本补上了此前权限控制与 schema 稳定性的核心缺口，对需要将 datasette-graphql 接入权限化工具链的开发者有直接参考价值。但作为 alpha 版本，其稳定性尚未经过大规模验证，不建议直接用于生产环境。

**「可关注」** 可关注：接入该插件需满足 Datasette≥1.0a47 的版本要求，且需针对隐藏表外键、日期类型列、下划线开头主键的场景验证 GraphQL schema 正确性。

**Tags**: `#permissions`, `#harness`, `#coding-agent`

---

<a id="item-agent-engineer-4"></a>
### [Molmo 3 发布 开源3D视觉语言模型](https://huggingface.co/blog/allenai/molmo3) ⭐️ 6.8/10

Allen AI与Hugging Face于2026年12月3日发布开源视觉语言模型家族Molmo 3，首批开放4B与8B两个版本，同步公开训练数据、训练代码与权重，该模型是双方联合推出的「Beyond the Model」系列开放研究发布的最后一个项目。Molmo 3在保留Molmo 2通用图像、视频理解能力的基础上，新增3D几何理解、3D定位、空间与具身推理能力，支持点定位、分割、深度图输入，可估计物体距离、表面朝向，跨视角定位同一目标点。评估显示其在点转深度、点转法线预测，2D/3D多视角定位等任务上超过Gemini 4 Argon、GPT-6 Astra等闭源模型，以及Qwen3系列等开源通用视觉语言模型；4B版本作为视觉语言动作策略骨干时，在标准机器人操作基准上与同尺寸Qwen模型表现持平，空间难度更高的任务上更优。该模型主要面向具身AI、机器人、增强现实、3D重建等领域的研发者与研究者。

rss · Hugging Face Blog · Dec 3, 15:55

**「为什么重要」** 这是当前少数开放权重的具备原生3D空间与具身推理能力的视觉语言模型，填补了开源生态在相关能力供给上的空白，为相关领域的研发提供了可自由修改、复用的基础模型与配套数据资源。

**「可关注」** Molmo 3采用的注意力式点定位架构、原生分割实现，以及从含噪声的3D源数据中提取可靠标注的方法，可作为开源视觉语言模型集成空间能力的参考实现。

**Tags**: `#vision-language-model`, `#3d-grounding`, `#open-weights`, `#embodied-ai`

---

<a id="item-agent-engineer-5"></a>
### [EmbodiVerse 基准 1k 任务 143 种具身形态](https://huggingface.co/papers/2612.04362) ⭐️ 6.0/10

2026-12-03，Hugging Face Daily Papers 发布 preprint，提出 EmbodiVerse，首个大规模开放世界具身智能基准测试。该基准包含 1,000 个任务、143 种具身形态，基于真实到模拟流水线构建，并纳入缺失配置信息、传感器故障、执行器故障等真实部署故障场景以评估智能体鲁棒性。材料指出该工作聚焦具身智能而非软件 agent，对更广泛的 agent 工程社区相关性有限，且内容截断、缺乏确认的生产采用，限制其即时可行动价值。

rss · Hugging Face Daily Papers · Dec 3, 00:00

**「为什么重要」** EmbodiVerse 填补了物理 AI 在开放世界场景下的评估工具空白，但材料明确其与软件 agent 工程主线距离较远，且无生产采用确认，因此对 coding agent / harness 工程师的参考价值有限。

**「可关注」** 可关注：具身智能评估开始纳入真实部署故障（传感器、执行器、配置缺失），但该基准聚焦物理机器人而非软件 agent，与当前 coding agent 工程主线存在距离。

**Tags**: `#eval`

---

<a id="item-agent-engineer-6"></a>
### [DriveBlox 代码定义积木世界](https://huggingface.co/papers/2612.04169) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-03 推送论文 DriveBlox（arXiv: 2612.04169），提出一种驾驶视频扩散模型。该模型以闭环编码智能体从单张图像或视频构建的代码定义积木世界为条件，通过实例级 KV 缓存实现精准场景控制与长时序生成一致性。现有驾驶生成器仅以交通参与者和道路布局为条件，导致静态世界与自车运动未明确，且帧级内存增长快、无法区分缓存 token 所属实例。当前摘要内容截断，缺少完整技术细节、性能验证数据与实现上下文，无法直接转化为可落地的 agent 改进方案，但相关机制对智能体内存设计与编码智能体工作流有参考价值。

rss · Hugging Face Daily Papers · Dec 3, 00:00

**「为什么重要」** 该工作将代码生成的世界表示与实例级缓存机制结合，针对驾驶视频生成的长期一致性与内存效率问题。对设计 coding agent 的长时序内存管理有参考价值，但摘要截断使实际性能收益与工程开销无法评估。

**「可关注」** 可关注：实例级 KV 缓存机制可能为长时序生成任务中的内存管理提供新思路，但需完整论文验证其实际 overhead 与检索精度。

**Tags**: `#memory`, `#coding-agent`

---

<a id="item-agent-engineer-7"></a>
### [MemRSI 提出记忆策略-Harness 递归进化](https://huggingface.co/papers/2611.36706) ⭐️ 6.0/10

HF Daily Papers 于 2026-12-03 介绍 MemRSI 框架。该框架通过递归策略-Harness 协同进化实现自我改进个人记忆代理，针对静态 Harness 限制策略提升的问题，构建多模态记忆环境与结构化记忆库。目前仅公开摘要，无实现细节、性能基准或可复现产物。

rss · Hugging Face Daily Papers · Dec 3, 00:00

**「为什么重要」** 这提出策略与 Harness 耦合进化的思路，可能影响记忆系统设计。但缺乏实现和基准，实际效果尚未验证。

**「可关注」** 静态 Harness 成为记忆策略改进瓶颈这一诊断，可对照现有 harness 设计检查耦合失效点。

**Tags**: `#memory`, `#harness`, `#orchestration`

---

<a id="item-agent-engineer-8"></a>
### [VisionPsy2 亚1B端侧VLM发布](https://huggingface.co/blog/qvac/visionpsy2-blog) ⭐️ 5.8/10

2026年12月3日，Hugging Face博客发布Tether AI Research推出的VisionPsy2系列视觉语言模型，包含两款亚1B参数规格：质量导向的850M旗舰版和通过深度剪枝、MLP宽度剪枝、词表剪枝压缩得到的490M超紧凑版。该系列基于增强后训练与失效分析pipeline优化，在26个多模态基准测试中，850M版本平均得分69.30，为当前评估的4B以下参数量VLM最高分，490M版本平均得分60.98，为0.5B以下参数量VLM最高分。实测850M版本在Galaxy S26+上推理耗时低于4秒，内存占用1.2GB；490M版本推理耗时2.9秒，内存占用0.8GB。模型权重以Apache 2.0协议开源，提供GGUF量化版本，支持Transformers、vLLM、llama.cpp及QVAC SDK部署，官方明确将端侧自主智能体、本地视觉处理作为核心落地方向。

rss · Hugging Face Blog · Dec 3, 05:01

**「为什么重要」** 该系列是当前公开4B以下参数量VLM中性能最高的开源方案，首次在亚1B参数规模上实现了可实用的端侧多模态推理能力，填补了小参数VLM在端侧部署的性能空白；其官方明确将端侧自主智能体作为目标场景之一，为相关agent开发提供了新的基础模型选项。

**「可关注」** 可关注：VisionPsy2-490M通过深度剪枝、MLP宽度剪枝与词表剪枝，在保留约88%旗舰版性能的前提下将参数量压缩至490M，内存占用仅0.8GB，推理耗时2.9秒，适合资源受限的端侧agent场景部署。

**Tags**: `#model`, `#on-device`, `#vlm`

---

<a id="item-agent-engineer-9"></a>
### [2026 中期选举 Claude 使用报告](https://www.anthropic.com/research/2026-midterms) ⭐️ 5.8/10

Anthropic 于 2026 年 12 月 3 日发布研究博客，披露 2026 年美国中期选举期间 Claude.ai 的使用数据。选举日约 9.6% 的美国 Claude 对话涉及政治，5.3% 具体讨论选举或投票；约 70% 的选举对话寻求信息，仅 0.05%–0.2% 要求代为决定投票对象，但在法官选举、投票措施等低知名度竞选中，用户请求辅助权衡选项的比例达 52%–73%。Anthropic 的选举护栏将用户导向 TurboVote 等可靠来源，选举相关滥用约 0.002% 被标记为违规，团队封禁数百个用于生成假新闻、虚假社交账号及未披露付费政治宣传的账号。分析基于 10 月 12 日至 11 月 8 日约每周 100 万条、高峰日每日 12.5 万条对话的隐私保护抽样，以及约 25 万个独立账户样本。

rss · Anthropic Research · Dec 3, 00:00

**「为什么重要」** 该研究提供了大规模选举期间 AI 使用行为的实证基线，区分了信息查询与决策辅助请求的分布。对构建选举场景 AI 护栏的团队而言，低知名度竞选中用户更倾向委托决策（73% 的法官选举对话请求辅助）与滥用占比极低（0.002%）这两个发现，可直接用于调整监控策略与资源分配。

**「可关注」** 可关注：选举相关滥用虽仅占 0.002%，但集中于生成假本地新闻、虚假社交账号及未披露付费推广四类模式，这为 agent 安全过滤器的规则优先级提供了具体参考。

**Tags**: `#observability`, `#permissions`, `#safety`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [OpenAI 详解对齐测量三方法](https://openai.com/index/how-we-measure-alignment) ⭐️ 7.8/10

OpenAI 官方博客阐述三类 AI 对齐测量方法：静态评估（static evals）、训练与部署监控、对抗性审计（adversarial auditing）。文章说明每类方法可揭示的信息范围及各自局限。未提供具体量化指标或性能对比数据。

rss · OpenAI Blog · Dec 3, 12:00

**「为什么重要」** OpenAI 作为主要 AI 实验室，公开其对齐测量框架有助于行业理解安全实践现状。三类方法覆盖评估、监控与审计环节。

**「可关注」** 可关注：OpenAI 将静态评估、训练部署监控、对抗审计并列为三类基础对齐测量手段，且公开承认各自存在局限。

**Tags**: `#lab`, `#eval`, `#policy`

---

<a id="item-ai-daily-2"></a>
### [Google Antigravity Eclipse 扩展发布](https://developers.googleblog.com/bringing-google-antigravity-to-your-eclipse-ide/) ⭐️ 7.8/10

Google 正式发布面向 Eclipse IDE 的 Antigravity 扩展，目前已上线 Eclipse Marketplace。该扩展将 Antigravity 此前已支持的 VS Code、JetBrains 系列、Visual Studio、Xcode、Zed 之外的 IDE 列表新增 Eclipse，面向数百万使用 Eclipse 开发企业 Java 代码库、C/C++ 系统、OSGi 插件及云后端的开发者群体。扩展原生嵌入 Eclipse 工作区，停靠于编辑器侧边栏，自动同步 IDE 主题，从上线第一天起就受工作区与文件夹信任控制约束，支持自主 Gemini 驱动 AI Agent 编排、交互式实现方案、后台子 Agent 沙箱，可在 Eclipse 原生对比编辑器中并排查看 Agent 建议，支持单步撤销与内联接受/拒绝操作，还可通过 @terminal 调用终端历史命令、构建失败记录辅助修复问题。

rss · Google Developers AI · Dec 3, 00:00

**「为什么重要」** Eclipse 是数百万企业开发者长期使用的核心开发平台，此次扩展发布让这部分群体无需更换工作环境即可使用 Gemini 驱动的自主 AI Agent 能力，填补了 Antigravity 在企业级 IDE 场景的覆盖空白。

**「可关注」** 可关注：Antigravity for Eclipse 原生适配 Eclipse 工作区信任控制，不会覆盖未保存的缓冲区与并发编辑，待处理的审查内容会在 IDE 重启后持久保留。

**Tags**: `#lab`, `#product`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [Claude Code 企业价值报告发布](https://claude.com/resources/articles/understanding-the-business-value-of-claude-code) ⭐️ 6.8/10

Anthropic 发布一项由 IDC 进行的商业价值研究，调研四家美国金融、制造、医疗和专业服务企业使用 Claude Code 的情况。IDC 报告称，这些企业的软件工程团队平均节省 46.7% 开发时间，相当于每名开发者每周释放 18.7 小时；按每家机构平均 1,063 名开发者计算，年化员工时间价值约 4,960 万美元。节省主要来自重复编码、设计、调试和测试，覆盖 SDLC 各环节，代码现代化迁移速度平均提升超 50%。该研究由 Anthropic 赞助，受访组织当时仅投入生产数月，样本量仅四家，数据基于工程领导者访谈，非独立第三方审计。

rss · Claude Blog · Dec 3, 00:00

**「为什么重要」** 该研究为技术领导者评估编码代理的商业回报提供了量化参考，但样本仅四家且处于早期采用阶段，结论普适性有限。

**「可关注」** 可关注：Claude Code 分析后台提供 Value 标签页与贡献指标（beta），Enterprise 客户可通过智能报告对照自身数据验证时间节省假设。

**Tags**: `#product`, `#industry`, `#lab`

---

<a id="item-ai-daily-4"></a>
### [Intuit 与 OpenAI 推出 NightFalcon](https://openai.com/business/customer-stories/intuit) ⭐️ 6.3/10

OpenAI 与 Intuit 联合推出 NightFalcon，将 Intuit 的业务上下文与 OpenAI 的网络安全能力结合，用于自动化安全调查并指导修复。目前公开信息仅提及该工具定位，未披露具体技术细节与既有能力的明确差异。

rss · OpenAI Blog · Dec 3, 14:00

**「可关注」** 可关注：NightFalcon 尝试将业务上下文与网络安全能力整合，用于自动化安全调查与修复指导场景。

**Tags**: `#industry`, `#product`, `#lab`

---