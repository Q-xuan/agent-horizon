---
layout: default
title: "Horizon Summary: 2026-12-20 (ZH)"
date: 2026-12-20
lang: zh
---

{% raw %}
> 从 137 条内容中筛选出 7 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">5条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [MCP SDK v2.4.0 发布](#item-harness-arch-1) ⭐️ 8.8/10
2. [Pydantic AI v2.83.0 发布](#item-harness-arch-2) ⭐️ 6.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [ARC-AGI-3D：3D 抽象目标执行基准](#item-agent-engineer-1) ⭐️ 7.0/10
2. [AutoCV-Bench 评测自主视觉工程](#item-agent-engineer-2) ⭐️ 6.5/10
3. [GPT-Live-1.2 扩展到视频双工](#item-agent-engineer-3) ⭐️ 6.0/10
4. [FEAL 基准：考察实验室智能体自主实验](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Recurva 提出嵌套循环 RSI 协议](#item-agent-engineer-5) ⭐️ 5.5/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [MCP SDK v2.4.0 发布](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0) ⭐️ 8.8/10

modelcontextprotocol/python-sdk 发布 \`mcp\` 2.4.0，内置 OAuth 客户端 \`mcp.client.oauth\`。向 \`Client\` 传 \`auth=\` 可选 \`BrowserAuth\`、\`OAuthApp\`、\`ClientCredentialsAuth\` 或 \`BearerAuth\`，自带 token 存储（\`FileOAuthStore\` 或自定义 \`OAuthStore\`）、浏览器登录、刷新与 scope step-up。同版加入暂定版的 Agent Skills 扩展（SEP-2640，\`mcp\[skills\]\`、\`Skills\`、\`SkillsClientExtension\`）和公开扩展点（SEP-3371，\`Method\`、\`Extension\`、\`apply\_extensions\(\)\`），客户端可挂 \`middleware=\[...\]\`。支持 Python 3.15，同时移除 Python 3.10。

github · maxisbey · 12月18日 23:33

**「设计要点」** 认证做成可替换策略：\`auth=\` 注入不同 OAuth 流程，token 持久层由 \`OAuthStore\` 抽象，\`OAuthClientProvider\` 在 \`mcp.client.auth\` 标记弃用。扩展层用 \`Method\` 集中声明自定义 JSON-RPC 请求，两端共用；\`Extension\` 承载 middleware 与 lifespan 钩子，低层 \`Server\` 通过 \`apply\_extensions\(\)\` 挂载，并声明所需 extension/capability。Skills 通过 \`SkillsClientExtension\` 下载后校验文件大小和 SHA-256。

**「改了什么」** 相对上一版，OAuth 客户端从 \`OAuthClientProvider\` 转到内置 \`mcp.client.oauth\`；新增 Agent Skills 扩展与公开的 extension、middleware API，均为暂定版。传输错误拆出 \`RequestTimeoutError\`、\`ConnectionClosedError\`、\`SessionNotFoundError\`，Streamable HTTP 客户端可用 \`keep\_open\_on\_network\_error=True\` 在失败时保留连接。Python 下限从 3.10 抬到 3.11，并加入 3.15 支持。

**标签**: `#mcp`, `#permissions`, `#tools`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [Pydantic AI v2.83.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.83.0) ⭐️ 6.8/10

Pydantic AI 发布 v2.83.0，新增 agent 运行时、提示词管理、模型互通与权限控制能力，没有架构级重构。新增 \`ClaudeAgentModel\`，可通过 Claude Code 运行 Pydantic AI agent；\`ManagedPrompt\` 支持 \`InstructionPart\(on\_change=&\#x27;append&\#x27;\)\` 追加变更；\`Workspace.read\_file\` 将文件读出为 \`BinaryContent\`；\`AskUser\` 与 \`HandleDeferredToolCalls\` 可在 Hatchet durable task 中持久等待。权限 \`auto\` 模式在规则未决时询问本次运行的模型，并提供 \`Permissions\(review=...\)\`；Gemini 会话中系统提示转成 \`system\_input\`，新增 \`gemini-helium\` 与 \`gemini-decision-2\` 支持。多类 capability 决策与工具结果截断改由 \`ctx.instrumentation\` 记录 span。

github · dsfaccini · 12月19日 13:25

**「设计要点」** 能力系统引入 \`CapabilityState\` 保存按运行的类型化状态，\`ToolBudgets\` 与 \`WrapUpAtLimits\` 已迁移；\`on\_activate\` 和 \`on\_deactivate\` 钩子覆盖运行中途加载的能力，中途启用的插件作为 deferred capability group 追加指令，不重写提示词前缀。权限 \`auto\` 审查把规则未决的工具调用交给本次运行的模型判断；durable 引擎重放 orchestrator 代码时，会警告 \`CodeMode\` 的 \`max\_duration\_seconds\` 被忽略。

**「改了什么」** 相对上一版，新增 \`ClaudeAgentModel\`、\`Agent37Sandbox\` 与 \`Transcriber\`/\`TranscriptionModel\`，权限审查扩展为可由运行模型裁决未决调用。\`CapabilityState\` 与能力激活、停用钩子引入后，\`ToolBudgets\` 和 \`WrapUpAtLimits\` 完成迁移；\`authority\` 接受路径到级别映射，\`path\_authority\` 被弃用；Ctrl+B 可将运行中的 Pax 工具或 shell 调用转入后台。

**标签**: `#runtime`, `#tools`, `#permissions`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [ARC-AGI-3D：3D 抽象目标执行基准](https://huggingface.co/papers/2612.28817) ⭐️ 7.0/10

Hugging Face 日报收录论文 ARC-AGI-3D，提出一个基于物理模拟的基准，评估智能体在 3D 环境中依抽象目标执行任务的能力。基准覆盖 12 个场景、5 个领域和 48 个 L1–L4 任务，沿两级指令抽象与两级机器人控制两条轴展开。每个任务在匹配的起点和判定条件下配一份标准提示与抽象提示，共 96 个变体，用来考察规则发现、规划、记忆和紧急情况处理。控制轴上，High-Level 轨道提供双视角、离散导航和姿态条件下的交互，并设能量预算；Native 轨道通过标准化开放接口暴露 5 个模拟机器人的基座、关节、夹爪和传感器控制。日报条目显示 82 次赞，但所给摘录在传感器控制处截断，未展示评测结果、代码发布或基线对比。

rss · Hugging Face Daily Papers · 12月19日 23:00

**「为什么重要」** 它把指令抽象程度与机器人控制层级拆成两条轴，并用起点和判定条件匹配的标准/抽象成对任务，便于分别观察规划、记忆和规则发现。当前材料未给出结果或基线，因此对 coding agent 评测的实际可用性仍待验证。

**「可关注」** 可关注：用成对的标准化与抽象目标提示，在相同起点和判定条件下做对照，可把目标抽象带来的规划与记忆负担单独暴露出来；材料尚未给出结果或基线。

**标签**: `#eval`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-2"></a>
### [AutoCV-Bench 评测自主视觉工程](https://huggingface.co/papers/2612.29408) ⭐️ 6.5/10

Hugging Face 日报收录预印本 AutoCV-Bench，用 46 道应用级计算机视觉任务考察前沿模型自主搭建可部署视觉系统的能力。任务覆盖六个领域，每题配有人类专家参考与算力预算。作者评测四个前沿模型，分别放在两种设置下：作为 Independent CV Agent 跑端到端开发，或作为 CV Expert 指导一个固定的 coding agent。结果显示，模型整体超过 coding-agent 基线，平均达到人类参考水平，但排名随设置变化。提供的摘录在此处截断，具体分数与完整排名未给出。

rss · Hugging Face Daily Papers · 12月19日 23:00

**「为什么重要」** 这是把评测对象从「模型直接做视觉预测」换成「模型搭视觉系统」的 agent 基准，且带人类参考与算力预算，便于横向对比。已给出的结论是平均持平人类参考、排名依赖设置；但它是否代表可稳定复用的能力，摘要未展开。

**「可关注」** 可关注：同一批模型在独立 agent 与专家顾问两种角色下排名不同，读 agent 评测数字时要连同角色设定与外层 coding agent 一起看，否则对比不成立。

**标签**: `#eval`, `#coding-agent`, `#benchmark`

---

<a id="item-agent-engineer-3"></a>
### [GPT-Live-1.2 扩展到视频双工](https://latent.space/p/ainews-gpt-live-1-2/) ⭐️ 6.0/10

AINews 汇总，OpenAI 在 GPT-Live-1.2 把 GPT-Live-1 的全双工音频架构扩展到视频：前端模型能看、听、说，再把请求交给后端推理模型，自身没有直接工具权限；开发者用 speech\_eagerness 调节插话频率。在 Responses 模式下，委派请求最多携带 8 帧采样视频和最近 15 秒用户音频（音频需主动开启），模型也能在用户沉默时主动委派。上下文达到 128K 的 90% 时，同一会话启动替换语音引擎，只保留最多 8,192 token 历史，此前视频帧在摘要中丢失。OpenAI 基础会话定价为音频 $3/小时、视频 $4.20/小时、待机 $1.20/小时，后端推理和工具另计；Artificial Analysis 估算 GPT-Live-1.2（Astra High）输入音频约 $7.50/小时，Google Gemini Live Duplex 1（Medium）约 $8.12/小时。

rss · Latent Space · 12月19日 06:17

**「为什么重要」** 实时双工模型正在把 computer-use 从截图推向连续视频加音频；Google Gemini Live Duplex 1 与 Thinking Machines Inkling Interaction 同周发布。已发生的是接口和角色分工变化，真实任务完成率仍缺公开数据。

**「可关注」** 可关注：前端模型无工具权限，任务取消由应用决定；harness 需在委派期间保留视频帧、处理打断，并注意上下文达到 90% 阈值后视频帧会在摘要中丢失。

**标签**: `#computer-use`, `#multimodal`, `#api`, `#coding-agent`, `#eval`

---

<a id="item-agent-engineer-4"></a>
### [FEAL 基准：考察实验室智能体自主实验](https://huggingface.co/papers/2612.25628) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-19 收录论文 FEAL（First Exam for Agentic Laboratories）。该基准考察实验室智能体的通用科学能力与安全能力，而不是具体仪器接口的操作技能。它要检查三件事：智能体能否挑选信息量大的测量、能否识破失败的测量、能否维持以证据为基础的实验状态；论文举的例子是，智能体对着空白显微图数细胞，报告 0 却没核对染色是否成功。目前只有截断的摘要，没有结果、任务设定、基线或代码仓库链接；日报页面显示 51 个赞。

rss · Hugging Face Daily Papers · 12月19日 23:00

**「为什么重要」** 做 agent 评测时，「识别失败测量」和「让状态留在证据上」这两条常被接口层的工具调用评测盖住。FEAL 把它明确列为考点，可以当作评测设计的参照；但它面向湿实验室场景，还没有公开数据说明效果。

**「可关注」** 可关注：把「这次测量是否失败」与「当前状态是否有证据支撑」写成显式检查项，而不只看任务是否完成；FEAL 的这两条设定值得借鉴。

**标签**: `#eval`, `#safety`, `#agent-benchmarks`, `#scientific-agents`

---

<a id="item-agent-engineer-5"></a>
### [Recurva 提出嵌套循环 RSI 协议](https://huggingface.co/papers/2612.29132) ⭐️ 5.5/10

Hugging Face 每日论文于 2026-12-19 收录 Recurva: Explicit Recursive Self-Improvement via Nested Loops，页面显示 49 赞。摘要提出一套用于设计、执行、调试与审计递归自改进（RSI）算法的基础设施，核心是算法无关的嵌套循环协议：每层封装一个自包含的自改进循环，外层优化它下面的改进机制，并通过执行内层循环逐个评估候选。摘要列出的动机有三条：只看任务增益无法区分系统更好与改进器更好；系统状态、任务和预算变化时增益难以归因；优化期消耗的反馈会掩盖泛化不足。公开摘要本身看不到实验结果、基准数字或代码，可得的摘要文本也在介绍评估方式处截断。

rss · Hugging Face Daily Papers · 12月19日 23:00

**「为什么重要」** 它把「改进机制」当成被优化的对象，并强制分层审计，这直接对应 eval 与编排里的归因难题。目前这仍是协议提案，没有结果支撑，49 赞只能算弱信号。

**「可关注」** 可关注：外层若要评估一个候选改进机制，就需要能重跑内层循环，并固定状态、任务与预算，否则增益归因无从谈起。

**标签**: `#eval`, `#orchestration`, `#harness`, `#observability`

---
{% endraw %}
