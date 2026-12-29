---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: zh
---

{% raw %}
> 从 157 条内容中筛选出 10 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">6条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [pydantic-ai v2.85.0 发布](#item-harness-arch-1) ⭐️ 7.3/10
2. [FastMCP v4.2.12 发布](#item-harness-arch-2) ⭐️ 5.5/10
3. [Agent Lightning 轻量 agentic RL 框架](#item-harness-arch-3) ⭐️ 5.0/10
4. [OmniParser 登上 GitHub 趋势榜](#item-harness-arch-4) ⭐️ 5.0/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Anthropic 移除 Claude 欺诈防护设备检查](#item-agent-engineer-1) ⭐️ 7.0/10
2. [Talk2Switch 语音任务切换基准](#item-agent-engineer-2) ⭐️ 6.0/10
3. [SteerGen 用 WO-TDL 提供纠错反馈](#item-agent-engineer-3) ⭐️ 6.0/10
4. [EgoSandbox 评测多日日常记忆](#item-agent-engineer-4) ⭐️ 6.0/10
5. [LLM 下棋实验暴露多轮状态问题](#item-agent-engineer-5) ⭐️ 5.5/10
6. [NumericBridge 用 agent 诊断数值差异](#item-agent-engineer-6) ⭐️ 5.5/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [pydantic-ai v2.85.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.85.0) ⭐️ 7.3/10

pydantic-ai v2.85.0 发布，这批改动集中在 agent 运行时的持久化状态、compaction、SubAgents 延迟加载和 MCP。\`DurableTraits.deferred\_replay\_patches\` 在 run 启动时按需询问能力加载；\`RunContext.run\_error\` 让 \`on\_deactivate\` 得知 run 如何结束。\`DynamicWorkflow\` 与 \`RepoContext\` 的 run-scoped 部分用 \`lifetime=&\#x27;run&\#x27;\` 跨 compaction 保留。运行中用 \`defer\_loading=True\` 加载的 \`SubAgents\` 可用任务控制，\`MCP\(include\_skills=True\)\` 把 MCP server 的 skills 作为可延迟加载能力提供。发布说明只列 PR 标题，未给出实现细节或破坏性变更说明。

github · dsfaccini · 12月28日 17:07

**「设计要点」** 能力可以延迟加载，并在 run 启动时按需解析；run-scoped 状态用 \`lifetime=&\#x27;run&\#x27;\` 跨过 compaction；清理钩子 \`on\_deactivate\` 读 \`run\_error\` 判断结束原因。

**「改了什么」** 相对上一版，本次改动包括：run-scoped 状态可跨 compaction 保留；延迟加载补丁可在 run 启动时按需回放；运行中加载的 SubAgents 具备任务控制；MCP server 的 skills 可延迟加载。

**标签**: `#runtime`, `#subagents`, `#mcp`, `#memory`, `#planning`

---

<a id="item-harness-arch-2"></a>
### [FastMCP v4.2.12 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.12) ⭐️ 5.5/10

FastMCP v4.2.12 发布，修复客户端已保存 OAuth 登录的 refresh token 安全问题：refresh token 现在与签发它的 token endpoint 一起保存，且只回送到该 endpoint。用 4.2.10 或更早版本保存的登录可能缺少来源信息，升级后需重新登录；传入 client\_id 时可设置 issuer= 跳过登录。4.2.11 保存的 token 必须删掉后重新登录；无人值守客户端无法完成浏览器登录，部署前应设置 issuer= 或重新登录。该版本还把 FastMCP 组件里的 FastAPI Depends\(function\) 参数改为注册时报错，并新增 AWSCognitoMCPProvider 与多签名算法 JWTVerifier\(algorithms=\[...\]\)。

github · github-actions\[bot\] · 12月28日 22:05

**「设计要点」** OAuth 客户端把 refresh token 与签发它的 endpoint 绑定，只向原 endpoint 回送；服务端对客户端未声明能力的输入请求返回 -32021，不再发出请求。FastAPI Depends\(function\) 不再被当作可由客户端填写的普通参数；需要依赖注入时改用 fastmcp.dependencies 的 Depends。

**「改了什么」** 调用 enable\(\)、disable\(\)、ctx.enable\_components\(\)、ctx.disable\_components\(\) 时，空 tags 或 components 集合不再被忽略，改成匹配不到任何组件；例如 disable\(tags=set\(\), components=\{&quot;tool&quot;\}\) 不再隐藏全部工具。停止 HTTP 服务器会先跑完 lifespan 清理再退出；代理共享后端连接时为每个客户端分别返回日志、进度和输入请求，无法区分归属时丢弃日志并拒绝输入请求；客户端未声明能力时，输入请求返回 -32021。

**标签**: `#mcp`, `#permissions`, `#tools`

---

<a id="item-harness-arch-3"></a>
### [Agent Lightning 轻量 agentic RL 框架](https://github.com/microsoft/agent-lightning) ⭐️ 5.0/10

microsoft/agent-lightning 进入 GitHub Trending，这是一个面向真实 harness 训练 agent 的轻量 Agentic RL 框架，采用 MIT 许可。README 称框架约 3,500 行，v1.0 完成整体重构，早于 v1.0 的版本移至单独分支。2026/11 新增 Score Centering 示例，覆盖数学推理，带 GRPO 与 score centering preset，并使用 INT8 推理与 INT4 Attention。以上是 README 级信息，没有代码路径或实现细节可对照。

rss · GitHub Trending Daily · 12月29日 04:46

**标签**: `#eval`, `#runtime`

---

<a id="item-harness-arch-4"></a>
### [OmniParser 登上 GitHub 趋势榜](https://github.com/microsoft/OmniParser) ⭐️ 5.0/10

GitHub Trending 日报收录 \`microsoft/OmniParser\`，属于趋势榜聚合条目，不是项目方发布。README 摘要写明：把界面截图解析为结构化元素，提升 GPT-4V 生成动作在界面区域上的落点准确度。仓库顶部挂出 V2 博客、Models V2 / V1.5 以及 HuggingFace Space Demo 链接。条目里没有版本号、更新日志或代码路径，无法判断相较上一版有何变化。

rss · GitHub Trending Daily · 12月29日 04:46

**标签**: `#tools`, `#planning`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Anthropic 移除 Claude 欺诈防护设备检查](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) ⭐️ 7.0/10

Anthropic 支持文档称，Claude Desktop 在 12 月 15–27 日对不到 10% 的 Free、Pro、Max、Ultra 账号运行了一项「欺诈防护」设备检查，现已移除该测试并删除所采集的数据。文档没有列出具体采集的字段，也没有给出单个用户确认自己是否在范围内的办法。该文档在 HN 上被讨论，前序两个线程分别有 768 和 245 条评论。

hackernews · matthieu\_bl · 12月29日 01:18 · [社区讨论](https://news.ycombinator.com/item?id=51097445)

**「为什么重要」** 官方公告确认客户端存在一段未公开说明的设备检查，并在测试结束后删除数据。对在开发机上装 Claude Desktop 的团队来说，采集范围和判定标准目前都不清楚，因此权限与合规评估缺少依据。

**「可关注」** 可关注：文档只给出「少于 10% 账号」这一条范围说明，没有可自查的判定方式；在受管开发机上部署桌面客户端时，可以把这类未事先说明的本地检查纳入权限与出网审计。

**「评论」** 评论普遍不满。有人指出文档只写了采集内容「包括」哪些，没有说明是否还有其他内容；有人引用了文档里「我的账号是否受影响」这一自问自答式小节，批评官方没有正面回答；还有人认为撤下只是因为已被发现，并提到没有道歉。也有人提醒「不到 10%」仍是大量账号，而且这项检查的目的并不是保护他的账号安全。

**标签**: `#permissions`, `#observability`, `#coding-agent`, `#privacy`

---

<a id="item-agent-engineer-2"></a>
### [Talk2Switch 语音任务切换基准](https://huggingface.co/papers/2612.37610) ⭐️ 6.0/10

Hugging Face Daily Papers 收录预印本《Speak, Plan, Switch》（页面显示 30 个赞）。作者提出 Talk2Switch 基准，包含 LIBERO-Goal-Switch 与 Audio-Switch 两部分，考察机器人在不重置环境的前提下按语音修改目标并切换任务。评测定义两个指标：Instruction Success Rate 检查修订目标是否达成、所有指定执行约束是否满足；Interaction Success Rate 检查任务管理动作或口头应答是否正确。文中还提出 SHINE，但摘要在此处截断，方法描述不完整；所给内容未确认代码、数据或复现结果。

rss · Hugging Face Daily Papers · 12月29日 04:46

**「为什么重要」** 作者称现有 VLA 任务切换方法缺少语音交互，音频条件机器人系统也少计交互历史与物理约束，两个指标的拆分针对的正是这一点。对做 agent 评测的人，可借的是这种计分方式，机器人结论本身则出自未经复现的预印本。

**「可关注」** 可关注：把目标达成、执行约束、交互管理动作分开计分，比只看最终状态更贴近多轮改需求的真实场景；但 SHINE 与指标实现细节不在摘要内，需等全文或代码确认。

**标签**: `#eval`, `#harness`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [SteerGen 用 WO-TDL 提供纠错反馈](https://huggingface.co/papers/2612.39241) ⭐️ 6.0/10

Hugging Face Daily Papers 收录预印本《SteerGen: Steering LLM agents with data-temporal policies》，提出声明式策略语言 WO-TDL，用来描述工具调用的动作顺序与数据值关系。它不只拦截违规动作，还在策略被违反后向 Agent 返回纠正性反馈，帮助模型修正错误。目前能获取的只有摘要：没有评测结果、基准、代码或执行轨迹数据可验证，页面显示 16 个赞。

rss · Hugging Face Daily Papers · 12月29日 04:46

**「为什么重要」** 现有护栏可能忽略动作的后续后果，拒绝时也常缺少修正线索，导致任务被放弃或错误重复。SteerGen 把重点放在拒绝之后给什么反馈；这一设计能否减少失败，摘要尚未给出证据。

**「可关注」** 可关注：WO-TDL 将动作顺序和数据值关系写入声明式策略；违规后的反馈是否足够具体、是否真能降低重复错误，仍需完整论文的评测与执行轨迹验证。

**标签**: `#permissions`, `#orchestration`, `#eval`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [EgoSandbox 评测多日日常记忆](https://huggingface.co/papers/2612.32646) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文《Towards Everyday Egocentric Assistants: Benchmarking Memory Across Recurring Daily Experiences》，提出 EgoSandbox。该框架按可配置日程，用已有录制拼接出多日第一人称视角历史，并自动生成有依据的问答，用来测试记忆方法能否在相似日程不断累积时识别日常惯例、发现偏差。作者指出，现有基准依赖固定录制历史，惯例难以改动，扩展成本高。摘要未给出实验结果、对比基线、代码，社区热度为 8 个赞。

rss · Hugging Face Daily Papers · 12月29日 04:46

**「为什么重要」** 该基准针对的是多日相似日程下的区分与偏差检测问题，场景偏窄，集中在智能眼镜和第一人称助手。用录制素材合成历史再自动生成问答，这种构造方式本身可以借鉴到记忆评测的扩展上；论文是否真的验证了记忆方法的表现，摘要里还看不到。

**「可关注」** 可关注：靠可配置日程拼接既有录制、再自动生成有依据问答，是一条低成本扩充记忆评测规模的路径；目前没有结果和代码可供核对。

**标签**: `#memory`, `#eval`, `#benchmark`, `#multimodal`

---

<a id="item-agent-engineer-5"></a>
### [LLM 下棋实验暴露多轮状态问题](https://alexandershov.github.io/playing-chess-with-astra-and-fable/) ⭐️ 5.5/10

Hacker News 上出现一篇博客《Playing chess with Astra and Fable》，记录让模型作为棋手对弈的实验，讨论集中在模型能力与 harness 两方面。帖子没有附带可复现的基准，也未说明具体版本与棋力数字，原文没有提供摘录，因此实验细节尚无法核实。评论者给出的解释是：对局之间没有正确保留模型的推理状态，导致表现大幅退化。另有评论指出，多家 LLM 国际象棋榜单近期已测到 2000 以上的 ELO；但这一说法与这篇实验本身是否已测得同样的水平无关。

hackernews · NigelTufnel · 12月28日 08:31 · [社区讨论](https://news.ycombinator.com/item?id=51083908)

**「为什么重要」** 做多轮 agent 的人会把这类实验当作 harness 的检验，而不是模型的判词：如果跨轮不把推理和局面记回上下文，测到的能力就会被 harness 缺陷拉低。上述解释只来自一条评论，帖子未确认这是失分原因。

**「可关注」** 可关注：对局这类长程多轮任务里，先把上一轮推理、走法与工具结果完整写回上下文，再做能力评估；同时，可以让模型判定对手走法是否合法，以检查它是否真正掌握规则。

**「评论」** 分歧在归因：有评论认为模型见过的棋局和书籍远超特级大师，棋力却更差，还常见非法走法，说明学习方法本身效率低；反驳一方则称，这是未保留轮次间推理造成的性能下降。还有人补充，现有 LLM 棋力榜已测到 2000 以上 ELO；也有评论设想，让模型同时判断对手的走法是否合法。

**标签**: `#eval`, `#harness`, `#memory`

---

<a id="item-agent-engineer-6"></a>
### [NumericBridge 用 agent 诊断数值差异](https://huggingface.co/papers/2612.41334) ⭐️ 5.5/10

Hugging Face Daily Papers 收录 NumericBridge，一个开源框架，用来诊断并修复现有 GPU 与 NPU 栈之间在推理、SFT 和 RL 中的数值差异。按摘要描述，用户给出一条自然语言请求后，agent 会自行适配两侧环境、跑实验、定位原因、实现并验证修复，最后起草一份上游 PR。框架同时提出建立一个由开发者扩展的开源社区。当前只有摘要可用，没有代码仓库、复现实验、性能数据或架构细节，该条目获 15 个赞，实际效果尚未验证。

rss · Hugging Face Daily Papers · 12月29日 04:46

**「为什么重要」** 模型跨 GPU/NPU 栈迁移时，预测结果和参数更新会变；对不熟悉 NPU 的用户，差异出现后难以判断该改什么。NumericBridge 把这一流程交给 agent 编排，覆盖推理、SFT 和 RL 三类场景，方向对 infra 与 agent 工程都有参考价值，但摘要未给出修复是否可复现的证据。

**「可关注」** 可关注：跨栈数值差异的排查目前多靠人工比对版本与算子行为；这套框架把环境适配、实验和 PR 起草交给 agent，但摘要未说明验证标准与失败情形，落地前需自行确认真实 GPU/NPU 环境中的稳定性。

**标签**: `#eval`, `#orchestration`, `#observability`, `#coding-agent`

---
{% endraw %}
