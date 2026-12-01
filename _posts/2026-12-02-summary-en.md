---
layout: default
title: "Horizon Summary: 2026-12-02 (EN)"
date: 2026-12-02
lang: en
---

> From 198 items, 15 important content pieces were selected

---

**Agent Harness Architecture**
1. [adk-go v2.9.0 发布](#item-harness-arch-1) ⭐️ 5.8/10
2. [LangGraph 1.2.25 发布](#item-harness-arch-2) ⭐️ 5.3/10

**AI Agent Engineer**
1. [DR Tulu 2 与 DR-Anything 开源发布](#item-agent-engineer-1) ⭐️ 8.8/10
2. [IBM CUGA 配置优化 VAKRA 表现](#item-agent-engineer-2) ⭐️ 8.8/10
3. [Amazon Ergo 开源模型发布](#item-agent-engineer-3) ⭐️ 8.0/10
4. [Cloudflare 开源 Clairic OCR 模型](#item-agent-engineer-4) ⭐️ 7.0/10
5. [Skill-Venus 论文：按需技能搜索框架](#item-agent-engineer-5) ⭐️ 7.0/10
6. [MarrBench 多模态视觉基准发布](#item-agent-engineer-6) ⭐️ 7.0/10
7. [HF 论文：EmbodiedExploreGym 基准发布](#item-agent-engineer-7) ⭐️ 6.0/10
8. [LiveCue 论文：VLM 流式主动交互边界](#item-agent-engineer-8) ⭐️ 6.0/10
9. [inspect\_ai 0.3.293 发布](#item-agent-engineer-9) ⭐️ 5.5/10

**AI Daily**
1. [DeepSeek 开源昇腾推理代码 DeepInfer](#item-ai-daily-1) ⭐️ 8.8/10
2. [OpenAI 与 AWS 扩大 re:Invent 合作](#item-ai-daily-2) ⭐️ 6.8/10
3. [ReMind 5B模型STEVO-Bench总分第一](#item-ai-daily-3) ⭐️ 5.5/10
4. [Nvidia 黄仁勋复职 AI 证黎曼猜想](#item-ai-daily-4) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [adk-go v2.9.0 发布](https://github.com/google/adk-go/releases/tag/v2.9.0) ⭐️ 5.8/10

Google ADK Go v2.9.0 发布于 2026-11-30，新增 REST 工件版本列表、RunConfig HTTP 选项与标签合并进模型请求并用 agent 名称标记、GCP mTLS 端点选择、实验性 FallbackModel 移植、SQLite 事件存储与记忆搜索、技能注册表、Gemini 上下文缓存生命周期管理及 Vertex AI RAG 检索配置暴露。模型层新增 Capabilities\(\) 与 LLMResponse 访问器以支持工具输出 schema，工件版本号从 0 开始编号。无重大架构变更或破坏性变更说明。

github · adk-go-bot · Dec 1, 09:35

**「设计要点」** 运行时通过 FromContext 读取活跃 runner 插件，会话层新增 NodeInfo.Name、RunID 与 ParentRunID 以支持链路追踪。记忆层新增 SQLite 后端，工具层扩展 BigQuery 只读执行、GCS 技能源及内存技能源，权限层统一向 Google API 主机和 Vertex AI 呈现客户端证书。

**「改了什么」** 相对 v2.8.0，v2.9.0 将 RunConfig 的 HTTP 选项和标签合并进模型请求并用 agent 名称标记，新增 REST 工件版本列表接口与版本化工件加载，实验区移植 Python FallbackModel。Gemini 模型增加上下文缓存生命周期管理与追踪，SQLite 作为事件存储和记忆搜索后端新增，技能注册表与 ToolCallIntegrityPlugin 新增。

**Tags**: `#runtime`, `#tools`, `#permissions`

---

<a id="item-harness-arch-2"></a>
### [LangGraph 1.2.25 发布](https://github.com/langchain-ai/langgraph/releases/tag/1.2.25) ⭐️ 5.3/10

LangGraph 1.2.25 发布，修复核心状态处理与工具流式传输问题。StateGraph 输入消息 ID 现在在保存前完成分配，避免状态追踪错误。\`stream\_mode=&quot;tools&quot;\` 支持单独触发工具事件实时流式输出，\`StreamMode\` 公开类型新增 \`&quot;tools&quot;\` 选项。内部将 \`\_\_root\_\_\` 通道重命名为 \`ROOT\` 常量，无破坏性变更。

github · github-actions\[bot\] · Dec 1, 15:43

**「改了什么」** 修复 StateGraph 输入消息 ID 分配时机，确保写入前赋值。修复 \`stream\_mode=&quot;tools&quot;\` 单独使用时的工具事件实时流式输出。公开 \`StreamMode\` 类型新增 \`&quot;tools&quot;\` 选项。内部重构将 \`\_\_root\_\_\` 通道改为 \`ROOT\` 常量。依赖项小幅更新。

**Tags**: `#runtime`, `#tools`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [DR Tulu 2 与 DR-Anything 开源发布](https://huggingface.co/blog/allenai/dr-tulu2) ⭐️ 8.8/10

Allen AI 于2026年12月1日发布完全开源的深度研究Agent DR Tulu 2及配套模拟训练环境构建框架DR-Anything。DR-Tulu2-4B无蒸馏，在10项开放深度研究基准中9项达开源SOTA，平均分超过带页面摘要器的通义深度研究9.7分、超过基于Nemotron 3 Super 120B-A12Z的DR agent超8分。DR-Anything支持从文档集和少量种子问题自动生成训练问题、评分标准、类网页文档集和BM25检索引擎，将训练阶段搜索成本从真实网页的4548美元降至17.52美元，单次搜索等待时间从186秒降至0.8秒。该Agent训练时采用128k token上下文窗口，单次尝试最多支持150次工具调用，所有技术报告、模型权重、训练数据和代码均已公开。

rss · Hugging Face Blog · Dec 1, 15:56

**「为什么重要」** 已证实的是DR-Anything首次公开了可自主搭建的深度研究Agent模拟训练全链路，大幅降低训练成本与第三方依赖，4B无蒸馏模型达到开源SOTA，对Agent训练与评测工链建设有直接参考价值。尚未证实的是该框架的训练范式能否复现到代码、问答等其他领域的Agent训练场景。

**「可关注」** 可关注：DR-Anything采用更弱的BM25检索引擎构建模拟训练环境，反而激励Agent提升信息检索能力，且模拟环境训练的Agent迁移到真实网页搜索时无观测到的sim-to-real落差。

**Tags**: `#coding-agent`, `#eval`, `#harness`

---

<a id="item-agent-engineer-2"></a>
### [IBM CUGA 配置优化 VAKRA 表现](https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra) ⭐️ 8.8/10

IBM Research 开源 CUGA agent 的 harness 配置改进，在 VAKRA 基准测试中使用 GPT-OSS-120B， multihop 任务成功率从 19% 提升至 52.8%，四项能力均超过同模型 LangGraph ReAct 参考 agent。其中多源多步策略遵循能力（Capability 4）得分 33.4%，高于 GPT-5.5 ReAct 的 28.8%。改进引入三个可配置点：原生函数调用模式、可配置工具预选器和最终答案管道，未修改底层模型。所有改进已开源，VAKRA 专用集成保留在独立适配器。结果基于单一基准与单一模型， frontier 模型在多数能力上仍更优。

rss · Hugging Face Blog · Dec 1, 15:50

**「为什么重要」** 这证明 harness 工程能为 100B 级开源模型关闭与 frontier 模型的性能差距，且改进以配置形式提供，企业可直接复用无需重写 harness。不过当前仅在 VAKRA 单一基准上验证，跨场景效果待确认。

**「可关注」** 可关注：默认 code-first 执行在依赖链式任务中会传递错误中间值，切换为函数调用模式可解决；工具选择需在模型看到完整目录前预筛选，否则相似 schema 会导致选错工具。

**Tags**: `#harness`, `#eval`, `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [Amazon Ergo 开源模型发布](https://www.aboutamazon.com/amazon-ergo) ⭐️ 8.0/10

Amazon 发布开源权重模型 Ergo。模型架构包含 8192 隐藏维度、262k 词表、MoE 层与标准注意力机制。Amazon Bedrock 提供该模型，定价为每百万输入 token $1、缓存输入 $0.03、输出 $3。官方宣称其在 AWS Trainium3 上实现超过 400 output tokens/sec 的推理速度，并在基准测试中击败 GLM 5.3。模型权重已发布于 HuggingFace，Bedrock 承诺零数据保留与 Nitro 系统零操作员访问。

hackernews · mtw14 · Dec 1, 17:52 · [Discussion](https://news.ycombinator.com/item?id=50718402)

**「为什么重要」** 这是 Amazon 首次在 Bedrock 上线自研开源模型，推理速度优于社区对比的 DeepSeek v4.1 但定价更高。Bedrock 用户因此获得高吞吐选项，但需权衡成本。性能声明尚未经第三方独立验证。

**「可关注」** 可关注：Ergo 在 Trainium3 上的 400+ tok/s 实测吞吐，以及 reasoning\_effort 从 low 到 max 的五档配置对 coding agent 延迟预算与成本模型的潜在影响。

**「评论」** 社区评价其架构“ vanilla”但训练和 RL 效果突出。用户对比 DeepSeek v4.1 指出 Ergo 速度快四倍但价格更高。另有用户表示 Bedrock 上 AWS 自有模型削弱了数据隔离的心理保障。

**Tags**: `#eval`, `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-4"></a>
### [Cloudflare 开源 Clairic OCR 模型](https://blog.cloudflare.com/open-clairic/) ⭐️ 7.0/10

2026年12月1日Cloudflare官方博客宣布将Clairic和Clairic-flash两款OCR模型以开源权重形式发布，支持本地部署，面向需要文档结构化提取的AI Agent工具链开发者。根据社区讨论引用的公告数据，处理1080×1920像素输入单页约消耗2042个输入token，单页成本约0.00049美元（按每百万token 0.24美元计），1000页成本约0.49美元，成本约为Mistral OCR 4.1的1/8。目前公开材料未披露模型完整性能基准、具体训练逻辑、开源许可证及本地部署的硬件要求。

hackernews · reddmachine · Dec 1, 03:08 · [Discussion](https://news.ycombinator.com/item?id=50710269)

**「为什么重要」** 已发生的变化是为AI Agent文档处理流程提供了低成本、可本地部署的OCR提取选项，有望降低结构化文档处理的调用成本。尚未证实的影响包括模型实际性能表现、本地部署门槛以及对现有OCR工具链的替代效果，还需社区进一步验证。

**「可关注」** 可关注：该模型低成本特性可替换Agent工具链中通用LLM调用的结构化提取环节，社区已有尝试用轻量决策引擎路由OCR任务的实践。

**「评论」** 社区普遍认可开源OCR模型降低文档提取成本的价值，对其成本优势表示认可；同时存在分歧，部分用户关注模型预测类能力的训练逻辑，另有用户希望推出基于更小骨干模型的版本以降低本地部署门槛。

**Tags**: `#orchestration`, `#eval`, `#open-weight`, `#ocr`, `#extraction`

---

<a id="item-agent-engineer-5"></a>
### [Skill-Venus 论文：按需技能搜索框架](https://huggingface.co/papers/2611.38132) ⭐️ 7.0/10

2026-12-01，Hugging Face Daily Papers 收录论文 Skill-Venus（arXiv:2611.38132），获 75 次点赞。该框架面向 LLM agent，通过 skill-search meta-skill 支持在执行过程中按需搜索、检查并加载外部技能。相比现有方法仅依据初始用户请求做一次检索，Skill-Venus 允许 agent 随任务执行动态调整能力需求并重复搜索。材料未给出该框架在具体任务上的性能数据或开源计划。

rss · Hugging Face Daily Papers · Dec 1, 00:00

**「为什么重要」** 对 coding agent 与 harness 设计者而言，技能检索的时机和频次直接影响工具链效率。Skill-Venus 把检索从任务前移到执行循环中，提供了新的 orchestration 思路。

**「可关注」** 可关注：现有 skill search 多为单次静态检索，Skill-Venus 将其封装为可在执行循环中反复调用的 meta-skill，这对设计动态工具链有参考价值。

**Tags**: `#orchestration`

---

<a id="item-agent-engineer-6"></a>
### [MarrBench 多模态视觉基准发布](https://huggingface.co/papers/2611.38006) ⭐️ 7.0/10

2026年12月1日Hugging Face Daily Papers发布论文介绍MarrBench，这是一个可复现的多模态智能体视觉感知评估基准，核心规则为图像仅输入模型视觉编码器，结果图需由智能体自行编写的代码生成，无图像重跑后与隐藏真值打分，解决了现有评估将能力归因于外部工具或预训练模型的问题，覆盖8个视觉家族共54个经典视觉任务，目前未公开智能体在该基准上的性能结果。

rss · Hugging Face Daily Papers · Dec 1, 00:00

**「为什么重要」** 当前多模态智能体视觉能力评估普遍存在归因偏差，将工具或预训练模型的能力误算为智能体自身感知能力，MarrBench的规则设计提供了更纯粹的评估范式，可直接用于相关智能体的视觉能力测试。

**「可关注」** 可关注：现有视觉能力评估易将外部工具/预训练模型的能力归到智能体头上，MarrBench通过限制输入仅到视觉编码器、要求智能体自写代码生成结果、隐藏真值打分的规则，提供了更纯粹的智能体自身视觉感知能力评估方案。

**Tags**: `#eval`, `#multimodal-agent`

---

<a id="item-agent-engineer-7"></a>
### [HF 论文：EmbodiedExploreGym 基准发布](https://huggingface.co/papers/2611.36464) ⭐️ 6.0/10

2026年12月1日，Hugging Face Daily Papers 分享了 EmbodiedExploreGym 及其配套基准 EmbodiedExploreBench。EmbodiedExploreGym 是基于 UnrealZoo 构建的可配置 3D 交互环境，提供第一人称观测与统一工具接口，可处理空间计算与路径执行，支持具身任务的构建与评估；配套的 EmbodiedExploreBench 覆盖 11 个室内外场景、12 类任务共 307 个验证任务，用于评估多模态大模型的具身规划能力。该内容来源为论文聚合器而非研究原始官方发布，目前影响范围限于具身智能体评估细分领域。

rss · Hugging Face Daily Papers · Dec 1, 00:00

**「为什么重要」** 它为具身智能体评估提供了可复用的环境框架与标准化任务集，降低了多模态大模型具身规划能力的测试门槛；但当前仅面向具身智能体细分领域，且来源为二次聚合内容，尚未看到原始研究的进一步验证信息。

**「可关注」** 可关注：EmbodiedExploreGym 的统一工具接口将空间计算、路径执行逻辑封装，可分离任务规划评估与底层执行依赖，适配多模态大模型的具身能力测试场景。

**Tags**: `#eval`, `#embodied-agent`

---

<a id="item-agent-engineer-8"></a>
### [LiveCue 论文：VLM 流式主动交互边界](https://huggingface.co/papers/2611.40933) ⭐️ 6.0/10

2026 年 12 月 1 日，Hugging Face Daily Papers 收录论文 LiveCue，评估通用视觉语言模型在主动流式助手任务中的能力。论文对比发现，现有 VLM 无需额外训练即可生成任务相关回答，但无法将这种能力转化为可靠的连续主动交互，其事件报告在持续交互中稳定性不足。具体性能数据需查阅完整论文，且研究主要针对流式视频场景，对其他输入模态的适用性尚未验证。

rss · Hugging Face Daily Papers · Dec 1, 00:00

**「为什么重要」** 该研究划清了通用 VLM 在主动交互场景中的能力边界，对设计连续输入 agent 的工程师有参考价值。但当前仅提供高层摘要，需阅读全文才能获得技术深度和具体性能数据。

**「可关注」** 可关注：通用 VLM 在流式主动任务中能生成相关响应，但连续交互稳定性不足，需专门训练或机制设计才能用于生产级流式助手。

**Tags**: `#eval`, `#orchestration`, `#agent`

---

<a id="item-agent-engineer-9"></a>
### [inspect\_ai 0.3.293 发布](https://github.com/UKGovernmentBEIS/inspect_ai/releases/tag/0.3.293) ⭐️ 5.5/10

2026-12-01，UK Government BEIS 发布 inspect\_ai 0.3.293。相对 0.3.292，\`score\(action=&quot;append&quot;\)\` 现强制校验 \`epochs\_reducer\` 的名称、参数及顺序与历史记录一致，否则抛出 \`ValueError\`。字典评分键下的 \`None\` 值不再被 \`max\`、\`mode\`、\`majority\`、\`at\_least\` 及按键指标计为 \`0\`，而是归入 \`unscored\_samples\`。\`inspect ctl\` 新增未启动任务的列表、取消与排空；模型缓存条目改为 JSON 格式，旧条目需 \`inspect cache prune\` 清理。本次补丁主要影响现有 eval 工作流与 harness 集成。

github · github-actions\[bot\] · Dec 1, 16:21

**「为什么重要」** 两项破坏性变更会静默改变评分聚合基线：旧逻辑将 \`None\` 视为 \`0\`，新逻辑将其剔除，未适配的 eval 脚本指标将偏移。\`append\` 模式的 reducer 校验收紧也可能中断依赖动态合并评分的流水线。\`inspect ctl\` 的未启动任务管理补全了任务生命周期控制，但实际生产调度收益尚待验证。

**「可关注」** 可关注：升级后需审计所有 \`score\(action=&quot;append&quot;\)\` 调用，确保 \`epochs\_reducer\` 与历史记录一致；字典评分中 \`None\` 值的语义已变，若需维持“缺失计零”须显式配置 \`on\_missing=&quot;zero&quot;\` 或让 scorer 返回 \`0\`，否则样本会被标记为未评分。

**Tags**: `#eval`, `#harness`, `#orchestration`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [DeepSeek 开源昇腾推理代码 DeepInfer](https://mp.weixin.qq.com/s?__biz=Mzk0OTYwNzc3NQ==&amp;mid=2247485923&amp;idx=1&amp;sn=f40cec241cef77420101c605af8e202b) ⭐️ 8.8/10

2026年12月1日，DeepSeek 官方宣布开源适配华为昇腾平台的生产级推理代码 DeepInfer，已系统性完成核心算子、通信与内存管理、推理流程及任务调度等模块优化，实现全球第一梯队的低延迟与经济性，并在生产环境承接 DeepSeek V4.1 Flash 的大规模用户流量。官方公布的昇腾 950DT-PC16 UBL128 机型实测数据显示，平均 98K Tokens 输入长度下，P50 首字时延为 277 ms，单流输出速度达 138 Tokens/s，按闲时价格折算单卡每小时收入 118 元。本次开源代码已发布至 GitHub 仓库 deepseek-ai/DeepInfer。

rss · DeepSeek · Dec 1, 12:22

**「为什么重要」** 该版本已验证国产算力承接大规模生产级推理流量的可行性，开源全套代码可降低其他团队在国产算力上的部署适配成本，加速技术普惠落地。

**「可关注」** 可关注：DeepInfer 针对昇腾平台的算子、通信内存管理与任务调度优化实现，可直接复用至国产算力推理部署场景。

**Tags**: `#model`, `#lab`, `#open-source`, `#industry`

---

<a id="item-ai-daily-2"></a>
### [OpenAI 与 AWS 扩大 re:Invent 合作](https://openai.com/index/openai-aws-reinvent-2026) ⭐️ 6.8/10

At the 2026 re:Invent conference, OpenAI and AWS announced an expansion of their partnership, with core goals of helping enterprises strengthen cybersecurity defenses and bring AI into production. No specific details about the scope of cooperation, new products, or technical differences have been disclosed in the public announcement.

rss · OpenAI Blog · Dec 1, 16:30

**「为什么重要」** This partnership reflects the ongoing trend of cloud providers and AI labs collaborating to serve enterprise customers, though the lack of specific implementation details leaves the practical impact unclear for now.

**Tags**: `#lab`, `#industry`, `#product`

---

<a id="item-ai-daily-3"></a>
### [ReMind 5B模型STEVO-Bench总分第一](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247957804&amp;idx=3&amp;sn=8eb97f3d50c3511a26c14a8c3b73156c) ⭐️ 5.5/10

Applied Intuition ReMind团队发布的5B参数世界模型，在专门测试镜头遮挡后场景持续演化能力的STEVO-Bench评测中获得300.9分、排名第一，相关论文已被NeurIPS 2026接收。该模型可通过回溯遮挡前的历史状态，衔接遮挡恢复后的场景演化过程，解决现有视频世界模型遮挡后状态冻结的问题。

rss · 量子位 · Dec 1, 08:59

**「为什么重要」** 当前主流视频世界模型在镜头遮挡、移开期间无法维持场景状态变化，遮挡恢复后容易出现时序断裂，ReMind的成果突破了该能力限制，对长时序视频生成、自动驾驶仿真等依赖连续场景理解的领域有参考价值。

**「可关注」** 可关注ReMind用于衔接遮挡前后时序的历史状态回溯机制，以及STEVO-Bench针对遮挡场景演化能力的评测设计。

**Tags**: `#model`, `#eval`, `#industry`, `#lab`

---

<a id="item-ai-daily-4"></a>
### [Nvidia 黄仁勋复职 AI 证黎曼猜想](https://lastweekin.ai/p/last-week-in-ai-349-jensens-back) ⭐️ 5.0/10

11月23日英伟达董事会全票通过恢复黄仁勋的CEO、总裁及董事职位，距其11月12日因相关丑闻辞职仅11天。黄仁勋在次日全员会上承认违反公司行为准则，称正在接受心理治疗，后续将出席包括参议院银行委员会公开听证在内的国会听证会。白宫公开确认特朗普深度参与复职过程，英伟达同步成立国家安全与出口管制监督委员会、将招聘首席合规官，前临时CEO Colette Kress回归CFO职位，针对外国情报报告的独立调查将继续推进。另有多方媒体报道Anthropic借助Claude完成黎曼猜想证明，引发学界验证 scramble 及加密系统安全担忧，但相关证明尚未公开。本则为二手聚合内容，正文存在截断，信息不完整。

rss · Last Week in AI · Dec 1, 09:59

**「为什么重要」** 黄仁勋复职事件涉及美国政商互动对科技企业高管任免的干预，以及AI深伪内容相关的企业治理风险；若AI证明黎曼猜想的结果得到验证，将颠覆现有数学研究范式，同时可能对现有加密体系造成冲击。

**「可关注」** 可关注：英伟达后续合规委员会运作及首席合规官招聘进展，以及黎曼猜想证明的公开验证结果。

**Tags**: `#industry`, `#policy`

---