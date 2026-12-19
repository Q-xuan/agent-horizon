---
layout: default
title: "Horizon Summary: 2026-12-19 (ZH)"
date: 2026-12-19
lang: zh
---

{% raw %}
> 从 246 条内容中筛选出 16 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">5条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">4条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [@mastra/core 1.91.0 发布](#item-harness-arch-1) ⭐️ 8.8/10
2. [MCP Python SDK v2.4.0 发布](#item-harness-arch-2) ⭐️ 8.3/10
3. [Agents SDK v0.28.0 发布](#item-harness-arch-3) ⭐️ 7.8/10
4. [ChatGPT 智能 UI 响应格式](#item-harness-arch-4) ⭐️ 6.8/10
5. [OpenAI 公开 Codex 插件示例仓库](#item-harness-arch-5) ⭐️ 6.5/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Google 发布 Gemini Helium](#item-agent-engineer-1) ⭐️ 7.5/10
2. [GPT-Live-1.2 加入全双工视频](#item-agent-engineer-2) ⭐️ 7.5/10
3. [Muse Glimmer 1.5 开源权重](#item-agent-engineer-3) ⭐️ 6.0/10
4. [Atlassian CEO 谈上下文供给](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Claude Conjectures 启动](#item-agent-engineer-5) ⭐️ 6.0/10
6. [llm Codex 插件 0.1a1 发布](#item-agent-engineer-6) ⭐️ 5.8/10
7. [Databricks 开源 Unity 本体](#item-agent-engineer-7) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [OpenAI 发布 GPT-Live-1.2 全双工视频](#item-ai-daily-1) ⭐️ 7.8/10
2. [OpenAI 衡量人类监督 Codex 研究决策](#item-ai-daily-2) ⭐️ 6.8/10
3. [ChatGPT 智能 UI 如何构建](#item-ai-daily-3) ⭐️ 6.8/10
4. [Anthropic 公开 270 条 Claude 生物学猜想](#item-ai-daily-4) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [@mastra/core 1.91.0 发布](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.91.0) ⭐️ 8.8/10

Mastra 发布 @mastra/core 1.91.0，为 SandboxComputer 增加基于无障碍树的桌面控制，并为知识导入器加入只读回查接口。新增 \`vault.recoverBindingToken\(\)\`，让多副本共享存储时复用当前会话令牌，避免互相失效。Valkey/Redis Streams 的事件与订阅处理也做了稳定性修复，\`@mastra/playground-ui\` 移除外观相关 API。

github · PaulieScanlon · 12月18日 11:00

**「设计要点」** SandboxComputer 通过可选的 \`accessibility\` 部件读取桌面控件树，按 ref 执行点击和改字；实验性的 \`PlatformSandbox\` 桌面模板同时提供截图、输入控制与 noVNC 查看入口。知识导入器的 \`ctx.items.lookup\(\)\` 与 \`ctx.knowledge\` 均为可选只读钩子，依赖 \`@mastra/pg\`、\`@mastra/libsql\` 新增的正文哈希列判断页面是否经人工编辑。

**「改了什么」** 相对上一版，新增无障碍树桌面操作、导入器回读与正文哈希基线、多副本令牌恢复，模型推理 span 保留 \`reasoningText\` 与工具结果。修复事件化 workflow 结果存储、会话内存泄漏及 Studio 中 scorer 轨迹缺失；\`@mastra/playground-ui\` 移除 \`appearance\` 属性、\`ActivityAppearanceProvider\` 等外观 API。

**标签**: `#sandbox`, `#memory`, `#tools`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [MCP Python SDK v2.4.0 发布](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0) ⭐️ 8.3/10

MCP Python SDK 发布 v2.4.0，新增内置 OAuth 客户端、Agent Skills、扩展 API 与客户端/服务端中间件。\`mcp.client.oauth\` 提供 \`BrowserAuth\`、\`OAuthApp\`、\`ClientCredentialsAuth\`、\`BearerAuth\` 四类实现，传入 \`auth=\` 即可自动获取、存储与刷新 access token；\`BrowserAuth\` 默认只保存到内存，长期登录需配 \`FileOAuthStore\`。Skills 让服务端在 tools 之外发布技能目录，客户端按服务端给出的大小与 SHA-256 校验文件。版本新增 Python 3.15 支持，同时移除 Python 3.10 支持。

github · maxisbey · 12月18日 23:33

**「设计要点」** OAuth 逻辑统一集中到 \`mcp.client.oauth\`，提供 OAuth flow 的逐步覆写，旧的 \`OAuthClientProvider\` 标记为弃用但仍可用。扩展用 \`Method\` 一次定义方法名、参数类型与返回类型，服务端和客户端共用同一定义；中间件分两层：\`Client\(middleware=...\)\` 可以查看并修改请求元数据，服务端继承 \`MethodMiddleware\`，按 \`on\_call\_tool\` 这类钩子收到类型化参数，\`OutgoingMiddleware\` 拦截发往客户端的通知与请求。

**「改了什么」** 相对 2.3，客户端调用不再需要自己编写 token 存储、重定向与回调处理；服务端可以发布 Skills；扩展作者只用公共 API 即可定义请求、加中间件、声明依赖以及挂载启动/停止钩子；\`Client\` 首次接受中间件。Python 3.10 支持被移除；Skills 扩展处于 Beta，扩展 API 新增强项标为 provisional，可能在 2.x 小版本变更。使用新的 OAuth 客户端时，Windows 和 macOS 需 \`truststore\` 0.10.5 或更新版本。

**标签**: `#mcp`, `#permissions`, `#runtime`, `#tools`

---

<a id="item-harness-arch-3"></a>
### [Agents SDK v0.28.0 发布](https://github.com/openai/openai-agents-python/releases/tag/v0.28.0) ⭐️ 7.8/10

openai/openai-agents-python 发布 v0.28.0，新增可选的类型化 A2A 客户端，供 Python agent 做协议级互通。流式运行可识别模型失败与 guardrail 失败；集成方可查看并移除 trace processor。VoicePipeline 增加可选的语音合成限制。MCP 侧支持过期 Streamable HTTP 会话按需续期，并允许按 agent 审批本地 MCP 工具调用。

github · openai-sdks\[bot\] · 12月18日 17:02

**「设计要点」** MCP 工具层加入两项可选控制：过期 Streamable HTTP 会话可续期，本地 MCP 工具调用可按 agent 审批。恢复运行时重新检查 shell 与 patch 工具；嵌套审批查找避免重复遍历。

**「改了什么」** 相对 v0.27.0，新增可选类型化 A2A 客户端、流式运行中的模型与 guardrail 失败标识、trace processor 的查看和移除接口、VoicePipeline 可选语音合成限制。MCP 增加过期 Streamable HTTP 会话续期与本地工具调用的按 agent 审批。

**标签**: `#runtime`, `#subagents`, `#mcp`, `#tools`

---

<a id="item-harness-arch-4"></a>
### [ChatGPT 智能 UI 响应格式](https://openai.com/index/how-we-built-intelligent-ui) ⭐️ 6.8/10

OpenAI 工程团队介绍 ChatGPT 的 Intelligent UI：一套让模型直接用答案专属界面作答的新响应格式。模型用 JSX 语法组合低层 UI 原语，并通过 JavaScript 状态、绑定和回调实现交互。为支撑该格式，ChatGPT 响应栈新增服务端编译器、客户端运行时和平台原生渲染器；团队此前试过内联 HTML 与预置答案卡，分别受限于生成速度、移动端 WebView 性能与界面覆盖范围。

rss · OpenAI Engineering · 12月18日 08:00

**「设计要点」** 格式沿用 Markdown、JSX 与 JavaScript 等模型已熟悉的语法，偏离仅限安全或延迟要求；响应栈在服务端编译、客户端运行时和平台原生渲染三个环节承接。

**标签**: `#runtime`, `#tools`, `#planning`

---

<a id="item-harness-arch-5"></a>
### [OpenAI 公开 Codex 插件示例仓库](https://github.com/openai/plugins) ⭐️ 6.5/10

\`openai/plugins\` 是 Codex 插件的示例集合，仓库在 2026-12-19 出现在 GitHub trending。每个插件放在 \`plugins/&lt;name&gt;/\` 目录下，必须带 \`.codex-plugin/plugin.json\` 清单；可选扩展面包括 \`skills/\`、\`.app.json\`、\`.mcp.json\`、插件级 \`agents/\`、\`commands/\`、\`hooks.json\`、\`assets/\` 等。默认 marketplace 文件位于 \`.agents/plugins/marketplace.json\`，指向标准的 \`plugins/\` 目录；README 还提到 API key 登录用户使用另一个 marketplace，但该句在素材中被截断。当前素材只有 Trending RSS 的 README 片段，没有 Release 说明、完整规范或代码路径。

rss · GitHub Trending Daily · 12月19日 02:24

**「设计要点」** 插件采用清单驱动：一个必需清单加一组可选扩展面，把技能、MCP 服务、子代理、命令和 hooks 收在同一个目录下；分发时由仓库级的 marketplace 清单统一指向 \`plugins/\` 目录。

**标签**: `#tools`, `#mcp`, `#subagents`, `#runtime`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Google 发布 Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) ⭐️ 7.5/10

Google 在官方博客发布新 Gemini 模型 Helium（2026-12-18），材料未给出参数规模、上下文长度、价格，也没有可复现的评测数字。HN 讨论中，KradleBench 称在 Minecraft 上的多智能体长时程基准里，Helium 是其测过表现最好的 Google 模型，速度与智能的搭配适合延迟敏感任务；这属于第三方的说法。Simon Willison 则指出，不同 thinking 档位下生成的 pelican 图差异比近期其他模型都大。

hackernews · \_hmj · 12月18日 16:33 · [社区讨论](https://news.ycombinator.com/item?id=50953587)

**「为什么重要」** 对做 coding agent 的人来说，模型选型多了一个官方选项，早期讨论集中在长时程多智能体和 thinking 档位行为上。但官方技术细节与可复现数字都缺，这些说法目前只能作为线索，不能当作结论。

**「可关注」** 可关注：thinking 档位会明显改变输出形态，接入新模型时，不妨把各档位分开做回归测试，而不是只看默认档的结果。

**「评论」** 命名是评论区最集中的不满：charlesabarnes 与 alexandre\_m 都说 Gemini 型号名难记、难与其他厂商横向比较，alexandre\_m 还把当下比作 2010 年代中期 JS 框架周更的年代。legitster 认为 Gemini 模型本身有竞争力、部分任务性价比高，但品牌被搜索和助手产品的口碑拖累。

**标签**: `#model-release`, `#agent`, `#eval`, `#orchestration`

---

<a id="item-agent-engineer-2"></a>
### [GPT-Live-1.2 加入全双工视频](https://openai.com/index/introducing-gpt-live-1-2/) ⭐️ 7.5/10

OpenAI 发布 GPT-Live-1.2，为实时模型和 API 加入全双工视频能力。Hacker News 评论称，已有开发者把该模型接入自建 PS5 MCP，直接接收完整 H.264 视频流，并随时唤醒调用。也有评论者称近一年半使用 OpenAI 音频模型时感到质量下滑。现有材料未提供基准测试、延迟、价格或破坏性变更细节，1.2 版本的实际影响仍待验证。

hackernews · ilkkao · 12月18日 16:04 · [社区讨论](https://news.ycombinator.com/item?id=50953208)

**「为什么重要」** 对做语音和视频 Agent 的团队，实时模型接入视频流会改变输入链路；Hacker News 上已有把 MCP 直接接到 H.264 流的实操。现有材料缺少延迟、价格和基准，实际收益与稳定性仍无法判断。

**「可关注」** 可关注：Agent 直接消费 H.264 流，可减少先录屏再抽帧的预处理；社区反馈的近版音频质量回退需单独验证。

**「评论」** Hacker News 评论以实操体验为主：有人把 GPT Live 1.2 接入自建 PS5 MCP，直接喂 H.264 流；有人测试音频模型一年半，认为近版实时语音质量下滑。也有评论者质疑产品定位不清，或把“全双工视频”首先联想到数字人形象。

**标签**: `#multimodal`, `#realtime-api`, `#mcp`, `#voice-agents`, `#openai`

---

<a id="item-agent-engineer-3"></a>
### [Muse Glimmer 1.5 开源权重](https://dev.meta.ai/models/muse-glimmer) ⭐️ 6.0/10

Meta 发布 Muse Glimmer 1.5 30B 稠密模型，开源权重。Hacker News 讨论中，评论者补上了 Meta 未列出的 Hugging Face 直链（meta-models/Muse-Glimmer-1.5-30B）。随条目没有官方基准数字、架构说明或技术报告，技术细节基本来自评论：有人用一个「写 HN 客户端」提示词测出它主动给出 macOS webkit 包装层难做的自定义右键菜单方案，只思考了几百 token；同一人指出它比 Qwen 4 35B 慢很多，1.0 在 M1 Max 上就不快。另一条评论把基准表现与 Mistral 5 Nano 相提并论，同时提醒这里是稠密 30B，对方是激活 7B 的 MoE。第三方 linen.ai 的图像转 HTML 评测认为，1.5 相比 1.0 大幅提升，但仍属「勉强可用」，只抓住基本结构。

hackernews · giancarlostoro · 12月18日 21:24 · [社区讨论](https://news.ycombinator.com/item?id=50957517)

**「为什么重要」** 对本地推理，30B 稠密与 MoE 的选型直接卡在显存和内存预算上；有评论以 48 GB 内存的 MacBook 为例，认为它比 95B MoE 更合适。但这些比较都依赖评论者的主观体验和单条第三方评测，缺少第一方基准，实际速度与质量仍未证实。

**「可关注」** 可关注：如果你在内存受限的机器上选模型，Muse Glimmer 1.5 与 Mistral 5 Nano 的取舍值得用自建提示词复核，图像转 HTML 这类任务目前看仍只有结构级质量。

**「评论」** 共识是开源权重进步明显。分歧在定位：有人被它对右键菜单的处理惊喜到，也有人认为与 Mistral 5 Nano 的基准相当但更慢，图像转 HTML 只算「勉强可用」。

**标签**: `#eval`, `#coding-agent`, `#open-weights`, `#local-inference`

---

<a id="item-agent-engineer-4"></a>
### [Atlassian CEO 谈上下文供给](https://latent.space/p/atlassian/) ⭐️ 6.0/10

Latent.Space 播客请到 Atlassian CEO Mike Cannon-Brookes，讨论把 Jira 与团队决策的上下文经 Teamwork Graph 提供给 Claude Code、Codex 和 Cursor，并用 Rovo 跨应用检索。节目还涉及让 agent 参加或代替人开会、内部使用 Dia，以及对「dark factory」式全自动开发的怀疑。节目称 AI 生成的合并代码在 10 月达到 70%，并追问有多少留存；材料没有给出可复现的评测或代码。

rss · Latent Space · 12月18日 15:00

**「为什么重要」** 这条路线把 coding agent 的上下文从当前提示词扩展到 Jira 与团队决策。不过访谈来自 Atlassian CEO，材料没有给出上下文选取规则或效果数据，实际影响尚未证实。

**「可关注」** 可关注：Teamwork Graph 要把 Jira issue 与团队决策接入 Claude Code、Codex、Cursor，并用 Rovo 跨应用检索；这期播客没有披露可复现的评测结果。

**标签**: `#coding-agent`, `#orchestration`, `#memory`, `#context-engineering`

---

<a id="item-agent-engineer-5"></a>
### [Claude Conjectures 启动](https://latent.space/p/ainews-claude-conjectures/) ⭐️ 6.0/10

Anthropic 公布 Claude Conjectures，计划最高投入 1 亿美元，让研究人员验证 AI 生成的生物学假说。技术论文称，项目用 11 周从公共基因组和蛋白质数据中生成约 230 万条线索，经 agent 复核筛到 33.1 万条，6 万条进入人工论坛，最终由 17 位科学家审阅 690 条并人工整理出 270 条，约占原始线索的 0.012%。Anthropic 报告 4 个入选早期示例已有实验证据，但未公布全部假说的实验成功率；论文还称，单个未发布的 Model 7 agent 在 24 小时内产生的高评分线索多于 100 个 Opus 5.5 agent，评分只衡量假说成立时的影响力。资助为每项初始 12 万美元加 10 万美元 Claude 额度，滚动评审从 2027 年 1 月开始。

rss · Latent Space · 12月18日 03:39

**「为什么重要」** 它把 agent 生成假说、分级筛选、人工复核和外部资助验证连成一条可观察的管线，但公开材料集中在筛选漏斗和内部模型对比，未给出可复现的 harness、评测机制或整体实验成功率。

**「可关注」** 可关注：从 230 万条线索筛到 270 条，论文公开了筛选漏斗和 5 分制评分标准；整体实验成功率和验证流程细节仍未给出。

**标签**: `#eval`, `#orchestration`, `#research`

---

<a id="item-agent-engineer-6"></a>
### [llm Codex 插件 0.1a1 发布](https://github.com/simonw/llm-openai-via-codex/releases/tag/0.1a1) ⭐️ 5.8/10

simonw 于 2026 年 12 月 18 日发布 \`llm-openai-via-codex\` 0.1a1，这是该 \`llm\` 插件的 alpha 版本。更新将兼容基线提到 \`llm&gt;=0.32\`，修复 Datasette Agent 等应用向 Codex 发送空 prompt 的问题；并新增 \`-o reasoning\_effort none\` 和 \`-o reasoning\_effort max\`，仅适用于支持这些取值的模型。另修复 Codex 拒绝 \`llm --schema\`、\`llm --schema-multi\` 所生成 schema 的错误，原因是这些 schema 缺少 \`additionalProperties\`。

github · simonw · 12月18日 07:10

**「为什么重要」** 对使用该插件的用户，空 prompt 与 schema 被拒这两个具体故障已有明确修复；影响范围限于该插件，不是 Codex 或 \`llm\` 主项目的通用更新。

**「可关注」** 可关注：\`llm --schema\` 生成的 schema 若缺少 \`additionalProperties\`，Codex 会拒绝；0.1a1 已补上该字段。

**标签**: `#coding-agent`, `#harness`, `#tooling`

---

<a id="item-agent-engineer-7"></a>
### [Databricks 开源 Unity 本体](https://latent.space/p/databricks-unity-ontology/) ⭐️ 5.5/10

据 Latent Space 报道，Databricks 开源 Unity Ontology（原名 Genie Ontology），将其定位为企业数据的语义上下文层，供自主 agent Genie 使用。Databricks 称初始实现已发布在 Unity Catalog OSS 的一个分支，配套 Ontology Manager 控制面、Unity Ontology MCP 与多种 API，并计划支持 RDF、OWL、OKF 和 Apache Ossie 格式的导入导出。报道还提到 Databricks 以 2360 亿美元估值完成 40 亿美元战略融资，营收 run-rate 超过 80 亿美元、同比增长逾 70%，资金将用于推进 Genie 与 Unity Ontology；该报道未给出架构细节、代码或基准数据。

rss · Latent Space · 12月18日 17:59

**「为什么重要」** Databricks CTO 称上下文层正成为企业 AI 的瓶颈，并主张其应开放且易扩展；报道把 Snowflake、Palantir、Microsoft、NVIDIA 列为接近的竞品，其中仅 NVIDIA 也开源了产品。对企业数据平台上的 agent 团队，这提供了判断上下文层竞争与治理接口的参照，但当前材料仍缺实现细节，影响尚待验证。

**「可关注」** 可关注：Unity Ontology 以 Unity Catalog OSS 分支、MCP、API 和 Ontology Manager 组合交付，并把 RDF、OWL 等格式支持列为计划；做企业 agent 的上下文与权限治理时，应跟踪这些接口的实际可用性，但现有材料没有代码、架构或基准可供验证。

**标签**: `#memory`, `#orchestration`, `#context-layer`, `#coding-agent`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [OpenAI 发布 GPT-Live-1.2 全双工视频](https://openai.com/index/introducing-gpt-live-1-2) ⭐️ 7.8/10

OpenAI 官方博客宣布 GPT-Live-1.2 为 ChatGPT 与 OpenAI API 带来全双工视频能力：模型在听你说话并实时回应时，可以同时看到你分享的内容。帖子正文只有这一句话，未给出发布日期、开放时间与地区、定价、支持范围、基准测试结果，也未说明与上一版的差异。

rss · OpenAI Blog · 12月18日 08:00

**「为什么重要」** 全双工视频把视觉输入从按轮次上传改成边说边看的连续通道；按公告描述，语音与画面不再串行等待。实际接口形态与可用范围尚未公布。

**「可关注」** 可关注：OpenAI API 上全双工视频的接口形式、并发限制与计费口径均未随公告给出，需等后续文档确认。

**标签**: `#model`, `#lab`, `#product`

---

<a id="item-ai-daily-2"></a>
### [OpenAI 衡量人类监督 Codex 研究决策](https://openai.com/index/human-oversight-of-ai-research) ⭐️ 6.8/10

OpenAI 发布博客，介绍如何衡量人类对 Codex 参与 AI 研究时的监督程度。做法是追踪 Codex 在设计实验时做出的决策，并统计研究者能识别出这些决策的频率。博客只给出这一层描述，未公开具体方法、数据或结论。

rss · OpenAI Blog · 12月18日 11:30

**「为什么重要」** agent 参与实验设计时，人类能否察觉它做了哪些决策，关系到监督是否真正发生。这条给出了一个可以量化的衡量方向，但目前没有结果可供参照。

**「可关注」** 可关注：把“研究者能否识别 Codex 的每个实验设计决策”当作监督指标来测；此次只说明会记录识别频率，尚无数据和结论。

**标签**: `#eval`, `#policy`, `#lab`, `#product`

---

<a id="item-ai-daily-3"></a>
### [ChatGPT 智能 UI 如何构建](https://openai.com/index/how-we-built-intelligent-ui) ⭐️ 6.8/10

OpenAI 工程博客介绍 ChatGPT 中 Intelligent UI 的构建方式。文中列出四个组成部分：新的响应格式、服务端编译器、客户端运行时和平台原生渲染器。所给材料未展开具体能力、与旧方案的差异或效果数据。

rss · OpenAI Blog · 12月18日 08:00

**「可关注」** 可关注：OpenAI 将 Intelligent UI 拆成响应格式、服务端编译器、客户端运行时、平台原生渲染器四层，这是其官方公开的架构描述。

**标签**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [Anthropic 公开 270 条 Claude 生物学猜想](https://mp.weixin.qq.com/s?__biz=MzIwNzc2NTk0NQ==&amp;mid=2247624457&amp;idx=1&amp;sn=58388cb52a3ac8acdcb9d789879aa62b) ⭐️ 5.0/10

夕小瑶科技说转述称，Anthropic 公开 270 条由 Claude 提出的生物学猜想，命名 Claude Conjectures，并出资最高 1 亿美元请高校和非营利实验室验证，其中 4 条已获初步实验支持。做法是撤掉生信软件，把约 53 万个基因组和序列片段切成最多 6.4 万碱基的窗口，原始序列直接交给模型识别结构，团队内部叫它「凝视基因组」。该账号称第 8 周换上内部 Model 7 后，每十亿输出 token 产出的高分线索翻了 10 倍，跨六代模型对比的单位 token 效率差 50 倍，且由数千个 Claude 分工、互查、翻论文，遇缺工具时自己造。这是一篇二手转述，未附 Anthropic 官方公告链接，标题中的「神秘 Model 7」「悬赏 1 亿美元」没有一手材料佐证。

rss · 夕小瑶科技说 · 12月18日 02:44

**「为什么重要」** 猜想本身还不是结论，但「从数据里提出假设、再把验证外包出去」这个流程，比模型复现已知结果更值得记录。目前只有一篇转述，机制与数字都需要官方口径复核。

**「可关注」** 可关注：去掉领域软件、把原始序列直接交给模型这条路径是否可复现，取决于原始窗口数据、猜想清单和判分标准是否公开。

**标签**: `#model`, `#lab`, `#industry`

---
{% endraw %}
