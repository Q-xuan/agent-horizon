---
layout: default
title: "Horizon Summary: 2026-12-03 (ZH)"
date: 2026-12-03
lang: zh
---

> 从 226 条内容中筛选出 18 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">5条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">3条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [Codex rust-v0.173.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [pydantic-ai v2.78.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [openai-agents-python v1.0.0-alpha.3 发布](#item-harness-arch-3) ⭐️ 7.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [MolmoWeb 2 开源视觉网页 Agent 发布](#item-agent-engineer-1) ⭐️ 8.8/10
2. [BAIR 发布 FrontierCS 2 基准](#item-agent-engineer-2) ⭐️ 8.8/10
3. [EVA-Multilingual 多语言语音代理基准发布](#item-agent-engineer-3) ⭐️ 7.8/10
4. [ty 1.0 发布 推荐生产使用](#item-agent-engineer-4) ⭐️ 7.0/10
5. [Freehand 挑战预设式 Agent Harness 设计](#item-agent-engineer-5) ⭐️ 7.0/10
6. [VideoRSI 提出代码到视频生成程序级 4D 验证](#item-agent-engineer-6) ⭐️ 6.0/10
7. [CohereWorld 论文：交互式世界模型一致性训练](#item-agent-engineer-7) ⭐️ 6.0/10

**[AI 日报](#sec-ai-daily)**
1. [Claude 通过 AWS AI Factories 支持本地部署](#item-ai-daily-1) ⭐️ 8.8/10
2. [Claude 推出两项 AWS 集成新能力](#item-ai-daily-2) ⭐️ 8.8/10
3. [Ironwood TPU7x 发布 DeepSeek-V3 MoE 训练基准 Part 2](#item-ai-daily-3) ⭐️ 8.3/10
4. [Claude 代理入驻 Bedrock 公测](#item-ai-daily-4) ⭐️ 7.8/10
5. [ChatGPT Dots Plus 全球开放](#item-ai-daily-5) ⭐️ 6.8/10

**[AI 羊毛](#sec-ai-deals)**
1. [椒图 AI 新用户赠 35 张生图额度](#item-ai-deals-1) ⭐️ 7.0/10
2. [POK 多平台模拟器 PRO 终身限免](#item-ai-deals-2) ⭐️ 7.0/10
3. [AWS Context 上线免费上下文图创建](#item-ai-deals-3) ⭐️ 6.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [Codex rust-v0.173.0 发布](https://github.com/openai/codex/releases/tag/rust-v0.173.0) ⭐️ 7.8/10

OpenAI Codex 发布 rust-v0.173.0。本次更新默认开启 MCP 连接共享，并兼容要求以 initialize 为首请求的旧版本地服务器。同步命令与 MCP 工具钩子新增 onFailure: block 选项，PreToolUse 检查失败可阻断工具执行。此外，管理员可通过 features.daemon\_updates = false 禁用守护进程自动更新，Codex 也能自动发现配置服务器发布的 OAuth 端点。

github · github-actions\[bot\] · 12月2日 02:16

**「设计要点」** MCP 连接共享默认启用，改变工具调用的连接管理模型。PreToolUse 钩子支持 onFailure: block，将权限检查失败直接映射为执行阻断，影响工具编排控制流。

**「改了什么」** 默认开启 MCP 连接共享并兼容旧版本地服务器协议，PreToolUse 钩子新增 onFailure: block 行为使检查失败可阻止工具执行。新增管理员禁用守护进程更新的配置项，配置服务器 OAuth 端点改为自动发现。

**标签**: `#mcp`, `#tools`, `#permissions`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [pydantic-ai v2.78.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0) ⭐️ 7.8/10

pydantic-ai v2.78.0 发布。Capability workspace 附加时机前移至 \`for\_run\` 之前，使 \`for\_run\` 可读取 \`ctx.workspace\`，但破坏 pax 包装 workspace factory 返回 sandbox 的插件。Durable 引擎统一通过 \`BaseDurabilityCapability.durable\_sleep\` 路由等待，\`CodeMode\` 移除耗时限制，\`WrapUpAtLimits\` 在成本或时间耗尽前包装输出。新增 \`pax\` 输入绑定、\`--output-format\` JSON 输出、输出工具 \`tool\_kind=&\#x27;output&\#x27;\` 标记，\`CurrentTime\` 重命名为 \`AnnounceCurrentTime\`，MCP stdio 采样不再阻塞并发限制器。

github · dsfaccini · 12月2日 16:07

**「设计要点」** Durable 引擎（Temporal、DBOS、AWS Lambda、Absurd、pgtask）将 agent 轮询等待转化为可挂起恢复的步骤，统一通过 \`BaseDurabilityCapability.durable\_sleep\` 路由。Capability workspace 在 \`for\_run\` 前附加，改变 durable execution 历史记录顺序，要求 pax 插件直接返回 workspace capability。

**「改了什么」** Capability workspace 附加时机前移，\`for\_run\` 可读取 \`ctx.workspace\`，pax 包装 workspace factory 返回 sandbox 的插件失效。Durable 引擎下 \`CodeMode\` 移除耗时限制，\`WrapUpAtLimits\` 改为在成本或时间耗尽前包装输出，\`FallbackModel\` 在 Temporal 上恢复重试，\`CurrentTime\` 重命名为 \`AnnounceCurrentTime\`，pax 新增输入绑定与 JSON 输出。

**标签**: `#runtime`, `#sandbox`

---

<a id="item-harness-arch-3"></a>
### [openai-agents-python v1.0.0-alpha.3 发布](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.3) ⭐️ 7.8/10

openai-agents-python v1.0.0-alpha.3 将默认 agent 运行时切换为 Codex harness，根导入 \`from openai\_agents import Agent, Runner\` 直接运行 Codex 引擎。该版本移除根命名空间的 \`agents\` 别名与 provider switch，新增工具结果反应、长对话压缩及跨 worker checkpoint 恢复。Classic 与 Realtime 工作流分别保留于 \`openai\_agents.classic\` 与 \`openai\_agents.realtime\` 子模块。本次 prerelease 仅通过 GitHub 发布，未上传 PyPI，提供 CPython 3.10–3.14 的四个平台 wheel 并附带 SHA-256 校验。

github · markstuart-oai · 12月2日 08:37

**「设计要点」** Codex 引擎以编译形式打包进 wheel，在用户 Python 进程内运行与 Codex CLI 相同的 agent loop。应用层负责提供工具、访问检查、审批逻辑与存储后端，运行时则处理工具结果反应、长对话压缩及跨 worker checkpoint 恢复。

**「改了什么」** 相对 alpha.2，根命名空间统一为 \`openai\_agents\`，默认运行 Codex，移除 \`agents\` 别名与 provider switch。Codex 运行时新增工具结果反应、长对话压缩及跨 worker checkpoint 恢复能力。

**标签**: `#runtime`, `#tools`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [MolmoWeb 2 开源视觉网页 Agent 发布](https://huggingface.co/blog/allenai/molmoweb2) ⭐️ 8.8/10

2026 年 12 月 2 日，Hugging Face 博客发布 Allen AI 开源的 MolmoWeb 2 视觉网页 Agent 家族，参数规模覆盖 4B 至 27B，基于强化学习训练，可处理长 horizon 复杂网页浏览任务。本次完整释放模型权重、约 34000 条轨迹的训练数据集、代码、demo 及技术报告，开发者可直接基于其适配自有网站或工作流。性能方面，27B 版本在 Odysseys 基准完美完成率达 46.0%，为同类开源方案最高，高于 Claude Opus 4.6 的 44.5%；Online-Mind2Web 任务成功率达 75.3%（4B 版本为 60.3%），WebVoyager 日常任务得分 94.2%，接近 GLM-5.3-Flash 的 95.4%；安全测试中 27B 在 WebTailBench-Refusals 上的拒绝率达 95.5%，仅需 4K 拒绝样本即可实现该效果。

rss · Hugging Face Blog · 12月2日 15:59

**「为什么重要」** 目前多数高性能网页 Agent 为闭源产品，MolmoWeb 2 是少数完全开源、附带完整训练流程的同类方案，为研究者与开发者提供了可直接复现、二次开发的基础。其性能已接近部分闭源模型，但真实业务场景下的稳定性与适配成本尚未有公开验证。

**「可关注」** 可关注：其异步 RL 训练流程比同步方案快约 3 倍，单次 judge 调用评估完整浏览轨迹的设计可降低训练成本；少量拒绝样本即可在 RL 后保持高安全拒绝率。

**标签**: `#coding-agent`, `#orchestration`, `#reinforcement-learning`, `#web-agent`

---

<a id="item-agent-engineer-2"></a>
### [BAIR 发布 FrontierCS 2 基准](http://bair.berkeley.edu/blog/2026/12/02/fcs2/) ⭐️ 8.8/10

2026 年 12 月 2 日 BAIR 发布 FrontierCS 2 基准测试，包含 48 个跨 13 个 CS 领域的开放 R&amp;D 任务，每个任务从已发表论文的真实仓库中删除核心贡献代码，要求 agent 在 5 小时内提交补丁，且必须在所有指标和隐藏 workload 上超越原作者代码才能通过。20 个模型参与测试，Claude Opus 5.5 以 28/48（58%）的通过率领先，Gemini 4 Carbon、Gemini 4 Argon、Claude Sonnet 5.5、GPT-6 Astra 分别以 26、26、24、22 个通过任务紧随其后，前八名之后无模型通过超过 11 个任务。该基准替代了 FrontierCS 1 的“问题陈述+无已知最优”设定，以真实作者代码作为硬性评分基准，12 个 agent 的论文评估中无模型通过超过 16 个任务，显示当前 agent 能力仍有明显上限。

rss · BAIR · 12月2日 09:00

**「为什么重要」** 该基准填补了现有 coding agent 评测的空白：此前同类评测要么仅给问题陈述赛后评分，要么以单元测试、复现 rubric 为评分标准，FrontierCS 2 直接以原作者真实代码和隐藏 workload 作为通过门槛，更贴近真实 CS R&amp;D 的工作模式。这套评测体系对 coding agent 的 harness 设计、能力边界研究有直接参考价值，后续可能推动 agent 从“解题”向“完成实际研究任务”迭代。

**「可关注」** 可关注：FrontierCS 2 将 harness 本身纳入评测变量，且不同模型单次运行成本存在 400 倍级差，后续 coding agent 评测需同步考虑工具链和成本约束。

**标签**: `#eval`, `#coding-agent`, `#benchmark`, `#harness`

---

<a id="item-agent-engineer-3"></a>
### [EVA-Multilingual 多语言语音代理基准发布](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual) ⭐️ 7.8/10

2026 年 12 月 2 日，Hugging Face 与 ServiceNow AI 联合发布 EVA-Bench 多语言扩展 EVA-Multilingual，覆盖英语、法语、欧洲西班牙语、意大利语、德语、荷兰语、日语、韩语、印地语共 9 种语言，包含全部 213 个企业语音代理场景。该扩展针对英语-only 基准无法覆盖的三类语言特定故障（字母-数字同音、语法性别/礼貌层级匹配、跨语言标识符与语码转换处理），本地化了场景数据并新增语言感知的 LLM 评判规则，可测量语音代理在非英语场景下的真实表现。评估针对 6 个语音代理系统输出单语言得分、与英语基准的得分差值、跨 9 种语言的多语言通过率三类指标，对比基线为原英语版 EVA-Bench。

rss · Hugging Face Blog · 12月2日 15:06

**「为什么重要」** 当前主流语音代理评估均以英语为唯一测试语言，无法暴露非英语场景下的字母-数字同音误识别、语法性别不一致、语码转换中标识符处理失败等实际生产故障，该扩展首次系统化补全了这块评估盲区。目前无公开信息表明该基准已被主流语音代理厂商纳入官方评估流程，其对行业评估标准的实际影响仍待观察。

**「可关注」** 可关注：多语言语音代理评估需单独适配评判逻辑，例如允许本地合法发音、区分语码转换中的正常借词与错误语言输出，且跨语言鲁棒性不能简单用单语言得分的平均值衡量，强制全语言通过的 pass^k 指标会显著拉低整体通过率。

**标签**: `#eval`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [ty 1.0 发布 推荐生产使用](https://simonwillison.net/2026/Dec/1/ty/) ⭐️ 7.0/10

Astral 开发的 Python 类型检查工具 ty 发布 1.0 版本，官方即日起推荐用于生产环境。OpenAI 公开的内部使用数据显示，迁移至 ty 后代码检查中位速度提升 24 倍，峰值内存占用降低 73%。该版本已内置 Django 类型检查支持，需额外安装 django-types 包。

rss · Simon Willison · 12月1日 21:53

**「为什么重要」** 这是 ty 首个稳定生产版本，OpenAI 公开的大规模 Python 代码库实测性能指标，为行业选型类型检查工具提供了可验证的参考，目前尚未有其他团队的公开验证数据。

**「可关注」** 可关注：若团队存在 Python 类型检查的性能瓶颈，可参考 OpenAI 公开的 ty 实测指标评估迁移可行性。

**标签**: `#toolchain`, `#python`, `#performance`

---

<a id="item-agent-engineer-5"></a>
### [Freehand 挑战预设式 Agent Harness 设计](https://huggingface.co/papers/2612.02442) ⭐️ 7.0/10

2026-12-02，Hugging Face Daily Papers 发布论文《Freehand: The Bitter Lesson Comes to Agent Harnesses》。该论文提出 Freehand，一种通用 agent harness，以 shell、模型控制内存和使用计量器替代主流 harness 预设的任务、动作与记忆规则。在五个领域和三个前沿模型家族的测试中，Freehand 在性能、成本和执行速度上均优于主流 harnesses。论文未披露具体性能数字、模型名称及测试细节。

rss · Hugging Face Daily Papers · 12月2日 00:00

**「为什么重要」** 论文将 The Bitter Lesson 引入 agent harness 设计，主张减少人工预设、扩大模型自主决策空间。这对构建 coding agent、工具链及评估系统的工程师有直接参考价值。

**「可关注」** 可关注：极简 harness 设计（shell + 模型控制内存 + 计量器）在多领域、多模型测试中优于预设规则架构。

**标签**: `#harness`, `#eval`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-6"></a>
### [VideoRSI 提出代码到视频生成程序级 4D 验证](https://huggingface.co/papers/2611.38151) ⭐️ 6.0/10

2026-12-02，Hugging Face Daily Papers 收录论文 VideoRSI（获 48 次 upvote），针对代码到视频生成场景提出程序级 4D 状态验证方法。现有 2D VLM judges 无法检测生成程序中的不可见 4D 时空错误，这些错误会不可逆地传递到视频中。VideoRSI 执行每个程序并维护对象与相机的统一 4D 状态，在其上检查几何、物理、运动与相机耦合的时空约束。该方法对自改进 coding agent 的 eval 与 harness 设计有参考意义，但论文内容被截断，应用领域相对小众。

rss · Hugging Face Daily Papers · 12月2日 00:00

**「为什么重要」** 该工作将验证点从 2D 帧提升到程序级 4D 状态，直接针对自改进 agent 的可靠性瓶颈。但当前仅见论文摘要，完整方法与效果尚未证实。

**「可关注」** 可关注：程序级 4D 状态验证思路可迁移到其他生成式 agent 的时空一致性校验场景。

**标签**: `#eval`, `#coding-agent`, `#harness`

---

<a id="item-agent-engineer-7"></a>
### [CohereWorld 论文：交互式世界模型一致性训练](https://huggingface.co/papers/2612.02452) ⭐️ 6.0/10

2026-12-02，Hugging Face Daily Papers 收录论文 CohereWorld，提出一种强化学习后训练框架，用于改善交互式视频世界模型的场景身份与几何保持能力。该框架引入 Cross-Action Branch Consistency Reward 与 Long-Horizon Loop Consistency Reward 两个互补奖励，前者对齐共享历史中噪声匹配动作分支的共同可见内容，后者在闭合相机轨迹的姿态匹配重访处评估场景恢复。两项奖励均结合语义与几何反馈，其中跨动作监督还将信息保持锚定至最后一个历史观测。该研究作为社区二次摘要，对构建 agent 仿真与训练工具管的工程师有参考价值，但直接生产适用性有限。

rss · Hugging Face Daily Papers · 12月2日 00:00

**「为什么重要」** 该框架针对交互式世界模型在视角变化与长程探索中的场景漂移问题，提供了可复现的双奖励训练方案，对 embodied agent 与 coding agent 的仿真环境构建有直接技术参考意义。

**「可关注」** CohereWorld 的 Cross-Action Branch Consistency Reward 将信息保持锚定至最后一个历史观测，Long-Horizon Loop Consistency Reward 在闭合相机轨迹的姿态匹配重访处评估场景恢复，两者均结合语义与几何反馈。

**标签**: `#eval`, `#coding-agent`, `#orchestration`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Claude 通过 AWS AI Factories 支持本地部署](https://claude.com/resources/articles/run-claude-on-premises-via-AWS-AI-factories) ⭐️ 8.8/10

Anthropic 官方博客宣布与 AWS 合作推出 AWS AI Factories 本地部署服务，支持企业在自有数据中心运行 Claude 系列模型，推理全流程在客户侧本地完成，满足监管及数据主权要求。该方案由 AWS 负责部署运营，客户需提供数据中心空间、电力及制冷支持，目前仅面向获批地区开放，需联系 Anthropic 账户团队申请使用。

rss · Claude Blog · 12月2日 00:00

**「为什么重要」** 此前企业自建符合合规要求的 AI 推理基础设施门槛高、周期长，该方案直接降低了受监管行业（如金融、法律、公共部门）部署前沿大模型的合规成本，无需企业自行承担基础设施运维复杂度。

**「可关注」** 可关注：AWS AI Factories 部署的 Claude 推理全在客户侧数据中心完成，输入输出均不出本地，同时可对接企业已有的 AWS 服务、工具与数据管道。

**标签**: `#model`, `#lab`, `#product`, `#industry`, `#policy`

---

<a id="item-ai-daily-2"></a>
### [Claude 推出两项 AWS 集成新能力](https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws) ⭐️ 8.8/10

Anthropic 于 2026 年 12 月 2 日在 re:Invent 大会发布两项 Claude on AWS 新集成能力：一是 Claude Managed Agents for Amazon Bedrock，已进入公开预览，由 AWS 托管运行，支持持续数小时的长时 agent 工作流，可对接现有 AWS IAM、CloudTrail 等管控体系，适用于跨系统复杂任务场景；二是 Claude via AWS AI Factories，首次支持将 Claude Opus、Sonnet、Haiku 模型（Fable 按地区开放）部署到客户本地数据中心，由 AWS 负责部署运维，推理过程的提示与输出默认留存本地。此外配套的 Enterprise Frontier Safeguards（EFS）由 Anthropic 联合超 100 家客户及 AWS 等云合作伙伴开发，已进入公开测试，面向合规客户提供 AI 滥用检测，支持零数据留存，Anthropic 与 AWS 均不保留客户数据，当前暂不覆盖 Claude Managed Agents 的会话。

rss · Claude Blog · 12月2日 00:00

**「为什么重要」** 这两项新能力补全了 Claude 在 AWS 生态的部署选项，既满足了需要超长时托管 agent 服务的开发需求，也首次让强监管行业能在本地数据中心使用 Claude 模型，配套的 EFS 工具进一步降低了合规场景的使用门槛。

**「可关注」** 可关注：Claude Managed Agents 当前暂未被 Enterprise Frontier Safeguards 覆盖，强监管场景需额外评估安全方案。

**标签**: `#model`, `#lab`, `#industry`, `#product`

---

<a id="item-ai-daily-3"></a>
### [Ironwood TPU7x 发布 DeepSeek-V3 MoE 训练基准 Part 2](https://developers.googleblog.com/benchmarking-moe-training-on-ironwood-part-2-pursuing-peak-performance/) ⭐️ 8.3/10

Google 开发者博客发布 Ironwood（TPU7x）上 DeepSeek-V3 671B 预训练的第二部分基准结果，测试覆盖 2048、4096、8192 芯片规模，对应单芯片吞吐为 4997、4790、3689 tokens/sec/chip，有效模型 FLOPs 利用率（EMFU）为 57%、55%、45%。随着芯片规模扩大，单设备每步处理的序列数减少，TensorCore 常因 ICI 通信处于空闲状态，导致单芯片吞吐下降。本次披露的 batch-split 调度等优化方案解决了该通信 stall 问题，同时通过调整 MoE 激活缓冲区大小、融合自定义内核进一步提升了内存与计算效率。

rss · Google Developers AI · 12月2日 00:00

**「为什么重要」** 该基准测试首次公开了 TPU7x 上大参数 MoE 模型训练的扩展瓶颈与针对性优化方案，其中的调度、内存优化思路对同类大规模 MoE 训练场景有直接参考价值。

**「可关注」** \*\*可关注\*\*：batch-split 调度通过交错双微批次计算隐藏 ICI 通信延迟，解决 8192 芯片规模下 MoE 训练 TensorCore 空闲问题

**标签**: `#model`, `#lab`, `#eval`, `#product`

---

<a id="item-ai-daily-4"></a>
### [Claude 代理入驻 Bedrock 公测](https://claude.com/resources/articles/claude-managed-agents-for-amazon-bedrock) ⭐️ 7.8/10

Anthropic 官方宣布 Claude Managed Agents for Amazon Bedrock 正式进入公开预览阶段，AWS 客户可基于现有 Bedrock 管控体系构建、部署长周期自主 Claude 代理。该服务无额外收费，仅需支付 Bedrock 的 Claude 模型调用费及代理所用 AWS 资源费，所有费用通过 AWS 账户结算。代理的提示词、输出、记忆、会话历史均存储在 AWS 侧，工具运行在用户自有 AWS 账号的 AgentCore Runtime 沙箱中，支持 IAM 权限、CloudTrail 审计、静态加密等 Bedrock 原有管控能力。早期客户 Above Security 反馈将其高负载代理迁移至该服务后，模型成本降低 41%，所有会话留痕于 CloudTrail。

rss · Claude Blog · 12月2日 00:00

**「为什么重要」** 这是 Claude 代理能力首次深度融入 AWS 原生管控体系，解决了企业客户在合规、数据驻留方面的顾虑，让已有 Bedrock 使用经验的团队可快速落地长周期自主代理。

**「可关注」** 可关注：Claude Managed Agents for Amazon Bedrock 的工具运行在用户自有 AWS 账号的 AgentCore Runtime 沙箱中，支持挂载 S3 文件、通过 AgentCore Gateway 访问 MCP 工具与内部系统，无需额外支付服务费，仅需承担模型调用与 AWS 资源成本。

**标签**: `#model`, `#lab`, `#product`, `#industry`

---

<a id="item-ai-daily-5"></a>
### [ChatGPT Dots Plus 全球开放](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt) ⭐️ 6.8/10

OpenAI 宣布 ChatGPT 的 Dots 主动助手功能面向全球 ChatGPT Plus 订阅用户开放。该功能可作为主动助手处理日常任务、跨应用协作，覆盖居家与工作场景。目前无更多技术细节或使用限制披露。

rss · OpenAI Blog · 12月2日 00:00

**「为什么重要」** 这是 OpenAI 将主动助手能力向全球付费用户推广的落地，拓展了 ChatGPT 的日常使用场景边界。

**「可关注」** 可关注：Dots 跨应用任务处理能力与现有 ChatGPT 工作流的整合逻辑。

**标签**: `#product`, `#lab`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [椒图 AI 新用户赠 35 张生图额度](https://www.appinn.com/jiaotuai-61258/) ⭐️ 7.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请点击链接阅读原文细致比对和校验。

椒图 AI 是国内 AI 生图平台，新用户注册可获 35 张免费生图额度，每日签到额外赠送 15 张额度，单张生图消耗 1 积分，积分套餐长期有效不过期，支持 MiniMax H3 Image 等生图模型，同时提供智能画布、电商套图生成、Agent 生图等功能，官网为 www.jiaotuai.cn。

rss · 小众软件 · 12月2日 10:04

**「为什么重要」** 该福利未标注明确截止时间，轻度生图用户可通过签到积分实现免费使用，且国内访问流畅、积分无过期风险，适合有生图需求的用户领取体验。

**「可关注」** 可关注：新用户注册及每日签到赠送的积分可兑换生图次数，单张生图消耗 1 积分，积分无有效期限制，适合轻度生图需求用户使用。

**标签**: `#credits`, `#promo`, `#limited-free`, `#free-tier`

---

<a id="item-ai-deals-2"></a>
### [POK 多平台模拟器 PRO 终身限免](https://www.appinn.com/pok-emulator/) ⭐️ 7.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/pok-emulator/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br /&gt;&lt;br /&gt;POK 是支持 PS2、3DS、Wii 等 22 种游戏系统的 iPhone、iPad 模拟器，12 月 2 日查看时，国区、美区 App Store 的 PRO 终身内购均显示为 0 元限免，可免费获取终身会员权益。领取方式为下载 POK 后进入设置-解锁 Pok PRO，选择买断，在苹果购买确认弹窗显示金额为 0 时确认。材料未明确限免失效时间，游戏文件需用户自行导入。

rss · 小众软件 · 12月2日 09:47

**「为什么重要」** 当前未确认该限免活动的统一截止时间，免费获取多平台游戏模拟器终身 PRO 权益的窗口仍可能存在，对 iOS 平台有跨平台模拟器需求的用户有实用价值。

**「可关注」** 领取时需在苹果购买确认弹窗确认金额为 0 再完成操作，月付选项仍正常收费，游戏文件需用户自行导入。

**标签**: `#limited-free`, `#promo`, `#app`

---

<a id="item-ai-deals-3"></a>
### [AWS Context 上线免费上下文图创建](https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation) ⭐️ 6.0/10

亚马逊官方宣布 AWS Context 正式上线，提供免费上下文图创建功能。当前仅披露上线信息，未公开具体额度、模型、价格、领取条件及截止时间。

rss · HN Free API / Credits · 12月2日 17:53

**「为什么重要」** AWS Context 正式可用，免费上下文图创建功能可降低开发者的上下文管理成本。

**「可关注」** 可关注：AWS Context 免费上下文图创建的具体额度、限制及适用场景，待官方披露细则后评估是否适用自身工作流。

**标签**: `#free-tier`, `#api`, `#promo`

---