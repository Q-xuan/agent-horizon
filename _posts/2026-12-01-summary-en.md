---
layout: default
title: "Horizon Summary: 2026-12-01 (EN)"
date: 2026-12-01
lang: en
---

> From 238 items, 16 important content pieces were selected

---

**Agent Harness Architecture**
1. [agents-extensions 0.23](#item-harness-arch-1) ⭐️ 7.8/10
2. [adk-go v2.9.0 发布](#item-harness-arch-2) ⭐️ 6.8/10

**AI Agent Engineer**
1. [Cloudflare 开放 Clairic](#item-agent-engineer-1) ⭐️ 7.0/10
2. [Lambert 后训练演讲资料公开](#item-agent-engineer-2) ⭐️ 7.0/10
3. [MarrBench 多模态视觉基准发布](#item-agent-engineer-3) ⭐️ 7.0/10
4. [Bowerbird 长视野视觉编码框架提出](#item-agent-engineer-4) ⭐️ 7.0/10
5. [Olmicro 开源小参数混合模型发布](#item-agent-engineer-5) ⭐️ 6.8/10
6. [循环MoE参数重访收益研究](#item-agent-engineer-6) ⭐️ 6.0/10

**AI Daily**
1. [Copilot 代码审查推多智能体架构](#item-ai-daily-1) ⭐️ 8.8/10
2. [ReMind 5B模型STEVO-Bench夺魁](#item-ai-daily-2) ⭐️ 5.5/10
3. [百度开源 0.5B 文心 Unlimited SVG](#item-ai-daily-3) ⭐️ 5.5/10
4. [JetSpec++ 发布 提速 40%](#item-ai-daily-4) ⭐️ 5.5/10
5. [AI周报第349期速递](#item-ai-daily-5) ⭐️ 5.0/10

**AI Deals**
1. [Device开源跨平台DAW免费上线](#item-ai-deals-1) ⭐️ 8.0/10
2. [BitSong AI 免费试点开放](#item-ai-deals-2) ⭐️ 6.0/10
3. [ToHD 免费浏览器端视频放大工具发布](#item-ai-deals-3) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [agents-extensions 0.23](https://github.com/openai/openai-agents-js/releases/tag/%40openai/agents-extensions%400.23.0) ⭐️ 7.8/10

@openai/agents-extensions 0.23.0 是 OpenAI 官方 JS SDK 次要版本。本次发布调整沙箱安全策略：恢复环境值需提供当前受信任清单，拒绝未绑定的持久化密钥引用。追踪层新增敏感数据捕获能力，开启后可在 AI SDK generation spans 上记录函数与交接定义，供自定义处理器检查名称、描述、严格性及输入 schema 结构，但省略提供程序特定工具、默认值、示例与未知 schema 关键字，托管 OpenAI 跟踪导出不包含这些定义。此外修复流式推理项 ID 冲突、Gemini 并行函数结果分组错误、函数工具输入流式传输及会话恢复时工具结果保留等问题。

github · openai-sdks\[bot\] · Nov 30, 19:08

**「设计要点」** 沙箱层通过受信任清单约束环境值恢复，持久化密钥引用必须显式绑定，防止未授权访问。追踪层在 generation span 上按需快照函数与交接元数据，敏感数据捕获关闭时不记录，托管导出路径主动省略定义以降低泄露风险。

**「改了什么」** 沙箱恢复环境值现需受信任清单并拒绝未绑定持久化密钥引用；追踪开启敏感数据捕获后，generation spans 记录函数与交接定义供自定义处理器检查。流式推理项获得独立 ID，Gemini 并行函数结果分组修复不再影响其他提供者，函数工具输入可流式传输至 UI，会话恢复保留被拒绝工具结果并取消挂起流读取。

**Tags**: `#sandbox`, `#tools`, `#permissions`, `#runtime`, `#eval`

---

<a id="item-harness-arch-2"></a>
### [adk-go v2.9.0 发布](https://github.com/google/adk-go/releases/tag/v2.9.0) ⭐️ 6.8/10

google/adk-go v2.9.0 发布，新增 FallbackModel 模型回退、REST 工件版本列表、SQLite 内存存储与搜索、Skill registry 支持。运行时将 RunConfig 的 HTTP 选项和标签合并进模型请求，并自动附加 agent 名称标签。GCP 认证层对齐 adk-python 的 mTLS 规则，向 Google API 和 Vertex AI 呈现客户端证书。

github · adk-go-bot · Dec 1, 09:35

**「设计要点」** 运行时透传 RunConfig HTTP 选项和标签到模型请求，并用 agent 名称标记；存储层新增 SQLite 事件存储与内存搜索；认证层遵循 adk-python mTLS 规则，向 Google API 和 Vertex AI 呈现客户端证书。

**「改了什么」** 新增 FallbackModel 实现模型回退；RunConfig HTTP 选项和标签合并进模型请求并附加 agent 名称标签；REST API 支持列出工件历史版本；GCP 认证遵循 adk-python mTLS 规则；新增 SQLite 内存存储与搜索、Skill registry；模型接口新增 Capabilities\(\) 和 LLMResponse 访问器。

**Tags**: `#runtime`, `#permissions`, `#tools`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Cloudflare 开放 Clairic](https://blog.cloudflare.com/open-clairic/) ⭐️ 7.0/10

Cloudflare 于 2026-12-01 发布 Clairic System One 提取模型的开放权重版本。模型包含计算、估算及结构化数据提取的专用头。社区反馈显示该模型在部分任务上精度与 Scaledown 接近，但价格高 2–5 倍，且无法提取变长对象列表。社区未在预览文章中找到 forecasting 能力的训练说明。

hackernews · reddmachine · Dec 1, 03:08 · [Discussion](https://news.ycombinator.com/item?id=50710269)

**「为什么重要」** 这为文档处理和数据提取工作流提供了新的开放权重选项，但实际部署需权衡成本与功能限制。社区已开始对比替代方案并分享本地 pipeline。

**「可关注」** 可关注：社区反馈该模型不支持变长对象列表提取，且价格是 Scaledown 的 2–5 倍，但基础提取精度已接近。

**「评论」** 社区讨论集中在三点：与 Scaledown 的精度和成本对比、自定义 OCR pipeline 实践、以及对 forecasting 训练细节和小参数量 backbone 的期待。部分用户指出 receipt 等场景的变长列表提取需求未被满足。

**Tags**: `#harness`, `#eval`, `#coding-agent`

---

<a id="item-agent-engineer-2"></a>
### [Lambert 后训练演讲资料公开](https://www.interconnects.ai/p/my-recent-talks-on-the-state-of-post) ⭐️ 7.0/10

Nathan Lambert 于 2026-11-30 公开三场近期演讲的录像与幻灯片，主题为后训练与开源模型。三场报告分别于 Cornell University CS Department AI Seminar、Harvard 及 Fireworks Forge 发表。首场回顾后训练在 18 个月内从轻量流程演变为前沿模型核心杠杆的过程，列出六项文献中严重不足的研究方向：harness 特化与设计、角色训练、开源 RL 环境、RL 推理效率、RL 缩放定律、多智能体缩放定律。第二场梳理开源模型许可证、竞争力、蒸馏影响及开放风险收益平衡，后续将补充芯片管制影响。第三场分析开源模型经济形态的碎片化与下一代模型融资挑战。所有材料通过 YouTube 及个人站点发布，幻灯片使用开源工具 Colloquium 制作。无社区评论数据。

rss · Interconnects · Nov 30, 14:15

**「为什么重要」** 后训练在 18 个月内成为前沿模型进展的核心杠杆，这一技术重心转移直接影响基于微调开源模型的 agent 工程实践。演讲将 harness 特化与设计列为最未被充分探索的研究方向，与 coding agent 和 harness 工程团队的工作直接相关。开源模型后训练加推理的产品形态正在形成，但经济可持续性尚未明确。

**「可关注」** 可关注：harness 特化与设计被明确列为后训练领域最未被充分探索的研究方向，当前缺乏系统性的环境设计与上下文管理方法论，这对 agent harness 的工程化路径构成直接缺口。

**Tags**: `#eval`, `#coding-agent`, `#harness`

---

<a id="item-agent-engineer-3"></a>
### [MarrBench 多模态视觉基准发布](https://huggingface.co/papers/2611.38006) ⭐️ 7.0/10

2026-12-01，Hugging Face Daily Papers 收录预印本 MarrBench，定位为多模态 Agent 视觉感知基准。测试规则限制图像仅输入模型视觉编码器，Agent 需编写程序生成结果图，推理过程与原始图像分离，最终与隐藏 ground truth 比对。套件包含 54 个任务，覆盖 8 个视觉家族（边缘检测、笔画恢复、像素分组、表面分离、遮挡结构推断、运动估计等）。该设计针对现有评估依赖视觉问答或预训练模型工具的局限，试图隔离 Agent 自身感知能力与工具使用得分。

rss · Hugging Face Daily Papers · Dec 1, 00:00

**「为什么重要」** 当前多模态 Agent 视觉评估普遍将工具调用或 VQA 表现等同于感知能力，存在系统性高估。MarrBench 提供了感知层隔离的评估路径，影响 Agent  harness 与 coding agent 开发者的测试标准制定。

**「可关注」** 可关注：MarrBench 的「代码生成结果图 + 隐藏 ground truth 离线评分」范式，为构建可复现的感知能力评估提供了具体框架。

**Tags**: `#eval`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [Bowerbird 长视野视觉编码框架提出](https://huggingface.co/papers/2611.37943) ⭐️ 7.0/10

2026-12-01，Hugging Face Daily Papers 介绍了 arXiv 预印本 Bowerbird，一个面向长视野视觉编码智能体的训练框架。该框架通过步骤级评估提供密集进度反馈，并采用反馈引导的策略进化与策略内化，以改进现有仅依赖最终任务结果筛选轨迹的监督微调（SFT）和轨迹级奖励强化学习（RL）。现有方法即使成功轨迹也可能包含冗余动作、回归或验证不足，而 outcome-level 监督难以指明应强化或修正的中间步骤。该预印本未经同行评审，来自二次聚合器，并非官方生产发布，其实际效果尚未在生产环境验证。

rss · Hugging Face Daily Papers · Dec 1, 00:00

**「为什么重要」** 该工作提出 step-level evaluation 作为 trajectory-level reward 的替代方案。作为预印本，其效果尚未在生产环境验证，但可能为 coding agent 中间步骤优化提供新思路。

**「可关注」** 可关注：step-level evaluation 与 strategy internalization 的结合，为 coding agent 训练提供了除 outcome-only SFT 和 trajectory-level RL 之外的第三条路径。

**Tags**: `#coding-agent`, `#eval`

---

<a id="item-agent-engineer-5"></a>
### [Olmicro 开源小参数混合模型发布](https://huggingface.co/blog/allenai/olmicro) ⭐️ 6.8/10

Allen AI 今日通过 Hugging Face 发布 Olmicro 系列五款全开源基础语言模型，参数规模 275M 至 2.7B，采用 80% 循环 Gated DeltaNet 层加 20% 全注意力层的混合架构，支持最长 64K 上下文且不依赖位置编码。训练采用统一三阶段流程，2.7B 模型训练约 5.07 万亿 token，在 OlmoBaseEval 上平均分 56.5，与 SmolLM3 3B（56.7）接近但训练 token 仅为其 47%。全套资源包含 1,707 个中间 checkpoint、训练数据、代码及评估结果；275M 模型在单台 8 卡 NVIDIA B300 节点上约一天完成训练，2.7B 模型在 16 台同类节点上约一周完成。Olmicro 是 Allen AI「Beyond the Model」系列四项发布中的首项。

rss · Hugging Face Blog · Nov 30, 16:17

**「为什么重要」** 这套模型为低算力环境下的 agent 本地测试、小模型评估和长上下文实验提供了可复现的开源基线。其混合架构在 65K 上下文下仅需 1.55 GiB 上下文内存（文章估计值），约为同规模全注意力模型的五分之一。

**「可关注」** 可关注：Olmicro 的混合架构将 65K 上下文内存需求压缩至同规模全注意力模型的约五分之一，且 1,707 个按训练步保存的 checkpoint 为研究能力涌现和训练恢复提供了细粒度观测点。

**Tags**: `#eval`

---

<a id="item-agent-engineer-6"></a>
### [循环MoE参数重访收益研究](https://huggingface.co/papers/2611.34821) ⭐️ 6.0/10

2026年12月1日发布的arXiv论文针对循环混合专家（MoE）架构开展受控实验，当前获Hugging Face Daily Papers 82次upvote：在匹配参数量、FLOPs、KV缓存预算，且控制网络形状、残差尺度等其他设计变量的前提下，发现参数重访本身几乎不带来性能收益。论文指出参数重访仅提供了MoE架构本就具备的灵活性，即可在固定参数量下通过增加层数、减少每层专家数的方式交换深度与专家规模。

rss · Hugging Face Daily Papers · Dec 1, 00:00

**「为什么重要」** 该研究拆分了此前循环MoE性能增益报告中的混淆变量，纠正了“参数重访本身能带来显著收益”的认知偏差，为LLM后端架构设计提供了更准确的实验依据。

**「可关注」** 可关注：在循环MoE架构的性能归因与实验中，需先分离参数重访、网络形状、残差尺度等变量的独立贡献，避免将其他设计选择的收益误归因于重访机制。

**Tags**: `#eval`, `#model-architecture`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Copilot 代码审查推多智能体架构](https://github.blog/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/) ⭐️ 8.8/10

GitHub 重构了 Copilot 代码审查功能，用多模型协作智能体架构替代原有单一 reviewer 设置，同时推出面向高要求 PR 的新 Max tier，Lite 和 Balanced  tier 也同步完成重构。ReviewBench 测试关键数据显示，单模型重复运行模式下，每 PR 3 美元预算下的最高关键 bug 召回率为 61.3%，混合 GPT-6.1 Sol 与 Claude Opus 5.5 后召回率升至 66.2%，提升 4.9 个百分点。聚合阶段提供两种策略：投票策略速度快、成本低，用于去重；智能体聚合策略速度慢、成本高，但可解决分歧并二次校验发现准确性。独立 reviewer 运行召回率遵循公式 1-\(1-p\)^n：当单 reviewer bug 检出概率 p=0.6 时，3 次并行运行召回率升至 94% 但成本翻 3 倍，同模型重复运行超过 3 次后收益递减。

rss · GitHub Blog · Nov 30, 17:30

**「为什么重要」** 该架构解决了 AI 代码审查漏报真实 bug 或误报过多的核心痛点，多模型互补方案可在固定预算下提升关键 bug 召回率，分层级（Lite、Balanced、Max）的设计也支持团队按 PR 风险匹配审查强度。

**「可关注」** 可关注：同模型重复运行超过 3 次后召回率收益递减，混合不同提供商的互补模型可在同预算下提升关键 bug 召回率，聚合策略需在速度、成本与准确率间权衡。

**Tags**: `#product`, `#lab`, `#model`

---

<a id="item-ai-daily-2"></a>
### [ReMind 5B模型STEVO-Bench夺魁](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247957804&amp;idx=3&amp;sn=8eb97f3d50c3511a26c14a8c3b73156c) ⭐️ 5.5/10

Applied Intuition团队研发的5B参数世界模型ReMind，解决了视频镜头被遮挡时段场景状态无法持续演化的问题。该模型在2026年3月发布的遮挡场景时序连续性评测基准STEVO-Bench中获得300.9分，位列第一，相关论文已被NeurIPS 2026接收。该成果为量子位二手报道，未附官方原始发布地址，可核对性有限。

rss · 量子位 · Dec 1, 08:59

**「为什么重要」** 当前主流视频世界模型在镜头遮挡后无法维持场景状态的自然演化，ReMind的成果填补了该方向的能力空白，也为后续视频生成模型的时序一致性优化提供了可参考的路径。

**「可关注」** 可关注：ReMind通过让模型回溯遮挡前的历史状态接续后续演化，突破了单向自回归模型依赖相邻帧连续性的限制。

**Tags**: `#model`, `#eval`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [百度开源 0.5B 文心 Unlimited SVG](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247957804&amp;idx=1&amp;sn=6e6e6fddb0a9665ff9b3a53401f4d9ff) ⭐️ 5.5/10

量子位报道百度文心多模态团队开源文心 Unlimited SVG 模型，激活参数约 0.5B，可将普通图片转为可编辑 SVG 矢量图，支持梗图、论文架构图、机械 CAD 工程图等内容的可编辑重绘，报道称其视觉能力接近 GPT-6.2 级别，但无官方一手发布链接佐证相关性能声明。

rss · 量子位 · Dec 1, 08:59

**「为什么重要」** 若相关能力属实，该模型以极低参数量实现了可编辑矢量图生成，可降低科研、设计领域的制图成本，且支持本地部署，无需依赖云端大模型。

**「可关注」** 可关注：开源小参数模型在垂直视觉任务上的落地可能性，以及 SVG 矢量生成在制图、二创等场景的工程化应用。

**Tags**: `#model`, `#open-source`, `#lab`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [JetSpec++ 发布 提速 40%](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651077389&amp;idx=3&amp;sn=1da4ce6e26c108ec5f8ee54c6f864afe) ⭐️ 5.5/10

JetSpec++ 由 JetSpec 团队发布，通过前瞻模块预判目标模型验证结果，将草稿生成与修正藏进验证时间窗口，移除了草稿处于关键路径的限制。在 Qwen3-8B 模型与 MATH-500 基准测试中，其单请求解码速度达 1361 tok/s，为自回归解码的 7.45 倍，较同双 GPU 配置的 DSpark 提速 40%，切换 NVFP4 量化后速度可达 4117 tok/s，所有输出 token 均经过目标模型验证。该内容为二手科技媒体转载，未附官方一手发布链接，相关性能表现暂缺官方核对信息。

rss · 机器之心 · Dec 1, 03:36

**「为什么重要」** 当前投机解码技术的演进焦点已转向提升草稿质量，JetSpec++ 提出的前瞻并行草稿与自我修正思路绕开了草稿关键路径的限制，为后续同类优化提供了新的可行方向。

**「可关注」** 可关注：JetSpec++ 的前瞻模块设计不绑定特定草稿模型，DFlash、DSpark 等读取目标隐藏状态的并行草稿方案均可接入复用。

**Tags**: `#model`, `#lab`, `#industry`, `#product`

---

<a id="item-ai-daily-5"></a>
### [AI周报第349期速递](https://lastweekin.ai/p/last-week-in-ai-349-jensens-back) ⭐️ 5.0/10

Last Week in AI 第349期为二手行业资讯汇总，无原始官方公告佐证。内容提及英伟达董事会于11月23日全票通过复职黄仁勋为CEO、总裁及董事，距其11月12日因与Alice Huang的关系报道辞职仅11天，黄仁勋是英伟达33年前联合创始人，其在全员会上承认违反公司行为准则、正在接受治疗，并将出席包括参议院银行委员会公开听证在内的国会听证；WIRED援引接近董事会的人士称，最初解雇黄仁勋的主要驱动是其在2025年10月至近期事件中的&quot;撒谎&quot;行为，而非国家安全问题。同时提及Anthropic数学家声称用Claude辅助证明黎曼猜想，引发学界验证潮及加密系统安全担忧，相关多智能体编排论文Cogentic已公开，另有传言称AI已破解部分不宜发表的数学秘密。

rss · Last Week in AI · Dec 1, 09:59

**「为什么重要」** 黄仁勋复职事件涉及科技企业治理、政府干预商业决策的边界，黎曼猜想相关突破则直接关联密码学基础安全，均为当前AI行业高关注议题。

**「可关注」** 可关注：黄仁勋复职后英伟达的合规体系调整（新增国家安全与出口管制监督委员会、将聘首席合规官），以及AI辅助数学证明的验证进展对加密算法的影响。

**Tags**: `#industry`, `#lab`, `#policy`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Device开源跨平台DAW免费上线](https://devicedaw.github.io/) ⭐️ 8.0/10

The devicedaw team shared a free, open-source digital audio workstation \(DAW\) on Hacker News, compatible with Mac, Windows and Linux. It has no paid tiers, and users can download and use it directly with no access restrictions or expiration date.

rss · HN Free API / Credits · Nov 30, 19:18

**「为什么重要」** Its open-source license allows users to freely modify or fork the code, and cross-platform support covers most mainstream desktop environments, filling a gap for users seeking a free DAW without platform locks.

**「可关注」** It is completely free and open-source, suitable for developers or audio enthusiasts who need cross-platform digital audio production capabilities, and can be used directly or customized based on the source code.

**Tags**: `#free-tier`, `#open-source`, `#promo`

---

<a id="item-ai-deals-2"></a>
### [BitSong AI 免费试点开放](https://news.ycombinator.com/item?id=50713441) ⭐️ 6.0/10

BitSong AI团队自11月20日起开展AI音乐生成工作室免费私有试点，底层自托管开源权重模型YuE2-3B，持有该模型的商业使用许可，该试点面向普通音乐爱好者而非开发者群体。试点每周为用户提供5首歌曲生成额度，总上限2500首，目前剩余约2000首，额度用完将提前关闭试点，每周团队还会挑选平台上的突出作品，为其创作者提前重置额度。截止时间为12月19日，用户需前往bitsong.ai注册候补名单，通过审核后即可获得登录权限，每次生成新歌前需对上一首创作进行评分。

rss · HN Free API / Credits · Dec 1, 11:13

**「为什么重要」** 试点期间用户生成的歌曲可商用，且剩余额度有限，若提前耗尽会提前关闭入口，当前提交申请仍有机会获得参与资格。

**「可关注」** 可关注：其底层采用自托管开源权重模型YuE2-3B，试点期间生成的创作可商用。

**Tags**: `#limited-free`, `#promo`

---

<a id="item-ai-deals-3"></a>
### [ToHD 免费浏览器端视频放大工具发布](https://tohd.video/) ⭐️ 5.0/10

HN开发者flreey发布免费浏览器端AI视频放大工具ToHD，基于Real-ESRGAN模型与WebGPU技术实现，无需安装额外客户端即可在浏览器内运行视频放大任务。目前官方未公布该工具的使用限额、有效期、地区限制等具体规则。

rss · HN Free API / Credits · Dec 1, 09:43

**「为什么重要」** 当前无明确使用限制与隐私上传风险，适合需要临时处理视频、不愿将内容上传至云端的用户，可作为轻量视频放大备选方案。

**「可关注」** 可关注：该工具依赖浏览器WebGPU能力运行，需使用支持WebGPU的现代浏览器访问，目前无公开额度与有效期说明，使用规则存在不确定性。

**Tags**: `#free-tier`, `#ai-video`, `#webgpu`

---