---
layout: default
title: "Horizon Summary: 2026-12-17 (ZH)"
date: 2026-12-17
lang: zh
---

{% raw %}
> 从 182 条内容中筛选出 17 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">6条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [Graphiti v1.0.0 发布](#item-harness-arch-1) ⭐️ 7.3/10
2. [pydantic-ai v2.82.0 发布](#item-harness-arch-2) ⭐️ 6.8/10
3. [OpenAI 的 Codex 插件模型](#item-harness-arch-3) ⭐️ 6.0/10
4. [Claude Code 2.1.349 发布](#item-harness-arch-4) ⭐️ 5.5/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [tokenizers v1.0.0 发布](#item-agent-engineer-1) ⭐️ 7.8/10
2. [OpenAI 博客：动态怪机器编程](#item-agent-engineer-2) ⭐️ 7.0/10
3. [Datasette Agent 接入 Sprites 沙箱](#item-agent-engineer-3) ⭐️ 7.0/10
4. [Gemini Live 1 双模型发布](#item-agent-engineer-4) ⭐️ 6.8/10
5. [Gemini Titanium 瞄准前沿网络防御](#item-agent-engineer-5) ⭐️ 6.3/10
6. [Sage Evolve 提出双环自进化后训练框架](#item-agent-engineer-6) ⭐️ 6.0/10
7. [Delta-Softmax 注意力：键选择性擦除](#item-agent-engineer-7) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [Anthropic 与 Arm 推进 MHS 标准](#item-ai-daily-1) ⭐️ 8.3/10
2. [ADK for Java 2.0 发布](#item-ai-daily-2) ⭐️ 8.0/10
3. [Claude 账号可登录第三方插件（Beta）](#item-ai-daily-3) ⭐️ 7.8/10
4. [Claude Outlook 插件全量上线](#item-ai-daily-4) ⭐️ 7.8/10
5. [Gemini 平台推出 Harbor 沙盒评测](#item-ai-daily-5) ⭐️ 7.8/10
6. [Claude Code 团队怎么用 Artifacts](#item-ai-daily-6) ⭐️ 6.3/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [Graphiti v1.0.0 发布](https://github.com/getzep/graphiti/releases/tag/v1.0.0) ⭐️ 7.3/10

Graphiti 发布 v1.0.0，固定公共 API：查询统一走 \`search\(query, group\_ids=\[...\], scope=...\)\`，节点与边操作迁入独立命名空间。此后遵循语义化版本，破坏性变更只进新大版本；0.32.x 仅接收 CVE 安全补丁，更早的 0.x 不再修补。要求 Python 3.11 及以上，并提供 0.x 迁移指南和可直接交给 coding agent 的迁移提示词，用户需自行核对 group ID 与数据库迁移。

github · prasmussen15 · 12月16日 21:49

**「设计要点」** 驱动改为显式注入：先创建 driver，再传 \`Graphiti\(graph\_driver=driver\)\`；自定义驱动必须实现 \`search\_ops\`、\`graph\_ops\` 等操作属性，旧接口与钩子已删除。写入、按 UUID 读取更新删除都要求非空 \`group\_id\`，列表与搜索要求非空 \`group\_ids\`；FalkorDB 每个 group 对应独立图。

**「改了什么」** 相对 0.x：新增实体与边类型层级（\`\_\_parent\_entity\_type\_\_\`、\`\_\_parent\_edge\_type\_\_\`），支持按 UUID 与 group ID 更新节点、边和 episode；移除 \`update\_communities\` 参数，改建图后调用 \`build\_communities\(group\_ids=\[...\]\)\`。导入时不再自动加载 \`.env\`，OpenAI 通用与 reranker 客户端默认模型改为 \`gpt-6-luna\`，Gemini 客户端和 embedder 默认模型分别改为 \`gemini-3.6-flash\`、\`gemini-embedding-001\`，改换嵌入模型后需重嵌入既有数据。

**标签**: `#memory`, `#runtime`, `#api`

---

<a id="item-harness-arch-2"></a>
### [pydantic-ai v2.82.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.82.0) ⭐️ 6.8/10

pydantic-ai v2.82.0 发布。\`InstructionDeltaPart\` 的 authority 改为由 \`source\` 派生；\`BackgroundTools\` 的真实调用纳入 run span 追踪；新增公开的 \`DurableEngineSuite\`，逐项校验 durable engine 的能力用例与场景，并公开 \`conformance\` 用例供第三方引擎接入。rubric 改用 \`Rubric\(\)\` 和 \`UseAsRubric\` 显式声明，按整数推断 rubric 的方式弃用。

github · dsfaccini · 12月16日 21:33

**「设计要点」** 评测与可观测设计上，durable engine 通过 \`DurableEngineSuite\` 跑统一能力用例，每个引擎的支持度就地声明，第三方引擎可复用公开的 conformance 用例。\`BackgroundTools\`、\`Advisor\`、\`TrajectoryJudge\` 等子 agent 的执行归到父 run 的 instrumentation 下。

**「改了什么」** 本版把 rubric 从整数隐式推断改为显式 \`Rubric\(\)\`/\`UseAsRubric\` 并弃用旧写法；harness capability 的 \`tool\_filter\`、\`tool\_selector\` 与 \`expose\_\*\`/\`include\_\*\` 统一改名为 \`tools\`，Pax 的 \`Plugin.configure\(\)\` 弃用，改用 \`settings\_menu\(\)\`。另新增 \`user\_id\` run 参数、\`DynamicCapability\(per\_run\_step=True\)\` 与 \`RunContext.attributed\_to\`。

**标签**: `#runtime`, `#tools`, `#eval`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [OpenAI 的 Codex 插件模型](https://github.com/openai/plugins) ⭐️ 6.0/10

GitHub Trending 收录了 openai/plugins 仓库。仓库维护一组 Codex 插件示例：每个插件位于 plugins/ 下，必须带 \`.codex-plugin/plugin.json\` 清单，可选附带 \`skills/\`、\`.app.json\`、\`.mcp.json\`、插件级 \`agents/\`、\`commands/\`、\`hooks.json\` 和 \`assets/\`。默认的 marketplace 位于 \`.agents/plugins/marketplace.json\`，指向标准 \`plugins/\` 目录；用 API key 登录的用户另有独立的 marketplace。来源摘要已被截断，没有提供实现细节或版本信息。

rss · GitHub Trending Daily · 12月16日 23:00

**「设计要点」** 插件用 \`.codex-plugin/plugin.json\` 清单声明；skills、MCP、agent、命令和钩子都是可选的附加组成部分，并放在插件级。默认 marketplace 指向 \`plugins/\` 目录；用 API key 登录的用户则使用独立配置。

**标签**: `#tools`, `#mcp`, `#subagents`, `#runtime`

---

<a id="item-harness-arch-4"></a>
### [Claude Code 2.1.349 发布](https://github.com/anthropics/claude-code/releases/tag/v2.1.349) ⭐️ 5.5/10

Claude Code v2.1.349 新增 MCP server 事件订阅（Pro、Max、Ultra 上的 opt-in beta）；当 MCP server 或 claude.ai connector 在工具调用中请求认证时，会弹出登录提示。内置 Claude Platform 插件，可在交互式终端会话中搜索 Claude API 文档，并可在 \`/plugin\` 中关闭。新增环境变量 \`CLAUDE\_CODE\_WEB\_SEARCH\_MODEL\`，用于指定执行网页搜索并总结结果的模型。修复了长度超过 10,000 字符的 Bash 命令被误拦或被禁止或询问的问题（回归来自 2.1.347）：quoted heredoc（如 commit message）中的命令文本会错误命中 \`deny\`/\`ask\` 规则。修复了 Amazon Bedrock 与 Google Cloud Agent Platform 上无可用 Opus，且 \`deniedModels\` 屏蔽 Sonnet 时消息失败的问题（回归来自 2.1.348）。

github · claude-code-publisher\[bot\] · 12月16日 18:15

**「设计要点」** 权限匹配器现在会识别 quoted heredoc 中的文本，避免 commit message 等正文误触发 \`deny\`/\`ask\` 规则。MCP 与 claude.ai connector 的认证流程从工具调用前移到调用中途，并由会话内提示完成；沙箱网络提示改为未授权站点立即失败，再由卡片询问。

**「改了什么」** 相对上一版，新增 MCP 事件订阅、工具调用中的 MCP/connector 登录提示、内置 Claude API 文档搜索插件，以及 \`CLAUDE\_CODE\_WEB\_SEARCH\_MODEL\` 模型选择变量。同时收敛了两处回归：Bash 长命令因 heredoc 文本误命中权限规则，Bedrock 与 Agent Platform 在模型受限时无法发消息。

**标签**: `#mcp`, `#permissions`, `#tools`, `#runtime`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [tokenizers v1.0.0 发布](https://huggingface.co/blog/tokenizers-v1-release) ⭐️ 7.8/10

Hugging Face 发布 tokenizers v1.0.0，称相对 0.23 最高提速 50 倍，99.99% 的编码输出相同 token id。官方用 Hub 下载量前 5 万个模型中的 3,611 个 tokenizer 与 0.23.3 对比，差异集中在 BERT 类 tokenizer 的少见脚本，源于 Unicode 表更新和对 0.23 回归的修复，已登记在 \#2728、\#2729、\#2730。v1 新增 WebAssembly 绑定并缩小体积，但 1.0.0 尚未暴露训练 API，windowing、token 字节偏移等功能未从 0.23 移植，transformers 仍依赖 0.23。可见摘录未给出完整基准数据和破坏性变更清单，0.x 用户需参考迁移指南。

rss · Hugging Face Blog · 12月16日 00:00

**「为什么重要」** tokenizer 版本更替可能改变同一文本的 token id 划分，给跨版本评测和 agent 管线的复现带来变量。官方声称 99.99% 一致，但剩余差异落在特定脚本上，是否影响自有模型仍需实测。

**「可关注」** 可关注：升级前用自有语料逐条比对 v1 与 0.23.3 的 token id，并确认 transformers 集成及所需 0.23 功能是否已补齐。

**标签**: `#tokenization`, `#toolchain`, `#inference`, `#performance`

---

<a id="item-agent-engineer-2"></a>
### [OpenAI 博客：动态怪机器编程](https://openai.com/index/dynamic-weird-machine-programming/) ⭐️ 7.0/10

OpenAI 在官网发布《Dynamic Weird Machine Programming》一文，2026 年 12 月 16 日被提交到 Hacker News，得 98 分、55 条评论。材料未提供原文正文，标题之外的论点、代码与评测数据都无法核实。评论主要集中在 agent 自动发现漏洞、攻击成本下降之后防御是否也必须 agent 化这两点。

hackernews · notfried · 12月16日 13:05 · [社区讨论](https://news.ycombinator.com/item?id=50919046)

**「为什么重要」** 评论中的前提是 agent 让漏洞发现与利用的成本下降；若它成立，带工具执行权限的 agent 产品就需要重估威胁模型与权限边界。目前能确认的只是讨论热度，攻击侧是否真的发生变化，材料里没有证据。

**「可关注」** 可关注：评论对攻防对称性的判断分歧明显，一方认为防御必须同等 agent 化，另一方强调仍要靠更多安全工程师持续盯防。两条路径都指向同一件事：给 agent 的代码执行权限需能收敛、能审计。

**「评论」** throwaway22032 列出三条推理：agent 攻击能力扩张将让 agent 防御成为公网服务的硬要求；前沿防御能力集中在少数公司；攻防的力量对称性可能已经改变。rvz 引用 Jevons 悖论，认为需要更多用 AI 持续监控的安全工程师，并称这类攻击目前只有前沿模型或 abliterated 模型做得到。tflinton 猜测会出现一轮「极简主义」编程风潮，少用第三方库、用 AI 自建反向代理。mtrpdx 提到文中配音漏读一句，与主题无关。

**标签**: `#security`, `#eval`, `#permissions`, `#coding-agent`, `#safety`

---

<a id="item-agent-engineer-3"></a>
### [Datasette Agent 接入 Sprites 沙箱](https://simonwillison.net/2026/Dec/15/fly-sprites-datasette-agent/) ⭐️ 7.0/10

Fly.io 发布 Sprites 2.0，同日 Simon Willison 演示了新开源插件 datasette-agent-sandbox-sprites。插件把 Sprites 接成 Datasette Agent 的代码执行后端，也是计划中的 datasette-agent-sandbox 抽象的首个实现。目标场景是导入任意数据，以及 SQL 难以表达的数据清洗。当前只有演示视频，没有基准或延迟数据；作者注明 Fly.io 曾赞助其工作，本次视频未获报酬。

rss · Simon Willison · 12月15日 23:54

**「为什么重要」** 给 agent 的代码执行留出可替换后端，换沙箱实现时无需改动主体。目前只跑通一个后端，跨后端差异尚未验证。

**「可关注」** 可关注：把代码执行抽成独立插件层，先落一个后端，再决定是否扩展其他沙箱。

**标签**: `#coding-agent`, `#harness`, `#permissions`, `#sandbox`

---

<a id="item-agent-engineer-4"></a>
### [Gemini Live 1 双模型发布](https://deepmind.google/blog/introducing-gemini-live-duplex-1-and-gemini-live-1/) ⭐️ 6.8/10

Google DeepMind 发布 Gemini Live 1 和 Gemini Live Duplex 1，主打更自然的对话体验。评论引用的公告称，Duplex 1 可在 Google AI Studio 试用，并通过 Live Interactions API 提供 WebRTC 与 WebSocket 接入，模型名为 gemini-live-duplex-1，支持异步工具调用和 Google Search grounding；Live 1 面向生产语音 agent，在 Google AI Studio 与 Gemini API 中升级，模型名为 gemini-live-1。现有公告材料未给出基准、时延、并发或定价细节，影响对象主要是实时语音 agent 开发者。

rss · Google DeepMind · 12月16日 20:03

**「为什么重要」** 实时语音 agent 的接入方式和工具调用能力有了新的官方选项。但缺少基准和工程量数据，暂时无法判断它对现有语音 agent 栈的实际收益。

**「可关注」** 可关注：Duplex 1 把异步工具调用与 Google Search grounding 放进 Live Interactions API，语音 agent 的工具编排可以直接对接；时延、并发和定价限制尚未披露。

**「评论」** 有用户用外放麦克风和扬声器复现了 Gemini 与自己的声音对话：模型识别出了问题，但无法隔离自己的声音，因为相关处理发生在更早阶段。也有人提到一周前 OpenAI Astra 已支持全双工音频、文本和视频输入，并质疑同时处理这些模态是否还算新颖。

**标签**: `#voice-agents`, `#realtime`, `#model-release`, `#conversational-ai`

---

<a id="item-agent-engineer-5"></a>
### [Gemini Titanium 瞄准前沿网络防御](https://deepmind.google/blog/advancing-frontier-cyber-defense-with-gemini-titanium/) ⭐️ 6.3/10

Google DeepMind 于 2026 年 12 月 16 日发布博客《Advancing frontier cyber defense with Gemini Titanium》，标题指向一款用于前沿网络防御的 Gemini 模型。目前公开材料只有标题和来源信息，没有技术细节、评测数据、访问方式或发布日期以外的任何说明。读者暂时无法判断其能力边界，也无法确认它是否对外开放。

rss · Google DeepMind · 12月16日 16:00

**「为什么重要」** 这条发布确认 Google DeepMind 有一条独立的网络防御模型线；但能力、评测和开放范围都未公开，目前只能作为跟踪线索，还不能作为选型依据。

**「可关注」** 可关注：官方只放出标题，关于访问门槛的讨论已经开始；后续要看 DeepMind 是否说明申请流程与可用对象。

**「评论」** Hacker News 评论集中在访问限制：多人担心这类安全模型需要专门申请和审核，中小团队与普通开发者被挡在门外，并对「可信客户」具体包括谁提出疑问。另有评论质疑，厂商把逆向工程看得比渗透测试更危险，认为这与防御方的实际需求不符。

**标签**: `#security`, `#model-release`, `#cyber-defense`

---

<a id="item-agent-engineer-6"></a>
### [Sage Evolve 提出双环自进化后训练框架](https://huggingface.co/papers/2612.24800) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 Sage Evolve，摘要称其为开源双环框架，把模型优化与动态能力观察配对，目前获 35 个 upvote。评估组件 Sage Atlas 独立于训练反馈演化，用动态题池、能力矩阵与黑盒隔离替代固定测试、单一基准与白盒暴露，并配有因果一致性检查、固定锚点与版本化机制。给出的材料只有摘要，开源仓库、实验结果与实现细节都未核实。

rss · Hugging Face Daily Papers · 12月16日 00:00

**「为什么重要」** 静态且公开的基准很快饱和，容易招致过拟合与 rubric gaming，评估能否持续暴露真实能力缺口，比训练执行更关键。这套设计把评估与训练反馈拆开，主张用动态题池和黑盒隔离减少泄漏，实际效果尚待验证。

**「可关注」** 可关注：把评估器与训练反馈解耦的思路，以及动态题池、能力矩阵、固定锚点这几个可复用的检查点；在代码与实验结果核实前，先按设计线索扫一遍即可。

**标签**: `#eval`, `#orchestration`, `#observability`

---

<a id="item-agent-engineer-7"></a>
### [Delta-Softmax 注意力：键选择性擦除](https://huggingface.co/papers/2612.20844) ⭐️ 5.5/10

Hugging Face Daily Papers 于 2026-12-16 收录论文 Delta-Softmax Attention（11 个赞）。摘要称：在全注意力上加入阈值化余弦核，实现键选择性擦除，使互不干扰的擦除容量随维度指数增长，同时已经存留一段时间的持久事实不会衰减；页面对齐核配合 Survival-Time RoPE，把并行训练期的软衰减转成推理期的物理页移除，从而在 3:1 混合中达到 0.0 B/tok，并把 test-time compute 缩放中的渐近 log-slope 提高一倍，同时解决 8 倍 super-rank 覆写问题。当前材料只有被截断的摘要，没有代码链接，也没有基准表、消融和第三方复核。

rss · Hugging Face Daily Papers · 12月16日 00:00

**「为什么重要」** 它针对的是长上下文与 agent 记忆中的核心矛盾：append-only 注意力的内存线性增长、固定尺寸 recurrence 的秩上限，以及衰减型注意力会削弱持久事实。摘要中关于擦除容量与 log-slope 翻倍的说法，目前都尚未验证。

**「可关注」** 可关注：把训练期的软衰减对应到推理期的物理页移除，这个思路能否对应到 KV cache 淘汰策略的设计。目前只有摘要，没有实现细节或复现结果。

**标签**: `#memory`, `#long-context`, `#attention-architecture`, `#eval`, `#efficiency`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Anthropic 与 Arm 推进 MHS 标准](https://www.anthropic.com/news/model-hardware-standard-arm) ⭐️ 8.3/10

Anthropic 宣布与 Arm、HHMI Janelia 合作推进 Model Hardware Standard（MHS）。该规范让 AI agent 通过统一接口操作物理设备，并为每台设备设定安全限制。Arm 将支持范围从单台设备扩展到设备网络，也覆盖内存与供电受限的芯片。MHS 目前处于研究预览阶段；Infineon、NXP、Universal Robots、AWS 和 Oracle 等厂商正在推进适配，Anthropic 计划将其开源。

rss · Anthropic News · 12月16日 00:00

**「为什么重要」** Agent 接入真实设备需要统一的发现、控制和权限边界。MHS 正尝试把这层能力写成跨厂商规范，并计划开源。

**「可关注」** 可关注：MHS 如何在设备网络中让授权 agent 发现设备，并为每台设备保留独立的安全限制。

**标签**: `#lab`, `#industry`, `#product`

---

<a id="item-ai-daily-2"></a>
### [ADK for Java 2.0 发布](https://developers.googleblog.com/announcing-adk-for-java-20-graph-based-workflows-for-production-jvm-agents/) ⭐️ 8.0/10

Google 发布 Agent Development Kit（ADK）for Java 2.0，在 Java 17+ 上加入基于图的工作流，对 LLM agent、工具和业务逻辑的执行给出确定、强类型的控制。节点可由 LlmAgent、Java 方法（FunctionNodes）、通过 ToolNodes.asNode 封装的 ADK 工具以及嵌套子工作流组合，图的边和端口类型在构造时校验，运行仍走 App 与 Runner。README 给出四类模式示例：用 ClassifierNode 与 LlmClassifier 做多路或带阈值的二值路由；用 JoinNode 等待并发分支汇聚；用 FunctionNodes.requestInput 暂停图等待人工输入；用 maxRounds 限制回流重检次数。该图模型此前已出现在 ADK Python 与 ADK for Kotlin 2.0 中。

rss · Google Developers AI · 12月16日 00:00

**「为什么重要」** 面向企业 Java 后端时，开放式任务可由 LLM 协调，但生产流程常要求模型无法绕过的确定性策略检查、并发 fan-out 与 fan-in 同步、有限重试和人工审批检查点。ADK for Java 2.0 把这些约束写进图拓扑，而不是靠提示词和字符串解析。

**「可关注」** 可关注：ClassifierNode 的 Choice/Binary 加概率阈值路由，以及构造期对图结构和端口可赋值性的校验，这两项能把原先脆弱的自由文本解析改成显式分支。

**标签**: `#product`, `#open-source`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [Claude 账号可登录第三方插件（Beta）](https://claude.com/resources/articles/connect-plugins-with-claude-account) ⭐️ 7.8/10

Claude 官方博客宣布，插件开发者可让自己的 MCP server 增加「用 Claude 账号」的注册与登录选项，目前处于 Beta。用户可以在 Claude 里推荐新插件时，用 Claude 账号创建该插件的账号，从而少管理一组登录信息。首批支持这一登录方式的插件来自 Airtable、Apollo、Clerk、Consensus、Descript、Evernote、Harvest、Lucid、monday.com、Netlify、Runway、Sentry、Supabase、Supermetrics、Vercel、Webflow、Wix、WordPress.com、Zapier 等 22 家，HubSpot 与 Plaud 即将支持。Beta 覆盖 Free、Pro、Max、Ultra 与 Team 套餐；该功能只用于创建账号和登录，不包含 Claude 套餐提供的额度或用量。开发者需要在 Claude Console 创建应用，并按文档接入；此外，也可以把 Claude 登录加到自有应用的登录页，并让符合条件的组织关联账单。

rss · Claude Blog · 12月16日 00:00

**「为什么重要」** 插件常在用户正需要它的对话里被推荐，注册这一步容易造成新用户流失。把注册和登录统一为 Claude 账号，可以减少这一环节的流失，并让已有账号的用户通过 Claude 绑定。该登录选项与 Team、Enterprise 管理员的 auto-connect 并存，分别覆盖个人与组织两条接入路径。

**「可关注」** 可关注：如果你的 MCP server 依赖 Claude 分发，可以评估在 Claude Console 建应用并接入 Claude 登录，同时留意 Beta 阶段仅覆盖账号与登录、不含用量的边界。

**标签**: `#product`, `#industry`, `#lab`, `#open-source`

---

<a id="item-ai-daily-4"></a>
### [Claude Outlook 插件全量上线](https://claude.com/resources/articles/claude-for-microsoft-365-enterprise) ⭐️ 7.8/10

Anthropic 宣布 Claude for Outlook 在全部付费计划正式可用，与 Excel、PowerPoint、Word 插件组成完整套件。Word 的修订跟踪重新设计：改动集中列在一处，供用户接受或拒绝；侧栏扩展后，可在聊天旁查看每条编辑。PowerPoint 改进模板遵循和数据图表选择，并可同时处理多张幻灯片，以第一张生成的幻灯片作为其余页面的样式参考。管理员可从 Microsoft 365 管理中心安装插件；Enterprise 计划的安全团队可通过 Compliance API 审查插件会话，或将活动流式传输到自建 OpenTelemetry collector，并可用客户托管密钥加密插件数据。

rss · Claude Blog · 12月16日 00:00

**「为什么重要」** Office 四件套插件全部可用后，企业部署不再受 Outlook 的覆盖缺口限制，但审计、加密与标签控制才是采购环节的硬门槛。

**「可关注」** 可关注：Enterprise 计划可用 Compliance API 审查插件会话、用自建 OpenTelemetry collector 接收活动流、用客户托管密钥加密插件数据，并通过 Microsoft Purview 指定禁用的敏感度标签。

**标签**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-5"></a>
### [Gemini 平台推出 Harbor 沙盒评测](https://developers.googleblog.com/evaluating-sandbox-agents-with-harbor-on-gemini-platform/) ⭐️ 7.8/10

Google Developers Blog 介绍 Harbor：一个 Apache-2.0 开源框架，把 agent 任务封装为任务文件夹，包含 instruction.md、environment/Dockerfile、task.toml 和 tests/test.sh。运行后由 test.sh 检查环境的最终状态，并把运行轨迹记录为 ATIF。Google 指出，仅看最终回复或轨迹不够，因为命令可能全部成功，产物仍然出错。Gemini 平台的评测服务已正式可用；新增的 Public Preview 会在用户 Google Cloud 项目的托管沙盒中运行同一套开源 Harbor，同时评分 test.sh 与轨迹。

rss · Google Developers AI · 12月16日 00:00

**「为什么重要」** 沙盒 agent 会改文件、数据库和服务，轨迹只能说明过程，不能证明结果正确。Harbor 把容器、检查脚本和轨迹格式固定下来，便于复现实验和做 skill 消融。

**「可关注」** 可关注：用同一 Harbor 任务做 skill 消融——保留其他 skill，只移除待测 skill，比较有、无两臂，判断该 skill 是否还值得占用上下文。

**标签**: `#eval`, `#product`, `#lab`

---

<a id="item-ai-daily-6"></a>
### [Claude Code 团队怎么用 Artifacts](https://claude.com/resources/articles/how-the-claude-code-team-uses-artifacts) ⭐️ 6.3/10

Claude Code 团队在官方博客介绍内部分两类使用 Artifacts 的做法：用完即弃的临时型，如会议简报、评审说明、白板；长期维护的常驻型，如项目跟踪表、常设仪表盘、个人评审队列。团队先问「这份产物还能相关多久」，再据此决定是否安排负责人，是否用定时任务维护。常驻型通过同链接发布新版本，可按需调用 connector 读取实时数据，也可在两次访问之间保存存储数据，默认上限为 100MB。这些能力在 Claude Code 与 Claude 网页版、桌面版上均可使用，但需要付费套餐。

rss · Claude Blog · 12月16日 00:00

**「为什么重要」** 这是 Claude 团队自己总结的产物生命周期管理方法，对需要让 agent 持续维护文档或看板的团队有实际操作参考。文中列出的限制，尤其是 100MB 存储上限和 connector 默认使用查看者自己的凭据，也值得提前知道。

**「可关注」** 可关注：常驻型产物要有署名负责人，或由定时任务定期刷新；定时任务在云端运行，因此不依赖负责人电脑是否开机。丢弃临时产物前，先检查 prompt 或版式是否值得保留。团队把一次设计决策清单的格式存成可重复运行的 skill。

**标签**: `#product`, `#industry`, `#lab`

---
{% endraw %}
