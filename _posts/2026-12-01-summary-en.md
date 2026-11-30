---
layout: default
title: "Horizon Summary: 2026-12-01 (EN)"
date: 2026-12-01
lang: en
---

> From 201 items, 18 important content pieces were selected

---

**Agent Harness Architecture**
1. [@openai/agents-extensions 0.23.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [E2B 2.67.0 发布](#item-harness-arch-2) ⭐️ 5.8/10
3. [fastmcp v4.2.7a2 预发布](#item-harness-arch-3) ⭐️ 5.3/10

**AI Agent Engineer**
1. [HF 每日论文：BaseRSI 免微调递归自改进](#item-agent-engineer-1) ⭐️ 7.0/10
2. [Olmicro 开源小参数量混合模型发布](#item-agent-engineer-2) ⭐️ 6.8/10
3. [Granite Docling V2 发布](#item-agent-engineer-3) ⭐️ 6.8/10
4. [Claude Mythos 5.2 上线 AWS GovCloud](#item-agent-engineer-4) ⭐️ 6.0/10
5. [LongWM-Bench 基准发布](#item-agent-engineer-5) ⭐️ 6.0/10
6. [HF 每日论文推荐 Maco-RL](#item-agent-engineer-6) ⭐️ 6.0/10
7. [HF 每日论文：RAG特权蒸馏反直觉结论](#item-agent-engineer-7) ⭐️ 6.0/10

**AI Daily**
1. [Ironwood TPU7x 公布 DeepSeek-V3 8K 芯片预训练基准](#item-ai-daily-1) ⭐️ 8.8/10
2. [OpenAI 发布 AI 安全共享框架](#item-ai-daily-2) ⭐️ 7.8/10
3. [GitHub Copilot 代码审查 tiers 重构](#item-ai-daily-3) ⭐️ 7.8/10
4. [GitHub PVR 前8月提交量年增8倍](#item-ai-daily-4) ⭐️ 7.8/10
5. [Claude Projects Beta 面向 Team/Enterprise 上线](#item-ai-daily-5) ⭐️ 7.8/10
6. [Claude Mythos 5.2 登陆 AWS GovCloud](#item-ai-daily-6) ⭐️ 7.8/10

**AI Deals**
1. [CloudCone 洛杉矶 VPS 年付 11.99 美元起](#item-ai-deals-1) ⭐️ 7.0/10
2. [离音 1.7.5 更新 抽奖送永久会员码](#item-ai-deals-2) ⭐️ 6.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [@openai/agents-extensions 0.23.0 发布](https://github.com/openai/openai-agents-js/releases/tag/%40openai/agents-extensions%400.23.0) ⭐️ 7.8/10

OpenAI 发布 openai-agents-js 扩展包 @openai/agents-extensions@0.23.0。沙箱层修复环境恢复逻辑，强制要求当前可信清单并拒绝未绑定持久化 secret 引用，未适配场景将触发破坏性变更。追踪层在 AI SDK generation span 上记录函数与 handoff 定义，敏感数据捕获开启时可查看名称、描述、严格度及输入 schema 结构，但省略 provider-specific 工具、默认值与未知关键字。运行时修复流式推理项 ID 冲突、Gemini 并行函数结果分组、函数工具输入流式传输，以及会话恢复时保留被拒绝工具结果并取消挂起 UI 流读取。

github · openai-sdks\[bot\] · Nov 30, 19:08

**「设计要点」** 该扩展包依赖 @openai/agents-core@0.23.0，通过沙箱模块隔离环境变量与密钥生命周期，追踪模块接入 AI SDK span 体系记录 agent 定义快照，扩展模块负责流式推理项去重与多 provider 并行函数结果格式化。

**「改了什么」** 沙箱恢复环境值时强制校验可信清单并拒绝未绑定 secret 引用。AI SDK generation span 新增函数与 handoff 定义快照。流式推理项分配独立 ID 避免重放冲突。Gemini 并行函数结果改为分组聚合。函数工具输入在参数到达时流式传输至 UI。会话恢复保留被拒绝工具结果并清理挂起流。

**「评论」** 无社区评论。

**Tags**: `#sandbox`, `#runtime`, `#tools`

---

<a id="item-harness-arch-2"></a>
### [E2B 2.67.0 发布](https://github.com/e2b-dev/E2B/releases/tag/e2b%402.67.0) ⭐️ 5.8/10

E2B 发布 2.67.0 版本，新增两项沙箱配置能力。一是 exposeLocalhostPorts 网络选项，设为 false 可阻止仅监听 loopback 的服务通过 sandbox URL 暴露，需 envd 0.12.0 或更新版本构建的模板支持。二是暂停沙箱保留时间配置，通过 lifecycle.pausedRetentionMs 或 setPausedRetention\(\) 管理暂停沙箱的自动删除时间，支持在暂停状态下修改。

github · github-actions\[bot\] · Nov 30, 10:59

**「改了什么」** 新增 exposeLocalhostPorts 网络选项，允许创建时禁止仅监听 loopback 的服务通过 sandbox URL 访问。新增暂停沙箱保留机制，支持设置和修改暂停沙箱的自动删除时间，并在 sandbox info 与 list 结果中报告过期时间。

**Tags**: `#sandbox`, `#lifecycle`, `#network`

---

<a id="item-harness-arch-3"></a>
### [fastmcp v4.2.7a2 预发布](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.7a2) ⭐️ 5.3/10

fastmcp v4.2.7a2 预发布版本引入 \`fastmcp-events\` 的 webhook 投递机制。MCP 服务器可向客户端提供的 HTTPS URL 推送签名事件，以 \`webhook-id\` 重试直至送达，解决无持久连接客户端的实时事件接收问题。该能力通过 \`EventsExtension\(webhooks=WebhookDelivery\(...\)\)\` opt-in，接收端须先通过验证挑战，且订阅与挑战数量均设上限防止端点被滥用。版本同时修复 \`OAuthProxy\` 刷新令牌撤销竞态、\`TaskContextSnapshot\` 凭据泄露及 lifespan 关闭时任务组崩溃等问题。

github · github-actions\[bot\] · Nov 29, 23:43

**「改了什么」** 相对上一版，v4.2.7a2 新增 opt-in 的 webhook 事件投递扩展，支持服务器向客户端 HTTPS 端点推送签名事件并基于 \`webhook-id\` 重试。同时修复 \`OAuthProxy\` 令牌撤销竞态、\`TaskContextSnapshot\` 凭据 repr 泄露、lifespan 任务组关闭崩溃，以及技能路径解析和代理验证相关多项缺陷。

**Tags**: `#mcp`, `#tools`, `#runtime`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [HF 每日论文：BaseRSI 免微调递归自改进](https://huggingface.co/papers/2611.24578) ⭐️ 7.0/10

2026年11月30日 Hugging Face 每日论文收录 arXiv 预印本，提出 BaseRSI 训练免微调递归自改进范式，该论文当前获 85 次社区点赞。该范式让基础视觉语言模型先优化自身 harness，再通过训练免微调权重编辑将 harness 新增能力写入自身权重，多轮迭代基于自身响应完成改进。研究配套提出 ReGap 监督机制，用 harness 对每个 transformer 块产生的高维激活差做监督，解决现有 RSI 改进仅停留在外部 harness、黑盒监督仅读取模型输出、编辑位置与强度预先固定不精确三类问题。当前提供的论文摘录截断，缺少完整性能基准数据。

rss · Hugging Face Daily Papers · Nov 30, 00:00

**「为什么重要」** 该研究将 AI agent harness 优化的作用域从外部提示/工具扩展到基础模型权重内部，且采用训练免微调路径，降低了递归自改进的落地成本。目前仅公开论文摘录，完整性能基准、泛化边界尚未披露，实际 harness 优化效果待验证。

**「可关注」** 可关注：BaseRSI 将外部 harness 改进内化到基础模型权重的训练免微调路径，以及 ReGap 用 harness 产生的高维激活差监督 transformer 块的设计，是否可复用到现有 AI agent 的权重迭代流程中。

**Tags**: `#harness`

---

<a id="item-agent-engineer-2"></a>
### [Olmicro 开源小参数量混合模型发布](https://huggingface.co/blog/allenai/olmicro) ⭐️ 6.8/10

Allen AI 通过 Hugging Face 发布 Olmicro 全开源小参数量混合模型套件，包含 275M 至 2.7B 五档规格。模型采用 80% 循环 Gated DeltaNet 层加 20% 全注意力层的混合架构，支持最长 64K 上下文并省略位置编码。全套发布包含技术报告、权重、代码及 1,707 个中间检查点，训练采用统一三阶段配方。2.7B 模型在 OlmoBaseEval 上平均分 56.5，与 SmolLM3 3B 的 56.7 持平，但训练 token 仅为其 47%（5.27 万亿 vs 11.2 万亿）。最小模型 275M 在单台 8 卡 B300 节点上约一天完成训练，2.7B 在 16 台同类节点约一周完成。材料未提及针对 coding agent 工作流的专项验证。

rss · Hugging Face Blog · Nov 30, 16:17

**「为什么重要」** Olmicro 填补了 fully open、可复现小模型套件的空白，其可预测的缩放曲线（四档小模型拟合外推 2.7B 误差在 0.3 分内）便于低成本研究。混合架构将长上下文内存压缩至同规模全注意力模型的约 20%，使本地部署和轻量 agent 实验在有限硬件上更可行。最小模型经少量后训练即可显著提升数学推理能力，适合轻量 tool-use 场景探索，但具体 agent 性能提升尚未经材料证实。

**「可关注」** 混合架构以 4:1 替换循环层与全注意力层，使 2.7B 模型承载 65K 上下文仅需 1.55 GiB 内存，较同规模全注意力模型降低约 80%。

**Tags**: `#coding-agent`, `#eval`

---

<a id="item-agent-engineer-3"></a>
### [Granite Docling V2 发布](https://huggingface.co/blog/ibm-granite/granite-docling-v2-compact-vision-language-models) ⭐️ 6.8/10

IBM 于 2026-11-30 发布 Granite Docling V2，包含 2B、500M 及对应 Flash 版本，均为紧凑型开源视觉-语言模型，用于端到端结构化文档转换。500M 模型在单 GPU 上达 18.49 页/秒，速度快于前代 258M；2B 模型在十个基准测试中准确率最高。两者输出 DocLang 格式，可转为 Markdown、HTML 或 JSON，供搜索、RAG 和 agent 使用。模型采用 Apache 2.0 许可，支持 Hugging Face Transformers、vLLM、MLX-VLM 及 Docling。

rss · Hugging Face Blog · Nov 30, 15:10

**「为什么重要」** 该发布为文档处理 agent 工具链提供了紧凑、开源的转换组件选项，但未改变 agent 架构、harness 或评估方法论的现状。

**「可关注」** 500M 模型在单 GPU 上达到 18.49 页/秒的转换速度，DocLang 输出可直接对接 RAG 与 agent 管道。

**Tags**: `#eval`, `#toolchain`, `#document-processing`

---

<a id="item-agent-engineer-4"></a>
### [Claude Mythos 5.2 上线 AWS GovCloud](https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud) ⭐️ 6.0/10

Anthropic 已将 Claude Mythos 5.2 部署至 AWS GovCloud，供美国公共 sector 网络防御人员识别漏洞。公告发布于 2026-11-30。社区讨论涉及红队测试、战略资产认定以及对 Anthropic 产品的采购限制。现有材料未提供技术规格、性能指标或架构细节。

hackernews · lumpa · Nov 30, 15:52 · [Discussion](https://news.ycombinator.com/item?id=50701430)

**「为什么重要」** This expands the deployment surface for coding agents in regulated government environments. Community comments cite existing contract prohibitions against Anthropic products, indicating adoption barriers that affect agent harness design for public sector contracts.

**「可关注」** Watch for procurement clauses in public sector RFPs that exclude Anthropic models; this determines which agent backends remain eligible for government deployments.

**「评论」** Commenters highlight value for CISA and certified red-team efforts. Some note existing contract prohibitions against Anthropic products. Others observe that finding vulnerabilities scales faster than fixing them or managing dependency chains.

**Tags**: `#coding-agent`, `#eval`, `#permissions`

---

<a id="item-agent-engineer-5"></a>
### [LongWM-Bench 基准发布](https://huggingface.co/papers/2611.36088) ⭐️ 6.0/10

2026年11月30日Hugging Face Daily Papers收录LongWM-Bench基准论文，该基准用于评测交互式世界模型在长时序持久化交互任务中的表现。基准包含300个 rollout 时长60-180秒的任务，覆盖持续控制、revisit记忆两类任务套件，设置重复控制变更、延迟/重复重访等六类轨迹，结合自动视觉运动测量与场景定制检查表，从视觉质量、时间一致性、重访保留、物理因果有效性、相机动作响应五个维度打分，公开了12个现有交互式世界模型的对比结果。当前该基准仅聚焦持久化导航/控制细分场景，对通用agent工程、工具链的改进指导有限。

rss · Hugging Face Daily Papers · Nov 30, 00:00

**「为什么重要」** 该基准首次系统覆盖长时序交互式世界模型的持久化能力评测维度，可为长时序agent、世界模型组件的eval体系构建提供参考；但当前仅覆盖导航/控制细分场景，对通用agent场景的适配性尚未验证。

**「可关注」** 可关注：现有交互式世界模型在视觉外观一致性相近的情况下，长时序重访保留、物理因果有效性等能力存在显著分化，当前通用eval体系未覆盖该差异。

**Tags**: `#eval`, `#memory`, `#observability`

---

<a id="item-agent-engineer-6"></a>
### [HF 每日论文推荐 Maco-RL](https://huggingface.co/papers/2611.34703) ⭐️ 6.0/10

2026年11月30日，Hugging Face 每日论文推荐了面向 Agent 能力扩展的混合任务强化学习方法 Maco-RL 相关研究，该推荐当前获得39次用户点赞。该研究针对混合任务强化学习（MixRL）扩展中的三大核心难题——稳定高效混合训练、rollout 算力有效分配、持续域扩展，提出配额式异步 rollout 调度器与 Tri-Buffer 采样（TBS）两项核心技术：前者通过平衡多任务域梯度贡献、降低 off-policy 效应稳定训练，后者为采样环节的正交优化方案。当前公开材料仅为截断的摘要片段，未披露完整技术细节、性能验证数据与实验结果，该研究方向主要面向基于强化学习的 Agent 训练场景，影响面较窄。

rss · Hugging Face Daily Papers · Nov 30, 00:00

**「为什么重要」** 该研究明确指向 MixRL scaling 的核心痛点，给出了可落地的技术方案方向，适合做 RL-based 多任务 Agent 训练的工程师快速判断与研究的相关性；但目前无公开完整实验数据，实际训练效果、泛化性及落地成本均未得到验证，尚未证实可复现或落地价值。

**「可关注」** 可关注：若团队正在开展基于强化学习的多任务 Agent 训练相关工作，可先检索完整论文确认配额式调度器与 Tri-Buffer 采样的实现细节、实验结论及开源情况。

**Tags**: `#orchestration`, `#agent-training`, `#reinforcement-learning`

---

<a id="item-agent-engineer-7"></a>
### [HF 每日论文：RAG特权蒸馏反直觉结论](https://huggingface.co/papers/2611.36826) ⭐️ 6.0/10

Hugging Face 每日论文2026年11月30日分享论文2611.36826的实证研究：在检索增强生成（RAG）的特权同策略蒸馏（OPD）中，给教师模型补充金标答案/证据等更充分信息，反而会生成可靠性更低的监督信号。该结论跨3个完整开发集、3个随机种子可复现，在HotpotQA上匹配条件下F1下降2.05，机制解释涉及可达性、投影与兼容性。该发现仅影响使用该特定蒸馏技术的AI Agent工程师，不涉及主流Agent工具、框架或基准变更。

rss · Hugging Face Daily Papers · Nov 30, 00:00

**「为什么重要」** 该结论打破了「给教师提供更多信息即可提升蒸馏监督质量」的普遍直觉，为RAG场景下同策略蒸馏的实践提供了可复现的反面证据，仅对使用该特定蒸馏技术的工程师有直接参考价值。

**「可关注」** 在RAG场景的同策略蒸馏实践中，给教师补充金标信息未必能提升监督质量，需针对具体数据集验证该现象是否复现。

**Tags**: `#memory`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Ironwood TPU7x 公布 DeepSeek-V3 8K 芯片预训练基准](https://developers.googleblog.com/benchmarking-moe-training-on-ironwood-part-1-scaling-to-8k-chips/) ⭐️ 8.8/10

Google开发者博客发布第七代TPU Ironwood（TPU7x）的MoE训练基准测试结果，以DeepSeek-V3 671B为测试模型，在8192芯片规模下1.70分钟完成预训练，单芯片提供4614 TFLOP/s FP8算力、192 GiB HBM与7.38 TB/s HBM带宽。测试固定模型、数据集、全局批次大小与目标验证损失，512到2048芯片规模下接近100%扩展效率，2048到4096芯片扩展效率为96%，2048到8192芯片扩展效率为74%，2048芯片规模下有效模型FLOPs利用率（EMFU）达56%。当前FSDP+EP方案在8192芯片下EP reduce-scatter通信仍暴露，batch-split调度方案将在后续文章公布。

rss · Google Developers AI · Nov 30, 00:00

**「为什么重要」** 这是Google第七代TPU的首个公开大规模MoE训练基准，提供了具体硬件规格与多芯片规模下的可核实性能数据，对AI训练基础设施选型与MoE模型训练优化有直接参考价值。

**「可关注」** 可关注：8192芯片规模下MoE训练扩展效率下降主要来自单设备批次缩小，而非芯片互联瓶颈，后续公布的batch-split调度方案或为优化重点。

**Tags**: `#lab`, `#product`, `#eval`

---

<a id="item-ai-daily-2"></a>
### [OpenAI 发布 AI 安全共享框架](https://openai.com/index/people-must-remain-in-control-of-the-future) ⭐️ 7.8/10

OpenAI 发布官方博客文章，提出共享 AI 安全标准的起始框架。该框架核心目标是确保 AI 能力提升过程中人类始终掌握控制权。目前未披露具体标准细则与落地时间表。

rss · OpenAI Blog · Nov 30, 00:00

**「为什么重要」** 这是头部 AI 实验室发布的官方政策类公告，其提出的初步安全标准框架将影响行业 AI 安全规范的后续走向。

**「可关注」** 可关注：OpenAI 提出的共享 AI 安全标准起始框架的核心导向是保障人类对 AI 的控制权。

**Tags**: `#lab`, `#policy`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [GitHub Copilot 代码审查 tiers 重构](https://github.blog/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/) ⭐️ 7.8/10

GitHub 官方博客 2026-11-30 发布 Copilot 代码审查功能更新，重构 Lite、Balanced 两个服务层级，新增面向高要求合并请求的 Max 层级。其技术方案采用多个互补小模型组成的评审者组合，替代原有单个强模型驱动的评审者。在 ReviewBench 基准测试中，每 PR 预算 3 美元时，混合 GPT-6.1 Sol 与 Claude Opus 5.5 的关键 bug 召回率达 66.2%，比单模型方案高 4.9 个百分点。多评审者的结果通过投票或智能聚合两种策略整合为统一审查，前者仅需单次 LLM 调用即可完成发现项去重，成本低、速度快；后者由智能体整合所有评审者的发现，可完成整理、精炼与校验，精准度更高但耗时更长。

rss · GitHub Blog · Nov 30, 17:30

**「为什么重要」** 这是 GitHub 官方首次公开 Copilot 代码审查的多模型评审者技术路线，同时完成 tiers 重构，为 AI 代码审查工具的精度与成本平衡提供了可落地的实践参考。

**「可关注」** 可关注：固定成本下，采用互补的多小模型评审者组合，比单强模型驱动的评审者能捕获更多关键 bug，同时可通过投票或智能聚合策略平衡去重效率与审查精准度。

**Tags**: `#product`, `#model`, `#lab`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [GitHub PVR 前8月提交量年增8倍](https://github.blog/security/vulnerability-research/private-vulnerability-reporting-is-reshaping-open-source-security-on-github/) ⭐️ 7.8/10

GitHub官方博客发布私有漏洞报告（PVR）2026年1-8月聚合统计数据，共收到85,520份提交，是2025年全年的8.4倍。截至2026年8月，已有1,891,639个符合条件的公共仓库启用PVR，2026年前8个月新启用仓库数较2025年全年增长40.2%。该统计不涉及私有报告内容与提交者身份识别。维护者分诊速度跟不上提交增速，待分诊报告占比从2025年底的28.5%升至2026年8月的37.6%。

rss · GitHub Blog · Nov 30, 16:00

**「为什么重要」** PVR提交量的爆发式增长印证了开源安全协调工具的采用正在加速，但维护者分诊 backlog 的持续扩大也凸显了开源项目安全运维的人力与效率缺口。

**「可关注」** 可关注：10,000星以上高星仓库PVR启用率已达36.8%，开源安全工具链需配套自动化分诊、优先级排序能力以应对报告积压。

**Tags**: `#product`, `#industry`, `#open-source`

---

<a id="item-ai-daily-5"></a>
### [Claude Projects Beta 面向 Team/Enterprise 上线](https://claude.com/resources/articles/claude-projects-beta-on-team-and-enterprise) ⭐️ 7.8/10

Anthropic 于 2026-11-30 宣布 Claude Projects beta 版本正式面向 Team 和 Enterprise 计划上线。新版项目替换原有文件夹式项目，新增协调器主聊天、并行线程、跨端支持能力，原有项目保留为 classic projects 可继续使用。部分组织（含 HIPAA 配置、零数据保留、自定义密钥等）暂不可用，Team 计划默认 12 月 9 日开启，Enterprise 需 Owner 手动开启，升级 classic 项目仅创建者可操作，部分共享项目无法升级。

rss · Claude Blog · Nov 30, 00:00

**「为什么重要」** 新版项目将分散在多聊天中的工作流整合为统一并行任务管理，降低了跨会话协作的成本，同时保留旧版项目兼容性，对团队和企业的 Claude 使用效率有直接提升。

**「可关注」** 可关注：项目额度消耗速度高于单聊天，计费跟随创建位置（Chat 标签 Cowork / Code 标签 Claude Code），升级 classic 项目后原项目归档可恢复但新工作不回退。

**Tags**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-6"></a>
### [Claude Mythos 5.2 登陆 AWS GovCloud](https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud) ⭐️ 7.8/10

Anthropic宣布验证通过的美国公共部门网络安全团队可通过Amazon Bedrock在AWS GovCloud（US）使用Claude Mythos 5.2、Opus 5.5和Sonnet 5.5开展网络防御工作。这是Claude Mythos首次在该区域可用，也是首个支持ITAR regulated工作负载使用Mythos的区域。访问需通过Anthropic的Cyber Verification Program申请，并非所有申请者都能获得资格。2026年4月至7月，参与早期有限访问计划的机构报告已发现至少129000个已验证软件漏洞；Booz Allen曾用Mythos预览版在12天内完成8个生产系统、138个代码库的审查，同等规模工作原本需要数月及更大团队完成。

rss · Claude Blog · Nov 30, 00:00

**「为什么重要」** 这是前沿网络安全模型首次在支持ITAR regulated工作负载的云区域可用，填补了美国公共部门合规使用先进AI开展网络防御的空白，早期测试数据也验证了该模型在漏洞发现效率上的显著优势。

**「可关注」** 可关注：验证通过的美国公共部门安全团队可通过Amazon Bedrock在AWS GovCloud（US）申请使用Claude Mythos 5.2，访问需通过Cyber Verification Program审核，并非所有申请者都能获得资格。

**Tags**: `#model`, `#lab`, `#industry`, `#policy`, `#product`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [CloudCone 洛杉矶 VPS 年付 11.99 美元起](https://www.appinn.com/cloudcone-cyber-monday-2026/) ⭐️ 7.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请点击链接阅读原文细致比对和校验。

CloudCone推出网络星期一洛杉矶VPS加场优惠，三款年付套餐价格分别为11.99、23.99、42.99美元，均支持活动价续费。三款套餐均位于洛杉矶机房，配备RAID-10存储、1Gbps端口、1个IPv4及3个IPv6地址，最低1核1GB档为40GB SSD缓存盘，更高两档为纯SSD。官方建议轻量场景可选最低档，生产环境优先选纯SSD档。当前最低档库存仅剩204台，先到先得。购买需先注册账户再充值，支持支付宝自动换算人民币，材料未明确活动截止时间。

rss · 小众软件 · Nov 30, 11:44

**「为什么重要」** 当前最低档库存仅剩204台，先到先得，且三档套餐均支持活动价续费，无需承担后续续费涨价风险，适合有轻量VPS需求的用户及时入手。

**「可关注」** 可关注：促销套餐无法升级或更换，下单前需确认vCPU、内存、月流量及磁盘类型是否满足需求，避免后续配置不足无法调整。

**Tags**: `#promo`, `#limited-offer`, `#vps`

---

<a id="item-ai-deals-2"></a>
### [离音 1.7.5 更新 抽奖送永久会员码](https://www.v2ex.com/t/1260798#reply7) ⭐️ 6.0/10

V2EX开发者andyiac分享本地音乐播放器离音1.7.5版本更新，该应用无内嵌广告、无订阅、无追踪，支持MP3/FLAC/DSD等多格式本地音频播放，本次更新优化曲库管理、重做均衡器、新增Navidrome服务器导入等功能；同步开展抽奖活动赠送10个永久Pro会员码，参与方式为在V2EX原帖下评论邮箱，届时统一发放，未提及截止时间。

rss · V2EX Hot · Nov 29, 23:38

**「为什么重要」** 本次更新后曲库管理、均衡器等核心整理功能全免费，抽奖赠送的永久Pro会员可解锁DSD/APE播放、无限均衡器预设、倍速、完整睡眠定时等付费权益，无账号无追踪的特性适配隐私优先的本地音频播放需求。

**「可关注」** 离音曲库不读取音频genre标签因此未做流派自动分类，同名歌手合并仅支持手动操作避免误伤；M3U导入支持相对路径识别，但导出仅记录本机路径，跨设备使用需提前统一音频存放目录。

**Tags**: `#promo`, `#free-tier`, `#limited-free`

---