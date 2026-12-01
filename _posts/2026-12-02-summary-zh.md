---
layout: default
title: "Horizon Summary: 2026-12-02 (ZH)"
date: 2026-12-02
lang: zh
---

> 从 198 条内容中筛选出 15 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">9条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">4条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [google/adk-go v2.9.0 发布](#item-harness-arch-1) ⭐️ 5.8/10
2. [langgraph 1.2.25 发布](#item-harness-arch-2) ⭐️ 5.3/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [DR Tulu 2 开源深度研究 Agent 发布](#item-agent-engineer-1) ⭐️ 8.8/10
2. [IBM 开源 CUGA Harness 改进](#item-agent-engineer-2) ⭐️ 8.8/10
3. [Amazon Ergo 开放权重模型发布](#item-agent-engineer-3) ⭐️ 8.0/10
4. [Cloudflare 开源 Clairic OCR 模型](#item-agent-engineer-4) ⭐️ 7.0/10
5. [Skill-Venus 提出 Agent 技能按需搜索](#item-agent-engineer-5) ⭐️ 7.0/10
6. [HF 每日论文：MarrBench 发布](#item-agent-engineer-6) ⭐️ 7.0/10
7. [EmbodiedExploreGym 具身评估基准发布](#item-agent-engineer-7) ⭐️ 6.0/10
8. [LiveCue VLM 主动流式交互分析](#item-agent-engineer-8) ⭐️ 6.0/10
9. [inspect\_ai 0.3.293 发布](#item-agent-engineer-9) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [DeepSeek 开源升腾生产级推理代码](#item-ai-daily-1) ⭐️ 8.8/10
2. [OpenAI 与 AWS 扩大合作](#item-ai-daily-2) ⭐️ 6.8/10
3. [ReMind 5B 世界模型获 STEVO-Bench 第一](#item-ai-daily-3) ⭐️ 5.5/10
4. [黄仁勋复职 黎曼猜想 AI 验证潮](#item-ai-daily-4) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [google/adk-go v2.9.0 发布](https://github.com/google/adk-go/releases/tag/v2.9.0) ⭐️ 5.8/10

google/adk-go v2.9.0 发布。本次更新扩展 REST API，支持 artifact 版本列表与版本化加载；将 RunConfig 的 HTTP 选项和标签合并进模型请求，并自动标注 agent 名称。新增 GCP mTLS 端点选择、Gemini 上下文缓存生命周期管理、SQLite 事件存储与记忆搜索，以及实验性 FallbackModel。无重大架构变更或破坏性变更说明。

github · adk-go-bot · 12月1日 09:35

**「设计要点」** 模型请求层统一合并 RunConfig 的 HTTP 选项与标签，并自动注入 agent 名称；GCP 认证链路统一向 Google API 主机及 Vertex AI 呈现客户端证书。SQLite 作为本地事件存储与记忆搜索后端，插件通过 FromContext 读取当前 runner 上下文。

**「改了什么」** 新增 REST 端点列出 artifact 版本；RunConfig 的 HTTP 选项与标签现在合并进模型请求；GCP mTLS 端点选择与客户端证书呈现覆盖 Google API 及 Vertex AI；实验性 FallbackModel 从 adk-python 移植；Gemini 模型增加上下文缓存生命周期管理与追踪；新增 SQLite 事件存储与记忆搜索；Skill registry 与 ToolCallIntegrityPlugin 上线。

**标签**: `#runtime`, `#tools`, `#permissions`

---

<a id="item-harness-arch-2"></a>
### [langgraph 1.2.25 发布](https://github.com/langchain-ai/langgraph/releases/tag/1.2.25) ⭐️ 5.3/10

langgraph 1.2.25 发布，修复核心状态处理与工具流式传输缺陷。修复 StateGraph 输入消息及 add\_messages 写入在保存前未分配 ID 的问题，以及 stream\_mode=&quot;tools&quot; 单独使用时工具事件不实时流式传输的缺陷。公开 StreamMode 类型新增 &quot;tools&quot; 选项，内部 \_\_root\_\_ 通道重命名为 ROOT 常量。无破坏性变更。

github · github-actions\[bot\] · 12月1日 15:43

**「改了什么」** 修复 StateGraph 输入消息 ID 分配与 stream\_mode=&quot;tools&quot; 单独流式传输缺陷。公开 StreamMode 新增 &quot;tools&quot; 选项，内部 \_\_root\_\_ 通道重命名为 ROOT 常量。

**标签**: `#runtime`, `#tools`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [DR Tulu 2 开源深度研究 Agent 发布](https://huggingface.co/blog/allenai/dr-tulu2) ⭐️ 8.8/10

Allen AI 今日发布完全开源的 DR Tulu 2 深度研究 Agent 及配套的 DR-Anything 模拟训练环境自动构建框架。DR-Tulu2-4B 以 4B 参数、无蒸馏的方式，在 10 项开放深度研究基准中的 9 项达到开源 SOTA，平均性能比带页面摘要的通义深度研究高 9.7 分，比基于 Nemotron 3 Super 120B-A12B 的 DR Agent 高 8 分以上。该发布属于 Allen AI「Beyond the Model」活动的四项开源发布之一，所有技术报告、模型权重、训练数据与代码均已公开。训练中 DR-Anything 将搜索流程离线本地化，单次训练搜索成本从实网的 4548 美元降至 17.52 美元，rollout 平均搜索等待从 186 秒降至 0.8 秒，支持 128k 上下文窗口与最多 150 次工具调用。

rss · Hugging Face Blog · 12月1日 15:56

**「为什么重要」** 这是目前首个完全开源、无蒸馏即达开源 SOTA 的深度研究 Agent，配套框架解决了深度研究 Agent 训练依赖商业搜索 API 的成本与限流瓶颈，让长时序强化学习训练具备可行性。其全公开的模型、代码、数据与训练框架，可直接为 Agent 开发、评测与训练链路建设提供可复现的参考基准。

**「可关注」** 可关注：使用更弱的本地检索器构建模拟训练环境，可倒逼 Agent 提升自主信息寻求能力；仅需 100 条种子问题即可生成新任务的训练环境，且模拟环境训练的成果可无差距迁移至实网搜索场景。

**标签**: `#coding-agent`, `#eval`, `#harness`

---

<a id="item-agent-engineer-2"></a>
### [IBM 开源 CUGA Harness 改进](https://huggingface.co/blog/ibm-research/cuga-lessons-from-vakra) ⭐️ 8.8/10

2026 年 12 月 1 日，IBM Research 通过 Hugging Face Blog 开源 CUGA agent 的 harness 配置改进，不修改底层模型即可提升性能。在 VAKRA 基准测试中，CUGA 的多跳任务成功率从首轮的 19%提升至 52.8%，四项能力均超过同用 GPT-OSS-120B 的 LangGraph ReAct 参考 agent，所有改进项均为通用配置，VAKRA 特定集成保留在独立适配器中。核心改进包含三个可配置点：原生函数调用执行模式、可配置工具预选器、最终答案流水线，三者贡献的性能增益占比分别约为 45%、30%、20%，剩余 5%来自更小范围的改动。结果仅基于 VAKRA 单一基准和 GPT-OSS-120B 模型，首轮能力 1、4 得分为估计值，前沿模型在多数能力上仍优于 CUGA，仅第四项（多源多跳带策略）CUGA 得分 33.4%高于 GPT-5.5 ReAct 的 28.8%。

rss · Hugging Face Blog · 12月1日 15:50

**「为什么重要」** 该成果证明不改动底层模型、仅通过 harness 工程优化即可显著提升 100B 级开源权重 agent 在特定企业场景的性能，且优化策略为通用配置项而非基准专属技巧。目前这套策略仅在 VAKRA 基准和 GPT-OSS-120B 模型上验证，其他场景的增益尚未证实。

**「可关注」** 可关注：CUGA 的三个 harness 配置点均为可插拔通用项，无需重写 harness 即可按任务依赖关系切换执行模式，适配不同企业自动化场景。

**标签**: `#harness`, `#eval`, `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [Amazon Ergo 开放权重模型发布](https://www.aboutamazon.com/amazon-ergo) ⭐️ 8.0/10

2026 年 12 月 1 日 Amazon 发布首款开放权重模型 Ergo，官方同步在 Hugging Face 放出模型与架构细节，包含 8192 隐藏维度、262k 词表、混合专家（MoE）结构。官方基准测试显示其表现优于 GLM 5.3，在 AWS Trainium3 上推理速度超 400 输出 token/秒，Amazon Bedrock 定价为输入 $1/百万 token、缓存输入 $0.03/百万 token、输出 $3/百万 token，承诺零数据留存、无运营商访问权限。该模型目前面向 Bedrock 用户与开源社区开放，对需要高吞吐、低成本推理的 coding agent 场景有潜在价值。

hackernews · mtw14 · 12月1日 17:52 · [社区讨论](https://news.ycombinator.com/item?id=50718402)

**「为什么重要」** Ergo 的定价与推理速度组合目前显著优于公开可比的 DeepSeek v4.1，若官方基准测试结果可复现，将填补高性价比开放权重模型在云推理服务上的空白。其零数据留存承诺也回应了部分用户对模型训练数据来源的隐私顾虑，但实际推理质量与 coding agent 适配性仍需社区验证。

**「可关注」** 可关注：Amazon Ergo 在 Bedrock 上基于 Trainium3 的推理吞吐与定价组合，可作为高并发 coding agent 场景的成本与性能参考基准。

**「评论」** 社区讨论认为 Ergo 架构偏常规但预训练与后训练强化学习效果突出，推理速度达同类模型两倍以上，定价低于 DeepSeek v4.1，同时有用户整理出低、中、高、超高、最高五个推理等级下的耗时与 token 消耗差异，发现推理等级与耗时、token 消耗并非线性对应。另有用户指出 Bedrock 上不同厂商模型均承诺零数据留存，此前因厂商差异带来的额外隐私安心感已不存在。

**标签**: `#eval`, `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-4"></a>
### [Cloudflare 开源 Clairic OCR 模型](https://blog.cloudflare.com/open-clairic/) ⭐️ 7.0/10

2026 年 12 月 1 日，Cloudflare 宣布将 Clairic 和 Clairic-flash 两款 OCR 模型开源，支持本地部署，可用于文档结构化提取。关键细节包括：处理 1080×1920 像素图像对应 2042 个输入 token，单页收据 OCR 成本约 0.00049 美元，千页成本约 0.49 美元，约为 Mistral OCR 4.1 千页 4 美元成本的 1/8，社区反馈其基准表现良好。该模型主要面向需要低成本、可本地部署 OCR 能力的 AI Agent 文档处理工具链开发者。

hackernews · reddmachine · 12月1日 03:08 · [社区讨论](https://news.ycombinator.com/item?id=50710269)

**「为什么重要」** 该开源模型提供了低成本、可本地部署的 OCR 选项，可直接集成到 AI Agent 文档处理工具链，替代通用 LLM 调用完成结构化提取，同时本地部署能力可满足数据敏感场景需求。

**「可关注」** 可关注：Clairic 系列模型支持本地部署，可测试替换 AI Agent 文档处理流程中通用 LLM 的 OCR 调用，降低结构化提取成本。

**「评论」** 社区用户普遍认可其成本优势，有用户分享本地 OCR pipeline 的实践经验，也有用户关注模型预测能力的训练细节，还有用户希望推出基于更小 Qwen 骨干的版本以优化本地运行效果。

**标签**: `#orchestration`, `#eval`, `#open-weight`, `#ocr`, `#extraction`

---

<a id="item-agent-engineer-5"></a>
### [Skill-Venus 提出 Agent 技能按需搜索](https://huggingface.co/papers/2611.38132) ⭐️ 7.0/10

Hugging Face Daily Papers 于 2026-12-01 介绍 Skill-Venus 论文，提出一种面向 agent 的技能搜索框架。该框架通过元技能（meta-skill）实现按需技能获取：agent 在执行任务过程中可自主为当前步骤制定查询、检查候选技能、加载合适技能，并在新能力需求出现时重新搜索。现有方法主要依赖初始用户请求，忽略执行中动态演变的能力需求。训练对应技能搜索模型需捕捉 agent 实际搜索行为的数据。

rss · Hugging Face Daily Papers · 12月1日 00:00

**「为什么重要」** 该研究针对现有技能搜索忽略执行中动态需求的局限，对 agent 编排和工具链设计有直接参考价值。

**「可关注」** 可关注：现有技能搜索方案多基于初始请求静态匹配，Skill-Venus 的元技能机制尝试在 agent 执行流中动态补能力缺口。

**标签**: `#orchestration`

---

<a id="item-agent-engineer-6"></a>
### [HF 每日论文：MarrBench 发布](https://huggingface.co/papers/2611.38006) ⭐️ 7.0/10

2026 年 12 月 1 日 Hugging Face 每日论文栏目介绍 MarrBench 可复现评估基准。该基准专为测试多模态智能体自身视觉感知能力设计，核心规则为图像仅输入模型视觉编码器，结果图由智能体自主编写的代码生成，重跑时无需图像，与隐藏 ground truth 比对打分。基准覆盖 8 个视觉家族共 54 项经典视觉任务，解决了现有评估将能力功劳归于外部工具或预训练模型、而非智能体自身感知的问题。当前公开材料未披露智能体在该基准上的具体性能结果。

rss · Hugging Face Daily Papers · 12月1日 00:00

**「为什么重要」** 它首次系统性修正了多模态智能体视觉评估中“能力归属错误”的核心缺陷，基准设计规则清晰可复现，为相关工程师提供了可直接落地的评估框架。目前公开内容暂未包含智能体性能数据，尚无法验证其对现有模型能力排序的实际影响。

**「可关注」** 可关注：MarrBench 的评估规则完全排除外部工具和预训练模型的干扰，能够直接测试多模态智能体自身的视觉感知能力，其 54 项任务的覆盖范围可作为视觉能力评估的参考框架。

**标签**: `#eval`, `#multimodal-agent`

---

<a id="item-agent-engineer-7"></a>
### [EmbodiedExploreGym 具身评估基准发布](https://huggingface.co/papers/2611.36464) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-01 介绍了 EmbodiedExploreGym，一个基于 UnrealZoo 的可配置 3D 交互环境，用于具身任务的构建与评估。该环境提供第一人称观察与统一工具接口，处理空间计算与路径执行，使评估聚焦于任务规划。配套的 EmbodiedExploreBench 包含 307 个验证任务，覆盖 12 种任务类型，分布在 11 个室内与室外场景中，用于评估多模态大语言模型的具身规划能力。材料未提供具体版本号或性能基线，且来源为论文聚合器而非原始官方发布。

rss · Hugging Face Daily Papers · 12月1日 00:00

**「为什么重要」** 该基准为具身智能体评估提供了新的标准化资源，但当前仅见于论文聚合器摘要，尚未证实实际部署或社区采纳情况。

**「可关注」** 该环境将空间计算与路径执行封装为统一工具接口，使评估可直接聚焦任务规划层。

**标签**: `#eval`, `#embodied-agent`

---

<a id="item-agent-engineer-8"></a>
### [LiveCue VLM 主动流式交互分析](https://huggingface.co/papers/2611.40933) ⭐️ 6.0/10

Hugging Face Daily Papers 2026-12-01 收录论文 LiveCue，评估通用 VLM 在流式主动助手任务中的零样本能力。传统 VLM 采用查询驱动范式，而流式助手需持续跟踪任务并自主决定报告时机与内容。实验显示，现有通用 VLM 无需额外训练即可生成任务相关回答，但难以实现可靠连续主动交互。该结论仅来自摘要，完整技术细节与性能数据需查阅原文；研究聚焦流式视频场景，结论向其他模态的泛化尚未验证。

rss · Hugging Face Daily Papers · 12月1日 00:00

**「为什么重要」** 该研究为通用 VLM 直接用于主动 agent 提供了实证边界，区分了单次任务响应与持续可靠交互两种能力层级。后者仍需专门训练支撑，直接影响 agent 架构设计决策。

**「可关注」** 可关注：通用 VLM 在零样本条件下可输出任务相关响应，但连续主动交互的可靠性仍需专门训练或工程补偿。

**标签**: `#eval`, `#orchestration`, `#agent`

---

<a id="item-agent-engineer-9"></a>
### [inspect\_ai 0.3.293 发布](https://github.com/UKGovernmentBEIS/inspect_ai/releases/tag/0.3.293) ⭐️ 5.5/10

2026 年 12 月 1 日，UK Government BEIS 发布 inspect\_ai 0.3.293 补丁版本，包含两项破坏性变更：一是 score\(action=&quot;append&quot;\)要求 epochs\_reducer 与已有分数的 reducer 名称、参数、顺序完全一致，否则抛出 ValueError，不传 epochs\_reducer 则默认使用日志的归约逻辑，或改用 action=&quot;overwrite&quot;指定保留的 scorer；二是字典评分键下的 None 值不再被 per-key 指标及 max、mode、majority、at\_least 等 reducer 计为 0，会被归入 unscored\_samples。本次更新还新增 inspect ctl 对未启动任务的列表、取消和 drain 功能，模型缓存改为 JSON 格式且旧版本缓存不兼容，同时修复了日志识别、接口调用等十余项问题。所有使用 inspect\_ai 开展 eval 工作流或任务管理的用户需关注变更影响。

github · github-actions\[bot\] · 12月1日 16:21

**「为什么重要」** 该版本的两项破坏性变更会直接改变现有 eval 流程的评分聚合结果，未提前适配的用户可能得到错误的评估指标；未启动任务管理、缓存格式变更等新特性也会影响现有任务调度和缓存使用逻辑。

**「可关注」** 可关注：升级前需核对现有 score\(action=&quot;append&quot;\)的 epochs\_reducer 配置，以及字典评分中 None 值的处理方式，必要时调整代码或清理旧版缓存以兼容新版本。

**标签**: `#eval`, `#harness`, `#orchestration`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [DeepSeek 开源升腾生产级推理代码](https://mp.weixin.qq.com/s?__biz=Mzk0OTYwNzc3NQ==&amp;mid=2247485923&amp;idx=1&amp;sn=f40cec241cef77420101c605af8e202b) ⭐️ 8.8/10

DeepSeek 于 2026 年 12 月 1 日宣布开源适配华为升腾平台的生产级推理代码 DeepInfer，已完成核心算子、通信与内存管理、推理流程与任务调度等模块的系统性优化。该代码已在生产环境承接 DeepSeek V4.1 Flash 的大规模用户流量。在升腾 950DT-PC16 UBL128 机型上，平均 98K Tokens 输入长度下，P50 首字时延 277ms，单流输出速度 138 Tokens/s，单卡每小时收入 118 元（按闲时价格计算）。

rss · DeepSeek · 12月1日 12:22

**「为什么重要」** 本次开源提供了经过大规模生产验证的升腾平台推理优化方案，可帮助更多团队降低国产算力部署模型的优化成本，加速国产算力在 AI 推理场景的落地。

**「可关注」** 可关注：DeepInfer 已开源全套源代码，可参考其核心算子、通信内存管理与任务调度优化方案适配升腾平台。

**标签**: `#model`, `#lab`, `#open-source`, `#industry`

---

<a id="item-ai-daily-2"></a>
### [OpenAI 与 AWS 扩大合作](https://openai.com/index/openai-aws-reinvent-2026) ⭐️ 6.8/10

OpenAI 与 AWS 在 2026 年 re:Invent 大会上宣布扩大合作，本次合作聚焦两大方向：帮助企业强化网络防御能力、推动 AI 落地生产环境。当前公开信息未披露合作的具体范围、新增产品或技术差异。

rss · OpenAI Blog · 12月1日 16:30

**「为什么重要」** 双方合作扩展指向企业级 AI 落地与网络安全核心场景，对关注云厂商 AI 生态的从业者有参考价值，但当前公开细节有限。

**「可关注」** 可关注：双方后续发布的具体集成方案、技术规范与落地案例。

**标签**: `#lab`, `#industry`, `#product`

---

<a id="item-ai-daily-3"></a>
### [ReMind 5B 世界模型获 STEVO-Bench 第一](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247957804&amp;idx=3&amp;sn=8eb97f3d50c3511a26c14a8c3b73156c) ⭐️ 5.5/10

Applied Intuition 旗下 ReMind 团队研发的 5B 参数视频世界模型，在专门测试镜头遮挡后场景持续演化能力的 STEVO-Bench 评测中以 300.9 分获得总分第一，相关论文已被 NeurIPS 2026 接收。

rss · 量子位 · 12月1日 08:59

**「为什么重要」** 当前多数视频世界模型遇到镜头遮挡时会冻结场景状态，无法接续遮挡后的演化过程，ReMind 的成果填补了该能力在视频生成领域的短板。

**「可关注」** 可关注：ReMind 通过让模型回溯遮挡前的历史状态，解决了主流自回归模型依赖相邻画面连续性的 KV cache 记忆链条在长遮挡下断裂的问题。

**标签**: `#model`, `#eval`, `#industry`, `#lab`

---

<a id="item-ai-daily-4"></a>
### [黄仁勋复职 黎曼猜想 AI 验证潮](https://lastweekin.ai/p/last-week-in-ai-349-jensens-back) ⭐️ 5.0/10

本次日报内容来自 Last Week in AI \#349 的二手聚合，正文截断且信息不完整。核心事件有两件：一是英伟达董事会 2026 年 11 月 23 日全票恢复黄仁勋的 CEO、总裁及董事职位，距其 11 月 12 日因相关报道辞职仅 11 天；白宫公开称特朗普“深度参与”促成复职，黄仁勋在全员会上承认违反公司行为准则、正在接受治疗，后续将出席包括参议院银行委员会公开听证在内的国会听证，同时英伟达成立国家安全与出口管制监督委员会、将招聘首席合规官，Colette Kress 回归 CFO 职位。二是 Anthropic 数学家宣称用 Claude 完成黎曼猜想证明，该证明属于千禧年大奖难题，引发学界验证 scramble，同时出现 AI 已破解不宜公开的数学秘密、威胁现有加密体系的传闻。

rss · Last Week in AI · 12月1日 09:59

**「为什么重要」** 黄仁勋复职事件涉及科技企业治理边界、美国政府干预私营企业人事的争议，同时伴随 AI 生成的黄仁勋深伪内容泛滥，暴露 AI 内容治理的新风险；黎曼猜想若经 AI 验证成立，将改写数学研究范式，其可能带来的加密体系冲击也需提前关注。

**「可关注」** 可关注：英伟达新设的出口管制合规委员会规则，以及 AI 辅助数学证明的验证流程对代码自动校验工具的参考价值。

**标签**: `#industry`, `#policy`

---