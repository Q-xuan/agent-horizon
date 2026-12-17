---
layout: default
title: "Horizon Summary: 2026-12-17 (EN)"
date: 2026-12-17
lang: en
---

{% raw %}
> From 206 items, 12 important content pieces were selected

---

**Agent Harness Architecture**
1. [ADK Python v2.17.0 Released](#item-harness-arch-1) ⭐️ 8.3/10
2. [pydantic-ai v2.82.0 发布](#item-harness-arch-2) ⭐️ 6.8/10
3. [Graphiti v1.0.0 发布](#item-harness-arch-3) ⭐️ 6.8/10
4. [OpenAI 发布 Codex 插件示例仓库](#item-harness-arch-4) ⭐️ 6.0/10

**AI Agent Engineer**
1. [Gemini Live 1 双模型发布](#item-agent-engineer-1) ⭐️ 7.0/10
2. [Google DeepMind pitches Gemini Titanium for cyber defense](#item-agent-engineer-2) ⭐️ 6.8/10
3. [Cognition 收购 Zellic 与 V12](#item-agent-engineer-3) ⭐️ 6.3/10
4. [Toy Challenge：视觉智能体基准](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Looped LM 论文：循环多在细化预测](#item-agent-engineer-5) ⭐️ 5.5/10
6. [Sage Evolve pairs post-training with independently evolving eval banks](#item-agent-engineer-6) ⭐️ 5.5/10

**AI Daily**
1. [Anthropic 内部：5300 员工跑 4.3 万 Agent](#item-ai-daily-1) ⭐️ 5.0/10

**AI Deals**
1. [Dot 开放 dotmail.com 邮箱](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [ADK Python v2.17.0 Released](https://github.com/google/adk-python/releases/tag/v2.17.0) ⭐️ 8.3/10

google/adk-python shipped v2.17.0 \(2026-12-15\) with new routing and export capabilities: multiple classification questions can now be batched into one \`ClassifierNode\` call, and \`GeminiDecisionsClassifier\` now authenticates against the Vertex AI Decisions API via IAM/ADC \(\`vertexai=True\`\). Both classifier backends now default to \`gemini-decision-2\`; \`gemini-decision-1\` is still selectable, but thresholds calibrated for it may need to be recalibrated. \`to\_mcp\_server\` can now export a full ADK \`App\` as an MCP server, \`McpTool\`, \`McpToolset\`, and \`McpToolsetConfig\` can suppress oversized output schemas with \`include\_output\_schema\`, and \`RunConfig.enable\_live\_context\_updates\` \(on by default\) rebuilds and pushes system instructions and tools to active Gemini Live sessions without reconnecting. This release also adds \`FsspecArtifactService\` authenticated and signed URL methods and \`BaseEnvironment.release\(\)\`, and cuts multi-agent late-turn overhead by 9–16%.

github · gao-yuhan · Dec 17, 00:11

**「Design Points」** These security defaults changed at the agent-boundary layer: A2A file URIs are denied by default \(they become a text placeholder, and file URIs nested in \`FunctionResponse.parts\` are stripped\) unless \`FileUriPolicy.allow\_prefixes\(...\)\` or \`allow\_all\(\)\` is set on \`A2aAgentExecutorConfig\` or \`A2aRemoteAgentConfig\`. \`AgentEngineSandboxCodeExecutor\` now keeps sandbox bindings in per-instance memory rather than \`session.state\[&\#x27;sandbox\_name&\#x27;\]\`, so pre-seeded state is ignored, and auto-created sandboxes are no longer shared across replicas; sharing a sandbox across replicas requires configuring \`sandbox\_resource\_name\` explicitly. Custom \`LlmAgent\` callers resuming OAuth2 must echo \`oauth2.state\` in the direct-\`access\_token\` and bare-\`auth\_code\` paths, and \`ModelArmorPlugin\` buffers partial SSE chunks until output screening completes.

**「What Changed」** Compared with v2.16.1, the security defaults changed for A2A file URIs \(denied unless explicitly allowed\), per-process sandbox bindings, and default OAuth2 state validation on resume. The classifier defaults moved to \`gemini-decision-2\`, \`App\` export to MCP and live context updates were added, and dependency floors were raised: \`gcsfs &gt;= 2026.12.0\` for GCS saves in \`FsspecArtifactService\`, and \`k8s-agent-sandbox &gt;= 0.5,&lt;2\` for \`GkeCodeExecutor\` sandbox mode with a migration from \`sandbox\_template\` to \`sandbox\_warmpool\`. The \`@a2a\_experimental\` decorator now emits an unconditional deprecation warning.

**Tags**: `#runtime`, `#mcp`, `#subagents`, `#planning`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [pydantic-ai v2.82.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.82.0) ⭐️ 6.8/10

pydantic-ai v2.82.0 ships roughly 50 incremental feature entries, no runtime rewrite. Instruction provenance becomes data: \`InstructionDeltaPart\` stores authority as a \`source\`, and \`gen\_ai.system\_instructions\` is recorded as one text part per instruction with the contributor marked via \`pydantic\_ai.instructions\`. A decision-model rubric must now be spelled \`Rubric\(\)\` / \`UseAsRubric\`; inferring one from whole numbers is deprecated. The durability layer goes public: \`DurableEngineSuite\` verifies every capability case and scenario on a durable engine, with the capability cases exposed in \`pydantic\_ai.capabilities.conformance\` and \`pydantic\_ai\_harness.conformance\` so third-party engines can run it.

github · dsfaccini · Dec 16, 21:33

**「设计要点」** Durability is now testable through a common suite: engine support is declared next to the engine, \`BaseDurabilityCapability\` gains a private engine-neutral replay patch hook gated by a recorded marker step, and \`RunDurability.waits\_for\_external\_events\` / \`keeps\_tasks\_across\_waits\` expose wait behavior. Instrumentation follows the parent run span: \`BackgroundTools\` call execution, \`Advisor\`, \`TrajectoryJudge\`, \`SystemReminders\`, \`SmartSearch\`, \`FileUnderstanding\` and \`SubAgents\` delegations all report under it. \`RunContext.attributed\_to\` lets code call a capability hook directly, and \`DynamicCapability\(per\_run\_step=True\)\` allows capabilities to change mid-run.

**「改了什么」** Deprecations and renames dominate the breaking surface: integer-based rubric inference, harness \`tool\_filter\` / \`tool\_selector\` and the \`expose\_\*\` / \`include\_\*\` flags \(superseded by \`tools\`\), and overriding Pax \`Plugin.configure\(\)\` in favor of \`settings\_menu\(\)\`. Harness \`Researcher\(instructions=\)\` now appends to its default instructions and \`subagents=\` is renamed \`sub\_agents=\`. New failure signals replace silent stops: \`ToolRetriesExceeded\`, \`OutputRetriesExceeded\` and \`RequestLimitApproachingWarning\`.

**Tags**: `#runtime`, `#tools`, `#eval`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [Graphiti v1.0.0 发布](https://github.com/getzep/graphiti/releases/tag/v1.0.0) ⭐️ 6.8/10

Graphiti v1.0.0 固化了用于构建和查询时序知识图谱的公开 API，并从这一版起采用 semver：公开 API 的破坏性变更只出现在新的大版本中。0.32.x 线仅接收 CVE 安全补丁，更早的 0.x 版本不再打补丁。升级门槛是 Python 3.11+，随版提供迁移指南 \`MIGRATION.md\` 和可直接交给 coding agent 的迁移 prompt；group ID 与数据库迁移仍需自行审查。

github · prasmussen15 · Dec 16, 21:49

**「设计要点」** API 表面收敛为一个 \`search\(query, group\_ids=\[...\], scope=...\)\`，返回 \`SearchResults\`，后面参数全部 keyword-only；节点与边操作拆进 \`graphiti.nodes.\*\` 和 \`graphiti.edges.\*\` 命名空间。\`Graphiti\` 不再接收连接串和 \`llm\_client=\`，改为注入 driver 对象与 \`llm\_runtime=\`，自定义 driver 必须实现 \`search\_ops\`、\`graph\_ops\` 等操作属性，旧接口与 hook 一并移除。所有 ingest 和按 UUID 的读写删都要求非空 \`group\_id\`，列表与检索要求非空 \`group\_ids\`。

**「改了什么」** 统一 \`search\(\)\` 替换 \`search\_\`、\`\_search\`；\`add\_episode\(update\_communities=True\)\` 取消，改为 ingest 后调 \`build\_communities\(group\_ids=\[...\]\)\`；库不再在 import 时自动加载 \`.env\`。新增实体与边类型继承（\`\_\_parent\_entity\_type\_\_\`、\`\_\_parent\_edge\_type\_\_\`，父标签保留在节点上，按 \`Person\` 过滤也能命中 \`Employee\`），以及按 UUID 与 group ID 更新节点、边、episode 的能力，名称或事实变化会重算 embedding。移除 Groq 客户端与 Python 3.10 支持，参考 MCP/REST 服务切到 1.0 API 且 MCP 传输去掉 \`sse\`。默认模型改为 \`gpt-6-luna\`（OpenAI 通用与 reranker）、\`gemini-3.6-flash\` 与 \`gemini-embedding-001\`，换 embedding 模型需重新嵌入既有数据。

**Tags**: `#memory`, `#api`, `#migration`, `#release`

---

<a id="item-harness-arch-4"></a>
### [OpenAI 发布 Codex 插件示例仓库](https://github.com/openai/plugins) ⭐️ 6.0/10

OpenAI 上线 \`openai/plugins\`，这是 curated 的 Codex 插件示例集合。每个插件位于 \`plugins/&lt;name&gt;/\`，入口为必需的 \`.codex-plugin/plugin.json\` manifest，并附带可选表面：\`skills/\`、\`.app.json\`、\`.mcp.json\`、插件级 \`agents/\`、\`commands/\`、\`hooks.json\`、\`assets/\` 等。默认 marketplace 位于 \`.agents/plugins/marketplace.json\`，指向 \`plugins/\` 目录；API key 登录用户使用另一个 marketplace，原文在此处截断。仓库未给出插件清单的版本号、changelog 或发布说明，无法判断这些表面是否已稳定。

rss · GitHub Trending Daily · Dec 17, 03:22

**「设计要点」** 扩展模型由 manifest 驱动：\`.codex-plugin/plugin.json\` 声明插件身份，skills、MCP 配置、agents、commands 与 hooks 作为并列的可选目录或文件挂载在同一插件根下。\`marketplace.json\` 提供注册表入口，默认指向 \`plugins/\`；API key 登录用户对应独立的 marketplace 路径。

**Tags**: `#tools`, `#mcp`, `#subagents`, `#runtime`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Gemini Live 1 双模型发布](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) ⭐️ 7.0/10

Google 于 2026 年 12 月 16 日宣布 Gemini Live 1 与 Gemini Live Duplex 1，新增实时语音代理 API。Live Duplex 1 可在 Google AI Studio 中使用，也可通过 WebRTC/WebSocket 的 Live Interactions API（\`gemini-live-duplex-1\`）构建，支持异步工具调用和 Google Search grounding；Live 1 则面向在 AI Studio 和 Gemini API（\`gemini-live-1\`）中升级生产语音代理。公告未提供基准测试或生产性能数据。

hackernews · acossta · Dec 16, 20:07 · [Discussion](https://news.ycombinator.com/item?id=50925298)

**「为什么重要」** 实时语音代理有了 Google 一方提供的选项，包含异步工具调用与 WebRTC/WebSocket 传输。生产稳定性仍待验证：公告未给出基准测试或延迟数据。

**「可关注」** 可关注：异步工具调用与 WebRTC/WebSocket 支持瞄准实时语音链路，但缺失延迟基准，生产行为尚未被量化。

**「评论」** 评论中的 AI Studio 初体验有好有坏：一人几分钟后遇到音频滞后数句而转录文本仍保持最新，另一人在不使用耳机时复现了回声循环，让 Gemini 和自己对话；第三人称体验尚可。滞后报告属于个例，原因未确认。

**Tags**: `#voice-agents`, `#tool-calling`, `#realtime-api`, `#api`

---

<a id="item-agent-engineer-2"></a>
### [Google DeepMind pitches Gemini Titanium for cyber defense](https://deepmind.google/blog/advancing-frontier-cyber-defense-with-gemini-titanium/) ⭐️ 6.8/10

Google DeepMind published a blog post on December 16, 2026, titled “Advancing frontier cyber defense with Gemini Titanium.” The supplied feed item contains only the title and link, with no benchmarks, access terms, or availability details. HN commenters treat the announcement as a security-focused model distributed under a gated-access program, though no commenter reports hands-on use.

rss · Google DeepMind · Dec 16, 16:00

**「Why it matters」** If a frontier lab ships a model tuned for defensive security, it can raise the baseline for malware analysis and vulnerability triage inside agent pipelines. The supplied material does not confirm the model&\#x27;s capabilities or how it is distributed, so the impact stays unverified.

**「Watch for」** Watch for: access terms. Commenters describe application and vetting processes for cyber-focused models, which determines whether such a model can sit behind a coding or triage agent at all.

**「Discussion」** Commenters question the gating. One argues reverse engineering is a core defensive skill and odd to treat as more dangerous than penetration testing; others ask what small startups and independent developers are supposed to do, and who counts as a “trusted customer.”

**Tags**: `#security`, `#frontier-models`, `#google-deepmind`

---

<a id="item-agent-engineer-3"></a>
### [Cognition 收购 Zellic 与 V12](https://cognition.ai/blog/zellic-joining-cognition) ⭐️ 6.3/10

Cognition 在 2026 年 12 月 16 日宣布收购安全研究公司 Zellic 及其自主安全系统 V12，理由是未来 6–12 个月企业要面对「恶意 agent 群体」攻击每个端点和系统。V12 源自 Zellic 的 DARPA AI Cyber Challenge 研究，公告称将用于驱动 Devin Security，包括 Devin Red Teaming。公告列举了 Zellic 的战绩：Telegram 内嵌消息应用上线不到 24 小时即被绕过补丁打出 RCE、从 Signal 安全飞地提取私钥、在微软为 Edge 打造的解释器里找到 23 个 RCE，以及一笔 250 万美元的 AI agent 全自主漏洞赏金；Cognition 同时提到两名最早期的工程师来自 Zellic，其中一人曾在 perfect blue 战队参赛。交易金额与条款未披露，公告没有给出架构、代码或基准数据。

rss · Cognition Blog · Dec 16, 17:00

**「为什么重要」** 这是 Cognition 从编码 agent 向自主安全 agent 扩张的第一步公开动作，且明确落到 Devin Security 这个具体产品上。实际能力尚未证实：公告是战略叙事，没有评测、时间表或限制说明。

**「可关注」** 可关注：一个被描述为自主挖掘并利用漏洞的 agent 会怎样设定权限、沙箱和披露策略。公告只给了产品名，没有权限模型、隔离边界或漏洞披露流程的任何细节。

**Tags**: `#coding-agent`, `#orchestration`, `#security`, `#permissions`

---

<a id="item-agent-engineer-4"></a>
### [Toy Challenge：视觉智能体基准](https://huggingface.co/papers/2612.26079) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 Toy Challenge，一个包含 107 个交互任务的视觉智能体基准。作者用四层分类把信息使用与信息获取分开：前者含 L1 感知（识别可见属性）与 L2 控制（执行精确动作），后者含 L3 探索（发现隐藏状态）与 L4 归纳（从反馈推出可复用规则）。动机是现有基准要么只测被动感知，要么把基础动作同领域知识、长程规划、机器人本体混在一起，导致基础动作能力基本没有被单独诊断。该条目只提供截断的摘要，没有结果、代码或数据链接，列表页显示 1 个点赞。

rss · Hugging Face Daily Papers · Dec 17, 00:00

**「为什么重要」** 把“基础动作”从感知、规划和领域知识里拆出来单独评测，这套分层对设计动作型评测的人有参考价值。但材料里只有分类框架和任务数量，缺任务示例、基线与成功判定细节，无法判断各层是否真的互不重叠。

**「可关注」** 可关注：这套四层划分可借鉴到动作型评测的设计中，但先要拿到完整论文，确认任务来源与实现——摘要既没有给出基线结果，也没有代码或数据入口。

**Tags**: `#eval`, `#visual-agents`, `#benchmark`

---

<a id="item-agent-engineer-5"></a>
### [Looped LM 论文：循环多在细化预测](https://huggingface.co/papers/2612.25599) ⭐️ 5.5/10

Hugging Face Daily Papers 收录论文《Do Loops Count as Reasoning Steps?》，2026-12-17 发布，查看 open-weight looped 预训练模型逐 loop 的 next-token 预测与隐状态，并在隐状态上做干预。结果显示循环与推理步骤并非一一对应：后续 loop 保留 top-1 并提高其概率的生成 token 占 42%–68%，真正替换 top-1 的只占 3%–22%。推理精度增益在默认循环次数附近饱和，且最可能的 next token 在隐状态收敛、漂移或循环时都保持稳定。该条目目前只有 1 个 upvote，未附代码或官方博客，也没有评论。

rss · Hugging Face Daily Papers · Dec 17, 00:00

**「为什么重要」** 把 test-time compute 直接等同于循环次数的做法，在这批模型上缺少实证支持：多加 loop 主要是放大已有预测的概率，而不是新增推理步。这只说明循环机制的计算性质，暂未给出跨架构的推广结论。

**「可关注」** 可关注：若在 harness 里把 loop 数换算成“推理步数”，需要实测 top-1 替换率和精度饱和点，采样与 early-exit 策略也应据此设定。

**Tags**: `#inference`, `#test-time-compute`, `#interpretability`, `#architecture`, `#eval`

---

<a id="item-agent-engineer-6"></a>
### [Sage Evolve pairs post-training with independently evolving eval banks](https://huggingface.co/papers/2612.24800) ⭐️ 5.5/10

Hugging Face Daily Papers highlighted Sage Evolve, a claimed open-source post-training framework that pairs model optimization with a dynamic capability-observation loop \(36 upvotes\). Its evaluation component, Sage Atlas, is said to evolve independently of training feedback to avoid leakage and rubric gaming, replacing fixed tests with dynamic item banks, single benchmarks with capability matrices, and white-box exposure with black-box isolation, backed by causal consistency checks and fixed anchors. The supplied abstract is truncated mid-sentence, with no benchmark results, implementation details, or code link, so the open-source and effectiveness claims remain unverified.

rss · Hugging Face Daily Papers · Dec 17, 03:22

**「为什么重要」** The stated premise targets a concrete failure mode: static, exposed benchmarks saturate and invite overfitting or rubric gaming. That premise is a design argument, not a measured outcome; no evaluation numbers are supplied to show gaps actually surface.

**「可关注」** 可关注：observation 与训练反馈的隔离如何落到版本化 item 库和固定 anchors 上——若代码与结果公开，这几处是可审计泄漏的抓手。

**Tags**: `#eval`, `#orchestration`, `#harness`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Anthropic 内部：5300 员工跑 4.3 万 Agent](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651081103&amp;idx=2&amp;sn=1b67ebd1fc90ac938ca1f70d485afd06) ⭐️ 5.0/10

机器之心报道称，Anthropic 拿出一份覆盖约 8 个月内部 Agent 使用情况的研究报告：截至 2026 年 10 月，其使用最广的 Agent 平台同时运行约 43,000 个 Agent，而公司员工约 5,300 人；自 2025 年底以来 Agent 工作时长增长约 500 倍。文中还列出数组对比：在研究团队，3 月中位员工每日并行 Agent 峰值约 3 个，10 月升至 10 个，前 10% 员工至少 50 个；3 月仅约 1% 的 Agent 身处 10 人以上团队，七个月后升至 72%；100 个 Agent 的团队与 10 个 Agent 的团队完成同等任务时，Token 消耗只多约 14%，完成速度快约 10 倍。报道未给出 Anthropic 官方公告或原始报告链接，上述数字暂无一手来源可核对。

rss · 机器之心 · Dec 16, 13:43

**「为什么重要」** 如果这些数字成立，它们给出的是 Agent 编排而非单次调用的成本曲线：Agent 数量放大 10 倍，Token 只多约 14%。报道描述的组织形态——一个协调 Agent 分发任务、Agent 之间开频道、由常驻 Agent 预约数据库访问——正是做 harness 的人现在要处理的结构问题。

**「可关注」** 有两点可关注：一是协调 Agent 模式，人类只对接一个 Agent，由它拆任务、组织讨论、汇总结果；二是 100 个 Agent 对比 10 个 Agent 的 Token 差额。两者都需拿到原报告再核对。

**Tags**: `#industry`, `#lab`, `#agent`, `#product`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Dot 开放 dotmail.com 邮箱](https://www.v2ex.com/t/1265240#reply30) ⭐️ 5.0/10

V2EX 用户称，ChatGPT 的 Dot 现在可以认领 @dotmail.com 邮箱，前缀可使用纯数字，长度为 1 到 30 位。该功能此前仅面向 Pro 及以上套餐开放，现已分批向 Plus 用户开放，免费用户不可用。设置方法是在 Dot 对话里让它「给你自己设置一个邮箱」；每个 Dot 只能设置一次，设置后不能修改。材料中没有官方公告，也没有名额或截止时间信息。

rss · V2EX Hot · Dec 16, 09:19

**「为什么重要」** Plus 用户也能拿到一个短域名邮箱地址，按帖子说法此前只有 Pro 及以上套餐能设置。帖子作者抢注了一个 3 位纯数字前缀，说明可选范围不限于字母组合。

**「可关注」** 可关注：设置不可逆，每个 Dot 只有一次机会，且没有官方公告和截止时间可核对，设置前需自行权衡是否值得。

**Tags**: `#promo`, `#limited-free`, `#plus-perk`

---
{% endraw %}
