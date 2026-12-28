---
layout: default
title: "Horizon Summary: 2026-12-29 (EN)"
date: 2026-12-29
lang: en
---

{% raw %}
> From 154 items, 10 important content pieces were selected

---

**Agent Harness Architecture**
1. [pydantic-ai v2.85.0 released](#item-harness-arch-1) ⭐️ 7.3/10
2. [FastMCP v4.2.12 修复 OAuth token 绑定](#item-harness-arch-2) ⭐️ 5.5/10
3. [microsoft/agent-lightning 登上 GitHub Trending](#item-harness-arch-3) ⭐️ 5.5/10
4. [anthropics/claude-code-action 登上 GitHub Trending](#item-harness-arch-4) ⭐️ 5.0/10

**AI Agent Engineer**
1. [SteerGen 提出 WO-TDL 策略语言](#item-agent-engineer-1) ⭐️ 6.0/10
2. [Talk2Switch 评测非重置任务切换](#item-agent-engineer-2) ⭐️ 5.5/10
3. [Obs2Act: Separating Task Memory from Validated Perception Tools](#item-agent-engineer-3) ⭐️ 5.5/10
4. [Basil 1B: 1B block diffusion LM, ~1,500 H200 GPU-hours](#item-agent-engineer-4) ⭐️ 5.5/10

**AI Daily**
1. [Google restricts Gemini math on cryptanalysis](#item-ai-daily-1) ⭐️ 5.0/10
2. [CoCoder 用依赖图给多 Agent 分工](#item-ai-daily-2) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [pydantic-ai v2.85.0 released](https://github.com/pydantic/pydantic-ai/releases/tag/v2.85.0) ⭐️ 7.3/10

pydantic-ai v2.85.0 is out, covering runtime, harness, and Pax changes. The release adds \`DurableTraits.deferred\_replay\_patches\` for capabilities loaded on demand, \`RunContext.run\_error\` so \`on\_deactivate\` can see how a run ended, and keeps \`DynamicWorkflow\` / \`RepoContext\` run-scoped parts across compaction with \`lifetime=&\#x27;run&\#x27;\`. \`SubAgents\` loaded mid-run with \`defer\_loading=True\` now support task control, and \`MCP\(include\_skills=True\)\` offers MCP server skills as deferred capabilities. Fixes apply the parent run&\#x27;s usage limits to a \`SubAgent\` with its own \`usage\_limits\`, deliver steering an interrupted Pax turn never read, and count inline-approved deferred tool calls toward \`tool\_calls\_limit\`.

github · dsfaccini · Dec 28, 17:07

**「Design notes」** \`SubAgents\` per-run state moves onto \`CapabilityState\`; \`for\_run\` reading or changing \`CapabilityState\` now warns, and becomes an error in the next major version. \`StatePart.frame\_overhead\(\)\` and \`DataCapabilityPart.frame\_overhead\(\)\` let the \`Memory\` snapshot and data frame be budgeted, while \`get\_state\` reports \`MemoryState\` and stale files from \`ReportStaleFiles\` on \`StatePart\`. \`ConversationSearch\` gains \`LogfireHistorySource\` to search an agent&\#x27;s past runs in Logfire traces, and skips copying searchable events into memory when it already covers the whole history.

**「What changed」** New against the previous release: deferred replay patches for on-demand capabilities, run-scoped state that survives compaction, and task control for deferred \`SubAgents\`. MCP server skills become deferrable, and Pax&\#x27;s \`compaction\` plugin can opt into \`InContextCompaction\` with \`in\_context\`.

**Tags**: `#runtime`, `#subagents`, `#mcp`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [FastMCP v4.2.12 修复 OAuth token 绑定](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.12) ⭐️ 5.5/10

FastMCP 发布 v4.2.12，客户端把每个 OAuth refresh token 与签发它的 token endpoint 一起保存，并且只向该 endpoint 回发。4.2.10 及更早版本保存的登录记录可能缺少来源信息，升级后会要求重新登录；如果传入 \`client\_id\`，则要设置 \`issuer=\` 指向授权服务器，才能跳过重新登录。同一个版本把「参数只由 FastAPI \`Depends\(function\)\` 提供」的组件改为在注册时直接失败，这是破坏性变更。版本新增 \`JWTVerifier\(algorithms=\[...\]\)\` 多算法支持和 \`AWSCognitoMCPProvider\`；HTTP 服务器收到 SIGTERM 或 Ctrl+C 后，会等 lifespan 清理结束再退出。

github · github-actions\[bot\] · Dec 28, 22:05

**「设计要点」** 权限设计上收紧两处：refresh token 与签发 endpoint 绑定，防止被投递到其他 endpoint；FastAPI 依赖不再让客户端填充，组件在注册阶段就失败，\`FileSystemProvider\` 会整份丢弃该工具文件并记一条 warning。HTTP 停机路径改为先完成 lifespan 清理再结束进程，慢清理需落在平台停止超时内。

**「改了什么」** 相比上一版，本次变化包括：已保存的登录只向签发它的 endpoint 回发 refresh token；4.2.11 保存的 token 仍需删除后重登，因为升级只能保护新登录。\`Depends\` 参数不再被当作普通参数交给客户端填写，需改用 \`fastmcp.dependencies\` 的 \`Depends\` 或删掉该参数。空过滤器不再匹配任何组件：\`disable\(tags=set\(\), components=\{&quot;tool&quot;\}\)\` 原先隐藏全部工具，现在不隐藏任何组件。客户端未声明支持时，服务器改回 \`-32021\` 错误并列出缺失能力，不再发起输入请求。OpenAPI 输出 schema 保留 tagged union 变体的必填字段，可用 \`validate\_output=False\` 关掉。TypeScript 改动单独在 \`@prefecthq/fastmcp-ts\` 发布。

**Tags**: `#mcp`, `#permissions`, `#tools`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [microsoft/agent-lightning 登上 GitHub Trending](https://github.com/microsoft/agent-lightning) ⭐️ 5.5/10

GitHub Trending 收录 microsoft/agent-lightning，一个约 3,500 行的轻量 agentic RL 框架，主打用真实 harness 训练 agent。项目在 v1.0 完成彻底重构，v1.0 之前的旧版本保留在单独分支。README 的 News 写到 2026 年 11 月发布 math reasoning 的 Score Centering 示例，含 GRPO 与 score centering preset、INT8 推理和 INT4 attention（原文在此处截断）。采用 MIT License，随附文档与技术报告链接。公开材料只有 README 简介，没有 release note、代码路径或架构细节。

rss · GitHub Trending Daily · Dec 28, 23:00

**Tags**: `#eval`, `#tools`, `#runtime`

---

<a id="item-harness-arch-4"></a>
### [anthropics/claude-code-action 登上 GitHub Trending](https://github.com/anthropics/claude-code-action) ⭐️ 5.0/10

The official \`anthropics/claude-code-action\` repository appeared on GitHub Trending on 2026-12-28. The README describes a general-purpose Claude Code GitHub Action for pull requests and issues that can answer questions and implement code changes. The action decides when to activate from workflow context: \`@claude\` mentions, issue assignments, or automation tasks with explicit prompts. There are no release notes, version numbers, PRs, or implementation details in this item, so it is a routine listing for a known integration tool.

rss · GitHub Trending Daily · Dec 28, 23:00

**「Design points」** Activation depends on the workflow context, not on a fixed trigger. Authentication supports the Anthropic direct API \(API key or workload identity federation\), Amazon Bedrock, Google Vertex AI, and Microsoft Foundry as listed in the README.

**Tags**: `#tools`, `#permissions`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [SteerGen 提出 WO-TDL 策略语言](https://huggingface.co/papers/2612.39241) ⭐️ 6.0/10

SteerGen 提出 WO-TDL（write-once temporal data logic），一种声明式策略语言，用来描述多工具调用任务中动作的先后顺序以及各动作数据值之间的关系。与只把提议动作标记为错误的护栏不同，它向模型返回可执行的纠正性反馈；论文的出发点是现有护栏看不出动作的后续后果，且拒绝后几乎不给指引，模型容易放弃任务或重复出错。目前可见的只是 Hugging Face Daily Papers 列表里一段被截断的摘要（15 个赞），没有仓库、基准数字或对比实验，影响与可复现性尚无法判断。

rss · Hugging Face Daily Papers · Dec 28, 00:00

**「为什么重要」** 做 harness 和护栏的人面对的是同一个接口问题：拒绝一个工具调用之后，回给模型什么。SteerGen 把顺序约束和数据值关系写进策略语言，方向对上了多步任务里护栏最常见的失效点，但现在只是主张，收益还无从核实。

**「可关注」** 可关注：顺序和数据值约束是拒绝消息本身传不出去的那部分信息，值得看论文全本是否给出纠正性反馈相对纯拒绝的量化对比，以及 WO-TDL 写在护栏侧的成本。

**Tags**: `#permissions`, `#orchestration`, `#harness`

---

<a id="item-agent-engineer-2"></a>
### [Talk2Switch 评测非重置任务切换](https://huggingface.co/papers/2612.37610) ⭐️ 5.5/10

Hugging Face Daily Papers 收录论文《Speak, Plan, Switch》，介绍 Talk2Switch：一个面向 VLA（视觉-语言-动作模型）的数据集与交互评测环境，含 LIBERO-Goal-Switch（不重置环境就切换任务）与 Audio-Switch（口头修改意图）两部分。论文定义两个指标：Instruction Success Rate 检查修改后的目标是否达成、且满足全部指定的执行约束；Interaction Success Rate 检查任务管理类动作或对口头请求的回答是否正确。方法部分提出 SHINE（Scene-memory Har…），摘要在此处被截断。页面显示 30 个点赞；目前只有摘要，未见代码、仓库或基线数值，论文日期为 2026-12-28。

rss · Hugging Face Daily Papers · Dec 28, 00:00

**「为什么重要」** 评测思路与 coding agent harness 相通：在环境中保留先前动作产生的状态，让用户中途改目标，再把「达成目标」和「满足约束」分开评分，并单独统计交互动作。目前这套做法只在机器人 VLA 场景得到验证，是否适用于其他场景尚未得到证实。

**「可关注」** 可关注：Talk2Switch 把任务管理动作单列为 Inter. SR，与衡量目标的 Instr. SR 分开计分；这种拆分可用于会长会话中改写任务、中途切换需求的 agent 评测设计。但该判断超出摘要所报内容，实现细节仍待核实。

**Tags**: `#eval`, `#harness`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [Obs2Act: Separating Task Memory from Validated Perception Tools](https://huggingface.co/papers/2612.40783) ⭐️ 5.5/10

A paper posted to Hugging Face Daily Papers \(11 upvotes\) introduces Obs2Act, a co-evolution framework for embodied manipulation agents. Its claim is a functional split of execution experience: task strategies go into a text memory, while perception is handled by validated, self-checking executable tools, and a shared Blackboard records structured execution feedback during a run. The stated motivation is that existing agentic methods condense past trajectories into text while holding sensing and control primitives fixed, leaving agents unable to compute 3D geometry or contact criteria across vision, tactile, and force feedback; raw multi-turn visual logs also inflate context and obscure whether a failure came from upstream planning or local perception. The supplied content is a truncated abstract: no results, benchmarks, code link, or artifact are given, so the claimed gains are unverified.

rss · Hugging Face Daily Papers · Dec 28, 00:00

**「为什么重要」** The split between a text strategy memory and executable, self-checking perception tools bears directly on how tool synthesis and agent memory are designed. The domain is embodied manipulation rather than coding agents or harnesses, so any transfer to a reader&\#x27;s own toolchain is plausible but not demonstrated, and the abstract supplies no evaluation to settle it.

**「可关注」** 可关注：What the validation criterion for admitting a perception tool actually is. The abstract says tools are validated and self-checking but gives no detail, and that admission check decides whether the memory-and-tool separation is reproducible outside embodied manipulation.

**Tags**: `#memory`, `#orchestration`, `#tool-use`

---

<a id="item-agent-engineer-4"></a>
### [Basil 1B: 1B block diffusion LM, ~1,500 H200 GPU-hours](https://huggingface.co/papers/2612.37545) ⭐️ 5.5/10

Basil 1B is a one-billion-parameter block diffusion language model trained from scratch to reason about math, code, and science. Pretraining and fine-tuning used about 89B tokens and ~1,500 H200 GPU-hours on a single node, and the authors put the whole pipeline, RL included, at roughly 2×10^21 FLOPs, far below their estimate for the models they compare against. The architecture uses uniform-state diffusion inside 32-token blocks, a diffusion transformer with looped middle layers, self-conditioning between denoising passes, and RL post-training over three domain experts merged with each update rescaled so the sum does not break the model. The supplied abstract cuts off mid-sentence on the four-benchmark comparison, so no benchmark numbers are available.

rss · Hugging Face Daily Papers · Dec 28, 00:00

**「为什么重要」** The claimed cost — 1,500 H200 GPU-hours on one node for a 1B reasoning model — is the figure worth checking, but the comparison sentence is truncated, so the margin over the diffusion baselines remains unverified.

**「可关注」** Watch: the expert-merge rescaling, which rescales each merged update before summing, as a low-cost way to combine domain experts; the efficiency claim itself needs the missing benchmark numbers.

**Tags**: `#diffusion-lm`, `#training-efficiency`, `#reasoning`, `#post-training`, `#eval`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Google restricts Gemini math on cryptanalysis](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973729&amp;idx=3&amp;sn=e18afe028491f0b8fc977a147a8b9b86) ⭐️ 5.0/10

QbitAI \(量子位\) reports that Google DeepMind imposed new safety limits on two models it names Gemini 4 Carbon and Neon, targeting cryptanalysis. The article lists three red lines: breaking widely used cryptographic schemes, weakening the computational-hardness assumptions cryptography relies on, and narrowing gaps between complexity classes in ways that affect cryptographic security. The piece also says Anthropic, OpenAI and Google have each restricted some math research capability within about a month. It cites no official announcement link and gives no clause text or scope of enforcement, so the details are a secondhand account only.

rss · 量子位 · Dec 28, 03:36

**「为什么重要」** If accurate, the second and third rules would put part of pure math and theoretical computer science inside a refusal boundary, not just attack-oriented prompts. That would touch how these models handle benign complexity-theory questions, though the article gives no example of what actually triggers a refusal.

**「可关注」** Watch: whether refusal behavior appears on ordinary hardness-assumption or complexity-class questions in coding and research workflows, and whether Google publishes the actual policy text.

**Tags**: `#model`, `#lab`, `#policy`

---

<a id="item-ai-daily-2"></a>
### [CoCoder 用依赖图给多 Agent 分工](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651083571&amp;idx=3&amp;sn=70ac0fb9ab7fc9fdf0835663a8796053) ⭐️ 5.0/10

UT Austin 与牛津大学团队提出 CoCoder（Cohesion-aware Coder），让 Agent 先显式写出架构设计和依赖图，再由划分算法决定分工，把强耦合的文件交给同一个 Agent，其余部分按依赖关系并行。在 CodeProjectEval 数据集上使用 Claude Sonnet 4.6 时，Claude Code 的 Agent Teams 模式比单个 Agent 快 2.26 倍，测试通过率只有 29.6%，低于单个 Agent 的 34.0%；CoCoder 的通过率为 39.4%，比 Agent Teams 高 9.8 个百分点，速度达到单个 Agent 的 3.13 倍，成本降低 42%，并且比 Agent Teams 更快、更省。该工作已被 NeurIPS 2026 接收，论文与代码均已公开。以上数字来自机器之心的转述，仅覆盖单一数据集和单一模型，未做独立复现。

rss · 机器之心 · Dec 28, 04:00

**「Why it matters」** 多 Agent 并行一直由主 Agent 根据自然语言需求隐式决定如何拆分任务，拆分依据留在推理里，难以复现。CoCoder 把结构信息写成显式依赖图，再按图划分任务，给「哪些文件该放在一起」提供一个可检查的判断，也回应了 Anthropic 关于合并子 Agent 的建议。

**「What to watch」** Worth watching: 分工前先生成显式依赖图，再用划分算法切分，比让主 Agent 凭推理派活更可控；评估多 Agent 方案时，要同时看速度和通过率，只有速度提升不算数。

**Tags**: `#eval`, `#lab`, `#industry`

---
{% endraw %}
