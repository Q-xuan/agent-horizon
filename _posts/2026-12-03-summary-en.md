---
layout: default
title: "Horizon Summary: 2026-12-03 (EN)"
date: 2026-12-03
lang: en
---

> From 218 items, 18 important content pieces were selected

---

**Agent Harness Architecture**
1. [OpenAI Agents SDK alpha.3 发布](#item-harness-arch-1) ⭐️ 8.8/10
2. [Codex rust-v0.173.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [pydantic-ai v2.78.0 发布](#item-harness-arch-3) ⭐️ 7.8/10

**AI Agent Engineer**
1. [FrontierCS 2 论文复现基准上线](#item-agent-engineer-1) ⭐️ 9.8/10
2. [MolmoWeb 2 开源视觉网页智能体发布](#item-agent-engineer-2) ⭐️ 8.8/10
3. [Freehand 让 Harness 自主决策](#item-agent-engineer-3) ⭐️ 8.0/10
4. [EVA-Bench 扩展多语言评测](#item-agent-engineer-4) ⭐️ 7.8/10
5. [Datasette 1.0a46 大文件CSV导入上线](#item-agent-engineer-5) ⭐️ 7.0/10
6. [ty 1.0 发布 推荐生产使用](#item-agent-engineer-6) ⭐️ 7.0/10
7. [EnvOpt 提出 agent 后训练环境优化](#item-agent-engineer-7) ⭐️ 7.0/10
8. [Sage-Med-Harness 医疗 Agent 框架提出](#item-agent-engineer-8) ⭐️ 7.0/10

**AI Daily**
1. [Claude 本地部署上线 AWS](#item-ai-daily-1) ⭐️ 8.8/10
2. [Claude 新增两项 AWS 集成能力](#item-ai-daily-2) ⭐️ 8.8/10
3. [Ironwood TPU7x DeepSeek-V3 基准发布](#item-ai-daily-3) ⭐️ 8.8/10
4. [Bedrock 公测 Claude 托管服务](#item-ai-daily-4) ⭐️ 7.8/10

**AI Deals**
1. [椒图AI 新用户35张生图福利](#item-ai-deals-1) ⭐️ 7.0/10
2. [POK 模拟器终身 PRO 限免](#item-ai-deals-2) ⭐️ 6.0/10
3. [AWS Context GA 免费图创建上线](#item-ai-deals-3) ⭐️ 6.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [OpenAI Agents SDK alpha.3 发布](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.3) ⭐️ 8.8/10

OpenAI released openai-agents-python v1.0.0-alpha.3, replacing the default runtime with the Codex harness that runs the Codex CLI agent loop inside the Python process. The release introduces tool result reaction, conversation compaction, and checkpoint resumption on another worker. It breaks the alpha.2 namespace by removing the \`agents\` alias and root provider switch, requiring \`openai\_agents\` imports. The prerelease ships four platform wheels for CPython 3.10–3.14 via GitHub only, each pinned with SHA-256 digests, and does not publish to PyPI.

github · markstuart-oai · Dec 2, 08:37

**「设计要点」** The Codex runtime executes the same agent loop as the Codex CLI within the user&\#x27;s Python process, while the application supplies tools, access checks, approvals, and storage. The state layer supports conversation compaction and cross-worker checkpoint resumption, and tool results can trigger reactive agent behavior.

**「改了什么」** Root imports now select Codex instead of the classic loop, and the namespace changed from \`agents\` to \`openai\_agents\` with no root alias or provider switch. Existing workflows must migrate to \`openai\_agents.classic\` or \`openai\_agents.realtime\`, while new Codex agents gain tool result reaction, conversation compaction, and checkpoint resumption.

**Tags**: `#runtime`, `#tools`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [Codex rust-v0.173.0 发布](https://github.com/openai/codex/releases/tag/rust-v0.173.0) ⭐️ 7.8/10

Codex 发布 rust-v0.173.0。默认共享 MCP 连接，兼容以 \`initialize\` 为首请求的旧版本地服务器。同步工具钩子支持 \`onFailure: block\`，\`PreToolUse\` 检查失败时阻断执行。管理员可通过 \`features.daemon\_updates = false\` 禁用守护进程更新。配置服务器省略 \`config\_server.oauth\` 时自动发现 OAuth 端点。

github · github-actions\[bot\] · Dec 2, 02:16

**「设计要点」** MCP 连接默认共享，减少重复握手。工具钩子执行流增加失败阻断分支。守护进程更新控制下沉至托管配置与 MDM 策略层。

**「改了什么」** MCP 连接默认共享并兼容旧版本地服务器。同步工具钩子支持 \`onFailure: block\` 阻断失败检查后的执行。管理员可配置禁用守护进程更新，配置服务器 OAuth 端点自动发现。

**「评论」** 无可用社区评论。

**Tags**: `#mcp`, `#tools`, `#permissions`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [pydantic-ai v2.78.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0) ⭐️ 7.8/10

pydantic-ai v2.78.0 正式发布，包含能力运行时工作区附着时机调整、pax 沙箱行为变更及持久化执行改进。\`for\_run\` 现在可读取能力函数提供的工作区，而非未附着占位符；pax 中包装工作区工厂的插件若返回沙箱，运行将直接失败。持久化引擎下，\`CodeMode\` 的 \`run\_code\` 内 DBOS 重放 diverged 时失败，\`max\_duration\_seconds\` 限制全面关闭；AWS Lambda、Absurd 和 pgtask 的等待操作改为挂起执行，已部署升级前正在等待背景响应的 Lambda 执行需先完成，否则重放时失败。\`FallbackModel\` 在 Temporal 上恢复对可重试错误的重试，\`CurrentTime\` 重命名为 \`AnnounceCurrentTime\` 并保留废弃别名。

github · dsfaccini · Dec 2, 16:07

**「设计要点」** 能力运行时将工作区附着提前至 \`for\_run\` 之前，改变持久化执行下的步骤顺序与历史记录追加时机。pax 沙箱拒绝包装工作区工厂的插件返回沙箱，强制工作区能力直接从能力函数返回或提前供给。

**「改了什么」** 工作区附着时机前移，\`for\_run\` 现在读取能力函数提供的工作区；pax 中包装工作区工厂的插件返回沙箱时运行失败。持久化引擎下 \`CodeMode\` 的 \`max\_duration\_seconds\` 限制全面关闭，DBOS 重放 diverged 时直接失败。\`FallbackModel\` 在 Temporal 上恢复对可重试错误的重试。\`CurrentTime\` 重命名为 \`AnnounceCurrentTime\`，输出工具部分标记 \`tool\_kind=&\#x27;output&\#x27;\`。

**Tags**: `#runtime`, `#sandbox`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [FrontierCS 2 论文复现基准上线](http://bair.berkeley.edu/blog/2026/12/02/fcs2/) ⭐️ 9.8/10

2026-12-02，Berkeley AI Research 发布 FrontierCS 2 论文复现基准。该基准包含 48 个跨 13 个 CS 领域的任务，每个任务删除已发表论文仓库中的核心贡献代码，要求 agent 在 5 小时内提交补丁，且最终版本必须在隐藏测试集上全面超越原作者代码。20 个模型参与评测，Claude Opus 5.5 以 58%（28/48）通过率领先，Gemini 4 Carbon/Argon 和 Claude Sonnet 5.5 分列二至四位。16 个任务无模型通过，且同一模型在不同 harness 下视为不同 agent。

rss · BAIR · Dec 2, 09:00

**「为什么重要」** 该基准将 coding agent 评测锚定到真实论文仓库与作者代码，而非单元测试或重新实现。其“全指标全测试集通过”的严格规则和开发集实时反馈，更接近研究员继承代码库做增量研究的实际工作流，为区分模型能力与 harness 设计提供了标准化场。

**「可关注」** 可关注：同一模型在不同 harness 下视为不同 agent，说明 harness 设计（工具调用、补丁策略、上下文管理）本身是评测变量，排名反映的是模型-harness 组合能力而非纯模型能力。

**Tags**: `#eval`, `#coding-agent`, `#harness`, `#benchmark`

---

<a id="item-agent-engineer-2"></a>
### [MolmoWeb 2 开源视觉网页智能体发布](https://huggingface.co/blog/allenai/molmoweb2) ⭐️ 8.8/10

2026 年 12 月 2 日，Allen AI 发布 MolmoWeb 2 开源视觉网页智能体系列（4B、27B），基于 Qwen3.5，采用两阶段监督微调加异步强化学习训练，训练步速约为同步方案的三倍。27B 模型在 Odysseys 上达到 46.0% 完美完成率（高于 Claude Opus 4.6 报告的 44.5%），在 Online-Mind2Web 上达 75.3%；4B 模型为 60.3%。仅 4K 条拒绝示例即让 27B 模型在 WebTailBench-Refusals 上的拒绝率从 61.9% 升至 95.5%，且 RL 后保持不变。项目公开权重、约 34,000 条轨迹数据、技术报告、训练代码、评估框架及演示。

rss · Hugging Face Blog · Dec 2, 15:59

**「为什么重要」** 当前多数高性能网页智能体仍闭源，MolmoWeb 2 提供了可复现的开源训练配方与完整工具链，降低了研究门槛。其在部分基准上接近或超越部分 proprietary 模型，且少量拒绝训练即可在 RL 后保持高安全拒绝率，为智能体安全对齐提供了可复现参考。

**「可关注」** 可关注：异步 RL 训练框架将网页智能体训练步速提升至同步方案的三倍，且单次 judge 调用评估完整浏览轨迹而非逐截图判断，这两项工程选择可能直接影响后续网页智能体训练基础设施的设计。

**Tags**: `#coding-agent`, `#eval`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [Freehand 让 Harness 自主决策](https://huggingface.co/papers/2612.02442) ⭐️ 8.0/10

2026-12-02，Hugging Face Daily Papers 介绍了论文《Freehand: The Bitter Lesson Comes to Agent Harnesses》。Freehand 是一种通用 agent harness，其设计仅向模型提供 shell、自有 memory 和 resource meter，由模型自主决定任务执行策略，替代主流 harness 中预设的 prompts、工具套件、超时时间和记忆压缩规则。论文在五个领域和三个 frontier model 家族上评估称，Freehand 在效果、成本和速度上优于现有 harness，但未披露具体数值、领域名称、模型家族及对比基线。该结果直接影响 agent harness 的架构设计与选型。

rss · Hugging Face Daily Papers · Dec 2, 00:00

**「为什么重要」** 该论文直接挑战当前 agent harness 普遍采用的预设规则范式，提出将执行控制权完全交给 frontier 模型。若结论可复现，可能推动 harness 设计从“规则固化”转向“模型自治”，进而影响 eval 与 memory 模块的实现方式。

**「可关注」** 可关注：当前主流 harness 对 prompts、工具、超时和记忆规则的预设可能在 frontier 模型上成为瓶颈，可评估“最小干预”式 harness 设计对自身场景的适用性。

**Tags**: `#harness`, `#eval`, `#memory`

---

<a id="item-agent-engineer-4"></a>
### [EVA-Bench 扩展多语言评测](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual) ⭐️ 7.8/10

Hugging Face 与 ServiceNow-AI 于 2026-12-02 发布 EVA-Multilingual，将 EVA-Bench 语音智能体基准扩展至 9 种语言（英语、法语、西班牙语、意大利语、德语、荷兰语、日语、韩语、印地语），覆盖全部 213 个企业场景。该扩展针对三类语言特定失败模式——实体识别、语法一致性与礼貌层级、跨语言边界——分别本地化了场景数据，并为 LLM 评判员增加了语言感知指导。评估包含 6 个语音系统（Grok Voice 3.0、Gemini 3.8 Live、Gemini 3.8 Live Extended Thinking Low、GPT Realtime 2.1、Cartesia Managed Agents 及 Ele...），指标沿用 EVA-A（准确率）与 EVA-X（对话体验），以英语基线作对比。原文结果表格未完整显示，具体分数与显著性差异待补充。

rss · Hugging Face Blog · Dec 2, 15:06

**「为什么重要」** 现有语音智能体基准多为英语单语，无法暴露字母-数字同音、性别一致性与语码转换等跨语言故障。EVA-Multilingual 提供了可对比的多语言评测框架，但原文未展示完整结果，其对工程实践的直接影响尚待观察。

**「可关注」** 多语言评测需同时本地化场景数据与评判标准，否则英语基线会掩盖字母-数字同音、性别一致性与语码转换等真实故障。

**Tags**: `#eval`, `#voice-agent`, `#multilingual`, `#benchmark`

---

<a id="item-agent-engineer-5"></a>
### [Datasette 1.0a46 大文件CSV导入上线](https://simonwillison.net/2026/Dec/1/large-csv-imports-in-datasette-datasette-advent-day-1/) ⭐️ 7.0/10

2026年12月1日，Datasette项目作者Simon Willison发布演示视频，介绍数小时前上线的Datasette 1.0a46新增的大文件CSV/TSV导入功能：该功能通过浏览器端流式解析上传文件、批量调用Datasette插入API实现，支持导入任意大小的CSV/TSV文件，演示中导入26000行iNaturalist观测数据仅耗时数秒；该版本同时新增表格列选择与重排的UI。

rss · Simon Willison · Dec 1, 23:59

**「为什么重要」** 该功能解决了Datasette此前大文件结构化数据导入的能力限制，为使用Datasette做数据探查的工程师提供了开箱即用的导入方案，目前影响面聚焦于Datasette工具链本身。

**「可关注」** 可关注：Datasette 1.0a46采用浏览器端流式解析+批量调用插入API的实现路径，无需修改后端核心逻辑即可支持超大CSV/TSV文件导入，具备轻量复用的参考价值。

**Tags**: `#harness`

---

<a id="item-agent-engineer-6"></a>
### [ty 1.0 发布 推荐生产使用](https://simonwillison.net/2026/Dec/1/ty/) ⭐️ 7.0/10

12 月 1 日，Astral 的 Python 类型检查器 \`ty\` 发布 1.0 版本，官方推荐用于生产环境。OpenAI 已将其作为默认类型检查器，覆盖数百万行关键 Python 代码，内部迁移后中位速度提升 24 倍，峰值内存降低 73%。\`ty\` 内置 Django 支持，需配合 \`django-types\` 包使用。

rss · Simon Willison · Dec 1, 21:53

**「为什么重要」** \`ty\` 达到 1.0 并获 OpenAI 大规模生产验证，Python 类型检查工具链新增成熟选项。性能数据来自 OpenAI 内部迁移，尚未见第三方独立复现。

**「可关注」** 可关注：在 Python 代码库规模较大时，\`ty\` 的 24 倍速度提升和 73% 内存下降可能改变类型检查的 CI 成本和本地体验。

**Tags**: `#harness`

---

<a id="item-agent-engineer-7"></a>
### [EnvOpt 提出 agent 后训练环境优化](https://huggingface.co/papers/2611.41901) ⭐️ 7.0/10

Hugging Face Daily Papers 于 2026-12-02 介绍 EnvOpt 框架。该框架针对工具使用 agent 的后训练场景，通过围绕可追溯训练目标组织环境进化，尝试解决递归自我改进（RSI）中观察行为、训练意图、可执行环境与学习结果之间连接频繁丢失的问题。当前材料为截断版本，未提供完整基准测试结果或实现细节，实际效果待验证。影响对象主要为 agent 训练 pipeline 工程师与工具使用 agent 开发者。

rss · Hugging Face Daily Papers · Dec 2, 00:00

**「为什么重要」** 该工作直接针对工具使用 agent 递归自我改进的核心瓶颈，提供了一种将环境演化与训练目标绑定的设计思路。但材料未给出量化基准对比或消融实验，框架的实际改进幅度与泛化能力尚未证实。

**「可关注」** 可关注：EnvOpt 将环境进化锚定在可追溯训练目标上，这种设计可能为工具使用 agent 的后训练数据生成提供更清晰的因果链路，便于定位环境实现与训练意图的偏差。

**Tags**: `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-8"></a>
### [Sage-Med-Harness 医疗 Agent 框架提出](https://huggingface.co/papers/2612.02356) ⭐️ 7.0/10

2026 年 12 月 2 日，Hugging Face Daily Papers 发布论文介绍 Sage-Med-Harness，一个面向生物医学研究与临床护理的开源医疗智能体框架，通过标准化超 10,000 个医疗组件生态与协同进化 Harness 编排器，自动化解决领域特定智能体手动配置 Harness 的痛点。该生态审计每个组件的可运行性与安全性，并在关系图中链接依赖、兼容性与替代方案，但源内容在解释编排器组装逻辑前截断。论文未提供性能基准或生产环境部署验证，框架在真实场景中的可靠性尚未证实。

rss · Hugging Face Daily Papers · Dec 2, 00:00

**「为什么重要」** 该框架为领域特定智能体的 Harness 自动编排提供了可参考的架构方案，直接关联 Harness 与编排工具链设计。不过其实际价值受限于缺少性能数据与生产验证，目前更偏向架构参考而非落地方案。

**「可关注」** 可关注：标准化组件生态加关系图查询的编排模式，可能降低医疗等领域特定 Agent 的手动 Harness 配置成本，但需等待完整论文确认安全审计与依赖解析的实际覆盖范围。

**Tags**: `#harness`, `#orchestration`, `#medical-agent`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Claude 本地部署上线 AWS](https://claude.com/resources/articles/run-claude-on-premises-via-AWS-AI-factories) ⭐️ 8.8/10

Anthropic 通过 AWS AI Factories 推出 Claude 本地部署方案，允许企业在自有数据中心运行 Claude 模型。AWS 负责在客户数据中心内建设并运营专用 AI 基础设施，推理过程完全在本地完成，输入输出均不出域。服务通过 Amazon Bedrock 提供，支持 Claude Opus、Sonnet、Haiku 模型，Fable 模型按地区开放，并附带公测中的企业级前沿安全防护。目前仅在批准的地理区域可用，需联系 Anthropic 账户团队开通。

rss · Claude Blog · Dec 2, 00:00

**「为什么重要」** 该方案让受监管和主权工作负载无需将数据传出本地即可使用前沿模型，解决了金融、法律、政府等行业的数据驻留合规痛点。客户由 AWS 负责基础设施运营，降低了自建 AI 集群的专业知识和成本门槛。

**「可关注」** 可关注：AWS AI Factories 采用客户提供场地、电力和冷却、AWS 负责建设运营的共建模式；推理通过 Amazon Bedrock 提供，可沿用现有 Bedrock 能力与 API。

**Tags**: `#model`, `#lab`, `#industry`, `#product`

---

<a id="item-ai-daily-2"></a>
### [Claude 新增两项 AWS 集成能力](https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws) ⭐️ 8.8/10

Anthropic 于 2026 年 12 月 2 日在 re:Invent 大会宣布两项 Claude 的 AWS 新集成能力：一是 Claude Managed Agents for Amazon Bedrock，目前处于公开预览阶段，支持运行数小时的长时间代理工作负载，由 AWS 负责运营服务并处理数据，可对接现有 AWS IAM、CloudTrail 等管控能力；二是 Claude via AWS AI Factories，首次将 Claude 模型部署至客户本地数据中心，由 AWS 部署并运营基础设施，支持 Claude Opus、Sonnet、Haiku 模型，部分地区可访问 Fable 模型，推理数据默认留存本地。此外面向符合条件的企业客户的 Enterprise Frontier Safeguards（EFS）进入公开测试阶段，提供 AI 滥用检测能力，支持零数据留存，目前暂不覆盖 Claude Managed Agents 的会话数据。

rss · Claude Blog · Dec 2, 00:00

**「为什么重要」** 两项新集成分别解决了长时间代理的运维成本、以及金融、医疗等受监管行业的数据驻留合规需求，配套的安全管控方案进一步补全了相关场景的应用条件，拓展了 Claude 在企业级 AWS 生态中的可用范围。

**「可关注」** 可关注：Claude Managed Agents 当前处于公开预览阶段，且 Enterprise Frontier Safeguards 暂不覆盖其会话数据。

**Tags**: `#model`, `#lab`, `#industry`, `#product`

---

<a id="item-ai-daily-3"></a>
### [Ironwood TPU7x DeepSeek-V3 基准发布](https://developers.googleblog.com/benchmarking-moe-training-on-ironwood-part-2-pursuing-peak-performance/) ⭐️ 8.8/10

Google Cloud 发布 Ironwood（TPU7x）上 DeepSeek-V3 671B 的 MoE 预训练基准，覆盖 2,048、4,096 和 8,192 芯片规模。实测吞吐分别为 4,997、4,790 和 3,689 tokens/sec/chip，有效模型 FLOPs 利用率（EMFU）从 57% 降至 45%。芯片规模扩大后，单设备 per-device batch size 缩小，TensorCore 在 ICI 通信期间空转，吞吐下降。文章提出 batch-split 调度将 token 通信隐藏在计算之下，并通过优化 HBM 访问与融合自定义 kernel 提升效率。

rss · Google Developers AI · Dec 2, 00:00

**「为什么重要」** 文章披露了 DeepSeek-V3 在第七代 TPU 上的可复现性能数据，并公开了 batch-split 调度这一解决大规模 MoE 训练通信瓶颈的工程实现，对预训练大型混合专家模型具有直接参考价值。

**「可关注」** 可关注：batch-split 调度将单条序列拆分为两个 microbatch 并交错执行，使 token dispatch 与 combine 的通信隐藏在 attention 与 expert 计算之下，在 8,192 芯片规模下消除 TensorCore 空转。

**Tags**: `#lab`, `#product`, `#industry`, `#model`

---

<a id="item-ai-daily-4"></a>
### [Bedrock 公测 Claude 托管服务](https://claude.com/resources/articles/claude-managed-agents-for-amazon-bedrock) ⭐️ 7.8/10

Claude Managed Agents for Amazon Bedrock 开启公测。AWS 客户可在 Bedrock 既有治理与基础设施上构建自主 Agent。提示词、输出、记忆及会话历史留存于 AWS，工具在客户账户的 AgentCore Runtime 沙箱运行，支持 IAM、CloudTrail 与静态加密。无额外服务费，仅按现有 Bedrock 模型定价及 AWS 资源用量计费。早期客户 Above Security 报告模型成本降低 41%，且支持需人工审批的异步工作流。

rss · Claude Blog · Dec 2, 00:00

**「为什么重要」** 企业客户无需自建编排层即可在 AWS 环境内运行 Claude 自主 Agent，数据驻留与合规控制沿用现有 Bedrock 策略，降低采用门槛。

**「可关注」** 可关注：Agent 工具在客户 AWS 账户的 AgentCore Runtime 沙箱中运行，每会话一个容器，通过 AgentCore Gateway 管理凭证并应用 IAM 角色。

**Tags**: `#model`, `#lab`, `#product`, `#industry`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [椒图AI 新用户35张生图福利](https://www.appinn.com/jiaotuai-61258/) ⭐️ 7.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/jiaotuai-61258/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br /&gt;&lt;br /&gt;椒图AI（官网 www.jiaotuai.cn）推出生图福利，新用户注册可领取35张免费生图额度，每日签到可再领15张额度，支持MiniMax H3 Image模型，该模型1积分即可生成1张图片，平台所有积分套餐长期有效、不过期。

rss · 小众软件 · Dec 2, 10:04

**「为什么重要」** 材料未提及该福利截止时间，轻度生图用户可零成本使用，且平台国内访问无卡顿，积分不过期特性适合低频使用场景。

**「可关注」** 可关注：新用户注册及每日签到领取的免费额度可用于MiniMax H3 Image模型生图，积分无过期限制，适合低频轻度生图需求。

**Tags**: `#credits`, `#free-tier`, `#promo`, `#limited-free`

---

<a id="item-ai-deals-2"></a>
### [POK 模拟器终身 PRO 限免](https://www.appinn.com/pok-emulator/) ⭐️ 6.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/pok-emulator/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br /&gt;&lt;br /&gt;POK 是支持 PS2、3DS、Wii 等 22 种游戏系统的 iPhone/iPad 游戏模拟器。12 月 2 日查看时，国区、美区 App Store 的 Pok PRO 终身内购均显示为 0 元可领取。领取方式为下载后进入设置选择「解锁 Pok PRO」-「买断」，在苹果购买确认弹窗显示金额为 0 时确认即可，需自行导入游戏文件，活动截止时间未公开，实际价格以购买确认弹窗为准。

rss · 小众软件 · Dec 2, 09:47

**「为什么重要」** 该限免活动未标注有效期，随时可能恢复收费。当前核实仍可 0 元领取终身 PRO，错过后续买断需付费。

**「可关注」** 可关注：领取时务必选择「买断」选项，确认弹窗显示金额为 0 再确认，月付选项仍正常收费，不要误选。

**Tags**: `#limited-free`, `#promo`

---

<a id="item-ai-deals-3"></a>
### [AWS Context GA 免费图创建上线](https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation) ⭐️ 6.0/10

AWS Context 现已普遍可用，官方提供免费图创建功能。材料未详述免费层具体配额、区域限制或有效期，也未给出截止时间。

rss · HN Free API / Credits · Dec 2, 17:53

**「为什么重要」** GA 状态意味着该服务可用于生产环境，免费图创建降低了开发者构建上下文图的成本。

**「可关注」** 可关注：免费图创建的具体使用配额、区域限制及超出后的计费策略尚未公布。

**Tags**: `#free-tier`, `#api`, `#aws`

---