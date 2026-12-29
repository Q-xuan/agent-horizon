---
layout: default
title: "Horizon Summary: 2026-12-29 (EN)"
date: 2026-12-29
lang: en
---

{% raw %}
> From 157 items, 10 important content pieces were selected

---

**Agent Harness Architecture**
1. [pydantic-ai v2.85.0 released](#item-harness-arch-1) ⭐️ 7.3/10
2. [FastMCP v4.2.12 发布](#item-harness-arch-2) ⭐️ 5.5/10
3. [microsoft/agent-lightning 登 GitHub Trending](#item-harness-arch-3) ⭐️ 5.0/10
4. [microsoft/OmniParser Trends on GitHub](#item-harness-arch-4) ⭐️ 5.0/10

**AI Agent Engineer**
1. [Claude Desktop 移除隐藏欺诈防护测试](#item-agent-engineer-1) ⭐️ 7.0/10
2. [Talk2Switch：语音切换任务基准](#item-agent-engineer-2) ⭐️ 6.0/10
3. [SteerGen 提出 WO-TDL 时序数据逻辑](#item-agent-engineer-3) ⭐️ 6.0/10
4. [EgoSandbox 提出日常例行记忆基准](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Chess with Astra and Fable: reasoning state in agent turns](#item-agent-engineer-5) ⭐️ 5.5/10
6. [NumericBridge：自动定位数值差异](#item-agent-engineer-6) ⭐️ 5.5/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [pydantic-ai v2.85.0 released](https://github.com/pydantic/pydantic-ai/releases/tag/v2.85.0) ⭐️ 7.3/10

pydantic-ai released v2.85.0, a feature-heavy release covering agent runtime state handling, compaction, deferred SubAgents, and MCP. Most of the change set is PR titles grouped by maintainers, including DouweM and mpfaffenberger; the notes state no breaking changes. The release description here is limited to PR titles and does not include implementation details.

github · dsfaccini · Dec 28, 17:07

**「设计要点」** The release extends run-scoped state handling: \`DynamicWorkflow\` and \`RepoContext\` retain their run-scoped parts across a compaction via \`lifetime=&\#x27;run&\#x27;\`, while \`Memory\` snapshots and \`ReportStaleFiles\` move onto \`StatePart\`. Those parts report frame overhead, where budgeting around memory and data frames is done for each part. It also fixes \`SubAgents\` per-run state by moving it onto \`CapabilityState\` and warns when \`for\_run\` reads or changes that state, an error planned for the next major version. On the tool layer, \`MCP\(include\_skills=True\)\` exposes MCP server skills as deferred capabilities; deferred patches are requested via \`DurableTraits.deferred\_replay\_patches\`, and a \`SubAgents\` loaded mid-run with \`defer\_loading=True\` can use task control. \`RunContext.run\_error\` lets \`on\_deactivate\` see how a run ended.

**「改了什么」** Compared with the previous version, this adds run-scoped retention across compaction, deferred replay patches, mid-run deferred \`SubAgents\` with task control, MCP server skills as deferred capabilities, and \`LogfireHistorySource\` so \`ConversationSearch\` can search past runs in Logfire traces. \`Agent37Sandbox\` file writes are described as faster. A \`BedrockConverseModel\` entry mentions serving &quot;OpenAI GPT-6.3 Astra&quot;; that model name comes from the PR title, and no additional detail is provided.

**Tags**: `#runtime`, `#subagents`, `#mcp`, `#memory`, `#planning`

---

<a id="item-harness-arch-2"></a>
### [FastMCP v4.2.12 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.12) ⭐️ 5.5/10

FastMCP v4.2.12 为已保存的 OAuth 登录带来安全修复：客户端现在把每个 refresh token 和签发它的 token endpoint 一起保存，并且只向该端点发送。由 4.2.10 或更早版本保存的登录可能不包含来源端点，升级后会要求再登录一次；如果传入了 \`client\_id\`，请设置 \`issuer=\` 指向授权服务器以跳过这次登录；无人值守客户端无法完成浏览器登录，请在部署前设置 \`issuer=\` 或重新登录。用 4.2.11 保存的登录必须删除客户端已存 token 并重新登录，因为该修复无法完全保护旧版 4.2.11 已保存的登录；默认的内存存储不受影响。该版本还把依靠 FastAPI \`Depends\(function\)\` 获取参数的组件改为在注册时报错，并新增 \`AWSCognitoMCPProvider\` 和 \`JWTVerifier\(algorithms=\[...\]\)\`。

github · github-actions\[bot\] · Dec 28, 22:05

**「设计要点」** FastMCP 从不执行 FastAPI 依赖，于是改为在注册阶段直接拒绝，避免客户端伪造参数而不是在运行时补救。输入请求改成能力校验：当工具、资源或 prompt 向未声明支持的客户端索要输入时，服务器直接返回错误 \`-32021\` 并列出缺失能力，而不是发出请求；应答方需要声明 \`elicitation\`、\`sampling\` 或 \`roots\`。共享同一后端连接的代理现在为每个客户端单独分发日志与进度，但不同客户端的调用重叠时会丢弃日志消息并拒绝输入请求，因为无法判断归属。

**「改了什么」** 工具、资源或 prompt 如果只从 FastAPI 的 \`Depends\(function\)\` 获取参数，现在会在注册时失败。此前该参数被当作普通参数，客户端可以自行填入任意用户。修复方式是同时从 \`fastmcp.dependencies\` 导入 \`Depends\(function\)\`，或者移除 FastAPI 的 \`Depends\`；在 \`FileSystemProvider\` 中，这类工具会带着警告日志整文件丢弃。停止 HTTP 服务器现在会先跑完 lifespan cleanup 再退出进程，慢清理必须落在平台的 stop timeout 内。空过滤器现在匹配不到任何东西：\`disable\(tags=set\(\), components=\{&quot;tool&quot;\}\)\` 过去会隐藏所有工具，现在一个都不隐藏。新增 \`AWSCognitoMCPProvider\`，支持带 DCR 与 CIMD 的 Cognito user pool；\`JWTVerifier\(algorithms=\[...\]\)\` 可接受多个签名算法。

**Tags**: `#mcp`, `#permissions`, `#tools`

---

<a id="item-harness-arch-3"></a>
### [microsoft/agent-lightning 登 GitHub Trending](https://github.com/microsoft/agent-lightning) ⭐️ 5.0/10

GitHub Trending 每日榜收录了微软的 microsoft/agent-lightning。该项目自称是一个 3,500 行的轻量级 Agentic RL 训练框架，定位是“用真实 harness 训练 agent”，采用 MIT 许可证，并附有文档、技术报告和微信群入口。README 声明 v1.0 完成了整体重构；v1.0 之前的旧版本已移到单独分支。News 栏列出一条 2026/11 的更新：发布用于数学推理的 Score Centering 示例，包含 GRPO 与 score centering 预设、INT8 推理和 INT4 attention。本条只有项目自述，没有代码路径、PR 或评测数字。

rss · GitHub Trending Daily · Dec 29, 04:46

**「设计要点」** README 强调的卖点是训练回路直接对接真实 agent harness，而不是另建一套简化环境；框架体量控制在 3,500 行。上述内容都是项目自己的描述，本条目没有可供对照的实现细节。

**Tags**: `#eval`, `#runtime`

---

<a id="item-harness-arch-4"></a>
### [microsoft/OmniParser Trends on GitHub](https://github.com/microsoft/OmniParser) ⭐️ 5.0/10

microsoft/OmniParser appeared in GitHub Trending Daily as a screen-parsing tool for pure vision-based GUI agents. The README describes parsing interface screenshots into structured, easy-to-understand elements, which it claims improves GPT-4V&\#x27;s ability to generate actions grounded in the correct regions of the interface. The listing links a project page, a V2 blog post, V2 and V1.5 model checkpoints, and a Hugging Face Space demo, but carries no release notes, changelog, version diff, or implementation detail beyond that blurb.

rss · GitHub Trending Daily · Dec 29, 04:46

**Tags**: `#tools`, `#planning`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Claude Desktop 移除隐藏欺诈防护测试](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) ⭐️ 7.0/10

Anthropic 官方支持文档确认，Claude Desktop 于 12 月 15–27 日对不到 10% 的 Free、Pro、Max、Ultra 账号运行了一项设备层面的「欺诈防护」检查，现已移除该测试，采集到的数据正在删除。文档称采集细节「因设备而异」，只列出其中「包含」的项目，却没有说明完整清单。文档在小标题里自问「我的账号是否被包含」，正文只重复了不到 10% 的范围，没有给出账号级答复。

hackernews · matthieu\_bl · Dec 29, 01:18 · [Discussion](https://news.ycombinator.com/item?id=51097445)

**「为什么重要」** 这是官方一手公告，承认在客户端里跑的检查没有对用户公开，且采集范围比原本的描述更宽。在开发机或共享环境里装 Claude Desktop 的 agent 工程师，如今拿不到「我这台机器是否被测试过」的确定答案，只能靠官方这句「不到 10%」。

**「可关注」** 可关注：在缺少账号级确认和采集清单的情况下，依赖 Claude Desktop 的机器实际处于一段不可核对的窗口期；编辑机上装了什么、算不算合规，需要自己留证据，不能指望支持文档回答。

**「评论」** HN 讨论里，读者的共同质疑是披露不完整：文档只说「包含」哪些项目，没说是不是全部，而自问自答的「我的账号是否被包含」正好空着。分歧在于定性：有人认定这次移除是「被发现后才做的」，要求道歉和监管介入；也有人只咬住「不到 10%」这个数字给出的口径本身就不算小。评论区以情绪化指责和链接到此前两个线程（245 条与 768 条评论）为主，没有代码级复现或技术细节。

**Tags**: `#permissions`, `#observability`, `#coding-agent`, `#privacy`

---

<a id="item-agent-engineer-2"></a>
### [Talk2Switch：语音切换任务基准](https://huggingface.co/papers/2612.37610) ⭐️ 6.0/10

A robotics preprint posted to Hugging Face Daily Papers \(30 upvotes\) proposes Talk2Switch, a benchmark built from two parts: LIBERO-Goal-Switch for switching tasks without resetting the environment, and Audio-Switch for spoken interaction. It also defines two metrics: Instruction Success Rate \(Instr. SR\) checks whether the revised goal is reached and every specified execution constraint is satisfied, while Interaction Success Rate \(Inter. SR\) checks whether the agent takes the right task-management action or answers a spoken request correctly. The authors argue that existing vision-language-action task-switching methods lack spoken input, and that audio-conditioned systems account poorly for interaction history and physical constraints. The harness component, named SHINE \(Scene-memory Har…\), is only partially described in the available abstract, and no code or release is confirmed.

rss · Hugging Face Daily Papers · Dec 29, 04:46

**「为什么重要」** The split between achieving the revised goal under constraints and taking the correct interaction step is a concrete way to score agents that must act on mid-task user corrections. The evidence here is a preprint assertion in a robotics setting, so the transfer to coding-agent harnesses is not yet demonstrated.

**「可关注」** 可关注：Separating Instr. SR from Inter. SR shows how a benchmark can isolate task-alignment from interaction handling; neither metric&\#x27;s behaviour has been reproduced outside the paper.

**Tags**: `#eval`, `#harness`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [SteerGen 提出 WO-TDL 时序数据逻辑](https://huggingface.co/papers/2612.39241) ⭐️ 6.0/10

Hugging Face Daily Papers 收录一篇预印本，提出 WO-TDL（write-once temporal data logic）：一种声明式策略语言，用来表达工具调用之间的动作顺序与数据值关系。作者主张现有 guardrail 看不见动作的后续后果，被拒绝后也几乎不给上下文，模型容易放弃任务或反复犯错，因此改用修正性反馈引导。目前只公开摘要，没有评测、基准、代码或 trace；该条目获 16 个赞。

rss · Hugging Face Daily Papers · Dec 29, 04:46

**「为什么重要」** 工具调用 agent 的 guardrail 通常只做允许/拒绝的二元判定。若把一次违规转成模型可用的修正信号，直接关系到权限与编排 harness 的设计；摘要把顺序约束和数据值约束放在同一门语言里表达，是否提高任务完成率尚无证据。

**「可关注」** 可关注：把拒绝改写成反馈载荷，带上动作顺序与数据值关系，而不是只返回一个拒绝标记。摘要没有给出重试率或任务放弃率的数字，需等全文再判断。

**Tags**: `#permissions`, `#orchestration`, `#eval`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [EgoSandbox 提出日常例行记忆基准](https://huggingface.co/papers/2612.32646) ⭐️ 6.0/10

2026-12-29 Hugging Face 日报收录论文 EgoSandbox（编号 2612.32646），给出一个可扩展的评测框架：按可配置日程把已有第一视角录像合成为跨多天的日常历史，再自动生成基于原始记录的问答。作者的理由是，现有基准依赖录好的历史，例行流程固定、扩展成本高，因此留下一个问题：相似的日子不断累积时，记忆方法能否认出日常例行、发现偏离。所给摘要里没有实验结果、对比基线、代码或实现细节，该条目获 8 个赞同。

rss · Hugging Face Daily Papers · Dec 29, 04:46

**「为什么重要」** 记忆评测的瓶颈常在数据：真实长程录像固定、难扩样。EgoSandbox 把“日程可配置”和“自动出题”做成基准生成流程，指向的是区分相似例行并识别偏差这一具体能力；能力提升与否尚未有证据。

**「可关注」** 可关注：把评测样本的构造（日程合成 + 自动问答生成）与记忆方法解耦，是可复用的合成基准思路；前提是自动生成的题目真能区分相邻的相似日程。

**Tags**: `#memory`, `#eval`, `#benchmark`, `#multimodal`

---

<a id="item-agent-engineer-5"></a>
### [Chess with Astra and Fable: reasoning state in agent turns](https://alexandershov.github.io/playing-chess-with-astra-and-fable/) ⭐️ 5.5/10

A blog post, &quot;Playing chess with Astra and Fable,&quot; published December 28, 2026, and discussed on Hacker News. It covers LLM agents playing chess, and it surfaces model limitations and the need to preserve reasoning state across agent turns. The supplied material includes no article text, no official release, and no reproducible benchmark, and the domain is a small test case. Commenters say the declared results look weaker because the agent harness did not carry the model&\#x27;s reasoning between turns.

hackernews · NigelTufnel · Dec 28, 08:31 · [Discussion](https://news.ycombinator.com/item?id=51083908)

**「Why it matters」** If the comments are right, the reported drop in performance cannot be attributed solely to the model&\#x27;s chess ability; it also reflects how the harness stores and passes reasoning state from one turn to the next. That is a claim from the thread, not a verified finding from the article.

**「What to watch」** What to watch: whether your multi-turn agent loop preserves the model&\#x27;s reasoning between turns; one commenter attributes the degraded play to losing that state and points to an OpenAI cookbook example.

**「Comments」** Commenters disagree about what the experiment shows. One argues that the model has seen vastly more games and books than a grandmaster, yet it plays worse and makes illegal moves more often than a beginner, which suggests inefficient learning. Another attributes the result to reasoning state lost between turns. Others point to GPT chess leaderboards with Elo above 2000, and to GothamChess chatbot tournaments in which models in 2025 were weak but in 2026 a few were good. One commenter proposes a variant in which models must also judge whether an opponent&\#x27;s move is legal.

**Tags**: `#eval`, `#harness`, `#memory`

---

<a id="item-agent-engineer-6"></a>
### [NumericBridge：自动定位数值差异](https://huggingface.co/papers/2612.41334) ⭐️ 5.5/10

Hugging Face Daily Papers 收录论文 NumericBridge，提出一个开源框架，用于诊断并缓解 GPU 与 NPU 栈之间的数值差异，覆盖推理、监督微调和强化学习。给定一条自然语言请求，agent 可自行适配两套环境、运行实验、定位原因、实现并验证修复，再起草上游 PR。论文页面显示 15 次点赞；当前只公开摘要，没有仓库地址、复现实验或性能数据。

rss · Hugging Face Daily Papers · Dec 29, 04:46

**「为什么重要」** 把大模型搬到另一套 GPU 或 NPU 栈会改变预测和参数更新，跨软件版本复现、诊断这类差异耗时，缺少 NPU 经验的用户更难判断改哪里。论文摘要给出的是这一问题的定位与 agent 流程，实际效果尚未证实。

**「可关注」** 可关注：agent 自行改两套环境、跑实验定位差异，验证成本与修复可靠性仍是待观察项。

**Tags**: `#eval`, `#orchestration`, `#observability`, `#coding-agent`

---
{% endraw %}
