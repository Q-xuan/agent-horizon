---
layout: default
title: "Horizon Summary: 2026-12-03 (ZH)"
date: 2026-12-03
lang: zh
---

> 从 218 条内容中筛选出 18 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">8条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">3条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [OpenAI Agents Python v1.0.0-alpha.3 发布](#item-harness-arch-1) ⭐️ 8.8/10
2. [Codex rust-v0.173.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [pydantic-ai v2.78.0 发布](#item-harness-arch-3) ⭐️ 7.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [FrontierCS 2 基准发布](#item-agent-engineer-1) ⭐️ 9.8/10
2. [MolmoWeb 2 开源发布](#item-agent-engineer-2) ⭐️ 8.8/10
3. [Freehand 论文：Bitter Lesson 进入 Agent Harness](#item-agent-engineer-3) ⭐️ 8.0/10
4. [EVA-Bench 多语言扩展 EVA-Multilingual 发布](#item-agent-engineer-4) ⭐️ 7.8/10
5. [Datasette 1.0a46 大 CSV 导入上线](#item-agent-engineer-5) ⭐️ 7.0/10
6. [ty 1.0 发布 推荐生产使用](#item-agent-engineer-6) ⭐️ 7.0/10
7. [EnvOpt 提出 Agent 后训练环境优化](#item-agent-engineer-7) ⭐️ 7.0/10
8. [Sage-Med-Harness 开源医疗 Agent 框架](#item-agent-engineer-8) ⭐️ 7.0/10

**[AI 日报](#sec-ai-daily)**
1. [Claude 本地部署服务上线 AWS AI Factories](#item-ai-daily-1) ⭐️ 8.8/10
2. [Anthropic 发布两项 Claude AWS 集成](#item-ai-daily-2) ⭐️ 8.8/10
3. [Ironwood 跑 DeepSeek-V3 预训练吞吐优化](#item-ai-daily-3) ⭐️ 8.8/10
4. [Claude Managed Agents for Amazon Bedrock 公测](#item-ai-daily-4) ⭐️ 7.8/10

**[AI 羊毛](#sec-ai-deals)**
1. [椒图 AI 生图免费额度福利](#item-ai-deals-1) ⭐️ 7.0/10
2. [POK 终身 PRO 限免 支持 22 种游戏系统](#item-ai-deals-2) ⭐️ 6.0/10
3. [AWS Context 正式上线 免费图谱创建](#item-ai-deals-3) ⭐️ 6.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [OpenAI Agents Python v1.0.0-alpha.3 发布](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.3) ⭐️ 8.8/10

OpenAI 发布 Python Agents SDK v1.0.0-alpha.3，核心变化是将默认运行时切换为 Codex harness，与 Codex CLI 使用相同的 agent loop。新版本支持工具结果反应、长对话压缩和检查点跨 worker 恢复。同时引入破坏性命名空间变更，根导入 \`from openai\_agents import Agent, Runner\` 直接运行 Codex，旧版 Python 工作流需改用 \`openai\_agents.classic\`。该预发布仅通过 GitHub 分发四个平台 wheel，支持 CPython 3.10 至 3.14，未发布至 PyPI。

github · markstuart-oai · 12月2日 08:37

**「设计要点」** 运行时采用 Codex harness，复用 Codex CLI 的 agent loop 并在 Python 进程内执行。应用层提供工具、访问检查、审批逻辑与存储后端；状态管理新增对话压缩与检查点恢复，支持跨 worker 续跑。

**「改了什么」** 相对 alpha.2，根命名空间变更为 \`openai\_agents\`，移除 \`agents\` 别名与 provider 切换。默认运行时从 Classic loop 切换为 Codex harness，新增工具结果反应、对话压缩和检查点恢复；旧版 Voice 适配器保留在 \`openai\_agents.classic\`，Realtime 独立为 \`openai\_agents.realtime\`。

**标签**: `#runtime`, `#tools`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [Codex rust-v0.173.0 发布](https://github.com/openai/codex/releases/tag/rust-v0.173.0) ⭐️ 7.8/10

openai/codex 发布 rust-v0.173.0。本次更新默认开启 MCP 连接共享，并兼容要求以 \`initialize\` 为首请求的旧版本地 MCP 服务器。同步工具钩子新增 \`onFailure: block\` 模式，\`PreToolUse\` 检查失败即可阻断工具执行。管理员现可通过 \`features.daemon\_updates = false\` 阻止守护进程自动更新，配置服务器也可自动发现 OAuth 端点。

github · github-actions\[bot\] · 12月2日 02:16

**「设计要点」** 本次更新未改变核心运行时架构，主要扩展 MCP 协议兼容层与工具权限控制路径。守护进程更新开关通过托管 \`requirements.toml\` 或 MDM 策略下推，体现企业部署场景的管控需求。

**「改了什么」** MCP 连接从按需建立改为默认共享，减少重复握手开销。工具钩子系统新增阻断式失败处理，允许预检查失败时直接终止工具调用链，并新增守护进程更新禁用开关支持企业批量管控客户端升级行为。

**标签**: `#mcp`, `#tools`, `#permissions`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [pydantic-ai v2.78.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.78.0) ⭐️ 7.8/10

pydantic-ai v2.78.0 正式发布，包含多项向后不兼容变更与功能增强。核心变更包括能力运行时工作区附加时机调整至 \`for\_run\` 之前、pax 沙箱对包装工作区工厂插件的失败处理、持久执行下等待操作的挂起重放机制，以及输出工具标记、FallbackModel 重试策略调整等。该版本要求 harness 工程师关注工作区供应顺序、DBOS/Lambda 重放行为及 \`CurrentTime\` 能力重命名等接口变化。

github · dsfaccini · 12月2日 16:07

**「设计要点」** 能力运行时将工作区附加时机前移至 \`for\_run\` 之前，改变能力执行顺序与持久执行下的历史记录追加行为。持久引擎（Temporal、DBOS、AWS Lambda、Absurd、pgtask）对 agent-graph 等待采用挂起重放而非进程内睡眠，并要求实时会话在持久工作流代码外打开；pax 沙箱拒绝包装工作区工厂的能力插件直接返回沙箱。

**「改了什么」** 工作区供应时机前移使 \`for\_run\` 可读 \`ctx.workspace\`，pax 包装工作区工厂的插件运行失败。持久引擎等待改为挂起重放，DBOS/Lambda 在 \`run\_code\` 重放偏离时失败；\`WrapUpAtLimits\` 改为返回包装答案，\`CurrentTime\` 重命名为 \`AnnounceCurrentTime\`，输出工具新增 \`tool\_kind=&\#x27;output&\#x27;\` 标记，Temporal 上 \`FallbackModel\` 恢复重试，\`CodeMode\` 的 \`max\_duration\_seconds\` 在所有持久引擎下关闭。

**标签**: `#runtime`, `#sandbox`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [FrontierCS 2 基准发布](http://bair.berkeley.edu/blog/2026/12/02/fcs2/) ⭐️ 9.8/10

2026 年 12 月 2 日，伯克利 AI 研究（BAIR）发布 FrontierCS 2 编码代理评估基准，包含 48 个跨 13 个 CS 领域的论文复现任务，已开源评估代码、论文及多模型排行榜，支持在 Hugging Face 运行。每个任务从已发表论文的公开仓库中删除核心贡献代码，要求代理在 5 小时时限内提交补丁，仅当最终补丁在所有指标及隐藏工作负载上均优于作者代码时才算通过。该基准覆盖 20 个模型，Claude Opus 5.5 以通过 28 个任务（58%）位列第一，Gemini 4 Carbon、Gemini 4 Argon、Claude Sonnet 5.5、GPT-6 Astra 分别通过 26、24、22 个任务，前八名之后模型通过数均不超过 11 个。对比 FrontierCS 1，本次基准采用真实代码仓库、支持任意时间提交补丁、每份补丁均返回开发集评分、最终仅对隐藏 held-out 套件评分，且三分之一任务无任何模型通过。

rss · BAIR · 12月2日 09:00

**「为什么重要」** 它首次将编码代理评估标准直接锚定到论文作者发布的真实代码及论文自有工作负载，而非问题陈述、单元测试或人工复现，更贴近真实 CS 研发中“继承代码库、修改组件、验证是否超越原结果”的日常工作场景，可能成为 coding agent 能力评估的新参考基准。

**「可关注」** 同一模型搭配不同 harness 会被视为不同评估代理，且通过率未反映单次运行成本差异，frontier 模型单次运行成本是低成本模型的数十到数百倍。

**标签**: `#eval`, `#coding-agent`, `#harness`, `#benchmark`

---

<a id="item-agent-engineer-2"></a>
### [MolmoWeb 2 开源发布](https://huggingface.co/blog/allenai/molmoweb2) ⭐️ 8.8/10

2026 年 12 月 2 日，AllenAI 通过 Hugging Face 博客发布开源视觉网页 Agent 家族 MolmoWeb 2，包含 4B 至 27B 三个规模版本，基于 Qwen3.5 经两阶段监督微调（SFT）结合异步强化学习（RL）训练，支持开箱即用的长 horizon 网页浏览任务。本次公开模型权重、34K 条浏览轨迹的训练数据集 MolmoWebMix 2、训练代码、评估工具链及在线 Demo，面向网页 Agent 开发者、coding agent 构建者及自动化评估工具开发者开放。公开基准测试显示，27B 版本在 Odysseys 基准的复杂任务完美完成率达 46.0%，高于 Claude Opus 4.6 的 44.5%，在 Online-Mind2Web 的任务成功率为 75.3%，有害请求拒绝率达 95.5%，实际落地效果暂无公开验证。

rss · Hugging Face Blog · 12月2日 15:59

**「为什么重要」** 本次发布首次公开了完整的长 horizon 视觉网页 Agent 强化学习训练 recipe 及全量开发资产，打破了此前高性能网页 Agent 多闭源的局面，为相关研究提供了可复现的基线。目前尚未有公开证据证明该方案可直接迁移至电商、政务等垂直网页场景，其异步 RL 训练的效率优势也未在其他 Agent 训练任务中得到验证。

**「可关注」** 异步 RL 训练与单次全轨迹 judge 评估的设计可降低长 horizon 网页 Agent 的训练成本；少量拒绝样本的监督训练即可显著提升 Agent 的安全拒绝能力，无需额外 RL reward 设计。

**标签**: `#coding-agent`, `#eval`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [Freehand 论文：Bitter Lesson 进入 Agent Harness](https://huggingface.co/papers/2612.02442) ⭐️ 8.0/10

2026 年 12 月 2 日，Hugging Face Daily Papers 收录论文《Freehand: The Bitter Lesson Comes to Agent Harnesses》，提出新型通用 agent harness Freehand。该设计放弃主流 harness 预设的固定 prompts、tool suites、timeouts 和 memory rules，改为给前沿模型提供 shell、自主 memory 和 resource meter，由模型自行决定所有执行决策。论文在五个领域、三个前沿模型家族上评估，显示 Freehand 在效果、成本和速度上优于现有 harness，但未披露具体领域、模型名称及量化对比基线。

rss · Hugging Face Daily Papers · 12月2日 00:00

**「为什么重要」** 主流 harness 的预设配置对前沿模型可能构成限制而非辅助。若 Freehand 的评估可复现，其设计哲学将直接影响 coding agent 和 harness 的架构选择，推动从规则预设转向模型自主决策。

**「可关注」** 可关注：当前 harness 中固定的 prompt、工具集、超时和记忆规则可能成为前沿模型的约束，可评估将执行控制权完全移交给模型的架构风险与收益。

**标签**: `#harness`, `#eval`, `#memory`

---

<a id="item-agent-engineer-4"></a>
### [EVA-Bench 多语言扩展 EVA-Multilingual 发布](https://huggingface.co/blog/ServiceNow-AI/eva-bench-goes-multilingual) ⭐️ 7.8/10

2026 年 12 月 2 日，Hugging Face 联合 ServiceNow-AI 发布 EVA-Bench 的多语言扩展 EVA-Multilingual，覆盖航空客户服务、医疗 HR、IT 服务管理三个企业领域的 213 个场景，支持英语、法语、西班牙语、意大利语、德语、荷兰语、日语、韩语、印地语共 9 种语言，针对字母-数字同音、语法性别一致、跨语言边界等英语-only 评估无法捕捉的多语言特定失败模式优化评估逻辑。该扩展保留原始场景的业务规则与任务逻辑，仅本地化面向用户的 caller 侧内容，确保多语言结果与英语基线可比；同时联合母语语言学家新增语言感知评判规则，调整语音保真度、忠实度、简洁度、对话流畅度等指标的评判标准。当前公开内容未披露 6 个被测语音代理系统的完整评估结果，该基准主要面向多语言语音代理、agent 评估方向的工程师。

rss · Hugging Face Blog · 12月2日 15:06

**「为什么重要」** 当前主流语音代理基准多为英语-only，无法覆盖多语言场景下的特定失败模式，该扩展填补了企业多语言语音代理标准化评估的空白。目前尚未公开完整评估结果，暂无法确认其对现有代理系统优化的直接指导价值。

**「可关注」** 可关注：多语言 agent 评估需同时保留跨语言可比的任务基准，并引入语言特定的评判规则，避免英语-only 指标的偏差。

**标签**: `#eval`, `#voice-agent`, `#multilingual`, `#benchmark`

---

<a id="item-agent-engineer-5"></a>
### [Datasette 1.0a46 大 CSV 导入上线](https://simonwillison.net/2026/Dec/1/large-csv-imports-in-datasette-datasette-advent-day-1/) ⭐️ 7.0/10

Datasette 项目作者 Simon Willison 于 2026-12-01 发布 Datasette 1.0a46，新增大文件 CSV/TSV 导入功能。该功能通过浏览器端流式解析上传文件，批量调用 Datasette 插入 API 实现导入，支持任意大小的 CSV/TSV 文件。演示中仅用数秒就完成了 26000 行 iNaturalist 观测数据的导入，同时上线了表格列选择与重排的新 UI。

rss · Simon Willison · 12月1日 23:59

**「为什么重要」** 该功能解决了 Datasette 此前大 CSV 导入的性能瓶颈，直接降低了使用 Datasette 做本地数据探索、Agent 数据接入的门槛。目前仅确认在 Datasette 1.0a46 中生效，对其他数据工具的影响尚未证实。

**「可关注」** 可关注：Datasette 大 CSV 导入采用浏览器端流式解析+批量插入 API 的实现路径，将大文件处理压力从服务端转移到客户端，避免了服务端内存溢出风险。

**标签**: `#harness`

---

<a id="item-agent-engineer-6"></a>
### [ty 1.0 发布 推荐生产使用](https://simonwillison.net/2026/Dec/1/ty/) ⭐️ 7.0/10

Astral 开发的 Python 类型检查器 ty 于 2026 年 12 月 1 日发布 1.0 版本，官方正式推荐用于生产环境。OpenAI 已将其作为默认类型检查器，覆盖数百万行关键 Python 代码，迁移后中位速度提升 24 倍，峰值内存占用降低 73%。ty 内置 Django 支持，需配合 django-types 包使用。

rss · Simon Willison · 12月1日 21:53

**「为什么重要」** ty 1.0 是首个被 OpenAI 大规模生产环境验证的稳定版本，其公开的性能数据为 Python 类型检查工具选型提供了可参考基准；其他团队迁移后的实际收益仍需结合自身代码库验证。

**「可关注」** 可关注：负责 Python 代码库类型检查流程的工程师可对比现有工具，评估 ty 的性能提升空间。

**标签**: `#harness`

---

<a id="item-agent-engineer-7"></a>
### [EnvOpt 提出 Agent 后训练环境优化](https://huggingface.co/papers/2611.41901) ⭐️ 7.0/10

Hugging Face Daily Papers 于 2026-12-02 介绍 EnvOpt，一个面向 tool-using agent 后训练的环境优化框架。该框架针对数据驱动递归自我改进（RSI）中 observed behavior、training intent、executable realization 与 learning outcomes 四者连接断裂的问题，通过 traceable training targets 组织环境演化。当前材料为截断摘要，未提供完整 benchmark 结果或实现细节。

rss · Hugging Face Daily Papers · 12月2日 00:00

**「为什么重要」** EnvOpt 直接针对 agent 训练 pipeline 中环境可执行性与学习目标对齐的瓶颈，对 coding agent 工程师有参考价值。但具体性能提升幅度和落地成本尚未证实。

**「可关注」** 可关注：tool-using agent 后训练中环境迭代与训练目标的可追溯性对齐机制。

**标签**: `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-8"></a>
### [Sage-Med-Harness 开源医疗 Agent 框架](https://huggingface.co/papers/2612.02356) ⭐️ 7.0/10

2026-12-02，Hugging Face Daily Papers 介绍 Sage-Med-Harness 开源医疗智能体框架论文。该框架标准化超万个医疗组件，经可运行性与安全性审计后，将依赖、兼容性及替代方案存入关系图；协同进化 Harness composer 按任务查询该图自动组装医疗 Agent，替代领域特定智能体手动配置 Harness 的工作流。论文对 Harness 与编排工具链设计有直接参考价值，但未提供性能基准、生产环境部署验证，且领域适配性有限。

rss · Hugging Face Daily Papers · 12月2日 00:00

**「为什么重要」** 它为领域特定智能体的 Harness 配置自动化提供了可参考的架构方案，直接关联 Harness 工程师关心的编排与组件管理问题。但性能与生产验证缺失，实际落地效果尚未证实。

**「可关注」** 医疗场景下通过标准化组件生态加关系图管理依赖与兼容性，再让编排器按任务自动组装 Agent 的架构思路。

**标签**: `#harness`, `#orchestration`, `#medical-agent`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Claude 本地部署服务上线 AWS AI Factories](https://claude.com/resources/articles/run-claude-on-premises-via-AWS-AI-factories) ⭐️ 8.8/10

Anthropic 联合 AWS 推出 Claude via AWS AI Factories，允许企业在自有数据中心运行 Claude 系列模型，由 AWS 搭建并运营专属基础设施，推理服务通过 Amazon Bedrock 提供，输入输出全程留在本地。当前支持 Claude Opus、Claude Sonnet、Claude Haiku 模型，Claude Fable 模型按地区开放，新模型将随 AWS 区域同步上线。该服务仅面向已批准的地理区域开放，需联系 Anthropic 账户团队申请开通，面向受监管、有数据主权要求的 workloads，AWS 与客户共同约定操作员国籍和安全 clearance。

rss · Claude Blog · 12月2日 00:00

**「为什么重要」** 该方案填补了受监管、有数据主权要求的企业本地部署大模型的基础设施缺口，无需自行投入数年时间搭建和运维专属 AI 算力集群，即可满足数据驻留合规要求。

**「可关注」** 可关注：Claude via AWS AI Factories 推理全流程运行在客户本地数据中心，配套 Anthropic 公测中的 Enterprise Frontier Safeguards 安全能力，已接入的 AWS 服务、工具和数据管道可直接复用。

**标签**: `#model`, `#lab`, `#industry`, `#product`

---

<a id="item-ai-daily-2"></a>
### [Anthropic 发布两项 Claude AWS 集成](https://claude.com/resources/articles/new-ways-to-build-with-claude-on-aws) ⭐️ 8.8/10

Anthropic 在 re:Invent 2026 上发布两项 Claude 与 AWS 的新集成能力。第一项为 Claude Managed Agents for Amazon Bedrock，现已进入公开预览，支持运行数小时的长时间代理工作流，由 AWS 负责运维与数据处理，支持 IAM 权限管控与 CloudTrail 日志记录，适合跨多系统的长时复杂任务。第二项为 Claude via AWS AI Factories，首次将 Claude 模型部署至客户本地数据中心，支持 Claude Opus、Sonnet、Haiku 模型，Claude Fable 的可用性因地区而异，由 AWS 部署运维，推理与数据默认留存本地。此外面向 regulated 行业的 Enterprise Frontier Safeguards（EFS）进入公开公测，可兼容零数据留存（ZDR），目前暂不覆盖 Claude Managed Agents 会话。

rss · Claude Blog · 12月2日 00:00

**「为什么重要」** 这两项集成分别填补了 Claude 在长时间代理托管、本地合规部署场景的空白，配合面向 regulated 行业的 EFS 公测，为金融、制造等领域的 AWS 企业客户提供了更灵活的部署与合规选择。

**「可关注」** 可关注：Claude Managed Agents 公开预览支持跨多系统的长时复杂代理任务，Enterprise Frontier Safeguards 暂不覆盖其会话。

**标签**: `#model`, `#lab`, `#industry`, `#product`

---

<a id="item-ai-daily-3"></a>
### [Ironwood 跑 DeepSeek-V3 预训练吞吐优化](https://developers.googleblog.com/benchmarking-moe-training-on-ironwood-part-2-pursuing-peak-performance/) ⭐️ 8.8/10

Google Cloud 发布技术文章（系列 Part 2），公开第七代 TPU Ironwood（TPU7x）上 DeepSeek-V3 671B MoE 预训练的基准测试结果，覆盖 2048、4096、8192 芯片规模。对应规模下单芯片吞吐分别为 4997、4790、3689 tokens/sec/chip，有效模型 FLOPs 利用率（EMFU）为 57%、55%、45%。随着芯片规模扩大，单芯片处理的序列数减少，TensorCore 在 ICI 通信期间常处于空闲状态，导致吞吐下降。文章提出 batch-split 调度、MoE 激活缓存优化、内核融合等方案解决该问题。

rss · Google Developers AI · 12月2日 00:00

**「为什么重要」** 该帖为 Google Cloud 官方公开的 TPU7x 大规模 MoE 预训练实测数据，提出的 batch-split 调度可解决大模型扩展时的通信 stall 问题，对训练框架优化工程师有直接参考价值。

**「可关注」** 可关注：batch-split 调度通过拆分微 batch 交错执行，可隐藏 MoE 大模型训练的 token/weight 通信开销，提升大规模 TPU 集群的 TensorCore 利用率。

**标签**: `#lab`, `#product`, `#industry`, `#model`

---

<a id="item-ai-daily-4"></a>
### [Claude Managed Agents for Amazon Bedrock 公测](https://claude.com/resources/articles/claude-managed-agents-for-amazon-bedrock) ⭐️ 7.8/10

Claude Managed Agents for Amazon Bedrock 现已开启公开预览，AWS Bedrock 客户可基于该服务构建长周期自主 Agent，基础设施与数据处理由 AWS 托管。服务继承 Bedrock 现有治理能力，支持 IAM 策略、静态加密、CloudTrail 审计，Agent 工具运行在客户自有 AWS 账户的 AgentCore Runtime 沙箱中。使用无额外费用，仅需支付 Bedrock 的 Claude 模型调用费及所用 AWS 资源的常规费用，早期访问客户 Above Security 反馈迁移后模型成本降低 41% 且精度保持一致。

rss · Claude Blog · 12月2日 00:00

**「为什么重要」** 该服务让需要将数据与推理保留在 AWS 生态内的企业，无需自建 Agent 编排层即可快速落地 Claude 驱动的长周期自主 Agent，同时满足现有安全合规要求。

**「可关注」** 可关注：Bedrock 客户可直接复用现有 IAM、VPC、S3 等 AWS 资源构建 Agent，无需额外适配基础设施。

**标签**: `#model`, `#lab`, `#product`, `#industry`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [椒图 AI 生图免费额度福利](https://www.appinn.com/jiaotuai-61258/) ⭐️ 7.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/jiaotuai-61258/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br /&gt;&lt;br /&gt;椒图 AI（官网 www.jiaotuai.cn）推出生图福利，新用户注册即送数十张免费生图额度，每日签到可再领 15 张额度，支持切换 MiniMax H3 Image 模型，1 积分生成 1 张生图，所有积分长期有效不过期。

rss · 小众软件 · 12月2日 10:04

**「为什么重要」** 该福利覆盖最新 MiniMax H3 Image 生图模型，生成速度快、指令遵循能力强，国内访问无卡顿，内置扩图、高清放大、反推提示词等修图功能，轻度使用可零成本完成生图全流程。

**「可关注」** 领取的积分无过期时间，支持切换 MiniMax H3 Image 模型生成生图，也可使用内置画布功能完成扩图、抠图、局部修改等后续处理。

**标签**: `#credits`, `#free-tier`, `#promo`, `#limited-free`

---

<a id="item-ai-deals-2"></a>
### [POK 终身 PRO 限免 支持 22 种游戏系统](https://www.appinn.com/pok-emulator/) ⭐️ 6.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/pok-emulator/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。POK 是一款支持 PS2、3DS、Wii 等 22 种游戏系统的 iPhone、iPad 游戏模拟器，12 月 2 日查看时，国区、美区 App Store 的 Pok PRO 终身买断内购均显示为 0 元，可免费领取，需自行导入游戏文件，月付内购仍正常收费（国区 ¥15.00、美区 US$1.99）；当前版本 2.0.5 已支持初代 Xbox 和 Java 手机游戏（J2ME），App Store 商品页共列出 25 项支持的系统。

rss · 小众软件 · 12月2日 09:47

**「为什么重要」** 当前该限免活动未明确标注截止时间，12 月 2 日核对的页面显示终身买断仍为 0 元，今日领取可锁定零元买断权益，避免后续恢复收费。

**「可关注」** 可关注：领取时需在苹果购买确认弹窗确认金额为 0 再完成付款，游戏文件需自行导入，该模拟器支持即时存档、金手指、外接手柄，也可使用 Delta 和悟饭游戏厅的皮肤。

**标签**: `#limited-free`, `#promo`

---

<a id="item-ai-deals-3"></a>
### [AWS Context 正式上线 免费图谱创建](https://www.aboutamazon.com/news/aws/aws-context-launches-free-context-graph-creation) ⭐️ 6.0/10

亚马逊官方宣布 AWS Context 服务正式上线，提供免费图谱创建功能。当前公开材料未披露具体免费额度、区域限制、有效期及领取条件。

rss · HN Free API / Credits · 12月2日 17:53

**「为什么重要」** 面向开发者的上下文关联工具正式可用，免费创建功能降低了初期试用门槛，适合有知识图谱构建需求的团队关注。

**「可关注」** 可关注：当前公开信息未明确免费图谱的调用限额、区域覆盖及长期免费规则，建议等待官方补充细则后再评估大规模接入可行性。

**标签**: `#free-tier`, `#api`, `#aws`

---