---
layout: default
title: "Horizon Summary: 2026-12-18 (ZH)"
date: 2026-12-18
lang: zh
---

{% raw %}
> 从 202 条内容中筛选出 17 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">10条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [ADK Python v1.40.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [opencode v2.6.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [MCP TypeScript SDK v2.6.0 发布](#item-harness-arch-3) ⭐️ 7.8/10
4. [Codex 插件示例仓库 openai/plugins](#item-harness-arch-4) ⭐️ 6.5/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Nemotron 3.5 做 Agent 交接门控](#item-agent-engineer-1) ⭐️ 8.3/10
2. [Molmo 3 接入 vLLM 的改造](#item-agent-engineer-2) ⭐️ 7.8/10
3. [Granite Switch 4.1.2 发布](#item-agent-engineer-3) ⭐️ 7.3/10
4. [opencode 用 Rust 重写桌面端](#item-agent-engineer-4) ⭐️ 7.0/10
5. [BOXBOX：任务中改写 Harness](#item-agent-engineer-5) ⭐️ 7.0/10
6. [公开 AI 基准失真，先读 trace](#item-agent-engineer-6) ⭐️ 7.0/10
7. [Mistral 5 Nano/Flash 发布](#item-agent-engineer-7) ⭐️ 6.5/10
8. [HF 论文：多轮交互中的注意力错位](#item-agent-engineer-8) ⭐️ 6.5/10
9. [Apriel Agent Preview 后训练配方](#item-agent-engineer-9) ⭐️ 6.5/10
10. [Toy Challenge 视觉智能体基准](#item-agent-engineer-10) ⭐️ 6.0/10

**[AI 日报](#sec-ai-daily)**
1. [OpenAI 发布 2026 选举后报告](#item-ai-daily-1) ⭐️ 6.3/10
2. [GitHub Copilot Fusion 如何选模型](#item-ai-daily-2) ⭐️ 5.8/10

**[AI 羊毛](#sec-ai-deals)**
1. [ChatGPT Plus 传美国 PayPal 用户半价](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [ADK Python v1.40.0 发布](https://github.com/google/adk-python/releases/tag/v1.40.0) ⭐️ 7.8/10

google/adk-python v1.40.0 是一次安全加固版本。YAML agent 配置禁止 yaml/ruamel 反序列化入口、内部开关和私有内置工具名。CLI 校验 app\_name 与 Dockerfile ENV 值中的换行，并把 Dockerfile 的 RUN/CMD 渲染为 exec 形式。工具层新增 SSRF 防护、BigQuery SQL 注入校验和 Spanner database\_id 语法校验。依赖要求 authlib&gt;=1.9.1,&lt;2，opentelemetry-api/sdk 上限收紧至 &lt;=1.45.2。

github · gao-yuhan · 12月18日 01:52

**「设计要点」** 权限边界落在四处：YAML agent 配置阻断反序列化 gadget；工具层对 RestApiTool、OpenAPIToolset、APIHubToolset、ApplicationIntegrationToolset、load\_web\_page、ComputerUseToolset 做主机/IP 校验、IP pinning 与重定向拦截，私网访问需显式开启 allow\_private\_network\_access；ExecuteBashTool 的允许列表改为按完整 shell token 匹配；会话层将旧 v0 events.actions 的 unpickling 限制在 ADK、Pydantic 和标准库数据类型的显式允许列表内。

**「改了什么」** 相对 v1.39.1，工具层加入 SSRF 防护和追加重定向阻断；LiteLLM 代理文件上传限制在已配置的代理端点，代理端点未知时 fail closed；BigQuery WriteMode.PROTECTED 限制在会话匿名数据集内。模型侧把 ADK session ID 以 x-litellm-session-id 转发给 LiteLLM Proxy，对 Gemini 3+/4+ 及无编号当前模型启用服务端工具与函数调用组合、改用 ThinkingLevel，并停止对拒绝显式上下文缓存的模型重试；DatabaseSessionService 对 StaticPool 关闭 pool\_reset\_on\_return，避免并发内存 SQLite 回滚。

**标签**: `#permissions`, `#sandbox`, `#tools`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [opencode v2.6.0 发布](https://github.com/anomalyco/opencode/releases/tag/v2.6.0) ⭐️ 7.8/10

opencode 发布 v2.6.0。桌面端与内嵌 Web UI 从 Electron + SolidJS 迁到 Rust 运行时 Rune，启动不再加载 Chromium，v2.5.1 可自动迁移。新增实验性 Psychoscript GUI 插件：零构建纯 JavaScript、\`plugin.toml\` 清单，与内置浏览器、终端、review 插件共用同一契约。\`GET /api/plugin/gui\` 改为返回本地路径，GUI 插件只从本地 sidecar 加载。官方给出的提速与内存数字（如 40 MB CPU / 90 MB GPU）未附测量条件。

github · github-actions\[bot\] · 12月17日 08:44

**「设计要点」** 运行时层：桌面壳换到 Rust 的 Rune，GUI 插件跑在同一 Psychoscript 契约上，\`opencode plugin add\` 安装后需显式批准权限，\`--plugin-hot\` 提供热重载。子代理默认嵌套从 1 层提到 2 层，\`general\` 可再派生子代理；本地会话能直接创建并互发消息，不用开开关。自动压缩对齐上游默认：1M 上下文 Claude 在约 367k token 触发，直连 OpenAI API key 的 GPT-6.1+ Sol/Terra 限 500k 窗口，可在配置里关闭。

**「改了什么」** 相对 v2.5.1，\`beta\` 桌面通道取消，只留 \`latest\` 与 \`dev\`；旧 Electron/GUI 插件需迁移，导入路径改为 \`@opencode/plugin/gui-experimental/\*\`（\`server\`、\`tui\` 入口不变），旧侧边栏、Inbox 视图与旧标签组设置被删除。Automations 支持原地编辑并去掉 30 秒代码上限、可设 \`timeout\`；\`generate\_image\` 参考图上限 8 → 16，新增 \`aspect\` 与 \`resolution\`（1K/2K/4K）。

**标签**: `#runtime`, `#tools`, `#permissions`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [MCP TypeScript SDK v2.6.0 发布](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.6.0) ⭐️ 7.8/10

modelcontextprotocol/typescript-sdk 发布 v2.6.0，三项新能力均标为 experimental。Events 按 SEP-3415 订阅服务端事件，支持轮询、push、webhook 三种方式（\#3209）。Tasks 允许工具返回 task，由客户端轮询拿结果（\#2782）。Skills 通过 \`extensions: \[skills\]\` 挂载，旧的 \`attach\(\)\` 标记为废弃（\#3066）。修复与行为变更分散在 server、client、node 三个包的 changelog 里，发布说明没有展开实现路径。

github · felixweinberger · 12月17日 19:00

**「设计要点」** 三项都在协议层以实验特性交付：事件订阅走 SEP-3415，长耗时工具调用由客户端轮询 task 状态，Skills 用扩展数组开关而非专用接口。\`attach\(\)\` 的废弃意味着挂载方式向扩展配置收敛。

**标签**: `#mcp`, `#tools`, `#runtime`, `#planning`

---

<a id="item-harness-arch-4"></a>
### [Codex 插件示例仓库 openai/plugins](https://github.com/openai/plugins) ⭐️ 6.5/10

OpenAI 在 GitHub 上发布了 openai/plugins 仓库，汇总一组 Codex 插件示例。每个插件放在 \`plugins/&lt;name&gt;/\` 目录下，必须有 \`.codex-plugin/plugin.json\` 清单，并按需附带 \`skills/\`、\`.app.json\`、\`.mcp.json\`、插件级 \`agents/\`、\`commands/\`、\`hooks.json\`、\`assets/\` 等文件。默认 marketplace 位于 \`.agents/plugins/marketplace.json\`，指向标准 \`plugins/\` 目录；使用 API key 登录的用户另有独立 marketplace，材料在此处截断。仓库没有发布说明或 changelog。

rss · GitHub Trending Daily · 12月18日 02:32

**「设计要点」** 插件由清单和一组可选目录定义：skill、MCP 配置、子代理、命令与 hook 都放在各插件自己的目录中，harness 通过 marketplace.json 找到这些插件。现有材料只有 README 片段，加载顺序与权限模型尚未给出。

**标签**: `#tools`, `#mcp`, `#subagents`, `#planning`, `#permissions`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Nemotron 3.5 做 Agent 交接门控](https://huggingface.co/blog/nvidia/nemotron-decide-handoff) ⭐️ 8.3/10

NVIDIA 与 Hugging Face 发布工程博客，介绍用 LoRA 微调 Nemotron 3.5 Decision 作为 Agent 交接门控：每个工具轮次后，模型读取原始任务和已有历史，判断能力更强的模型是否已解决主要不确定性、可交给高效模型接手，Switchyard 在 READY 分数越过阈值后单向切换。训练数据来自 1,338 个 SWE-rebench 任务的 1,727 条轨迹，更大模型的教师标出最早可交接轮次，最终训练集 52,260 条，READY 与 NOT\_READY 各半；13,367 条验证决策上准确率从 76.00% 升至 86.95%。报告称 Terminal-Bench 2.1 上 actor API 支出降 44.2%（每轮 $51.58 到 $28.79），解题率与能力模型单独运行持平；DeepSWE 1.1 在阈值 0.9 下支出降 39.0%，解题率 66.08% 对 69.03%。作者说明所用底座为内部版本、与公开权重不同，READY 分数只是可调阈值，不是校准后的正确概率。

rss · Hugging Face Blog · 12月17日 22:51

**「为什么重要」** 它把「何时交给便宜模型」做成可学习的逐轮分类，并给出带任务名和成本数字的评测，对做 coding agent harness 的人是直接的工程参考。结果由厂商自报、未见独立复现，且依赖微调而非开箱即用，接入前需在自己的任务集上验证。

**「可关注」** 可关注：阈值从 0.5 提到 0.9 会把 DeepSWE 1.1 的中位交接点从第 12 轮推到第 20 轮，支出与解题率随之变化；若要在自有 harness 复现，先按自身工作负载重标阈值并重跑评测，不要把 READY 分数当概率直接使用。

**标签**: `#orchestration`, `#eval`, `#coding-agent`, `#harness`, `#fine-tuning`

---

<a id="item-agent-engineer-2"></a>
### [Molmo 3 接入 vLLM 的改造](https://huggingface.co/blog/allenai/molmo3-vllm) ⭐️ 7.8/10

一篇 Hugging Face Blog 文章记录了把 Molmo 3 基于注意力的指向与分割头接入 vLLM 的过程。Molmo 3 不再用文本坐标，而以 &lt;\|PATCH\|&gt;、&lt;\|SUBPATCH\|&gt;、&lt;\|LOCATION\|&gt; 和 &lt;\|MASK\|&gt; 等 grounding token 触发注意力头，在 28×28、14×14 与 3.5×3.5 像素三级粒度上选 key，再由后处理还原坐标和掩码。vLLM 的 pre\_process、embed\_multimodal、embed\_input\_ids、forward、compute\_logits、post\_process 原本按顺序执行，接入后需跨阶段传 ViT 特征、位置映射与生成状态；作者用假 token（如 &lt;\|PATCH\_591\|&gt;）携带 location ID，并在 compute\_logits 约束 token 顺序。

rss · Hugging Face Blog · 12月17日 19:24

**「为什么重要」** 对需要把视觉 grounding 能力放进推理服务的团队，这篇文章展示了非文本输出头与主流推理框架流水线之间的接口缝隙。作者也据此讨论推理基础设施如何反过来影响模型设计。

**「可关注」** 可关注：vLLM 的顺序流水线需要额外侧通道承载位置 ID、ViT 特征和跨步生成状态；这类改造会成为模型接口设计的一部分。

**标签**: `#inference`, `#vllm`, `#multimodal`, `#grounding`, `#toolchain`

---

<a id="item-agent-engineer-3"></a>
### [Granite Switch 4.1.2 发布](https://huggingface.co/blog/ibm-granite/granite-switch-4-1-2) ⭐️ 7.3/10

Granite 团队发布 Granite Switch 4.1.2，重训 Granite 4.1 8B 和 30B 的 Decision adapter，Jev Decision Index 上 30B LoRA 从 53.8 升至 67.6，8B LoRA 从 48.2 升至 64.4。新版可调用 vLLM 的 /v1/systemone 端点一次返回多个选项的校准概率，也支持对话中由 Decision aLoRA 复用缓存。同步提供查询澄清、可回答性检查、幻觉检测和引用生成四个 agent adapter，并以 MCP server 暴露给任何带工具调用的模型。AskIBM 的实验室测试把三个 adapter 组合进同一个 8B 模型，模型占用增加约 3.5%，完整一轮中位耗时 3.65 秒，对比 Claude Sonnet 5 路由调用单独中位 8.5 秒；路由一致率为 85%，基于 1,000 条未见真实轮次。

rss · Hugging Face Blog · 12月17日 17:52

**「为什么重要」** 对 agent 构建者的直接变化是：路由和澄清、可回答性、幻觉检测、引用等固定子任务可交给同一组小模型适配器，并通过 MCP 从任意支持工具调用的模型调用。生产收益尚未证实，AskIBM 数据来自实验室测试和内部流量抽样，不能直接外推到其他负载。

**「可关注」** 可关注：把固定子任务做成可组合 adapter 并以 MCP 暴露，可让闭源前沿模型只负责主体推理。但 AskIBM 的 3.65 秒对 8.5 秒是受控实验，85% 路由一致率意味着替换前要按自有流量测误路由成本。

**标签**: `#mcp`, `#orchestration`, `#eval`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [opencode 用 Rust 重写桌面端](https://opencode.ai/changelog/v2.6.0) ⭐️ 7.0/10

opencode v2.6.0 变更日志显示，桌面客户端从 Electron 换为原生 Rust/Rune 实现，该条目在 Hacker News 获得 824 分。评论者顺着 PR（anomalyco/opencode 与 anomalyco/opencode-rune）核对后给出可查数据：Windows 暖启动下首次绘制从 556 ms 降到 38.1 ms（14.6x），可输入状态从 597 ms 降到 40.0 ms（14.9x）；标题里的「100x」说辞未找到对应证据。改动限于客户端外壳，不涉及 agent 循环、协议或评测 harness。

hackernews · wondersky · 12月17日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=50936753)

**「为什么重要」** 它证明 coding agent 的桌面外壳可以去掉捆绑的浏览器引擎，把冷启动到可输入的延迟压到几十毫秒量级；目前能验证的只是 Windows 暖启动一项，其他平台与冷启动仍无数据。

**「可关注」** 可关注：性能宣称先看测量条件与基线，再看倍数——评论者能从两个 PR 复现出约 15x，却复现不出 100x。

**「评论」** 多位评论者认同 harness 类应用没必要背 Electron 的浏览器引擎包袱，内存成本重新被重视；实际体验上，有人为避开现有跨平台 GUI 库的限制，自建了 Rust 原生 GUI 组件库，也有人指出 Rust 编译慢、占磁盘，因此转向 Go。

**标签**: `#coding-agent`, `#harness`, `#observability`

---

<a id="item-agent-engineer-5"></a>
### [BOXBOX：任务中改写 Harness](https://huggingface.co/papers/2611.09218) ⭐️ 7.0/10

Hugging Face Daily Papers 收录论文 BOXBOX，同时发布基准 PerfRace，面向软件项目的长时性能优化。BOXBOX 允许 Agent 在任务进行中触发 harness 修改，由内核管理热重载，并保留执行上下文。摘要指出，既有离线 harness 优化依赖参考答案、优化后复用到留出任务，而开放式任务与长跑过程会暴露离线 harness 覆盖不到的新困难。当前来源是一段截断的摘要，没有评测结果、数字或代码链接，该条目在 Hugging Face Daily Papers 获 28 个 upvote。

rss · Hugging Face Daily Papers · 12月18日 02:32

**「为什么重要」** 材料把 harness 从 run 前的一次性配置，改成 run 中可改写的对象，并配了一个长时性能优化基准，正好落在 harness 设计与评测的交界处。收益是否成立，目前还没有可见数据。

**「可关注」** 可关注：热重载时怎样保住执行上下文，包括已有进度、候选策略、已试过并失败的改动。这一点决定了 harness 自改写是累积经验，还是从半途状态重新起步。摘要未交代实现细节。

**标签**: `#harness`, `#eval`, `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-6"></a>
### [公开 AI 基准失真，先读 trace](https://hamel.dev/blog/posts/benchmarks/) ⭐️ 7.0/10

2026-12-17 发布的 Hamel.dev 文章汇总对公开 AI 基准的审计，指出加权合成（如 Artificial Analysis Index 把 9 个基准按任意权重相加）、不可完成任务和 grader 错误等问题，并认为这些分数正被用来选模型和分配预算。文中例子包括：Terminal-Bench 4 补上未说明的要求后，同一模型从 63% 升到 89%；LiveMCPBench 用同一 agent 和 judge 跑 23 次，得分在 58% 到 77% 之间摆动；SWE-bench Multimodal v2 去掉图片后分数几乎不变。作者建议公开基准只用于粗略筛选，商业决策回到私有评测，并给出读 trace 的清单，例如优先读近饱和基准的失败样本。团队挑选了愿意配合的基准，为 DeepSWE、OSWorld、RTEB、GDPx 等搭了查看器，称每个基准数分钟到一小时可发现实质问题，但节选未展开完整方法与修复建议。

rss · Hamel Husain · 12月17日 08:00

**「为什么重要」** 文章称有人用不熟悉的基准分数做采购决定，而缺陷常藏在 grader、环境、harness 和答案键里，总分上看不出来。Epoch AI 已在集中收录公开基准的已知问题，但错误版本的结果仍在被引用。

**「可关注」** 可关注：把公开基准当筛选器，自建 trace viewer 抽读少量轨迹；优先看近饱和基准的失败样本、重复运行方差大的任务，以及 grader 检查了 prompt 未写规则的题。

**标签**: `#eval`, `#benchmarks`

---

<a id="item-agent-engineer-7"></a>
### [Mistral 5 Nano/Flash 发布](https://mistral.ai/news/mistral-5/) ⭐️ 6.5/10

Mistral 发布 Mistral 5 Nano 与 Flash，HN 讨论直接指向官方公告页（2026-12-17）。材料里没有公告正文，所以基准表、价格、延迟与上下文上限都不可查；数字全部来自评论者的自测。一位评论者称 Nano 在 AA cyber index 得 64，与 Kimi K3.1 持平，并可在 DGX Spark、Strix Halo 上以 5-bit/6-bit 量化、大上下文运行；另一位评论者称 Flash 在自建数据分析测试中答对 41/43，比同价位的 Haiku 5.5、DeepSeek V4.1 Flash 略好。

hackernews · terramex · 12月17日 18:33 · [社区讨论](https://news.ycombinator.com/item?id=50940325)

**「为什么重要」** 如果这些自测数字能成立，Nano 的定位是每次提交都能跑的安全扫描和低成本子 agent，而不是只做演示。量化后还剩多少能力、真实任务通过率如何，材料里没有可验证的数据。

**「可关注」** 可关注：Nano 主打同价位下的安全类基准与本地可跑，选型时要把量化损耗和真实任务通过率一起看，别只盯榜首分数。

**「评论」** 普遍认可 Mistral 在参数效率上有明显进步，评论区还拿它与自家 Mistral Large 4 等旧代模型相比。分歧在于是否已接近帕累托前沿：一位评论者把 Flash 排进数据分析测试的 A 档，另一位认为 Mistral 5 离前沿仍远。也有人提醒基准未必反映真实使用，希望实测能对上分数。

**标签**: `#eval`, `#coding-agent`, `#model-release`, `#local-inference`

---

<a id="item-agent-engineer-8"></a>
### [HF 论文：多轮交互中的注意力错位](https://huggingface.co/papers/2612.11568) ⭐️ 6.5/10

Hugging Face Daily Papers 收录论文《What Matters Right Now? Unpacking Attention Misalignment in Multi-Turn Human-AI Interaction》，提出 User Attention Prediction 任务，并构建 40,375 轮真实多轮基准，用来检验模型能否预判用户在后续回复中的关注点。作者报告，近一半轮次里用户关注点落在回复结束之前，而关注点之后的新内容被主动采纳的比例不足 1%。受控多轮实验显示，限制单轮接收会降低任务成功率，甚至导致协作崩溃；材料为预印本列表页，摘要截断，未附代码或仓库链接。

rss · Hugging Face Daily Papers · 12月18日 02:32

**「为什么重要」** 这项任务把模型是否把用户当前关注点放在合适位置变成可测指标，并给出真实多轮数据，对评测设计和上下文接收策略有直接参考。当前材料未见 agent harness 相关结果。

**「可关注」** 可关注：回复内信息顺序和单轮接收量都会影响多轮协作；论文报告限制单轮接收会降低成功率，但摘要截断，具体实验条件待确认。

**标签**: `#eval`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-9"></a>
### [Apriel Agent Preview 后训练配方](https://huggingface.co/papers/2612.25636) ⭐️ 6.5/10

Hugging Face Daily Papers 收录 Apriel Agent Preview：一个基于 google/gemma4-26B-A4B-it 后训练得到的开放权重企业 agent。摘要给出的配方有三段：AutoSynthData 生成针对具体能力缺口的可验证任务，按任务的难易程度分阶段训练，再用蒸馏与合并把各专精方向整合进单一模型；目标是让模型在企业场景表现更强的同时，保留基座模型的通用能力，总算力约 12,500 GPU-hours。当前内容只是摘要，没有给出基准对比或评测数字，条目本身也仍标注为 Preview，热度 16 个赞。

rss · Hugging Face Daily Papers · 12月18日 02:32

**「为什么重要」** 这篇摘要给出了可见的算力量级和分层训练流程，对搭建 agent 训练与数据管线的团队有参考价值；不过公开材料只到摘要，企业场景的提升幅度尚无法核实。

**「可关注」** 可关注：合成数据优先保证可验证性。任务能自动判对错，监督信号才能支撑后续的分阶段训练与蒸馏合并。

**标签**: `#eval`, `#orchestration`, `#coding-agent`, `#post-training`

---

<a id="item-agent-engineer-10"></a>
### [Toy Challenge 视觉智能体基准](https://huggingface.co/papers/2612.26079) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 Toy Challenge：107 个交互任务组成的视觉智能体基准。任务按四层分类：L1 感知、L2 控制、L3 探索、L4 归纳；前两层测信息使用，后两层测信息获取。论文摘要称，现有基准要么只测被动感知，要么把基础动作与领域知识、长程规划、机器人本体混在一起，基础动作能力因此缺少单独诊断。当前条目只给出截断摘要，没有结果表、基线、代码或榜单链接；条目获得 17 个赞。

rss · Hugging Face Daily Papers · 12月18日 02:32

**「为什么重要」** 若任务设计成立，它把「会做数学题、会写代码」与「能完成幼儿级物理交互」分开测量，为多模态智能体评测补上一块空白。摘要未给结果，区分度和难度分布仍待确认。

**「可关注」** 可关注：它将感知、控制与探索、归纳拆成独立层级，这种分层可作为 agent 能力评测的设计参考；完整任务与基线尚未在条目中给出。

**标签**: `#eval`, `#multimodal-agents`, `#benchmark`, `#agent-evaluation`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [OpenAI 发布 2026 选举后报告](https://openai.com/index/global-post-election-report) ⭐️ 6.3/10

OpenAI 发布 2026 年全球选举后报告，回顾 ChatGPT 在选举期间如何帮助选民获取可靠信息。报告还涉及遏制 AI 滥用、保护选举系统的举措。公开正文只有高层概括，没有给出具体发现、数据或政策变化。

rss · OpenAI Blog · 12月17日 17:00

**「为什么重要」** 这是 OpenAI 官方对该轮选举周期的复盘，涉及选举场景下的产品使用与治理动作。缺少可核查的细节，目前只能作为时间线记录。

**「可关注」** 可关注：这份报告暂无具体数据，后续若有完整版本，可看它对 AI 滥用处置流程和选举系统防护的具体做法。

**标签**: `#policy`, `#product`, `#lab`

---

<a id="item-ai-daily-2"></a>
### [GitHub Copilot Fusion 如何选模型](https://blog.github.com/ai-and-ml/how-github-copilot-fusion-picks-a-model-and-other-questions-from-github-copilot-day/) ⭐️ 5.8/10

GitHub 在 12 月 15 日 Copilot Day 后发布问答，说明 Copilot Fusion 会按任务需求、所选 effort level，以及各模型的实时健康与可用性，选择单个模型或模型组合来执行。执行模式分为 Single、Cascade 和 Critique：Single 由单个模型完成，Cascade 先让高效模型起草，再由判定模型决定接受还是升级，Critique 则由多模型并行评审，但只有原模型修改草稿。文章重申了与 Microsoft AI for Good Lab 合作公布的说法：相较 Opus 5.5 Max with Claude Code，成本降低 58%，能耗降低 41%；该材料是会后整理，未提供独立验证。

rss · GitHub Blog · 12月17日 23:34

**「为什么重要」** 对做 coding agent / harness 的读者，Fusion 把模型路由拆成 Single、Cascade、Critique 三种模式，并受 effort level 与组织允许的模型池约束，可作为模型编排策略的参考。

**「可关注」** 可关注：Fusion 在路由前检查模型实时健康与可用性，并把 Critique 中的评审模型限定为只指出问题、不改草稿。

**标签**: `#product`, `#model`, `#industry`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [ChatGPT Plus 传美国 PayPal 用户半价](https://www.v2ex.com/t/1265530#reply21) ⭐️ 5.0/10

V2EX 帖称，美国 PayPal 用户订阅 ChatGPT Plus 可享前 6 个月半价，约 10 美元/月。原帖只贴出一张活动截图，未给出官方活动页、领取路径或截止日期。该信息为二手转述，是否仍可领取需自行核对 PayPal 侧资格。

rss · V2EX Hot · 12月17日 10:35

**「可关注」** 可关注：帖子只有截图，没有官方链接；活动限定美国 PayPal 账户。开通前先确认资格，以及 6 个月后恢复原价时的续费金额。

**标签**: `#promo`, `#coupon`, `#region-limited`, `#chatgpt-plus`

---
{% endraw %}
