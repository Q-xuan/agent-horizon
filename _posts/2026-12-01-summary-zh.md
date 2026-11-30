---
layout: default
title: "Horizon Summary: 2026-12-01 (ZH)"
date: 2026-12-01
lang: zh
---

> 从 201 条内容中筛选出 18 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">6条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">2条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [@openai/agents-extensions 0.23.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [E2B 2.67.0 发布](#item-harness-arch-2) ⭐️ 5.8/10
3. [fastmcp v4.2.7a2 发布](#item-harness-arch-3) ⭐️ 5.3/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [HF 论文：BaseRSI 无训练自改进](#item-agent-engineer-1) ⭐️ 7.0/10
2. [Olmicro 全开放小混合模型发布](#item-agent-engineer-2) ⭐️ 6.8/10
3. [Granite Docling V2 发布](#item-agent-engineer-3) ⭐️ 6.8/10
4. [Claude Mythos 5.2 上线 AWS GovCloud](#item-agent-engineer-4) ⭐️ 6.0/10
5. [LongWM-Bench 基准发布](#item-agent-engineer-5) ⭐️ 6.0/10
6. [HF 每日论文：Maco-RL 混合任务 RL](#item-agent-engineer-6) ⭐️ 6.0/10
7. [HF Daily Paper：特权 OPD 中教师越知情监督越不可靠](#item-agent-engineer-7) ⭐️ 6.0/10

**[AI 日报](#sec-ai-daily)**
1. [Ironwood TPU7x 公布 DeepSeek-V3 8K 训练基准](#item-ai-daily-1) ⭐️ 8.8/10
2. [OpenAI 提出共享 AI 安全标准框架](#item-ai-daily-2) ⭐️ 7.8/10
3. [GitHub Copilot 代码审查升级 Max 层级](#item-ai-daily-3) ⭐️ 7.8/10
4. [GitHub PVR 提交量同比增长超 8 倍](#item-ai-daily-4) ⭐️ 7.8/10
5. [Claude Projects Beta 面向 Team/Enterprise 上线](#item-ai-daily-5) ⭐️ 7.8/10
6. [Claude 三模型上线 AWS GovCloud 公卫网防](#item-ai-daily-6) ⭐️ 7.8/10

**[AI 羊毛](#sec-ai-deals)**
1. [CloudCone 洛杉矶 VPS 年付 11.99 美元起](#item-ai-deals-1) ⭐️ 7.0/10
2. [离音 1.7.5 更新 抽奖送永久会员码](#item-ai-deals-2) ⭐️ 6.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [@openai/agents-extensions 0.23.0 发布](https://github.com/openai/openai-agents-js/releases/tag/%40openai/agents-extensions%400.23.0) ⭐️ 7.8/10

OpenAI 发布 openai-agents-js 扩展包 0.23.0 版本。本次更新包含沙箱安全修复、AI SDK 追踪能力增强及多项运行时 bug 修复。沙箱层现在要求恢复环境值时校验当前可信清单，并拒绝未绑定的持久化密钥引用，未使用可信清单或未绑定密钥的场景将遭遇破坏性变更。追踪层新增对 AI SDK generation span 上函数与 handoff 定义的记录，支持自定义处理器和导出器检查名称、描述、严格度及输入 schema 结构，但快照省略 provider-specific 工具、选项、默认值、示例及未知 schema 关键字，托管 OpenAI 追踪导出同样省略定义。

github · openai-sdks\[bot\] · 11月30日 19:08

**「设计要点」** 该 SDK 采用模块化扩展架构，核心层 @openai/agents-core 0.23.0 提供运行时基础，extensions 层负责沙箱、追踪及流式推理增强。运行时通过会话恢复机制保留被拒绝的工具结果，并为 Gemini 并行函数结果提供分组处理，同时为其他 provider 保持消息级选项不变。

**「改了什么」** 沙箱安全修复引入破坏性变更：恢复环境值必须校验当前可信清单，未绑定持久化密钥引用将被拒绝。AI SDK 追踪 span 新增函数与 handoff 定义记录，流式推理层修复 reasoning items ID 冲突、Gemini 并行结果分组、函数工具输入流式传输及会话恢复时的工具结果保留与流取消。

**标签**: `#sandbox`, `#runtime`, `#tools`

---

<a id="item-harness-arch-2"></a>
### [E2B 2.67.0 发布](https://github.com/e2b-dev/E2B/releases/tag/e2b%402.67.0) ⭐️ 5.8/10

E2B 发布 2.67.0 版本，新增两项沙箱配置能力。网络层新增 \`exposeLocalhostPorts\` 选项（Python: \`expose\_localhost\_ports\`），设为 \`false\` 可阻止仅监听 loopback 的服务通过 sandbox URL 暴露，但需 envd 0.12.0+ 模板支持。生命周期管理新增暂停沙箱自动保留时间，创建时通过 \`lifecycle.pausedRetentionMs\`（Python: \`lifecycle\[&quot;paused\_retention&quot;\]\`，单位为秒）设置，后续通过 \`setPausedRetention\(\)\`（Python: \`set\_paused\_retention\(\)\`）修改且支持已暂停沙箱；sandbox info 与 list 接口同步返回保留配置及 \`pausedExpiresAt\`（Python: \`paused\_expires\_at\`）到期时间。

github · github-actions\[bot\] · 11月30日 10:59

**「改了什么」** 新增 \`exposeLocalhostPorts\` 网络选项（Python: \`expose\_localhost\_ports\`），设为 \`false\` 需 envd 0.12.0+ 模板，仅阻止 loopback 监听服务暴露，省略时使用项目默认值。新增暂停沙箱保留时间配置，创建时通过 \`lifecycle.pausedRetentionMs\`（Python: \`lifecycle\[&quot;paused\_retention&quot;\]\`，单位为秒）设置，后续通过 \`setPausedRetention\(\)\`（Python: \`set\_paused\_retention\(\)\`）修改且支持已暂停沙箱，sandbox info 与 list 结果返回 \`pausedExpiresAt\`（Python: \`paused\_expires\_at\`）字段。

**标签**: `#sandbox`, `#lifecycle`, `#network`

---

<a id="item-harness-arch-3"></a>
### [fastmcp v4.2.7a2 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.7a2) ⭐️ 5.3/10

fastmcp v4.2.7a2 是 PrefectHQ 发布的 alpha 预发布版本，核心新增 fastmcp-events 的 webhook 事件投递能力。MCP 服务器现在可通过 HTTPS POST 向客户端推送签名事件，使用 webhook-id 保证重试语义，支持无法维持持久连接的客户端。该功能通过 EventsExtension\(webhooks=WebhookDelivery\(...\)\)  opt-in 启用，接收方需先通过验证挑战，且订阅和挑战数量均设上限以防滥用。此外，该版本还修复了 OAuthProxy 中 refresh token 撤销竞态、TaskContextSnapshot 凭据泄露以及 lifespan 持有 task group 时的关闭崩溃等问题。

github · github-actions\[bot\] · 11月29日 23:43

**「设计要点」** webhook 投递作为 opt-in 扩展实现，不改变 MCP 核心运行时，仅通过 EventsExtension 挂载。事件投递依赖 HTTPS 回调，服务器向客户端推送签名事件并重试，验证挑战和配额上限构成基础滥用防护，但 alpha 阶段接口可能变动。

**「改了什么」** 新增 fastmcp-events webhook 投递，允许服务器向客户端 HTTPS 端点推送签名事件并以 webhook-id 重试。修复 OAuthProxy 中 refresh token 撤销竞态、TaskContextSnapshot 凭据泄露、lifespan 持有 task group 时的关闭崩溃，以及 skills/list 代理过滤和路径编码问题。

**标签**: `#mcp`, `#tools`, `#runtime`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [HF 论文：BaseRSI 无训练自改进](https://huggingface.co/papers/2611.24578) ⭐️ 7.0/10

2026 年 11 月 30 日 Hugging Face Daily Papers 更新 arXiv 预印本解读，介绍 BaseRSI 无训练递归自改进范式，该解读获得 85 次用户点赞。该范式让基础视觉语言模型先优化外部 harness，再通过无训练权重编辑将 harness 的改进写入模型权重，循环迭代。研究配套提出 ReGap 监督机制，用 harness 产生的高维激活差异监督每个 transformer 块的改进，旨在解决现有 RSI 方法增益停留在外部 harness、黑盒监督仅读取模型输出、编辑精度不足的问题。当前公开摘要片段未包含完整性能基准数据。

rss · Hugging Face Daily Papers · 11月30日 00:00

**「为什么重要」** 该研究针对现有递归自改进方法增益无法沉淀到基础模型的核心痛点，提出的无训练范式直接关联 AI agent harness 优化方向，为相关技术路径提供新参考。

**「可关注」** 可关注：无训练权重编辑将外部 harness 能力沉淀到基础模型的实现路径，以及 ReGap 用高维激活差做逐块监督的机制设计。

**标签**: `#harness`

---

<a id="item-agent-engineer-2"></a>
### [Olmicro 全开放小混合模型发布](https://huggingface.co/blog/allenai/olmicro) ⭐️ 6.8/10

Hugging Face 与 Allen AI 联合发布全开放小尺寸混合语言模型套件 Olmicro，包含 275M、450M、810M、1.4B、2.7B 五个参数规模的基座模型，采用 80% 循环 Gated DeltaNet 层加 20% 全注意力层的混合架构，支持最长 64K tokens 上下文且无位置编码。整套发布包含技术报告、模型权重、训练代码、全部 1707 个中间检查点及评估结果，是 Allen AI「Beyond the Model」系列四个全开放研究发布中的首个，最小 275M 模型单 8 卡 NVIDIA B300 节点约 1 天可完成训练，2.7B 模型用 16 个同节点约 1 周完成。实验显示最小 275M 模型经过少量算力后训练即可大幅提升数学推理能力。在 OlmoBaseEval 基准上，Olmicro 2.7B 平均得分 56.5，与同尺寸 SmolLM3 3B 的 56.7 基本持平，但训练 token 量不到后者一半；其生成式问答集群得分 68.6，高于 SmolLM3 3B 的 67.8 和 Qwen2.5 3B 的 64.5；32K 上下文长文档问答与上下文学习任务上，其表现优于 Qwen3.5 4B 和 Gemma 4 E4B；65K 上下文下 2.7B 模型的内存占用仅 1.55 GiB，约为同尺寸全注意力模型的 1/5。

rss · Hugging Face Blog · 11月30日 16:17

**「为什么重要」** Olmicro 是目前少有的全开源、低算力门槛的小尺寸混合模型套件，完整公开的训练流程、权重和检查点为低资源场景下的模型研究、轻量 agent 实验提供了可复现的基础设施；目前尚未公开其在具体 agent 工具链场景下的实际验证效果。

**「可关注」** 可关注：其 4:1 循环 Gated DeltaNet 层/全注意力层的混合架构在 64K 上下文下的内存占用仅为同尺寸全注意力模型的约 1/5，适合低显存场景的长上下文轻量部署。

**标签**: `#coding-agent`, `#eval`

---

<a id="item-agent-engineer-3"></a>
### [Granite Docling V2 发布](https://huggingface.co/blog/ibm-granite/granite-docling-v2-compact-vision-language-models) ⭐️ 6.8/10

2026 年 11 月 30 日，IBM 发布 Granite Docling V2，是 SmolDocling 和 Granite Docling 258M 的后续版本，包含 2B、500M 及对应 Flash 版本共 4 个紧凑开源视觉语言模型，用于端到端结构化文档转换。模型输出采用 DocLang 格式，保留文档元素的类型、页面位置与阅读顺序，支持通过 Docling 转换为 Markdown、HTML 或 JSON，适配搜索、RAG 及 agent 场景，支持按需提取页面中的表格、公式或文本内容。500M 版本单 GPU 下推理速度达 18.49 页/秒，官方称 2B 版本在 10 个文档转换基准中准确率最高，500M 模型在接近准确率的前提下速度更快。所有模型采用 Apache 2.0 协议开源，支持 Hugging Face Transformers、vLLM、MLX-VLM 及 Docling 运行。

rss · Hugging Face Blog · 11月30日 15:10

**「为什么重要」** 该模型可作为文档处理工具链的潜在组件，为需要处理含表格、公式、代码等复杂元素的 agent 提供结构化文档输入，但当前未披露其在 agent 架构、harness 或评估方法论上的突破性进展。

**「可关注」** 可关注其 DocLang 输出格式与 Docling 工具的兼容性，以及 500M Flash 版本在 IBM watsonx 场景下的实际推理延迟表现。

**标签**: `#eval`, `#toolchain`, `#document-processing`

---

<a id="item-agent-engineer-4"></a>
### [Claude Mythos 5.2 上线 AWS GovCloud](https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud) ⭐️ 6.0/10

2026 年 11 月 30 日，Anthropic 官方宣布 Claude Mythos 5.2 上线 AWS GovCloud，面向美国公共 sector 网络防御人员提供漏洞识别能力。当前公开信息未披露该工具的具体技术规格、性能指标与使用限制，实际落地范围存在不确定性。该发布引发社区关于红队测试边界、战略资产认定、Anthropic 产品采购限制的讨论，部分受合同约束的承包商暂时无法使用该工具。

hackernews · lumpa · 11月30日 15:52 · [社区讨论](https://news.ycombinator.com/item?id=50701430)

**「为什么重要」** 该工具落地 AWS GovCloud，为美国公共 sector 安全团队提供了合规的 AI 漏洞检测工具选项；但当前公开信息未披露具体性能指标、使用限制，且部分承包商因合同要求无法使用，实际落地范围仍有不确定性。

**「可关注」** 可关注：AWS GovCloud 上 AI 安全工具的采购合规约束，以及红队测试场景下的工具可用性与授权边界。

**「评论」** 社区共识认为该工具为美国公共 sector 安全团队提供了新的漏洞检测选项；分歧集中在采购限制合规性、政府系统红队测试的授权边界，以及漏洞发现后的修复落地成本。

**标签**: `#coding-agent`, `#eval`, `#permissions`

---

<a id="item-agent-engineer-5"></a>
### [LongWM-Bench 基准发布](https://huggingface.co/papers/2611.36088) ⭐️ 6.0/10

2026 年 11 月 30 日 Hugging Face Daily Papers 发布交互式世界模型长时序评测基准 LongWM-Bench 相关论文，该论文在平台获 57 次 upvote。该基准包含 300 个目标 rollout 时长 60-180 秒的任务，覆盖持续控制、revisit 记忆两类任务套件，通过自动视觉/运动测量与场景定制检查表评估视觉质量、时序一致性、重访记忆保留等维度，同时公开 12 个现有交互式世界模型的对比结果。该基准聚焦持久化导航/控制细分场景，对通用 agent 工程、工具链的改进指导有限，现有模型的具体能力差异未完全披露。

rss · Hugging Face Daily Papers · 11月30日 00:00

**「为什么重要」** 该基准公开了长时序交互场景的评测框架与多维度指标，可为长时序 agent、世界模型组件的 eval 体系构建提供参考。但其聚焦细分场景，对通用 agent 工程、工具链的实际改进效果尚未证实。

**「可关注」** 可关注：LongWM-Bench 的重访记忆保留、物理因果有效性等多维度评测指标，可补充现有长时序 agent eval 体系的缺失维度。

**标签**: `#eval`, `#memory`, `#observability`

---

<a id="item-agent-engineer-6"></a>
### [HF 每日论文：Maco-RL 混合任务 RL](https://huggingface.co/papers/2611.34703) ⭐️ 6.0/10

2026 年 11 月 30 日 Hugging Face 每日论文推荐了题为《Maco-RL: Scaling Agent Capabilities with Mixed-Task Reinforcement Learning》的研究，该论文当前在平台获得 39 次赞同。该研究针对混合任务强化学习（MixRL）扩展时面临的稳定高效训练、rollout 算力分配、持续域扩展三大难题，提出 Maco-RL 方案。其核心技术包括配额式异步 rollout 调度器，可平衡多任务梯度贡献、降低 off-policy 效应以稳定训练；以及正交维度的 Tri-Buffer 采样（TBS）方案。当前公开的材料仅为截断的摘要片段，未披露完整技术细节、性能验证数据与实验结果，该研究方向主要面向基于强化学习的 Agent 训练场景，影响面较窄。

rss · Hugging Face Daily Papers · 11月30日 00:00

**「为什么重要」** 该研究明确针对 MixRL scaling 的核心痛点给出了可落地的技术设计方向，但具体性能收益、泛化能力等关键信息尚未公开，适合做 RL-based Agent 训练的研究者先快速判断与自身工作的相关性，再决定是否深入阅读。

**「可关注」** 可关注：若你的工作涉及 RL-based Agent 混合任务训练，可先通过该论文公开的摘要确认配额式调度器、Tri-Buffer 采样两项设计是否匹配你的算力分配与采样痛点，再投入时间阅读完整论文。

**标签**: `#orchestration`, `#agent-training`, `#reinforcement-learning`

---

<a id="item-agent-engineer-7"></a>
### [HF Daily Paper：特权 OPD 中教师越知情监督越不可靠](https://huggingface.co/papers/2611.36826) ⭐️ 6.0/10

2026 年 11 月 30 日，Hugging Face Daily Papers 收录一篇关于检索增强生成（RAG）中特权在线策略蒸馏（Privileged On-Policy Distillation）的实证研究。研究发现，给教师模型提供 gold evidence 或 gold answer 后，教师产生的监督信号反而更不可靠，在 HotpotQA 上 F1 降低 2.05。该结果在 3 个完整开发集和 3 个随机种子上可重现，作者通过 reachability、projection 和 compatibility 三个机制解释这一反直觉现象。该结论仅针对特权 OPD 技术，不涉及主流 agent 框架或工具变更。

rss · Hugging Face Daily Papers · 11月30日 00:00

**「为什么重要」** 对于使用 RAG 和模型蒸馏构建 agent 管道的工程师，该研究揭示了一个特定技术场景下的反直觉陷阱：增加教师信息量可能损害学生训练。这提醒工程师在 privileged OPD 场景中需谨慎评估额外信息对监督质量的实际影响。

**「可关注」** 可关注：在 privileged on-policy 蒸馏中，给教师增加 gold evidence 可能降低监督可靠性，需在 RAG agent 管道中验证该现象是否复现。

**标签**: `#memory`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Ironwood TPU7x 公布 DeepSeek-V3 8K 训练基准](https://developers.googleblog.com/benchmarking-moe-training-on-ironwood-part-1-scaling-to-8k-chips/) ⭐️ 8.8/10

Google 开发者博客发布第七代 TPU Ironwood（TPU7x）的 MoE 训练基准测试报告，以 DeepSeek-V3 671B 为测试模型，在 2048、4096、8192 芯片规模下测量预训练耗时。单芯片 FP8 算力达 4614 TFLOP/s，配备 192 GiB HBM；8192 芯片规模下 1.70 分钟完成预训练，所有通信在单 ICI 域内完成。2048 芯片时有效模型 FLOPs 利用率（EMFU）为 56%，2048 到 4096 芯片的收敛扩展效率为 96%，2048 到 8192 为 74%。在 9 月 28 日至 10 月 5 日的一周优化周期内，采用的 FSDP+EP MaxText 方案在三个测试规模下的单芯片吞吐提升 1.56–1.82 倍，模型、数据集、全局批次大小与目标损失均保持不变。该方案在 8192 芯片下仍存在专家并行 reduce-scatter 通信暴露的问题，后续 batch-split 调度方案将在 Part 2 公布。

rss · Google Developers AI · 11月30日 00:00

**「为什么重要」** 这是 Google 官方首次公开第七代 TPU Ironwood 的硬件规格与大规模 MoE 训练基准数据，为行业评估 TPU 集群训练效能、优化 MoE 模型训练方案提供了可核实的参考基准。

**「可关注」** 可关注：8192 芯片规模下 MoE 训练的扩展效率损失主要来自小批次下通信暴露，而非芯片数量增加本身，后续 batch-split 调度是核心优化方向。

**标签**: `#lab`, `#product`, `#eval`

---

<a id="item-ai-daily-2"></a>
### [OpenAI 提出共享 AI 安全标准框架](https://openai.com/index/people-must-remain-in-control-of-the-future) ⭐️ 7.8/10

OpenAI 发布官方博客文章，提出共享 AI 安全标准的起始框架，核心目标是确保 AI 能力提升过程中人类始终掌握控制权。目前仅公开框架方向，未披露具体标准细则与落地时间表。

rss · OpenAI Blog · 11月30日 00:00

**「为什么重要」** 该框架由头部 AI 实验室提出共享安全标准方向，聚焦 AI 能力提升过程中的人类控制权核心命题，为行业安全规范讨论提供了官方参照。

**「可关注」** 可关注 OpenAI 后续披露的共享 AI 安全标准具体细则及行业响应情况。

**标签**: `#lab`, `#policy`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [GitHub Copilot 代码审查升级 Max 层级](https://github.blog/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/) ⭐️ 7.8/10

GitHub 官方博客 2026-11-30 发布 Copilot 代码审查更新，重构 Lite、Balanced 两个服务层级，推出面向高要求合并请求的新 Max 层级。技术方案采用多个互补小模型组成的评审者组合，可调用不同提供商的模型避免单一模型盲区，重复运行同一评审者第三次后会出现收益递减，多评审者并行运行会使审查时延略有增加。测试中使用 GPT-6.1 Sol 与 Claude Opus 5.5 模型，在 ReviewBench 测试中，每 PR 花费 3 美元时，混合模型组合比单模型重复运行的 critical bug 召回率高 4.9 个百分点（从 61.3% 提升至 66.2%）。系统通过投票和智能体聚合两种策略合并多评审者的发现，前者速度快、成本低，后者准确度更高但耗时更久。

rss · GitHub Blog · 11月30日 17:30

**「为什么重要」** 当前 AI 代码审查需平衡漏检、误报、时延与成本，该更新首次公开了 Copilot 代码审查的多模型组合技术路线与分层服务逻辑，为同类 AI coding 工具的设计提供了可参考的实践。

**「可关注」** 可关注：固定预算下多互补小模型组合的代码审查效果优于单强模型，可通过投票或智能体聚合策略合并多评审者结果，前者成本低时延短，后者准确度更高。

**标签**: `#product`, `#model`, `#lab`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [GitHub PVR 提交量同比增长超 8 倍](https://github.blog/security/vulnerability-research/private-vulnerability-reporting-is-reshaping-open-source-security-on-github/) ⭐️ 7.8/10

GitHub 官方博客发布私有漏洞报告（PVR）2026 年 1-8 月统计数据，期间共收到 85,520 份提交，是 2025 年全年总量（10,147 份）的 8.4 倍。截至 2026 年 9 月 3 日，已有 1,891,639 个符合条件的公共仓库启用 PVR，2026 年 1-8 月新增启用数较 2025 年全年增长 40.2%。维护者分诊处理比例从 2024-2025 年平均的 73.4%降至 59.9%，待分诊报告积压量从 2025 年底的 6,256 份升至 2026 年 8 月底的 40,440 份。

rss · GitHub Blog · 11月30日 16:00

**「为什么重要」** PVR 提交量激增表明开源安全协同机制正被广泛采用，但维护者分诊压力同步上升，可能影响漏洞响应效率；同时 PVR 来源的已发布漏洞公告元数据完整度显著更高，有助于提升漏洞信息标准化程度。

**「可关注」** 可关注：PVR 来源的已发布漏洞公告 CVSS 覆盖率达 78.1%，比其他来源高 15.1 个百分点，可优先纳入漏洞情报采集范围。

**标签**: `#product`, `#industry`, `#open-source`

---

<a id="item-ai-daily-5"></a>
### [Claude Projects Beta 面向 Team/Enterprise 上线](https://claude.com/resources/articles/claude-projects-beta-on-team-and-enterprise) ⭐️ 7.8/10

Anthropic 官方宣布 Claude Projects beta 版本正式面向 Team 与 Enterprise 计划推出，该功能与旧版文件夹式项目存在明确差异。新项目内置协调器主聊天，用户提交需求后 Claude 会自动拆分任务到独立线程并行运行，支持 Web、桌面及移动端跨端访问，用户可在一个界面查看所有线程的完成进度与待处理项，新线程会自动继承项目指令与记忆，关闭设备后仍可继续运行。现有项目更名为经典项目并保持原有功能，升级为新项目为可选操作，仅项目创建者可发起，共享项目、部分自定义数据留存策略的组织暂不支持升级，升级后原项目会被归档，可后续恢复，但新项目的工作不会回写至原项目；每个新项目可从 Chat 和 Code 标签页创建，默认不与组织内其他成员共享。项目额度消耗速度高于单聊，计费按项目创建位置（Chat 或 Code 标签页）走对应计划规则，两个计划的定价不变；Team 计划默认 12 月 9 日开启该功能，Enterprise 需组织所有者手动开启。此外 HIPAA 配置、零数据留存（含 Claude Code）、客户管理加密密钥、部分自定义数据留存设置或通过 Amazon Bedrock 等第三方服务访问的组织暂不支持该功能；Enterprise 计划还支持测试版项目标签功能，创建者可为新项目添加类似成本代码的标签，11 月 30 日后升级的项目可保留原有标签。

rss · Claude Blog · 11月30日 00:00

**「为什么重要」** 该功能将原本分散在多轮对话中的长周期工作流整合到统一项目框架，支持并行线程处理复杂任务，可降低团队使用 Claude 进行研发、运营等工作的协调成本。

**「可关注」** 可关注：项目额度消耗速度高于单聊，需根据团队使用场景评估对应计划的额度是否充足。

**标签**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-6"></a>
### [Claude 三模型上线 AWS GovCloud 公卫网防](https://claude.com/resources/articles/claude-mythos-5-2-in-aws-govcloud) ⭐️ 7.8/10

Anthropic 宣布通过验证的美国公共部门安全团队可通过 Amazon Bedrock 在 AWS GovCloud \(US\) 使用 Claude Mythos 5.2、Opus 5.5 和 Sonnet 5.5 开展网络防御。这是 Claude Mythos 首次在该区域可用，也是首个支持 ITAR 监管工作负载使用 Mythos 的区域。此前 limited-access 试点期间，2026 年 4 月至 7 月参与组织共发现至少 129000 个已验证软件漏洞；Booz Allen 分析师用 Mythos Preview 在 12 天内完成 8 个生产系统、138 个代码仓库的审查，同等规模工作原本需数月。访问需通过 Anthropic 网络验证计划（CVP）申请，仅通过审核的申请组织可获取权限。

rss · Claude Blog · 11月30日 00:00

**「为什么重要」** 这是 Claude Mythos 首次支持 ITAR 监管工作负载的区域落地，填补了美国公共部门网防场景下前沿 AI 能力与合规要求的空白；此前试点中单团队 12 天完成原本需数月的代码审查、累计发现超 12 万漏洞，验证了该能力对提升网防效率的价值。

**「可关注」** 可关注：随着 AI 漏洞发现能力提升，验证与修复环节已成为新瓶颈，需同步规划对应产能以匹配发现速度。

**标签**: `#model`, `#lab`, `#industry`, `#policy`, `#product`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [CloudCone 洛杉矶 VPS 年付 11.99 美元起](https://www.appinn.com/cloudcone-cyber-monday-2026/) ⭐️ 7.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/cloudcone-cyber-monday-2026/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br /&gt;&lt;br /&gt;CloudCone 推出网络星期一洛杉矶 VPS 加场优惠，三款年付套餐价格分别为 11.99、23.99、42.99 美元，均支持活动价续费。三款套餐均位于洛杉矶机房，提供 1Gbps 端口、1 个 IPv4 及 3 个 IPv6 地址，采用 RAID-10 存储。最低档 11.99 美元年付套餐当前剩余 204 台，先到先得，支持支付宝充值，未明确活动截止时间。

rss · 小众软件 · 11月30日 11:44

**「为什么重要」** 本次优惠三档套餐均支持活动价续费，无需承担续费涨价风险，最低档年付 11.99 美元性价比突出，适合轻量服务、小站等场景，当前库存有限先到先得。

**「可关注」** 可关注：促销套餐无法升级或更换，下单前需确认配置满足长期需求；最低档采用 SSD 缓存盘，磁盘性能弱于后两档纯 SSD 配置，生产环境、开发测试等对磁盘性能有要求的场景建议选择更高档位。

**标签**: `#promo`, `#limited-offer`, `#vps`

---

<a id="item-ai-deals-2"></a>
### [离音 1.7.5 更新 抽奖送永久会员码](https://www.v2ex.com/t/1260798#reply7) ⭐️ 6.0/10

V2EX 开发者 andyiac 分享纯本地音乐播放器「离音」1.7.5 版本更新，该应用适配 iPhone/iPad/Apple 芯片 Mac，无账号、无内嵌广告、无订阅、无追踪，支持 MP3、FLAC、APE、DSD 等格式，提供 Wi-Fi 传歌、10 段均衡器功能。本次更新主要优化曲库，新增最近添加/最常播放/好久没听/从未播放四条只读派生列表、仅本地存储的「每日聆听」热力图、Navidrome/Subsonic 服务器导入、M3U/M3U8 导入导出、可保存自定义预设的均衡器等功能，同时修复了播放中断、前级音量异常等问题。配套开展抽奖活动，共 10 个永久 Pro 会员码，参与方式为在指定页面评论邮箱，届时统一发放，材料未提及活动截止时间。

rss · V2EX Hot · 11月29日 23:38

**「为什么重要」** 该播放器所有曲库整理功能全免费，无账号、无广告、无追踪的纯本地特性适合注重隐私的音乐用户；抽奖赠送的永久 Pro 会员可解锁 DSD/APE 播放、不限量均衡器预设、完整睡眠定时等付费功能，福利属性明确。

**「可关注」** 可关注：离音 1.7.5 的均衡器支持导入 AutoEq/REW 曲线并导出 EqualizerAPO 兼容文本，Navidrome/Subsonic 服务器导入仅将音频文件下载到 App 本地暂存目录离线播放，不做云端串流。

**标签**: `#promo`, `#free-tier`, `#limited-free`

---