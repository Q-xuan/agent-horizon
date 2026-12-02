---
layout: default
title: "Horizon Summary: 2026-12-03 (EN)"
date: 2026-12-03
lang: en
---

> From 226 items, 18 important content pieces were selected

---

**Agent Harness Architecture**
1. [Codex v0.173.0 ships](#item-harness-arch-1) ⭐️ 7.8/10
2. [pydantic-ai v2.78.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [OpenAI Agents a3 发布](#item-harness-arch-3) ⭐️ 7.8/10

**AI Agent Engineer**
1. [MolmoWeb 2 发布 开源视觉网页 Agent](#item-agent-engineer-1) ⭐️ 8.8/10
2. [FrontierCS 2 基准发布](#item-agent-engineer-2) ⭐️ 8.8/10
3. [EVA-Multilingual 多语言语音代理基准发布](#item-agent-engineer-3) ⭐️ 7.8/10
4. [ty 1.0 发布 官方推荐生产使用](#item-agent-engineer-4) ⭐️ 7.0/10
5. [Freehand 论文：Harness 去预设化](#item-agent-engineer-5) ⭐️ 7.0/10
6. [VideoRSI 程序级 4D 验证](#item-agent-engineer-6) ⭐️ 6.0/10
7. [CohereWorld 提升交互世界模型一致性](#item-agent-engineer-7) ⭐️ 6.0/10

**AI Daily**
1. [Claude 上线 AWS AI Factories 本地部署方案](#item-ai-daily-1) ⭐️ 8.8/10
2. [Anthropic 发布 Claude AWS 托管与本地部署](#item-ai-daily-2) ⭐️ 8.8/10
3. [Ironwood TPU7x MoE 基准](#item-ai-daily-3) ⭐️ 8.3/10
4. [Claude托管代理登陆Bedrock公测](#item-ai-daily-4) ⭐️ 7.8/10
5. [OpenAI Dots 向全球 ChatGPT Plus 用户开放](#item-ai-daily-5) ⭐️ 6.8/10

**AI Deals**
1. [椒图AI 新用户赠35张生图额度](#item-ai-deals-1) ⭐️ 7.0/10
2. [POK 多平台模拟器 PRO 终身限免](#item-ai-deals-2) ⭐️ 7.0/10
3. [AWS Context GA 免费创建上下文图](#item-ai-deals-3) ⭐️ 6.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [Codex v0.173.0 ships](https://github.com/openai/codex/releases/tag/rust-v0.173.0) ⭐️ 7.8/10

openai/codex rust-v0.173.0 ships with MCP connection sharing enabled by default, adding backward compatibility for legacy local servers that require \`initialize\` as the first request. Synchronous command and MCP tool hooks now support \`onFailure: block\` to prevent tool execution when \`PreToolUse\` checks fail. The release also lets administrators disable daemon updates via \`features.daemon\_updates = false\`, auto-discovers OAuth endpoints for config servers, and improves WebSocket error reporting for rejected or stalled uploads.

github · github-actions\[bot\] · Dec 2, 02:16

**「Design Key Points」** The release centralizes policy enforcement by refreshing Guardian policies on running threads during config reload and account changes. MCP connection pooling reduces per-tool connection overhead, while hook-based tool gating with blocking failures extends the control plane for execution permissions.

**「What Changed」** MCP connections are shared by default with legacy server fallback support. \`PreToolUse\` hooks gain \`onFailure: block\` to halt execution on failure. Administrators can disable daemon updates via \`features.daemon\_updates = false\`. Config servers auto-discover OAuth endpoints when \`config\_server.oauth\` is omitted. WebSocket failures now report server rejection reasons including size limits.

**Tags**: `#mcp`, `#tools`, `#permissions`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [pydantic-ai v2.78.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0) ⭐️ 7.8/10

pydantic-ai v2.78.0 发布，引入 breaking change 调整 capability function 的 workspace 附件时机与 \`for\_run\` 执行顺序，改变 durable execution 行为。pax 中包装 workspace factory 并返回 sandbox 的插件（如 \`BubblewrappedWorkspace\(DynamicCapability\(...\)\)\`）现直接失败。同步扩展 pax \`input.\*\` 配置、将 agent-graph 等待路由至 \`BaseDurabilityCapability.durable\_sleep\` 以支持 AWS Lambda/Absurd/pgtask 持久化，并调整 \`CodeMode\` 在 DBOS 重放分歧时的失败策略。

github · dsfaccini · Dec 2, 16:07

**「设计要点」** Durable execution 引擎覆盖 Temporal、DBOS、AWS Lambda、Absurd 与 pgtask，通过 \`BaseDurabilityCapability.durable\_sleep\` 统一等待路由。Capability 系统的 workspace 生命周期与 \`for\_run\` 执行顺序耦合，影响重放历史与沙箱隔离边界。

**「改了什么」** Workspace 附件时机前移至 \`for\_run\` 之前，\`for\_run\` 现可读取已附件的 \`ctx.workspace\`；pax 包装 workspace factory 并返回 sandbox 的插件失败。\`CodeMode\` 在 DBOS/AWSLambda 重放分歧时失败而非返回检查点结果，\`max\_duration\_seconds\` 在所有 durable engine 下失效。\`WrapUpAtLimits\` 在达到 \`cost\_limit\` 或 \`timeout\` 前返回包装答案。\`CurrentTime\` 重命名为 \`AnnounceCurrentTime\`。Durable workflow 内拒绝 realtime 会话并抛 \`UserError\`。Pax 非字符串输出以 JSON 打印，输出工具标记 \`tool\_kind=&\#x27;output&\#x27;\`。Temporal 上 \`FallbackModel\` 在可重试错误时重试。

**Tags**: `#runtime`, `#sandbox`

---

<a id="item-harness-arch-3"></a>
### [OpenAI Agents a3 发布](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.3) ⭐️ 7.8/10

OpenAI 发布 openai/openai-agents-python v1.0.0-alpha.3。该版本将默认运行时切换为 Codex harness，根命名空间统一为 \`openai\_agents\`，移除 \`agents\` 别名与 provider 切换入口。新增工具结果反应、长对话压缩、跨 worker 检查点恢复能力。经典与实时工作流分别保留在 \`openai\_agents.classic\` 与 \`openai\_agents.realtime\` 子模块。当前为 GitHub 专属预发布，未上传 PyPI，支持 CPython 3.10 至 3.14，提供四平台 wheel 及 SHA256 校验。

github · markstuart-oai · Dec 2, 08:37

**「设计要点」** Agent 循环与 Codex CLI 同构，运行在 Python 进程内。Wheel 内置编译引擎，应用层负责提供工具、访问检查、审批逻辑与存储后端。

**「改了什么」** 根导入 \`from openai\_agents import Agent, Runner\` 默认启动 Codex 运行时，替代原有 provider 选择机制。与 alpha.2 不同，根命名空间统一为 \`openai\_agents\`，移除 \`agents\` 别名。新增工具结果反应、长对话压缩、跨 worker 检查点恢复三项核心运行时能力。经典与实时工作流迁移至独立子模块，旧版 \`agents\` 导入路径失效。

**Tags**: `#runtime`, `#tools`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [MolmoWeb 2 发布 开源视觉网页 Agent](https://huggingface.co/blog/allenai/molmoweb2) ⭐️ 8.8/10

2026 年 12 月 2 日，Hugging Face Blog 发布 MolmoWeb 2，一套基于 Qwen3.5、参数 4B 至 27B 的开源视觉网页 Agent，经两阶段监督微调（SFT）与强化学习（RL）训练，可直接处理长程浏览任务。团队同步放出完整模型权重、约 34,000 条轨迹的 MolmoWebMix 2 数据集、训练代码、评估框架及在线 Demo。27B 模型在 Odysseys 上完美完成率 46.0%，高于 Claude Opus 4.6 报告的 44.5%；Online-Mind2Web 成功率 75.3%，WebTailBench-Refusals 拒绝率 95.5%。异步 RL 使训练步速约为同步方案的三倍，judge 单次调用评估完整轨迹而非逐截图。

rss · Hugging Face Blog · Dec 2, 15:59

**「为什么重要」** 多数高性能网页 Agent 仍以 proprietary 形式存在，MolmoWeb 2 以开源方式公开完整训练配方、权重与安全训练数据，降低了研究社区复现与适配的门槛。其 RL 流程与拒绝行为的可验证评估，为网页 Agent 的行为对齐提供了可复现的基线。

**「可关注」** 可关注：异步 RL 框架将训练步速提升至同步方案的三倍，且 judge 单次调用评估完整浏览轨迹，减少了 LLM 调用次数与延迟。

**Tags**: `#coding-agent`, `#orchestration`, `#reinforcement-learning`, `#web-agent`

---

<a id="item-agent-engineer-2"></a>
### [FrontierCS 2 基准发布](http://bair.berkeley.edu/blog/2026/12/02/fcs2/) ⭐️ 8.8/10

2026年12月2日，BAIR发布FrontierCS 2基准测试，包含48个跨13个CS领域的开放R&amp;D任务，每个任务基于已发表论文的真实代码仓库，删除其中的核心贡献代码后交由agent还原。任务限制为单次5小时运行时长，agent仅可编辑被删除贡献对应的文件，沙箱无外网访问权限，需自行提交补丁，每次提交返回开发集分数及达标workload数量、不暴露参考代码分数；GPU类任务允许agent自行启动开发用GPU，评分在独立验证硬件上执行，最终提交将在隐藏测试集上评分，仅当补丁在所有指标和所有保留workload上均超越原作者代码时才算通过。相较于FrontierCS 1，其任务从抽象问题陈述改为真实仓库还原，评分基准从无已知最优改为原作者代码，新增开发集实时反馈，覆盖领域从7个扩展至13个，headline指标从平均分改为通过率、平均分与FCI。排行榜覆盖20个模型，每个模型搭配对应harness（如Claude Code、Codex CLI等）运行一次所有任务，该基准明确将harness纳入测量范围，同一模型搭配不同harness视为不同agent；Claude Opus 5.5以28/48的通过率（58%）领先，Gemini 4 Carbon、Gemini 4 Argon以26个通过任务紧随其后，Claude Sonnet 5.5、GPT-6 Astra分别通过24、22个任务，排名第8之后的模型通过任务数均不超过11，且基准三分之一的任务无任何模型通过。

rss · BAIR · Dec 2, 09:00

**「为什么重要」** 已发生的变化是FrontierCS 2填补了现有coding agent评测的空白：此前同类评测多基于问题陈述、单元测试或复现代码评分，未直接对标论文原作者的真实代码与私有workload，更贴近真实CS R&amp;D中“继承代码库、迭代组件、验证是否超越原结果”的日常工作场景。尚未证实的影响是其严格通过标准揭示的当前agent能力天花板，以及对后续评测体系、harness设计的参考价值仍需更多实践验证。

**「可关注」** 可关注：FrontierCS 2要求最终补丁在所有指标和所有隐藏workload上均超越原作者代码，单指标整体领先但存在单个阈值不满足仍判定失败，这对agent的跨指标泛化能力和评测harness的评分规则设计有直接参考。

**Tags**: `#eval`, `#coding-agent`, `#benchmark`, `#harness`

---

<a id="item-agent-engineer-3"></a>
### [EVA-Multilingual 多语言语音代理基准发布](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual) ⭐️ 7.8/10

Hugging Face与ServiceNow AI联合发布EVA-Bench的多语言扩展EVA-Multilingual，覆盖英语、法语、西班牙语、意大利语、德语、荷兰语、日语、韩语、印地语共9种语言，包含全部213个企业语音代理场景。该扩展针对字母-数字同音、语法性别/正式度一致、跨语言边界三类语言专属故障场景，本地化了场景数据并新增语言感知的LLM评判规则。评估对象包含6款语音代理系统，结果以0-100分的指标得分、与英语的差值、多语言通过率等形式呈现。

rss · Hugging Face Blog · Dec 2, 15:06

**「为什么重要」** 现有主流语音代理基准多为英语-only设计，无法暴露多语言场景下的专属故障模式，该扩展填补了企业级多语言语音代理评估的空白。目前仅公开了6款系统的评估结果，尚未覆盖更多主流语音代理产品。

**「可关注」** 可关注：EVA-Multilingual通过保持场景核心任务与业务策略不变、仅本地化用户侧内容，实现了多语言结果与英语基准的可比性，同时针对不同语言的发音、语法、语码转换特征定制了LLM评判规则。

**Tags**: `#eval`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [ty 1.0 发布 官方推荐生产使用](https://simonwillison.net/2026/Dec/1/ty/) ⭐️ 7.0/10

Astral 旗下 Python 类型检查器 ty 正式发布 1.0 版本，官方即日起推荐用于生产环境。OpenAI 已将 ty 作为内部默认类型检查器，覆盖数百万行关键 Python 代码，迁移后中位检查速度提升 24 倍，峰值内存占用降低 73%。新版本内置 Django 类型检查支持，需额外安装 django-types 包。

rss · Simon Willison · Dec 1, 21:53

**「为什么重要」** 这是 ty 首个稳定大版本，生产可用性已获 OpenAI 大规模内部场景验证，对 Python 工具链选型有直接参考价值。目前公开的性能数据仅来自 OpenAI 内部场景，其他规模项目的实际表现尚未有广泛验证。

**「可关注」** 可关注：Python 项目若当前使用其他类型检查工具，可对比 ty 在自身代码库上的性能表现，评估迁移成本。

**Tags**: `#toolchain`, `#python`, `#performance`

---

<a id="item-agent-engineer-5"></a>
### [Freehand 论文：Harness 去预设化](https://huggingface.co/papers/2612.02442) ⭐️ 7.0/10

2026-12-02 Hugging Face Daily Papers 收录 Freehand 论文，提出通用 agent harness。该设计以 shell、模型控制内存和使用表替代主流 harness 预设的任务、动作与记忆规则，在五个领域和三个前沿模型家族上表现、成本与速度均更优。论文未披露具体性能数字与领域名称。

rss · Hugging Face Daily Papers · Dec 2, 00:00

**「为什么重要」** 该设计直接挑战预设驱动范式，对构建 coding agent 与评估系统的工程师有参考价值。结果尚未在更广泛模型或工业场景中独立验证。

**「可关注」** 可关注：前沿模型下，预设规则可能从辅助变为约束，模型自主决策空间或成新变量。

**Tags**: `#harness`, `#eval`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-6"></a>
### [VideoRSI 程序级 4D 验证](https://huggingface.co/papers/2611.38151) ⭐️ 6.0/10

2026-12-02 的 HF daily paper 收录论文 VideoRSI，提出程序级 4D 状态验证方法，用于代码到视频生成的自改进代理。该方法针对 2D VLM judges 无法检测生成程序中不可见 4D 时空错误的缺陷：VideoRSI 执行程序并维护统一 4D 状态（对象与相机），在其上检查时空约束。源内容在 &\#x27;As a non-compens&\#x27; 处截断，细节不全。论文获 48 个赞，暂无社区评论。

rss · Hugging Face Daily Papers · Dec 2, 00:00

**「为什么重要」** 程序级 4D 状态验证的思路对自改进编码代理的评估与 harness 设计有参考价值，但论文聚焦代码到视频生成这一相对 niche 的领域，且内容不完整，其通用影响尚未证实。

**「可关注」** 可关注：自改进代理的评估若只 judging 最终输出，可能漏掉执行轨迹中的隐式状态错误；程序级验证提供了另一种检查维度。

**Tags**: `#eval`, `#coding-agent`, `#harness`

---

<a id="item-agent-engineer-7"></a>
### [CohereWorld 提升交互世界模型一致性](https://huggingface.co/papers/2612.02452) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-02 介绍 CohereWorld 研究论文。该框架采用强化学习后训练，通过 Cross-Action Branch Consistency Reward 与 Long-Horizon Loop Consistency Reward 两个互补奖励，解决交互式视频世界模型在视角变化和长期探索中的场景身份保持与几何一致性问题。前者对齐共享历史中噪声匹配动作分支的共同可见场景内容，后者在闭合相机轨迹的姿态匹配重访处评估场景恢复。两者均结合语义与几何反馈，并辅以动作遵循与视觉质量反馈。作为研究摘要，其直接生产适用性尚未证实。

rss · Hugging Face Daily Papers · Dec 2, 00:00

**「为什么重要」** 该工作提供了可操作的 dual-consistency reward 设计，对构建需要长期视觉稳定性的 embodied agent 与 coding agent 仿真环境有参考价值。

**「可关注」** 可关注：CohereWorld 的 cross-action 与 long-horizon 双奖励机制，或可迁移至 agent 仿真中的视觉一致性评估。

**Tags**: `#eval`, `#coding-agent`, `#orchestration`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Claude 上线 AWS AI Factories 本地部署方案](https://claude.com/resources/articles/run-claude-on-premises-via-AWS-AI-factories) ⭐️ 8.8/10

Claude 官方博客宣布与 AWS 合作推出 AWS AI Factories 本地部署服务，允许企业在自有数据中心运行 Claude 系列模型，推理全流程在本地完成以满足监管及数据主权要求。该服务由 AWS 负责部署与运营，客户仅需提供数据中心空间、电力与制冷，部署标准与 AWS 区域一致，通过 Amazon Bedrock 提供服务，输入输出均留在客户本地环境。目前该服务仅在获批地区可用，Claude Fable 模型的访问权限因地区而异，新模型会随 AWS 区域上线同步推送，同时提供公测中的 Anthropic 企业前沿安全保护，已有土耳其 Akbank、巴西 Forlex 等客户计划使用该服务满足本地合规要求。

rss · Claude Blog · Dec 2, 00:00

**「为什么重要」** 该服务填补了受监管行业、有严格数据驻留要求的企业本地运行前沿大模型的落地空白，此前企业自建对应 AI 基础设施需要专门技术积累、长期投入且运营复杂度高，现在可通过 AWS 运营的专属部署满足合规要求。

**「可关注」** 可关注：AWS AI Factories 部署模式下，客户仅需提供数据中心空间、电力与制冷，其余部署运营由 AWS 承担，且支持对接现有 AWS 服务、工具与数据管道。

**Tags**: `#model`, `#lab`, `#product`, `#industry`, `#policy`

---

<a id="item-ai-daily-2"></a>
### [Anthropic 发布 Claude AWS 托管与本地部署](https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws) ⭐️ 8.8/10

本周在 AWS re:Invent 上，Anthropic 发布两项 Claude 与 AWS 集成的新选项。Claude Managed Agents for Amazon Bedrock 进入公开预览，支持 AWS 托管的长时运行 agent 工作流（可达数小时），并兼容 IAM 与 CloudTrail 治理。Claude via AWS AI Factories 支持将 Claude 模型（Opus、Sonnet、Haiku，Fable 因地区而异）部署至客户自有数据中心，推理与数据默认留在本地。配套的 Enterprise Frontier Safeguards 目前处于公开测试阶段，但暂不覆盖 Claude Managed Agents 会话。

rss · Claude Blog · Dec 2, 00:00

**「为什么重要」** 这两项扩展让受监管行业客户能在满足数据驻留要求的前提下使用 Claude，同时将长时 agent 运维负担转移给 AWS。对需要运行跨系统复杂工作流的团队而言，Bedrock 上的托管代理减少了自建任务持久化与调度环境的需求。

**「可关注」** 可关注：Claude Managed Agents 暂未被 Enterprise Frontier Safeguards 覆盖，需自行补齐安全监控。

**Tags**: `#model`, `#lab`, `#industry`, `#product`

---

<a id="item-ai-daily-3"></a>
### [Ironwood TPU7x MoE 基准](https://developers.googleblog.com/benchmarking-moe-training-on-ironwood-part-2-pursuing-peak-performance/) ⭐️ 8.3/10

Google 开发者博客发布 Ironwood（TPU7x）上 DeepSeek-V3 671B MoE 预训练的第二部分基准结果，披露了 2048、4096、8192 芯片规模下的单芯片吞吐与有效模型 FLOPs 利用率（EMFU）数据。测试显示随着芯片规模扩大，单设备每步处理的序列数减少，TensorCore 常因 ICI 通信空闲，单芯片吞吐从 4997 tokens/sec/chip 降至 3689 tokens/sec/chip，EMFU 从 57% 降至 45%。为消除该瓶颈，Google 推出 batch-split 调度等优化方案，通过将 MoE 层的两个独立微批次交错执行隐藏通信开销，同时优化 MoE 激活缓冲区大小减少 HBM 浪费、消除无用 HBM 访问，还将数据移动与量化融合到分组矩阵乘法（GMM）和 attention 内核提升计算效率。

rss · Google Developers AI · Dec 2, 00:00

**「为什么重要」** 该基准公开了 8192 芯片规模下 MoE 训练的实际性能数据与可落地的通信隐藏优化方案，为大规模 MoE 模型在 TPU 上的预训练提供可核对的技术参考。

**「可关注」** 可关注：batch-split 调度通过拆分微批次交错执行隐藏 ICI 通信，配合 HBM 访问优化与内核融合，解决大规模 MoE 训练的 TensorCore 空闲问题。

**Tags**: `#model`, `#lab`, `#eval`, `#product`

---

<a id="item-ai-daily-4"></a>
### [Claude托管代理登陆Bedrock公测](https://claude.com/resources/articles/claude-managed-agents-for-amazon-bedrock) ⭐️ 7.8/10

Claude官方宣布Claude Managed Agents for Amazon Bedrock正式进入公开预览阶段，AWS客户可依托现有Bedrock管控体系构建、部署自主Claude代理。该服务无额外收费，仅收取Bedrock的Claude模型调用费及代理所用AWS资源的常规费用。代理的提示词、输出、记忆与会话历史均留存于AWS，工具及代码运行环境部署在用户自有AWS账号，支持静态加密、IAM策略、CloudTrail审计等Bedrock既有治理能力。早期客户测试中，有案例实现41%的模型成本下降，同时保持原有代理精度。

rss · Claude Blog · Dec 2, 00:00

**「为什么重要」** 这是Claude代理能力在AWS生态的核心落地，让AWS企业客户无需调整现有治理、合规体系即可部署自主Claude代理，满足数据驻留、推理地域等强监管要求。同时它补全了Claude在AWS上的部署选项矩阵，为不同数据管控需求的企业提供分层选择。

**「可关注」** 可关注：Bedrock上的Claude托管代理将工具运行在用户自有AWS账号的AgentCore Runtime沙箱，每会话分配独立容器，支持挂载S3文件、通过持有凭证的AgentCore Gateway访问MCP工具与内部系统；若需最新Claude功能，可选择Anthropic运营的Claude Platform on AWS版本。

**Tags**: `#model`, `#lab`, `#product`, `#industry`

---

<a id="item-ai-daily-5"></a>
### [OpenAI Dots 向全球 ChatGPT Plus 用户开放](https://openai.com/index/bringing-dots-to-more-people-in-chatgpt) ⭐️ 6.8/10

OpenAI 宣布其 ChatGPT 的 Dots 主动助手功能即日起面向全球 ChatGPT Plus 订阅用户开放。该功能可处理日常任务、跨应用协同工作，覆盖居家与办公两类场景。目前仅 ChatGPT Plus 订阅用户可使用该功能。

rss · OpenAI Blog · Dec 2, 00:00

**「为什么重要」** 这是 OpenAI 将主动式 AI 助手能力向全球付费用户普及的动作，进一步拓展了 ChatGPT 在跨场景任务处理中的覆盖范围。

**「可关注」** 可关注：Dots 功能的跨应用任务处理逻辑与用户权限边界设计。

**Tags**: `#product`, `#lab`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [椒图AI 新用户赠35张生图额度](https://www.appinn.com/jiaotuai-61258/) ⭐️ 7.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/jiaotuai-61258/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br /&gt;&lt;br /&gt;椒图AI生图平台推出新用户福利，新用户注册即可获得35张免费生图额度，每日签到额外赠送15张额度，使用MiniMax H3 Image模型生成图片仅需1积分/次，积分套餐长期有效无过期限制。

rss · 小众软件 · Dec 2, 10:04

**「为什么重要」** 该福利可满足轻度生图用户的免费使用需求，积分不过期规则降低了长期使用成本，国内访问无卡顿的特性适配本地用户使用习惯。

**「可关注」** 可关注：新用户注册及每日签到可领取免费生图额度，MiniMax H3 Image模型生成成本为1积分/次，积分长期有效无过期限制。

**Tags**: `#credits`, `#promo`, `#limited-free`, `#free-tier`

---

<a id="item-ai-deals-2"></a>
### [POK 多平台模拟器 PRO 终身限免](https://www.appinn.com/pok-emulator/) ⭐️ 7.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/pok-emulator/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br /&gt;&lt;br /&gt;POK 是支持 PS2、3DS、Wii 等 22 种游戏系统的 iPhone/iPad 模拟器，12 月 2 日核查时，国区、美区 App Store 的 Pok PRO Lifetime、Pok PRO Lifetime Offer 两项终身内购均显示为 0 元限免，可免费获取终身会员权益。领取方式为下载 POK 后进入设置页的「解锁 Pok PRO」，选择买断项，需在苹果购买确认弹窗确认金额为 0 再完成付款；游戏文件需用户自行导入，活动统一截止时间尚未确认。

rss · 小众软件 · Dec 2, 09:47

**「为什么重要」** 12 月 2 日核查时该限免仍处于有效状态，终身会员可解锁即时存档、金手指、外接手柄、自定义皮肤等全部 PRO 功能，若限免结束可能恢复原价收费。

**「可关注」** 可关注：仅终身买断内购项限免，月付订阅仍正常收费（国区 ¥15/月、美区 US$1.99/月），领取时务必核对购买确认弹窗的实际金额为 0 再确认。

**Tags**: `#limited-free`, `#promo`, `#app`

---

<a id="item-ai-deals-3"></a>
### [AWS Context GA 免费创建上下文图](https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation) ⭐️ 6.0/10

Amazon officially announced that AWS Context is now generally available, with free context graph creation offered. Specific benefit rules, quotas, eligibility conditions, and deadline have not been disclosed yet.

rss · HN Free API / Credits · Dec 2, 17:53

**「为什么重要」** As a developer-focused context management tool from AWS, its general availability and free graph creation feature can reduce the initial cost for developers building knowledge graphs.

**「可关注」** Keep an eye on: Follow AWS official announcements later to obtain the specific quotas and usage restrictions for free context graph creation.

**Tags**: `#free-tier`, `#api`, `#promo`

---