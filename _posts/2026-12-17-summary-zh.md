---
layout: default
title: "Horizon Summary: 2026-12-17 (ZH)"
date: 2026-12-17
lang: zh
---

{% raw %}
> 从 206 条内容中筛选出 12 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">6条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [ADK Python v2.17.0 发布](#item-harness-arch-1) ⭐️ 8.3/10
2. [pydantic-ai v2.82.0 发布](#item-harness-arch-2) ⭐️ 6.8/10
3. [Graphiti v1.0.0 发布](#item-harness-arch-3) ⭐️ 6.8/10
4. [OpenAI 发布 Codex 插件示例仓库](#item-harness-arch-4) ⭐️ 6.0/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Gemini Live 双模型发布](#item-agent-engineer-1) ⭐️ 7.0/10
2. [Gemini Titanium 面向网络防御](#item-agent-engineer-2) ⭐️ 6.8/10
3. [Cognition 收购 Zellic 与 V12](#item-agent-engineer-3) ⭐️ 6.3/10
4. [Toy Challenge 视觉智能体动作评测](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Looped LM 的循环多在细化预测](#item-agent-engineer-5) ⭐️ 5.5/10
6. [Sage Evolve 自演化后训练框架](#item-agent-engineer-6) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [Anthropic：4.3 万 Agent](#item-ai-daily-1) ⭐️ 5.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [ChatGPT Dot 开放 dotmail 邮箱](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [ADK Python v2.17.0 发布](https://github.com/google/adk-python/releases/tag/v2.17.0) ⭐️ 8.3/10

Google ADK Python 发布 v2.17.0。ClassifierNode 支持一次调用批量分类多个问题，GeminiDecisionsClassifier 接入 Vertex AI Decisions API 并默认使用 gemini-decision-2；to\_mcp\_server 可将完整 App 导出为 MCP 服务器，Live 会话状态变化时直接重建并推送系统指令与工具，无需重连。版本新增 FsspecArtifactService 签名 URL 与 BaseEnvironment.release\(\)，同时收紧 A2A 文件 URI、OAuth2 恢复校验和沙箱绑定权限，多 agent 后段开销降低 9–16%。

github · gao-yuhan · 12月17日 00:11

**「设计要点」** 分类器把动态问题与自定义路由合并成单次 ClassifierNode 调用；Live 上下文更新在状态变化或回合结束时重建并推送指令与工具，不中断连接。权限上，A2A 文件 URI 默认降级为文本占位，AgentEngineSandboxCodeExecutor 的沙箱绑定移入进程内存并忽略 session.state 预置值；ModelArmorPlugin 配置输出筛查时先缓冲 SSE 分块再统一审查。

**「改了什么」** 相比 v2.16.1，新增分类器批量提问、App 导出 MCP、Live 会话上下文热更新、fsspec 认证与签名 URL 及环境资源释放。默认行为收紧：A2A 文件 URI 默认拒绝且嵌套 URI 被剥离，OAuth2 自定义恢复需回传 state，沙箱绑定不再从 session.state 读取且跨副本共享需显式配置；GeminiDecisionsClassifier 默认模型改为 gemini-decision-2，GCS 保存要求 gcsfs &gt;= 2026.12.0。

**标签**: `#runtime`, `#mcp`, `#subagents`, `#planning`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [pydantic-ai v2.82.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.82.0) ⭐️ 6.8/10

pydantic-ai v2.82.0 发布，新增指令溯源、Rubric 显式声明、耐久引擎一致性测试和后台工具调用追踪。指令的 authority 改存为 source，并由 source 推导 authority；整数不再隐式推断为决策模型 rubric，需用 Rubric\(\) 或 UseAsRubric 显式标注。公开 DurableEngineSuite 与能力用例，第三方耐久引擎可自行声明支持项并接入测试。另新增 user\_id 运行参数、DynamicCapability\(per\_run\_step=True\) 和 RunContext.attributed\_to。

github · dsfaccini · 12月16日 21:33

**「设计要点」** 耐久引擎测试改为能力用例与引擎支持声明并存：用例在 pydantic\_ai.capabilities.conformance 和 pydantic\_ai\_harness.conformance 公开，引擎侧按能力声明支持项。可观测性上，BackgroundTools 调用真实执行被纳入 run span，gen\_ai.system\_instructions 按每条指令一个 text part 记录，并标出贡献者。

**「改了什么」** InstructionDeltaPart 的 authority 改为从 source 推导；Rubric 与 UseAsRubric 显式化，弃用整数推断；公开 DurableEngineSuite；新增 user\_id、per\_run\_step 动态能力、RunContext.attributed\_to。工具或输出重试耗尽时抛出 ToolRetriesExceeded、OutputRetriesExceeded，默认限制接近 request\_limit 时发出 RequestLimitApproachingWarning。

**标签**: `#runtime`, `#tools`, `#eval`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [Graphiti v1.0.0 发布](https://github.com/getzep/graphiti/releases/tag/v1.0.0) ⭐️ 6.8/10

Graphiti 发布 v1.0.0，固化构建与查询时序知识图的公开 API，并从 1.0 起采用 semver：破坏性变更只出现在新主版本；0.32.x 只接收 CVE 安全补丁，更早的 0.x 不再维护。该版本要求 Python 3.11 及以上，安装命令为 \`pip install &\#x27;graphiti-core==1.0.0&\#x27;\`。迁移指南与面向 coding agent 的迁移 prompt 一并提供，但 group ID 与数据库迁移需自行评审、自行规划。

github · prasmussen15 · 12月16日 21:49

**「设计要点」** 摄取与维护逻辑移入 driver operations，自定义 driver 必须实现 \`search\_ops\`、\`graph\_ops\` 等操作属性，旧接口与钩子已删除。FalkorDB 为每个 group 使用独立图，因此空 group ID 的存量记录需在升级前归到具名 group，原先使用 FalkorDB 默认图的用户可传 \`\_\` 继续复用 \`default\_db\`。

**「改了什么」** 破坏性变更集中在 API 收敛：\`search\(\)\`、\`search\_\(\)\`、\`\_search\(\)\` 合并为 \`search\(query, group\_ids=\[GROUP\_ID\], scope=...\)\`，返回 \`SearchResults\`，需要事实列表时读 \`.edges\`，\`query\` 之后参数为 keyword-only；节点与边操作进入独立命名空间，例如 \`graphiti.nodes.entity.get\_by\_uuid\(uuid, group\_id=GROUP\_ID\)\`；建图改为传入预先创建的 \`graph\_driver\`；\`llm\_client=\` 与 \`prompt\_library=\` 换成 \`llm\_runtime=\`，旧 prompt library 移除。群组不再可省略：写入、按 UUID 读取、更新、删除要求非空 \`group\_id\`，list 与 search 要求非空 \`group\_ids\`。社区构建从 \`add\_episode\(update\_communities=True\)\` 改为写入后调用 \`build\_communities\(group\_ids=\[GROUP\_ID\]\)\`；导入库不再加载 \`.env\`。Groq client、Groq extra 与 Python 3.10 支持移除；默认模型改为 \`gpt-6-luna\`、\`gemini-3.6-flash\`，Gemini embedder 默认 \`gemini-embedding-001\`，切换 embedding 模型需重算已有数据。新增实体与边类型层级：用 \`\_\_parent\_entity\_type\_\_\`、\`\_\_parent\_edge\_type\_\_\` 声明父类型，父标签保留在节点上，按 \`Person\` 过滤也能命中 \`Employee\`；同时支持按 UUID 与 group ID 更新实体节点、实体边与 episode，改名或改写事实会重新生成 embedding。

**标签**: `#memory`, `#api`, `#migration`, `#release`

---

<a id="item-harness-arch-4"></a>
### [OpenAI 发布 Codex 插件示例仓库](https://github.com/openai/plugins) ⭐️ 6.0/10

openai/plugins 登上 GitHub 每日 trending，仓库收录一批 Codex 插件示例。每个插件放在 plugins/ 下，必须带 .codex-plugin/plugin.json 清单，可选挂 skills/、.app.json、.mcp.json、插件级 agents/、commands/、hooks.json、assets/ 等文件。默认市场配置位于 .agents/plugins/marketplace.json，指向标准 plugins/ 目录。原文提到 API key 登录用户使用另一个市场入口，但正文在此截断，仓库没有版本号、变更日志或发布说明。

rss · GitHub Trending Daily · 12月17日 03:22

**「设计要点」** 扩展模型由清单驱动：plugin.json 声明插件，技能、MCP 配置、子代理、命令和钩子按约定挂到同级目录。marketplace.json 充当注册表，把插件目录组织成市场，并按登录方式区分市场入口。

**标签**: `#tools`, `#mcp`, `#subagents`, `#runtime`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Gemini Live 双模型发布](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) ⭐️ 7.0/10

Google 发布 Gemini Live Duplex 1 和 Gemini Live 1 两款实时语音模型。Duplex 1 可通过 Google AI Studio 或 Live Interactions API（gemini-live-duplex-1）接入，支持 WebRTC/WebSocket、异步工具调用和 Google Search grounding；Live 1（gemini-live-1）面向生产语音 agent 升级，已在 Google AI Studio 和 Gemini API 提供。Google 还列出发者文档、模型对比指南和定价。材料未包含基准测试或生产性能数据。

hackernews · acossta · 12月16日 20:07 · [社区讨论](https://news.ycombinator.com/item?id=50925298)

**「为什么重要」** 这次发布把实时语音、异步工具调用和 Search grounding 放进同一套 API，并区分试验用与生产用模型。对正在选型语音 agent 的团队，这是新的候选；实际延迟与稳定性仍要看后续数据。

**「可关注」** 可关注：实时语音 API 已支持异步工具调用和 Search grounding，但公告未给基准或生产性能数据，实际延迟与稳定性仍待验证。

**「评论」** 评论里的体验反馈不一致：有人称对话数分钟后音频开始延迟、屏幕转录领先数句，怀疑是 AI Studio 的 UI 问题；也有人称体验尚可。另有用户用外放复现模型自问自答，称它无法隔离自己的声音。

**标签**: `#voice-agents`, `#tool-calling`, `#realtime-api`, `#api`

---

<a id="item-agent-engineer-2"></a>
### [Gemini Titanium 面向网络防御](https://deepmind.google/blog/advancing-frontier-cyber-defense-with-gemini-titanium/) ⭐️ 6.8/10

Google DeepMind 于 2026 年 12 月 16 日发布博客文章《Advancing frontier cyber defense with Gemini Titanium》。材料只有标题与链接，正文、模型能力、基准数据和开放范围均未提供，所以「前沿网络防御」具体指什么仍无法核实。社区评论关注的焦点并不是模型能力，而是访问门槛：文中提到多数网络安全模型需要申请和审核。

rss · Google DeepMind · 12月16日 16:00

**「为什么重要」** 安全方向的专用模型若真能落地，会影响做 coding agent 和安全 agent 的人；但现有材料无法证实 Gemini Titanium 发布了什么、谁能用。读者若关心这一点，需要回原文确认能力范围与准入门槛。

**「可关注」** 可关注：评论者反复提到，这类模型需要申请与审核，同时「滥用风险」的界定也很模糊，甚至可能把逆向工程排在渗透测试之前；对小团队来说，这会直接决定能否拿到模型，以及拿到后该怎么用。

**「评论」** 评论者 r1ch 质疑把逆向工程列为比渗透测试更危险的做法，认为 defender 需要几分钟内解出恶意脚本的影响，而这正是模型擅长的事。fabitosh、quibono、hn\_submit 指向另一个共识性问题：访问要经过申请和审核，目标似乎是大机构与所谓「信任客户」，小团队难以判断该不该跟进。

**标签**: `#security`, `#frontier-models`, `#google-deepmind`

---

<a id="item-agent-engineer-3"></a>
### [Cognition 收购 Zellic 与 V12](https://cognition.ai/blog/zellic-joining-cognition) ⭐️ 6.3/10

Cognition 宣布收购安全研究公司 Zellic 及其自主安全系统 V12。Cognition 称，未来 6–12 个月，网络安全将是最紧迫的威胁，因此需要为恶意 agent 持续攻击端点与系统的局面做准备。Zellic 过去五年专注于加密与软件安全；V12 源自 Zellic 的 DARPA AI Cyber Challenge 研究。Cognition 表示，相关能力将用于 Devin Security，包括 Devin Red Teaming。公告未给出架构、代码、基准或性能数据。

rss · Cognition Blog · 12月16日 17:00

**「为什么重要」** 自主漏洞研究能力被并入 Devin 产品线，对做 coding agent 的读者，这是观察安全 agent 产品化进展的一个节点。公告只交代团队来源与能力归属，尚无技术细节或验证材料。

**「可关注」** 可关注：V12 以漏洞发现战绩被介绍，公告未给架构、代码、基准或性能数据；这类自主安全 agent 的能力边界还需后续材料验证。

**标签**: `#coding-agent`, `#orchestration`, `#security`, `#permissions`

---

<a id="item-agent-engineer-4"></a>
### [Toy Challenge 视觉智能体动作评测](https://huggingface.co/papers/2612.26079) ⭐️ 6.0/10

Hugging Face Daily Papers 收录基准 Toy Challenge，共 107 个交互任务。它用四层分类把「信息使用」与「信息获取」拆开：L1 感知识别可见属性，L2 控制执行精确动作，L3 探索揭示隐藏状态，L4 归纳从反馈推出可复用规则。作者指出，现有基准要么只测被动感知、不涉及操作，要么把基本动作与领域知识、长程规划、机器人实体绑定在一起，因此基础动作能力长期被混在一起测。目前公开的只有截断摘要，没有结果、代码或数据集链接，该条目仅 1 个 upvote，也没有评论。

rss · Hugging Face Daily Papers · 12月17日 00:00

**「为什么重要」** 给需要动手而非只作答的 agent 做评测，缺的正是这种把感知、控制、探索、归纳分开计分的题目集；被动 VQA 基准测不出这些能力。是否真能区分模型强弱，要等完整论文和结果出来才能说。

**「可关注」** 可关注：设计动作型 eval 时，可以把「看得见」与「拿得动」拆成独立档位，避免长程规划把基础动作的失败掩盖或放大。

**标签**: `#eval`, `#visual-agents`, `#benchmark`

---

<a id="item-agent-engineer-5"></a>
### [Looped LM 的循环多在细化预测](https://huggingface.co/papers/2612.25599) ⭐️ 5.5/10

Hugging Face Daily Papers 收录论文《Do Loops Count as Reasoning Steps?》，考察 looped 预训练语言模型每次循环的计算性质。这类模型通过重复应用共享的 Transformer 层块扩展 test-time 计算。作者检查开源权重模型逐次循环后的 next-token 预测与隐状态，并干预隐状态。结果显示循环与推理步骤并非一一对应：在每个被测试的模型里，后续循环在 42% 到 68% 的生成 token 上保留原有 top-1 并抬高其概率，只在 3% 到 22% 上替换 top-1。推理精度增益在默认循环数附近饱和；最可能的 next-token 无论隐状态是收敛、漂移还是循环，都会稳定下来。给出的摘要文本末尾提到后期循环仍在构建表示，但在此处截断。该条目在 HF 上只有 1 个 upvote，材料中未见代码或官方博客。

rss · Hugging Face Daily Papers · 12月17日 00:00

**「为什么重要」** looped 模型把更多循环当作增加 test-time 计算的手段，已有工作默认额外循环能换来推理收益。这篇论文的逐循环统计给出了实测限制：多数循环只提高已有预测的概率，更少改变预测本身，且精度增益在默认循环数附近就已经饱和。属于可复核的机制观察；相关影响尚未经复现验证。

**「可关注」** 可关注：论文用逐循环的 top-1 替换率、概率提升幅度和隐状态干预来判断一次循环是否还在改变预测，这套测量方式可用来检验“多循环等于多推理”的假设。

**标签**: `#inference`, `#test-time-compute`, `#interpretability`, `#architecture`, `#eval`

---

<a id="item-agent-engineer-6"></a>
### [Sage Evolve 自演化后训练框架](https://huggingface.co/papers/2612.24800) ⭐️ 5.5/10

Hugging Face Daily Papers 于 2026 年 12 月 17 日收录 Sage Evolve，页面显示 36 个赞。该框架采用双环架构：一个环做模型优化，另一个环做动态能力观察；观察结果会持续调整训练优先级，而其中的评估组件 Sage Atlas 独立于训练反馈自行演化。设计上把评估从固定测试集改为动态题库，从单一评测改为能力矩阵，并从白盒暴露改为黑盒隔离，辅以因果一致性检查、固定锚点和分版本记录的 arc（原文截断）。摘要未给出基准结果、实现细节或代码链接，因此所称开源与有效性尚未核实。

rss · Hugging Face Daily Papers · 12月17日 03:22

**「为什么重要」** 对做 eval harness 的团队来说，把评估演化与训练反馈解耦，是防止题库泄漏和评分规则被过度适配（rubric gaming）的一种具体机制。该框架是否优于静态基准，目前没有可复现数据支撑。

**「可关注」** 可关注：动态题库若要独立于训练反馈演化，需要版本化记录和固定锚点来保证跨轮次可比；在拿到源码与基线对比前，这套做法仍只是设计主张。

**标签**: `#eval`, `#orchestration`, `#harness`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Anthropic：4.3 万 Agent](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651081103&amp;idx=2&amp;sn=1b67ebd1fc90ac938ca1f70d485afd06) ⭐️ 5.0/10

机器之心报道称，Anthropic 一份内部研究报告显示，截至 2026 年 10 月，其最常用的 Agent 平台上同时运行约 4.3 万个 Agent，公司员工约 5300 人；自 2025 年底以来，Agent 工作时长增长约 500 倍。报道称，研究团队中位员工每日峰值并发 Agent 从 3 月的 3 个升至 10 月的 10 个，前 10% 至少 50 个；处于 10 人以上团队的 Agent 占比从约 1% 升至 72%。报道中的对比实验还称，100 个 Agent 的团队在相同任务水平下比 10 个 Agent 的团队仅多消耗 14% Token，完成快约 10 倍。机器之心未附 Anthropic 官方报告或一手链接，上述数字暂时无法独立核对。

rss · 机器之心 · 12月16日 13:43

**「为什么重要」** 报道里的关键变化是 Agent 开始组队：人类只对接一个协调 Agent，由它拆任务、分发并汇总结果；内部公开频道中，3 月有 97% 的消息至少一方是人类，10 月有 99.3% 的消息至少一方是 Agent，人与人之间的公开消息基本没变。对做 harness 的团队，调度、消息路由和跨团队审批随之变成独立问题。

**「可关注」** 报道中的常驻协调 Agent 负责管理中央数据库访问，其他团队大规模读取前先向它报备，只有规模特别大的请求才上报人类负责人。

**标签**: `#industry`, `#lab`, `#agent`, `#product`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [ChatGPT Dot 开放 dotmail 邮箱](https://www.v2ex.com/t/1265240#reply30) ⭐️ 5.0/10

V2EX 用户称，ChatGPT Dot 可设置 @dotmail.com 邮箱；前缀可用 1–30 位纯数字，有人已抢注一个 3 位数字。该设置此前只对 Pro 及以上套餐开放，现在正分批下放给 Plus 用户，免费用户不可用。设置方法是在 Dot 聊天里说「给你自己设置一个邮箱」。每个 Dot 只能设置一次，设置后不可修改；材料未提供官方公告、名额或截止时间。

rss · V2EX Hot · 12月16日 09:19

**「为什么重要」** 对 Plus 用户，这是此前仅限 Pro 及以上套餐的设置权限开始下放。每个 Dot 只能设置一次且不可修改，前缀需要一次确定。

**「可关注」** 可关注：@dotmail.com 前缀支持 1–30 位纯数字，但每个 Dot 只能设置一次且不可修改，免费用户不可用。开放状态来自 V2EX 用户转述，缺官方公告与截止时间。

**标签**: `#promo`, `#limited-free`, `#plus-perk`

---
{% endraw %}
