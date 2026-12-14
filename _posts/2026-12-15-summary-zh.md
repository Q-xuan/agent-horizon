---
layout: default
title: "Horizon Summary: 2026-12-15 (ZH)"
date: 2026-12-15
lang: zh
---

{% raw %}
> 从 197 条内容中筛选出 19 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">8条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">7条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [OpenAI Agents alpha.7 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [fastmcp-ts 1.19.0 发布](#item-harness-arch-2) ⭐️ 7.3/10
3. [LangGraph checkpoint 4.4.0 发布](#item-harness-arch-3) ⭐️ 6.8/10
4. [TokenEconomizer 降 Coding Agent 成本](#item-harness-arch-4) ⭐️ 5.5/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [IBM 推出 ProgInf 程序化推理](#item-agent-engineer-1) ⭐️ 7.8/10
2. [Robota-RSI 自动改进机器人 harness](#item-agent-engineer-2) ⭐️ 7.0/10
3. [OpenAI 发布 Skydive 语音操作](#item-agent-engineer-3) ⭐️ 6.5/10
4. [Antigravity CLI 日志写入 287 GB](#item-agent-engineer-4) ⭐️ 6.5/10
5. [DeepSeek 更新 v4.1-Flash-1214 模型](#item-agent-engineer-5) ⭐️ 6.0/10
6. [CoWISE 联合训练智能体与世界模型](#item-agent-engineer-6) ⭐️ 6.0/10
7. [SiliconCoder 半导体代码模型](#item-agent-engineer-7) ⭐️ 6.0/10
8. [OpenSauce 拆分技能与环境 MCP](#item-agent-engineer-8) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [OpenAI 发布 Skydive，可实时操作 Mac](#item-ai-daily-1) ⭐️ 8.8/10
2. [Google 发布 AI Catalog 与 ARD 发现规范](#item-ai-daily-2) ⭐️ 8.8/10
3. [DeepSeek V4.1-Flash 更新](#item-ai-daily-3) ⭐️ 8.3/10
4. [Claude 应用支持自定义主屏小组件](#item-ai-daily-4) ⭐️ 7.8/10
5. [Claude 企业版 Auto 路由测试版](#item-ai-daily-5) ⭐️ 7.8/10
6. [OpenAI 刊文讨论保险定价 AI 失控风险](#item-ai-daily-6) ⭐️ 6.8/10
7. [Claude 伙伴网络推出经销商计划](#item-ai-daily-7) ⭐️ 6.8/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [OpenAI Agents alpha.7 发布](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.7) ⭐️ 7.8/10

OpenAI 发布 Agents SDK for Python v1.0.0-alpha.7，包版本为 \`1.0.0a7\`，Codex 仍为 \`0.173.0\`，Python 依赖要求与现有公共参数默认值不变。Code Mode 支持 stored Responses，可把选定函数移出代码单元，并在工具参数陆续到达时显示进度。实验性 Temporal 适配器新增 specialists、并发子任务和可搜索工具目录。此版还标出三项破坏性变更：命令重试重新审批、MCP 输出 schema 与响应大小校验、POSIX 网关安装位置。

github · markstuart-oai · 12月14日 18:53

**「设计要点」** MCP 适配器在发现阶段复制 output schema，并施加与输入 schema 相同的限制；成功响应先检查大小，再验证 \`structuredContent\`，最后才运行 \`output\_transform\`。POSIX 网关以 Python \`-I\` 隔离模式重启，忽略工作目录、\`PYTHONPATH\` 与 user-site 包。

**「改了什么」** 相对 alpha.6，Code Mode 接入 stored Responses，支持保留选定函数于代码单元之外，并按工具参数到达显示进度。实验性 Temporal 适配器增加 specialists、并发子任务和可搜索工具目录。审批改为按每次 \`exec\_command\` 尝试单独判断，MCP 成功响应在转换前受 schema 与大小校验约束。

**标签**: `#runtime`, `#tools`, `#mcp`, `#subagents`, `#sandbox`

---

<a id="item-harness-arch-2"></a>
### [fastmcp-ts 1.19.0 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.19.0) ⭐️ 7.3/10

PrefectHQ/fastmcp 发布 TypeScript 包 @prefecthq/fastmcp-ts@1.19.0。新版为生成的 OpenAPI 工具增加 title，并在 serverInfo 中提供 title、description、websiteUrl 与 icons 等服务器元数据。GenerativeUI 改用编译为 WebAssembly 的 QuickJS 执行 generate\_ui 表达式，与服务器进程不共享对象；表达式必须同步，返回 Promise 会报错。OAuth 与 BrowserOAuth 支持 issuer，clientId/clientSecret 仅发往指定授权服务器；另修复 HTTP 关闭挂起、校验路径参数并收紧 staticTokenVerifier。

github · github-actions\[bot\] · 12月14日 22:55

**「设计要点」** 生成式 UI 求值层从 node:vm 换到 QuickJS/WASM，隔离边界由共享进程对象变为独立 WASM 实例，代价是求值函数必须同步。OAuth 凭证按 issuer 绑定，createOpenAPIServer 默认拒绝路径参数中的斜杠和 \`.\`/\`..\` 段，可用 \`allowPathSlashes: true\` 放开。

**「改了什么」** 相对上一版，核心变化是 GenerativeUI 求值改为 QuickJS/WASM 隔离，并将仅同步表达式定为破坏性约束。OpenAPI 工具可设 title，FastMCP 可向 serverInfo 填服务器展示元数据；OAuth 凭证按 issuer 限定，路径参数新增安全校验，staticTokenVerifier 只接受映射内 token，同时修复 HTTP 响应未读尽时的 close 挂起。

**标签**: `#mcp`, `#sandbox`, `#tools`, `#permissions`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [LangGraph checkpoint 4.4.0 发布](https://github.com/langchain-ai/langgraph/releases/tag/checkpoint%3D%3D4.4.0) ⭐️ 6.8/10

LangGraph 发布 \`checkpoint==4.4.0\`，变更自 \`4.3.2\`。saver 接口新增 transcript 存储（\#9725），langgraph 侧加入 \`TranscriptChannel\`（\#10089），并同步发布 \`checkpoint-conformance 0.0.3\`。这次同时移除 Python 3.10 支持（\#9983）。changelog 只到 PR 标题一级，没有数据模型、迁移路径和接口细节。

github · github-actions\[bot\] · 12月14日 22:29

**「改了什么」** 相对 \`checkpoint==4.3.2\`：saver 接口增加 transcript 存储，\`TranscriptChannel\` 进入 langgraph，一致性测试套件升到 0.0.3。Python 3.10 支持被移除，属于破坏性变更。依赖侧，\`langsmith\` 升到 0.16.12，lock 文件中去掉 orjson。

**标签**: `#memory`, `#runtime`, `#state-persistence`, `#breaking-change`

---

<a id="item-harness-arch-4"></a>
### [TokenEconomizer 降 Coding Agent 成本](https://github.com/microsoft/TokenEconomizer) ⭐️ 5.5/10

Microsoft Research 在 GitHub 上线 TokenEconomizer 仓库，主题是面向 coding agent 的经验驱动黑盒成本控制，作者来自 UC Berkeley、Microsoft Research 与 Microsoft Security。仓库给出的 SWE-Bench 测量显示：在五种 agent–model 组合上平均成本降低 18.4–30.9%，30 个仓库全部更便宜。材料目前只到摘要层，没有给出具体机制、代码路径、接入方式或评测方法，18.4–30.9% 这一数字暂无法核对。仓库暂无社区评论。

rss · GitHub Trending Daily · 12月14日 23:00

**标签**: `#runtime`, `#eval`, `#tools`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [IBM 推出 ProgInf 程序化推理](https://huggingface.co/blog/ibm-research/programmatic-inference) ⭐️ 7.8/10

IBM Research 发布 Programmatic Inference（ProgInf），把请求编译成带检查的 Python 程序再执行。生成器在 Granite 4.1 上只训练一个轻量 LoRA 适配器，用来写出依赖 Mellea 库的程序；执行器直接调用未加适配器、未再训练的 Granite 基座模型，回答程序里的模型调用。程序用 Python 计算和控制流组合模型调用；判断某项要求是否满足，既可用 Python 检查，也可由模型判断。检查失败时，程序会带着反馈重试对应调用，重试次数受固定预算限制。服务端用 vLLM 托管 Granite，在资源受限沙箱中运行生成的 Python，并返回答案、代码和执行轨迹。作者在 7 个指令遵循基准上比较：与同一模型直接作答相比，3B 平均分提高 4.7 分，8B 平均分提高 5.3 分；3B 加 ProgInf 的平均分为 42.1，达到直接作答的 8B 的 41.0。材料称其为技术演示，未给出生产环境运行数据。

rss · Hugging Face Blog · 12月14日 21:49

**「为什么重要」** 这项工作把“检查答案是否满足要求”从应用侧移入推理流程：生成器从请求中推出约束条件，写成程序里的检查；检查失败时，只重试对应的模型调用，并保留程序其他部分的已完成结果。返回值除答案外，还包含代码和执行轨迹，可查看检查了哪些项、重试了哪些调用、哪些检查仍未通过。当前证据只覆盖 7 个指令遵循基准的平均分，这套做法在真实 agent 负载中的表现尚未得到验证。

**「可关注」** 可关注：Program Generator 只通过 LoRA 学习把请求约束转成检查；执行器保持基座模型原样；资源受限的沙箱和固定重试预算则是 harness 侧两项硬性限制。

**标签**: `#harness`, `#eval`, `#orchestration`, `#coding-agent`

---

<a id="item-agent-engineer-2"></a>
### [Robota-RSI 自动改进机器人 harness](https://huggingface.co/papers/2612.13193) ⭐️ 7.0/10

Robota-RSI 提出一套递归自我改进流程：模型权重不动，由编码 Agent 根据执行反馈改写 harness 指令与可执行工具。流程分三段——预训练在源任务上学一份共享策略和可执行工具库；合并阶段把工具组合、检查与恢复逻辑打包成以原生工具形式暴露的技能，产出 Robota-Harness；后训练让另一个副本适配各个目标任务，同时保留继承来的技能。论文称在 34 个 RoboDojo 配置上把 Opus 5.5 的成功率从 9.1% 提到 49.4%，在双方都成功的布局上相对预训练 harness 运行快 1.49 倍、模型成本低 45.5%。原文还提到 Opus 预训练与合并后的 harness 可不加改动迁移到 PEAR，但摘要在此截断，上述数字均未经独立复现。

rss · Hugging Face Daily Papers · 12月14日 00:00

**「为什么重要」** 它把 harness 改进本身交给编码 Agent 反复迭代，同时固定权重，并给出成功率、速度与成本的量化基线，对做 harness 和 eval 的人是可直接对照的参考。局限也明确：场景限于机器人操作任务，材料只有摘要，迁移结论被截断。

**「可关注」** 可关注：收益被归到合并阶段——工具组合、检查与恢复逻辑被打包成原生工具技能；如果想在自己的 harness 上做自动迭代，先判断哪些恢复模式足够稳定、值得固化成工具，再交给 Agent 改写。

**标签**: `#harness`, `#coding-agent`, `#eval`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [OpenAI 发布 Skydive 语音操作](https://openai.com/index/meet-skydive/) ⭐️ 6.5/10

OpenAI 发布 Skydive，这是一个无需键鼠、由语音驱动的电脑操作体验。公告页登上 Hacker News 首页，获得 812 分、782 条评论。当前材料只有社区评论，没有官方正文、架构、代码或基准，实际能力与限制仍待确认。

hackernews · amima · 12月14日 19:02 · [社区讨论](https://news.ycombinator.com/item?id=50895017)

**「为什么重要」** OpenAI 公开展示语音操作电脑，Hacker News 上的高互动说明这一输入方式受到开发者关注。实际能力、延迟和权限边界仍缺材料验证。

**「可关注」** 可关注：社区指出的语音精度、延迟和用量限制，与演示中缺少犹豫和试错形成对照；这些是评估语音操作电脑能否进入实际工作流的关键变量。

**「评论」** 评论者把它和《Her》对比，有人称这是 Siri 未兑现的体验；讨论还质疑语音精度不如键盘、演示缺少犹豫和试错，并担心用量限制与对单一公司的依赖。

**标签**: `#orchestration`, `#harness`, `#coding-agent`, `#mcp`

---

<a id="item-agent-engineer-4"></a>
### [Antigravity CLI 日志写入 287 GB](https://github.com/google-antigravity/antigravity-cli/issues/1641) ⭐️ 6.5/10

google-antigravity/antigravity-cli 的 issue \#1641 在 Hacker News 上引发讨论：用户报告称，Antigravity CLI 为一份 25 MB 的后台任务日志，在约 3.5 小时内向磁盘写入了 287 GB。这是用户提交的 issue，尚无维护者确认根因或修复。评论者将它与此前 openai/codex 的 issue \#28224 并列，后者带有 SSD 磨损估算。

hackernews · paulgdp · 12月14日 10:40 · [社区讨论](https://news.ycombinator.com/item?id=50888073)

**「为什么重要」** 如果报告属实，本地运行 coding agent 的机器会承受与日志大小不相称的写入量和 SSD 磨损，主要影响日志留存和 I/O 观测。目前证据仍只有单条用户报告。

**「可关注」** 可关注：测量后台任务日志的实际写入字节与日志体积的比值，比只看日志大小更能暴露写入放大。

**「评论」** 评论者普遍认为这种写入量会损伤 SSD，并援引 openai/codex issue \#28224 中的磨损计算。mrtksn 称在 Wine 环境下安装 Steam 曾写了几 TB，MacBook Air 的 SSD 寿命下降几个百分点，现在用 disk clicker 这类工具监测写入。

**标签**: `#coding-agent`, `#observability`, `#harness`

---

<a id="item-agent-engineer-5"></a>
### [DeepSeek 更新 v4.1-Flash-1214 模型](https://api-docs.deepseek.com/zh-cn/updates/) ⭐️ 6.0/10

Hacker News 上一条 1747 分的帖子指向 DeepSeek 官方 API 文档更新页，页面上列出 DeepSeek-v4.1-Flash-1214 模型刷新。材料没有收录官方页面正文，架构、定价、评测方法都缺失。评论区把这次更新放进 Claude Code 与 OpenRouter 的 agentic coding 工作流，讨论成本与效果。

hackernews · dares2573 · 12月14日 12:40 · [社区讨论](https://news.ycombinator.com/item?id=50889013)

**「为什么重要」** Flash 档模型是长任务 agent 的一个成本变量，所以模型刷新会被直接放进编码工作流里试。目前能看到的只有社区自述，官方说明还没到。

**「可关注」** 可关注：评论区贴出的 SWE-sweep 与 Terminal-Bench 4.1 分数为用户自行整理，材料内无法核实，也未见评测条件与复现细节。用作选型依据前，值得等官方评测方法。

**「评论」** 有用户称自 10 月起通过 OpenRouter 在 Claude Code 里使用 DeepSeek Flash V4.1 1017，花费下降、token 用量明显上升，并附上用量截图。也有人认为只以质量分衡量基准会低估 Flash 模型的成本与速度优势；对 GLM、Kimi 在多语言与思考循环上的表现，社区存在分歧。

**标签**: `#coding-agent`, `#eval`, `#model-release`

---

<a id="item-agent-engineer-6"></a>
### [CoWISE 联合训练智能体与世界模型](https://huggingface.co/papers/2612.18226) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 CoWISE，提出联合训练 LLM 智能体与世界模型：由任务结果决定世界模型预测的内容与形式（文本或代码），智能体据此保留或修改动作。冷启动阶段先教世界模型生成多种文本与代码形式；相比此前联合训练中世界模型仍以复现环境为主、只从变强的智能体获得更多数据，这一方法让世界模型按任务结果调整预测内容。条目只给出摘要，未附实验结果、代码或评测细节，所列编号 2612.18226 按现有元数据也难以核对提交日期。该条目于 2026-12-14 发布，获得 19 个赞。

rss · Hugging Face Daily Papers · 12月14日 00:00

**「为什么重要」** 如果这一方法成立，智能体训练循环中的世界模型可以把容量从无关细节挪到决策所需的信息上，任务结果则直接筛选有用的预测。目前只有摘要，效果尚未证实。

**「可关注」** 可关注：把世界模型的监督信号接到任务结果，而不是要求它精确复现下一次观测，可能减少预测中对决策无用的细节；该设计尚无公开结果可供验证。

**标签**: `#world-models`, `#llm-agents`, `#agent-training`, `#eval`

---

<a id="item-agent-engineer-7"></a>
### [SiliconCoder 半导体代码模型](https://huggingface.co/papers/2612.09384) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 SiliconCoder：一个 27B 代码 LLM，面向半导体工程设计流程。方法用知识树驱动的数据飞轮，把工业工作流阶段映射到软件包，并把包内函数组织成知识树；再以留出的树锚定任务识别知识与能力缺口，指导多轮定向数据收集和合成可自动验证、带真值答案的编码任务，并采用两阶段训练。所给内容仅为截断摘要，未提供基准数字或代码链接，社区信号为 14 个 upvotes。

rss · Hugging Face Daily Papers · 12月14日 00:00

**「为什么重要」** 对做 eval 与训练数据管线的人，价值在方法：先定位能力缺口，再合成可自动验证的任务。领域限于半导体 EDA 工具链，且当前材料未给出效果数据，暂不能判断迁移性。

**「可关注」** 可关注：把知识树锚定的留出任务用于缺口定位，再将缺口转成自动可验证的合成编码任务，这条数据飞轮可作为领域数据管线的评估与迭代设计参考。

**标签**: `#coding-agent`, `#eval`, `#domain-llm`, `#data-synthesis`, `#training`

---

<a id="item-agent-engineer-8"></a>
### [OpenSauce 拆分技能与环境 MCP](https://huggingface.co/papers/2612.17072) ⭐️ 5.5/10

Hugging Face Daily Papers 收录预印本《From My Robot to Yours》，提出 OpenSauce：把平台无关的任务技能与绑定平台的环境 MCP 分开，每个 MCP 说明如何操作对应平台。作者让 coding agent 把调试经验蒸馏成显式任务技能，另一个 agent 无需新数据或重训，就能适配不同机器人、相机或场景。实验覆盖 8 个仿真平台和 2 种真实机器人本体，评估 sim-to-sim、sim-to-real 与 real-to-real 迁移。目前可见摘要截断，未给出性能数字，也未见到代码或制品链接。

rss · Hugging Face Daily Papers · 12月14日 00:00

**「为什么重要」** 关键在抽象边界：可迁移技能作为独立产物，平台差异收进 MCP 接口。这对 agent 的技能库和工具接口设计有参考价值；但材料落在机器人领域，且尚无性能数字，对 coding agent harness 的直接影响仍待验证。

**「可关注」** 可关注：把可跨平台复用的任务技能与平台专属操作接口分层存放，前者作为显式技能产物，后者由每个平台的 MCP 承接。

**标签**: `#mcp`, `#coding-agent`, `#memory`, `#orchestration`, `#eval`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [OpenAI 发布 Skydive，可实时操作 Mac](https://openai.com/index/meet-skydive) ⭐️ 8.8/10

OpenAI 在官方博客发布 Skydive，让 ChatGPT 实时查看并操作 Mac。用户可用文字或语音下达指令，并在它工作时进行引导。公告只有两句，未交代可用性、权限与隐私机制、地区限制。

rss · OpenAI Blog · 12月14日 18:00

**「为什么重要」** ChatGPT 从对话界面延伸到本机桌面操作，并且允许在执行中接受用户引导。授权范围、风险隔离和退出方式这些关键环节，公告没有说明。

**「可关注」** 可关注：ChatGPT 支持键入或语音驱动 Mac，并可在运行中被引导；可用性范围与权限模型仍待补充。

**标签**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-2"></a>
### [Google 发布 AI Catalog 与 ARD 发现规范](https://developers.googleblog.com/connecting-the-agentic-web-with-ard-and-ai-catalog/) ⭐️ 8.8/10

Google Developers 博客发布两份开放规范：AI Catalog 与 ARD，分别对应 \`/.well-known/ai-catalog.json\` 和 \`/.well-known/ard.json\`。ARD 构建在 AI Catalog 之上，目前索引四类资源：Agent Plugins、Skills、MCP 服务器与 A2A Agent。SAP Agent Gateway 已集成这两份规范并进入正式可用，AWS、Microsoft、GitHub、Cisco、Snowflake、Hugging Face 等平台表示对齐。身份与信任部分依靠 DNS 身份、\`trustManifest\`（RFC 8785 规范化加分离式 JWS 签名）以及调用前的 OAuth、mTLS 校验；原文节选没有完整说明两份规范各自负责什么，SAP 集成也只对已开通 SAP 产品的客户可用。

rss · Google Developers AI · 12月14日 00:00

**「为什么重要」** 硬编码 MCP 服务器 URL、把静态 A2A Agent Card 粘进本地配置，都会在企业生产环境里失败。企业希望把私有描述符留在自己的管理边界内，再用 ARD 与信任的伙伴做联邦发现，而不是在多家云市场重复登记同一批工具。

**「可关注」** 在自己域名发布 \`/.well-known/ard.json\`，ARD 客户端就能直连解析，不必经过第三方索引；ARD finder 用 \`representativeQueries\` 给技能排序，harness 可按需渐进加载。

**标签**: `#industry`, `#product`, `#open-source`, `#lab`

---

<a id="item-ai-daily-3"></a>
### [DeepSeek V4.1-Flash 更新](https://mp.weixin.qq.com/s?__biz=Mzk0OTYwNzc3NQ==&amp;mid=2247486010&amp;idx=1&amp;sn=3ee99b7f429f8da832433dd49cc7b9aa) ⭐️ 8.3/10

DeepSeek 宣布 V4.1-Flash 迭代至 V4.1-Flash-1214，由英伟达 GPU 与升腾 950DT 联合训练。网页端、App 与 API 已同步切换，API 调用方式不变。官方称新模型整体性能可媲美参数规模数倍的开源模型，相比 1017 版本借助并行工具调用缩短端到端耗时，但仍与海外顶尖模型有差距。公告还强调 CUA 能力；所提供正文未给出具体基准数字或技术报告链接。

rss · DeepSeek · 12月14日 12:05

**「为什么重要」** 对做 coding agent / harness 的人，API 调用方式不变，可直接切换；CUA 已适配 Codex、Claude Code、OpenCode 等框架，可作为电脑操作后端候选。

**「可关注」** 可关注：升级 DeepSeek Harness 至 0.3.0-rc2，并在 Codex、Claude Code 或 OpenCode 中接入 V4.1-Flash-1214，实测并行工具调用与 CUA 长程任务；公告未附具体基准数字，效果需自行验证。

**标签**: `#model`, `#lab`, `#product`

---

<a id="item-ai-daily-4"></a>
### [Claude 应用支持自定义主屏小组件](https://claude.com/resources/articles/make-widgets) ⭐️ 7.8/10

Anthropic 在 Claude 博客宣布，Claude 应用新增了一项目前处于 beta 阶段的功能：用户可以用自然语言描述需求，由 Claude 生成并修改 iPhone、iPad 或 Android 主屏上的自定义小组件。该功能面向 Pro、Max、Ultra 订阅，要求 iOS 26.4 或 Android 12 及以上版本。每个小组件可以接入一个已连接的 App，或使用用户批准的网站，也可以调用 Claude 自己提取信息。小组件在 Claude App 关闭后仍会更新，通常每 15 至 60 分钟刷新一次；如果连续 7 天未打开 App，来自 Claude 和已连接 App 的更新会暂停，直到再次打开 App。创建小组件及其对 Claude 的请求都计入套餐用量上限。

rss · Claude Blog · 12月14日 00:00

**「为什么重要」** 自然语言生成从对话窗口延伸到了手机主屏，Claude 需要满足后台定期刷新的调度约束。这是消费级 App 的 beta 功能，不涉及模型或 API 能力变化。

**「可关注」** 可关注：小组件刷新间隔为 15 至 60 分钟，App 关闭期间的 Claude 请求照样计入用量上限，超出后用已开启的 usage credits 结算。

**标签**: `#product`, `#lab`, `#beta`

---

<a id="item-ai-daily-5"></a>
### [Claude 企业版 Auto 路由测试版](https://claude.com/resources/articles/auto-model-router) ⭐️ 7.8/10

Anthropic 为 Claude Enterprise 推出 Auto 模型路由测试版。管理员启用后，Auto 成为模型选择器默认项；Claude 读取每条新对话的首条消息，在 Haiku 5.5、Sonnet 5.5、Opus 5.5 之间选择模型和 effort 级别。选定后整段对话通常沿用同一模型，以复用 prompt cache（通常约为标准输入成本的 5–10%）。Anthropic 称测试中整体成本大致中性，但此前默认小模型的组织可能略多付费；该功能为 opt-in，尚未覆盖 zero data retention、HIPAA-ready 配置、客户管理加密密钥，Efficient 模式成员也不能使用。

rss · Claude Blog · 12月14日 00:00

**「为什么重要」** Auto 把复杂工作交给 Opus 5.5、简单工作留给 Haiku 5.5 或 Sonnet 5.5，让企业按任务分配前沿模型额度，成员仍可手动切换到可用模型。Anthropic 明确说 Auto 并非设计为比默认小模型更便宜，只把前沿模型支出导向更受益的工作。

**「可关注」** 可关注：Auto 以首条消息判定任务，选定模型后通常不中途切换；每个模型有独立 prompt cache，切换会重算整段对话。

**标签**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-6"></a>
### [OpenAI 刊文讨论保险定价 AI 失控风险](https://openai.com/index/is-insurance-the-answer) ⭐️ 6.8/10

OpenAI 博客发布 Dean Ball 的文章，讨论保险公司如何借助独立评估，为研究实验室里前沿 AI 智能体失控的风险定价。文章属于概念性政策讨论，没有发布新模型、新政策或可验证的产品变化。

rss · OpenAI Blog · 12月14日 18:00

**「为什么重要」** 文章提出一条把独立评估接入保险定价的思路。若这一思路可行，实验室的失控风险会得到一个来自外部市场的信号。文中尚未给出实施机制或数据。

**「可关注」** 可关注：保险方如何引用独立评估来给前沿 AI 智能体定价；这条思路把第三方评估放进了风险决策链条。

**标签**: `#policy`, `#lab`, `#eval`

---

<a id="item-ai-daily-7"></a>
### [Claude 伙伴网络推出经销商计划](https://claude.com/resources/articles/introducing-reseller-program) ⭐️ 6.8/10

Anthropic 宣布为 Claude Partner Network 推出经销商计划，首站覆盖日本和韩国，首批合作伙伴有 9 家：日本为 Classmethod、KDDI iret、NEC、野村综合研究所和 Serverworks；韩国为三星 SDS、LG CNS、Megazone Cloud 和 SK AX。经销商持有商业关系，并向客户销售 Claude；服务伙伴负责部署和开发。该计划提供认证、Anthropic 支持的技术支持、本地货币单合同和单发票，并允许伙伴转售 Amazon Bedrock 上的 Claude。Anthropic 称，日本使用 Claude 的企业数量自 2025 年 10 月以来增长十倍，并已承诺投入 1 亿美元支持伙伴培训、技术支持和联合营销；未来数月将增加更多伙伴和国家。

rss · Claude Blog · 12月14日 00:00

**「为什么重要」** 企业采购 Claude 多了本地语言和本地货币签约的路径，可通过已有授权伙伴合同采购，并沿用云承诺消费。企业仍可直接从 Anthropic、Amazon Bedrock、Google Cloud 和 Microsoft Foundry 购买 Claude。

**「可关注」** 可关注：经销商可在 Amazon Bedrock 上转售 Claude，让客户使用已有云承诺额度；合作伙伴员工可通过 Anthropic Partner Academy 获得认证。

**标签**: `#industry`, `#product`, `#lab`

---
{% endraw %}
