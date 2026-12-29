---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: zh
---

{% raw %}
> 从 178 条内容中筛选出 11 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">6条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [pydantic-ai v2.85.0 发布](#item-harness-arch-1) ⭐️ 6.8/10
2. [FastMCP v4.2.12 发布](#item-harness-arch-2) ⭐️ 5.5/10
3. [agent-lightning 登上趋势榜](#item-harness-arch-3) ⭐️ 5.0/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [SteerGen 提出 WO-TDL](#item-agent-engineer-1) ⭐️ 6.0/10
2. [Anthropic 移除反欺诈测试](#item-agent-engineer-2) ⭐️ 5.5/10
3. [Astra 与 Fable 的 LLM 象棋实验](#item-agent-engineer-3) ⭐️ 5.5/10
4. [Chronicle 提出双脑语音评测框架](#item-agent-engineer-4) ⭐️ 5.5/10
5. [NumericBridge 数值差异诊断](#item-agent-engineer-5) ⭐️ 5.5/10
6. [GLM-5.4 登上 HF 趋势榜](#item-agent-engineer-6) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [DRBench Pro 区分调研广度与深度](#item-ai-daily-1) ⭐️ 5.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [Fizland 免费零鉴权 MCP 数据服务](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [pydantic-ai v2.85.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.85.0) ⭐️ 6.8/10

pydantic-ai 发布 v2.85.0，补上延迟加载、压缩边界和运行级状态的几项运行时能力。\`DurableTraits.deferred\_replay\_patches\` 在运行开始时请求按需加载的能力，延迟组内的能力也在请求范围内；\`SubAgents\` 以 \`defer\_loading=True\` 中途加载后可用任务控制。\`DynamicWorkflow\` 和 \`RepoContext\` 的运行级部分通过 \`lifetime=&\#x27;run&\#x27;\` 跨 compaction 保留；\`MCP\(include\_skills=True\)\` 把 MCP server skills 作为延迟能力提供。状态接口上，\`ReportStaleFiles\` 移到 \`StatePart\`，\`Memory\` 快照以 \`MemoryState\` 从 \`get\_state\` 暴露。

github · dsfaccini · 12月28日 17:07

**「设计要点」** 能力加载与运行生命周期分开处理：按需能力可在运行开始或中途以 deferred 方式载入，运行级状态挂在 \`lifetime=&\#x27;run&\#x27;\` 上越过 compaction 边界，子代理每次运行的状态移到 \`CapabilityState\`。

**「改了什么」** 本版新增 \`DurableTraits.deferred\_replay\_patches\`、延迟加载 \`SubAgents\` 的任务控制、\`MCP\(include\_skills=True\)\` 技能延迟暴露，以及 \`lifetime=&\#x27;run&\#x27;\` 跨压缩保留；\`ReportStaleFiles\` 移到 \`StatePart\`，\`Memory\` 快照改由 \`MemoryState\` 暴露。修复父运行 \`usage\_limits\` 未约束自带 \`usage\_limits\` 的 \`SubAgent\`、被中断轮次未读的 steering 内容未随下一提示发送等问题；\`for\_run\` 读写 \`CapabilityState\` 现在告警，下一主版本转为错误。

**标签**: `#runtime`, `#subagents`, `#mcp`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [FastMCP v4.2.12 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.12) ⭐️ 5.5/10

FastMCP v4.2.12 发布，修复客户端 OAuth 登录的 refresh token 作用域问题：每个 refresh token 与签发它的 token endpoint 绑定，只发回该端点。升级后，4.2.10 及更早版本保存的登录可能要求重新登录；4.2.11 保存的 token 需删除再登录；无人值守客户端应设置 \`issuer=\` 或先完成登录。该版本还让 FastAPI \`Depends\(function\)\` 参数在组件注册时报错，新增 \`AWSCognitoMCPProvider\` 和 \`JWTVerifier\(algorithms=\[...\]\)\`，HTTP 服务器停止时等待 lifespan 清理。

github · github-actions\[bot\] · 12月28日 22:05

**「设计要点」** 权限上把 refresh token 的作用域收紧到签发端点；FastAPI 依赖不再被当作客户端可填参数，未声明的输入请求改为返回错误 \`-32021\` 与缺失能力。

**「改了什么」** 相对上一版，客户端 OAuth 令牌存储加入签发端点绑定；FastAPI \`Depends\(function\)\` 参数不再注册为可调用参数，\`FileSystemProvider\` 会丢弃该文件并记录警告。\`enable\(\)\`/\`disable\(\)\` 的空 \`tags\` 或 \`components\` 集合改为不匹配任何组件；HTTP 服务器收到停止信号后等待 lifespan 清理；代理为共享后端连接的客户端隔离日志、进度和输入请求，无法归属时丢弃日志并拒绝输入请求。

**标签**: `#mcp`, `#permissions`, `#tools`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [agent-lightning 登上趋势榜](https://github.com/microsoft/agent-lightning) ⭐️ 5.0/10

GitHub Trending 收录 microsoft/agent-lightning。该项目定位轻量 agentic RL 框架，README 称约 3,500 行代码，用真实 harness 训练 agent；v1.0 已完成整体重构，v1.0 之前的版本保留在旧分支。2026 年 11 月发布数学推理用的 Score Centering 示例，含 GRPO 与 score centering 预设、INT8 推理及 INT4 Attention。所给条目只有 README 概述，未附实现细节。

rss · GitHub Trending Daily · 12月29日 04:32

**标签**: `#eval`, `#runtime`, `#tools`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [SteerGen 提出 WO-TDL](https://huggingface.co/papers/2612.39241) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-29 收录 SteerGen 论文，提出声明式策略语言 WO-TDL（write-once temporal data logic），用于表达多步工具调用中动作顺序及数据值之间关系的规则。作者称，现有 guardrail 会漏掉动作的后续后果，拒绝后也缺少指引，模型难以纠错，容易放弃任务或重复犯错。该工作据此用纠正性反馈引导模型避开这些失败。该条目获 16 次投票；当前材料仅为截断摘要，没有代码、完整评测数据或可复现的 benchmark 结果，影响尚无法验证。

rss · Hugging Face Daily Papers · 12月29日 04:32

**「为什么重要」** 对做 agent harness 的人来说，它与权限和护栏设计直接相关：策略检查要覆盖多步工具调用的时序与数据关系，并在拒绝后给出可用的纠正反馈。是否真能减少重复错误，目前没有可复现评测支撑。

**「可关注」** 可关注：把策略检查从单步拦截扩展到多步时序与数据关系，并让拒绝携带纠正反馈，而非只返回失败。

**标签**: `#harness`, `#permissions`, `#orchestration`, `#guardrails`, `#agents`

---

<a id="item-agent-engineer-2"></a>
### [Anthropic 移除反欺诈测试](https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude) ⭐️ 5.5/10

Anthropic 支持文档称，一项反欺诈测试在 12 月 15–27 日运行于不到 10% 的 Claude Desktop 账号，覆盖 Free、Pro、Max 和 Ultra。文档称测试收集的数据正在删除，但没有说明具体实现，也未回答单个账号是否被纳入。HN 评论主要批评披露方式与同意流程。

hackernews · matthieu\_bl · 12月29日 01:18 · [社区讨论](https://news.ycombinator.com/item?id=51097445)

**「为什么重要」** 这关系到 Claude Desktop 的客户端权限与遥测边界，也影响开发者对 agent 客户端数据采集的信任。已发生的是测试结束与数据删除；测试细节和用户影响仍未公开。

**「可关注」** 可关注：若客户端遥测无法让用户核查自己是否被纳入，比例声明「不到 10%」难以支撑信任判断。

**「评论」** HN 评论质疑文档用「不到 10%」回避「我的账号是否被纳入」，并批评缺少道歉或承认错误；一名用户称因此考虑取消订阅。部分评论者称该测试为木马或恶意软件，此类说法来自评论，材料未证实。

**标签**: `#permissions`, `#observability`, `#coding-agent`

---

<a id="item-agent-engineer-3"></a>
### [Astra 与 Fable 的 LLM 象棋实验](https://alexandershov.github.io/playing-chess-with-astra-and-fable/) ⭐️ 5.5/10

Hacker News 上出现一篇个人实验记录，作者与两个模型 Astra、Fable 对弈象棋，讨论集中在两点：模型会走出非法着法，以及跨轮次保留模型推理状态对棋力的影响。帖子没有可读的正文，只能依据讨论区判断内容，具体对局数、模型版本与胜负数据无法核实。讨论者 r3muxd 认为该实验没有正确保留轮次间的推理状态，因此棋力被大幅削弱。

hackernews · NigelTufnel · 12月28日 08:31 · [社区讨论](https://news.ycombinator.com/item?id=51083908)

**「为什么重要」** 这是一次业余对弈实验，不是正式基准或产品发布，但它把两个与 harness 相关的变量放到了台面上：非法着法的出现频率，以及轮次之间是否保留推理状态。讨论者对结果成因的判断并不一致，尚无数据把差距归因到任一因素。

**「可关注」** 可关注：在多轮交互中是否把模型上一轮的推理状态传回上下文，可能比模型本身更能左右表现，值得在你的 harness 里作为可控变量验证。

**「评论」** 分歧明显：RivieraKid 认为象棋暴露了这类模型的学习效率短板——见过的棋局与棋书远超特级大师，走子却更差、非法着法也更多；yewenjie 列出多个 LLM 象棋榜单，称近期已有 ELO 超过 2000 的成绩；r3muxd 则把性能下降归因于推理状态没有正确保留。gus\_massa 提到 GothamChess 组织的聊天机器人锦标赛，称 2025 年参赛模型偏弱，2026 年的部分模型已相当不错。

**标签**: `#eval`, `#harness`, `#memory`

---

<a id="item-agent-engineer-4"></a>
### [Chronicle 提出双脑语音评测框架](https://huggingface.co/papers/2612.41890) ⭐️ 5.5/10

Chronicle 论文提出一套面向双脑语音智能体的统一框架，覆盖数据合成、后训练与评测；系统由实时全双工前脑和异步通用后脑协同。配套的 WavAgentBench 含 1,007 个实时沙箱实例，其中 749 个单轮快照、258 个端到端任务，覆盖代码与通用领域。评测采用 harness-agnostic 设计，可分别评估独立前脑、单 harness 下的跨模型泛化，以及完整系统在直接对话、本地工具调用和异步委派中的表现。提供的摘录未给出评测结果或代码证据，具体效果尚不清楚。

rss · Hugging Face Daily Papers · 12月29日 00:00

**「为什么重要」** 它把独立前脑、跨模型泛化和完整系统拆成三类评测，可定位问题来自模型能力还是编排链路。材料未给出结果，实际诊断效果仍待验证。

**「可关注」** 可关注：WavAgentBench 的 harness-agnostic 评测接口，以及 749 个单轮快照和 258 个端到端任务的分层设计，是否能让双脑语音系统分别暴露前脑、后脑与异步委派环节的问题。

**标签**: `#eval`, `#orchestration`, `#harness`, `#voice-agents`, `#benchmark`

---

<a id="item-agent-engineer-5"></a>
### [NumericBridge 数值差异诊断](https://huggingface.co/papers/2612.41334) ⭐️ 5.5/10

HF Daily Papers 收录预印本 NumericBridge，提出一个开源框架，用于诊断并缓解 LLM 在现有 GPU 与 NPU 栈之间迁移时的数值差异，覆盖推理、SFT 和 RL。摘要称，用户给出单条自然语言请求后，agent 可自行适配两套环境、运行实验、定位原因、实现并验证修复，再起草上游 PR。当前材料只有摘要，未给仓库链接、作者机构或基准数据，效果尚未核实；该条目获 15 个赞。

rss · Hugging Face Daily Papers · 12月29日 04:32

**「为什么重要」** 跨 GPU 与 NPU 的数值差异直接影响推理和训练结果的可比性，复现与定位又耗时。该工作尝试把诊断和修复交给 agent，但摘要未提供可核查的基准与代码。

**「可关注」** 可关注：agent 自主适配环境、跑实验、定位数值差异，再验证修复并起草 PR 的完整链路，能否在公开仓库和基准上复现。

**标签**: `#eval`, `#coding-agent`, `#orchestration`, `#harness`, `#observability`

---

<a id="item-agent-engineer-6"></a>
### [GLM-5.4 登上 HF 趋势榜](https://huggingface.co/zai-org/GLM-5.4) ⭐️ 5.5/10

Hugging Face 趋势榜出现 zai-org/GLM-5.4，条目为 text-generation 模型，trendingScore 968，likes 1230。仓库标签含 transformers、safetensors、glm\_loop、conversational、en/zh/ar，并挂 arXiv:2602.15763。榜单条目本身未给出基准成绩、上下文长度、许可或价格，也没有 agent 与代码能力说明。

rss · Hugging Face Trending Models · 12月29日 04:32

**「为什么重要」** zai-org 新模型上架属已发生的事实，arXiv 编号说明背后有技术报告。技术细节目前只停留在榜单元数据，尚未证实。

**「可关注」** 可关注：标签里的 glm\_loop 与 arXiv:2602.15763 是仅有的技术线索；要判断它是否值得接入，得打开 model card 与论文确认基准、上下文长度和许可。

**标签**: `#coding-agent`, `#open-weights`, `#model-release`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [DRBench Pro 区分调研广度与深度](https://mp.weixin.qq.com/s?__biz=MzIwMTc4ODE0Mw==&amp;mid=2247724953&amp;idx=2&amp;sn=fd696973e1847679cff8ccfcebfc9376) ⭐️ 5.0/10

浙江大学与腾讯提出 DRBench Pro，该工作已被 ICLR 2027 接收。基准从维基百科知识子树生成调研题和评分细则：树上每条入选的知识关系对应一条有原文依据的评分细则；基准覆盖 24 个领域、144 项调研任务和 44,102 条评分细则，并评测了 16 个深度研究智能体。它把评分细则放回知识树，区分命中数相同时报告是覆盖更多分支，还是沿少数线索挖得更深。代码与数据集均已公开。

rss · PaperWeekly · 12月28日 10:07

**「为什么重要」** 评分细则命中数量相同，报告查到的知识未必相同。知识树提供对照范围，可同时观察报告覆盖了哪些分支、沿线索挖到了哪一层。

**「可关注」** 可关注：评测深度研究报告时，单一 rubric 计数之外，还需要检查报告在知识树上的覆盖形态和线索挖掘深度。

**标签**: `#eval`, `#product`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Fizland 免费零鉴权 MCP 数据服务](https://fizland.com/docs/ai) ⭐️ 5.0/10

Fizland 在 Hacker News 发布 Show HN，提供一个免费、无需鉴权的 MCP server，覆盖 SEC 13F 持仓、Form 4 内部人交易与美国国会议员交易数据，文档在 fizland.com/docs/ai。帖子未说明配额、速率限制、适用条件或截止时间。发布时获 1 分、0 条评论。

rss · HN Free API / Credits · 12月28日 16:40

**「为什么重要」** 对需要接入证券披露数据做工具的开发者来说，零鉴权意味着省去密钥申请与配置这一步。帖子没有给出额度与有效期，实际是否适合生产使用还得自己核实。

**「可关注」** 可关注：零鉴权适合本地调试和原型验证，但材料未写速率限制、数据更新频率与商用条款，正式接入前需读文档确认。

**标签**: `#free-tier`, `#api`, `#mcp`, `#data`

---
{% endraw %}
