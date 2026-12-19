---
layout: default
title: "Horizon Summary: 2026-12-19 (ZH)"
date: 2026-12-19
lang: zh
---

{% raw %}
> 从 234 条内容中筛选出 16 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">5条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">4条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [MCP SDK v2.4.0 发布](#item-harness-arch-1) ⭐️ 8.8/10
2. [Agents SDK v0.28.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [adk-python v1.40.0 安全加固](#item-harness-arch-3) ⭐️ 7.8/10
4. [ChatGPT 智能 UI 响应格式解析](#item-harness-arch-4) ⭐️ 7.8/10
5. [openai/plugins 公布插件布局](#item-harness-arch-5) ⭐️ 6.0/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Gemini Helium 模型发布](#item-agent-engineer-1) ⭐️ 7.0/10
2. [llm-openai-via-codex 0.1a1 发布](#item-agent-engineer-2) ⭐️ 6.3/10
3. [GPT-Live-1.2 支持全双工视频流](#item-agent-engineer-3) ⭐️ 6.0/10
4. [Anthropic 发布 Rattle 语言](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Rattle 解析器三处 bug](#item-agent-engineer-5) ⭐️ 5.5/10
6. [Databricks 开源 Unity 本体](#item-agent-engineer-6) ⭐️ 5.5/10
7. [Atlassian CEO 质疑全自动暗工厂](#item-agent-engineer-7) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [GPT-Live-1.2 加入全双工视频](#item-ai-daily-1) ⭐️ 9.3/10
2. [OpenAI 测量 Codex 研究人工监督](#item-ai-daily-2) ⭐️ 7.3/10
3. [OpenAI 拆解 ChatGPT 智能界面架构](#item-ai-daily-3) ⭐️ 6.8/10
4. [Claude 提出 270 条生物学猜想](#item-ai-daily-4) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [MCP SDK v2.4.0 发布](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0) ⭐️ 8.8/10

MCP Python SDK v2.4.0 加入内置 OAuth 客户端、Agent Skills 扩展、统一扩展 API 和客户端/服务端中间件。OAuth 客户端由 mcp.client.oauth 提供，BrowserAuth、OAuthApp、ClientCredentialsAuth、BearerAuth 分别覆盖 CLI、多用户 Web、服务账号和已有令牌场景；SDK 负责令牌获取、存储与刷新。Skills 扩展（SEP-2640）允许服务端随工具发布技能目录，客户端列出并读取文件，并校验大小与 SHA-256。此次新增 Python 3.15 支持，移除 Python 3.10，并标记 OAuthClientProvider 等旧 provider 弃用。

github · maxisbey · 12月18日 23:33

**「设计要点」** OAuth 层把令牌存储抽成 OAuthStore，BrowserAuth 默认放内存，FileOAuthStore 将令牌加密写入文件；Web 场景由 OAuthApp 统一管理多用户令牌，缺权时抛 AuthorizationRequiredError，任一共享存储的进程都可处理回调。扩展层用 Method 一次声明方法名、参数类型和结果类型，服务端与客户端共用，并支持声明依赖、启动/停止钩子以及双向中间件；服务端中间件按 on\_call\_tool、on\_list\_tools 等类型化钩子拦截请求。

**「改了什么」** 相对 2.3，新增完整 OAuth 客户端和 Skills 扩展，扩展可以声明依赖、加中间件并参与生命周期，客户端可挂中间件，服务端中间件改为类型化 MethodMiddleware。运行环境新增 Python 3.15，移除 Python 3.10；旧的 OAuthClientProvider 等迁移期弃用。

**标签**: `#mcp`, `#permissions`, `#runtime`, `#tools`

---

<a id="item-harness-arch-2"></a>
### [Agents SDK v0.28.0 发布](https://github.com/openai/openai-agents-python/releases/tag/v0.28.0) ⭐️ 7.8/10

openai-agents-python v0.28.0 于 2026-12-18 发布。新增可选的类型化 A2A 客户端提升 Python agent 互操作能力；流式运行能区分模型失败与 guardrail 失败；集成可检查并移除 trace processor；MCP 增加过期 Streamable HTTP 会话续期和按 agent 审批本地 MCP 工具调用；VoicePipeline 新增可选语音合成限制。changelog 只列出 PR 链接，未注明 breaking change。

github · openai-sdks\[bot\] · 12月18日 17:02

**「设计要点」** A2A 客户端为可选启用；MCP 的会话续期和本地工具审批都是 opt-in；运行时可统一管理 trace processor，并把流式运行中的模型失败与 guardrail 失败分别归因。

**「改了什么」** 相对 v0.27.0，新增类型化 A2A 客户端、VoicePipeline 语音合成限制、可检查并移除 trace processor，以及 MCP 的两项 opt-in 能力：过期 Streamable HTTP 会话续期、按 agent 审批本地 MCP 工具调用。修复覆盖恢复运行时复查 shell 与 patch 工具审批、A2A 请求大小检查与嵌套回复内存占用、取消后的 sandbox/runner 清理，以及 Codex 显式工具环境不泄漏宿主凭据。

**标签**: `#a2a`, `#runtime`, `#tools`, `#observability`, `#agents`

---

<a id="item-harness-arch-3"></a>
### [adk-python v1.40.0 安全加固](https://github.com/google/adk-python/releases/tag/v1.40.0) ⭐️ 7.8/10

google/adk-python 发布 v1.40.0，主体是一批安全加固修复（\#8745）。YAML agent 配置封堵 yaml/ruamel 反序列化入口、内部 ADK 开关与私有内置工具名；CLI 对 app\_name 和 Dockerfile ENV/字面量做换行校验，RUN/CMD 改用 exec 形式。依赖改为 authlib&gt;=1.9.1,&lt;2、opentelemetry-api/sdk 上界 &lt;=1.45.2；legacy v0 session 的 events.actions unpickle 收窄到 ADK、Pydantic 与标准库类型白名单。工具层给 RestApiTool、OpenAPIToolset、APIHubToolset、ApplicationIntegrationToolset、load\_web\_page、ComputerUseToolset 加 SSRF 防护（host/IP 校验、IP pinning、禁重定向，私有网访问需 allow\_private\_network\_access 显式开启），BigQuery 加 SQL 注入防护并把 WriteMode.PROTECTED 限定在会话匿名数据集，Spanner 在建库前校验 database\_id 语法，ExecuteBashTool 允许列表按整 shell token 匹配。

github · gao-yuhan · 12月18日 01:52

**「设计要点」** 边界默认拒绝：LiteLLM 代理端点未知时 fail closed，SSRF 防护默认挡私有网访问、需显式 opt-in，legacy session 反序列化走显式白名单。

**「改了什么」** 相对 v1.39.1，安全面补上上述全部项：YAML 配置、CLI/Dockerfile 渲染、依赖区间、session 反序列化白名单、多类工具的 SSRF 与 SQL 注入防护。功能面新增把 ADK session ID 作为 x-litellm-session-id 转发到 LiteLLM Proxy，并去掉 Gemini 1.x / 2+ 的过时模型 id 判断；eval 对 Gemini 4+ 与无编号当前模型改传 ThinkingLevel，Gemini Developer API 上 Gemini 3+ 开启 server-side tool 与 function tool 组合。

**标签**: `#permissions`, `#tools`, `#runtime`

---

<a id="item-harness-arch-4"></a>
### [ChatGPT 智能 UI 响应格式解析](https://openai.com/index/how-we-built-intelligent-ui) ⭐️ 7.8/10

OpenAI 工程博客介绍 Intelligent UI：ChatGPT 不再只输出文本，可用为单次回答定制的界面作答，界面由 JSX 组件和 JavaScript 交互逻辑渲染。模型用 box、text 等底层原语组件组合布局，用 state、绑定和回调实现交互，格式接近 MDX，但组件集由 OpenAI 自建。为支持该格式，团队在响应栈中加入服务端编译器、客户端运行时和平台原生渲染器，称这是 ChatGPT 上线以来对响应系统的最大改动之一。源文截断，沙箱、失败模式与具体约束未展开。

rss · OpenAI Engineering · 12月18日 08:00

**「设计要点」** 运行时分为服务端编译器、客户端运行时与平台原生渲染器。组件粒度在“能组合未预期界面”和“不必每次重建整套 UI”之间取舍；语法沿用 Markdown、JSX、JavaScript，偏离部分受安全与延迟要求约束，以便把训练重点放在判断力上。前期 HTML 方案受生成慢、移动端 WebView 性能与割裂感限制；预置卡片则难以覆盖长尾请求。

**标签**: `#runtime`, `#tools`, `#sandbox`

---

<a id="item-harness-arch-5"></a>
### [openai/plugins 公布插件布局](https://github.com/openai/plugins) ⭐️ 6.0/10

GitHub Trending 收录 openai/plugins，仓库收集 Codex 插件示例。每个插件位于 plugins/ 下，必须带 .codex-plugin/plugin.json 清单，并可选附带 skills/、.app.json、.mcp.json、插件级 agents/、commands/、hooks.json、assets/ 等文件或目录。默认 marketplace 位于 .agents/plugins/marketplace.json，指向标准 plugins/ 目录；摘录还提到 API key 登录用户使用单独 marketplace，但 README 片段在此截断，未给出规范、版本或变更记录。

rss · GitHub Trending Daily · 12月19日 01:50

**「设计要点」** 插件以 .codex-plugin/plugin.json 为必需清单，skills/、.app.json、.mcp.json、插件级 agents/、commands/、hooks.json、assets/ 均为可选伴随面；默认 marketplace 由 .agents/plugins/marketplace.json 指向标准 plugins/ 目录。

**标签**: `#tools`, `#mcp`, `#subagents`, `#runtime`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Gemini Helium 模型发布](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) ⭐️ 7.0/10

Hacker News 上一条提交指向 Google 官方博客，宣布新的 Gemini 模型家族 Gemini Helium。该条目没有附带博客正文，因此没有参数、基准数字、价格和上下文长度可供核对。讨论主要围绕 Gemini 命名难记展开；有一条评论引用第三方 KradleBench 的 Minecraft 多智能体长时程基准，称 Helium 是 Google 表现最好的模型，速度快、适合延迟敏感任务，但这是单条未经核实的说法。需要做模型路由或重设 eval 基线的 agent 工程师，目前只能从这条提交得知发布存在，拿不到可用的技术细节。

hackernews · \_hmj · 12月18日 16:33 · [社区讨论](https://news.ycombinator.com/item?id=50953587)

**「为什么重要」** Google 官方确实发布了一个新模型家族，但条目没有给出能力、价格或限制，无法据此判断是否需要重跑评测或调整路由。唯一的具体性能指向来自评论区的一条第三方基准引用，尚未核实。

**「可关注」** 可关注：等 Google 博客正文或模型卡出现后，再对照延迟、上下文长度和价格评估是否进入路由候选；那条 Minecraft 基准里的延迟敏感说法，目前只有一条评论支撑。

**「评论」** 多数评论认为 Gemini 的命名让人分不清各代模型，也难以与其他厂商横向比较，有人把它比作 mid-2010s 每周冒出新 JS 框架的年代。另有用户认为 Google 的品牌形象受到搜索产品和助手产品拖累。产品体验方面，有人吐槽 Gmail/Docs 里 Gemini 的邮件草稿质量，也有人问这些产品到底用的是哪个 Gemini 型号。

**标签**: `#eval`, `#orchestration`, `#model-release`, `#coding-agent`

---

<a id="item-agent-engineer-2"></a>
### [llm-openai-via-codex 0.1a1 发布](https://github.com/simonw/llm-openai-via-codex/releases/tag/0.1a1) ⭐️ 6.3/10

simonw 发布 llm-openai-via-codex 0.1a1 alpha。该版本升级以兼容 llm&gt;=0.32，修复 Datasette Agent 等应用可能向 Codex 发送空 prompt 的问题；新增面向支持模型的 \`-o reasoning\_effort none\` 与 \`-o reasoning\_effort max\`。此外，Codex 会拒绝 llm --schema 和 llm --schema-multi 生成的、缺少 \`additionalProperties\` 的 schema，此版本修复了该错误。

github · simonw · 12月18日 07:10

**「为什么重要」** 对通过 llm --schema 或 llm --schema-multi 把结构化输出接到 Codex 后端的链路，schema 缺少 \`additionalProperties\` 是一个具体的兼容障碍，0.1a1 在插件侧修复了这条拒绝路径。空 prompt 与 reasoning\_effort 的调整同样服务于调用兼容；版本仍属 alpha。

**「可关注」** 使用 llm --schema 或 llm --schema-multi 向 Codex 模型传 schema 时，0.1a1 修复了因缺少 \`additionalProperties\` 被拒的错误，该版本目前仍是 alpha。

**标签**: `#coding-agent`, `#harness`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [GPT-Live-1.2 支持全双工视频流](https://openai.com/index/introducing-gpt-live-1-2/) ⭐️ 6.0/10

OpenAI 发布 GPT-Live-1.2，官方标题写明支持 full-duplex 视频流。该 HN 条目只有标题和评论，未给出 API 形态、延迟、价格、基准测试或兼容性变更。对做实时多模态与语音 agent 的团队，这是需要扫描的新品，但能否用于生产还缺参数。

hackernews · ilkkao · 12月18日 16:04 · [社区讨论](https://news.ycombinator.com/item?id=50953208)

**「为什么重要」** 实时多模态 agent 的输入从音频扩到视频流，会直接影响采集、编码和决策链路的选型。当前只有发布标题，能力边界与成本都未确认，先观察再评估更稳妥。

**「可关注」** 可关注：已有评论者把 GPT Live 1.2 接进自建 MCP，用 h264 视频流做游戏伴随场景，并保留设备控制通道；同一讨论里对「全双工视频」的定义和近期 OpenAI 音频模型表现都有质疑。

**「评论」** 评论分歧集中在命名和产品定位。有用户认为模型并非同时收发视频，「full-duplex video」会误导；也有人问这模型面向谁、解决什么问题，并反馈近一年 OpenAI 音频模型体验下滑，但只给出主观使用感受。

**标签**: `#realtime`, `#multimodal`, `#voice-agent`, `#video`

---

<a id="item-agent-engineer-4"></a>
### [Anthropic 发布 Rattle 语言](https://github.com/anthropics/rattle) ⭐️ 6.0/10

Anthropic 研究人员 Ben Driscoll、Rohan Yadav、sujayakar 发布 Rattle，一个带细化验证方向的早期研究语言/编译器，代码放在 GitHub 的 anthropics/rattle。三人称以研究制品形式分享，并在 Hacker News 上答疑、征集反馈。现有材料未给出基准数据，也没有与 coding agent 或 harness 集成的说明。有评论者指出，细化定理的假设，如公平性，只散落在 README 示例里，难以判断验证的适用性。

hackernews · guybedo · 12月18日 16:15 · [社区讨论](https://news.ycombinator.com/item?id=50953345)

**「为什么重要」** 它把细化验证放进语言与编译器，但仍是早期研究产物；现有材料未给出基准，也未显示与 coding agent harness 的集成。对做 agent 工具链的人，可看的是验证前提如何暴露给使用者，而不是直接接入。

**「可关注」** 可关注：若要把形式化验证接进 agent 生成代码流程，细化条件与假设是否写明，比语言特性更先决定评估成本；评论者指出公平性等前提埋在 README 示例里。

**「评论」** 讨论尚无共识：创建者到场答疑并邀请反馈，评论者 johnbender 质疑细化定理的假设说明不足、难判断适用性，另几位则在介绍各自的语言项目，并提到人类理解代码的成本。

**标签**: `#coding-agent`, `#programming-language`, `#verification`, `#compiler`, `#research`

---

<a id="item-agent-engineer-5"></a>
### [Rattle 解析器三处 bug](https://modulovalue.com/blog/bugs-in-a-verified-parser/) ⭐️ 5.5/10

博客文章列举 Anthropic 编译器 Rattle 解析器的三处 bug，标题称其为 verified 编译器。HN 讨论中有人贴出 Rattle README：表面语言尚未定义语义，前端把源码编译到 MIR 的过程是 trusted，威胁模型 README 还单列了“前端已知 bug”一节。按项目自述，解析器不在验证范围内，这三处 bug 不构成对已验证部分的直接反例。材料未给出三处 bug 的细节，成因未经复核。

hackernews · Lobsters · 12月18日 23:17 · [社区讨论](https://news.ycombinator.com/item?id=50958822)

**「为什么重要」** 验证边界画在哪里，比 verified 这个标签更能决定声明是否成立；这次讨论把边界摆到了明面。三处 bug 对验证主张的实际影响仍未经证实。

**「可关注」** 可关注：读到 verified 先去找 threat model 与 trusted 边界；前端 trusted、规格本身写错，都是项目已声明的已知风险。

**「评论」** 跟帖主要指出项目已自述前端 trusted，README 里也写了已知前端 bug，因此“verified”的落差没有那么大。讨论随后转向规格本身：从代码或 prompt 生成规格再验证只是 validation，不保证意图被形式化正确；另一条意见是软件规格比数学定理更容易藏错。

**标签**: `#coding-agent`, `#eval`, `#formal-verification`, `#compilers`

---

<a id="item-agent-engineer-6"></a>
### [Databricks 开源 Unity 本体](https://latent.space/p/databricks-unity-ontology/) ⭐️ 5.5/10

Databricks 本周开源 Unity Ontology（原 Genie Ontology），并把它定位为企业 agent 的开放、受治理上下文层。首个实现位于 Unity Catalog OSS 的 ontology 分支，配套 Ontology Manager 控制面、Unity Ontology MCP 与若干 API；官方还计划支持 RDF、OWL、OKF 和 Apache Ossie 的导入导出。这紧接上月新版 Genie 发布；Databricks 同时宣布 40 亿美元战略融资、估值 2360 亿美元，称资金将用于推进 Genie 与 Unity Ontology。

rss · Latent Space · 12月18日 17:59

**「为什么重要」** Databricks CTO Matei Zaharia 表示，上下文层正成为企业 AI 的瓶颈，需要开放且易于扩展。该市场已有 Snowflake、Palantir、Microsoft、NVIDIA 等参与者，文章称其中仅 NVIDIA 也开源了相关产品；开放能否换来实际生态仍有待观察。

**「可关注」** 可关注：首个实现只放在 Unity Catalog OSS 的 ontology 分支，不在主干；RDF、OWL、OKF、Apache Ossie 的导入导出仍列为计划，兼容性要等实际落地。

**标签**: `#memory`, `#orchestration`, `#context-layer`

---

<a id="item-agent-engineer-7"></a>
### [Atlassian CEO 质疑全自动暗工厂](https://latent.space/p/atlassian/) ⭐️ 5.5/10

Latent Space 播客这期嘉宾是 Atlassian CEO Mike Cannon-Brookes，他称完全自主的「暗工厂」（dark factory）被过度吹捧。同场介绍 Atlassian 的产品路线：Teamwork Graph 为单个 Jira issue 挑选上下文，Rovo 负责跨应用检索，Jira 把规格和团队决策送进 Claude Code、Codex、Cursor。节目由 Atlassian 赞助，公开文本只提供章节提纲，技术细节和基准要听完整访谈。提纲还提到 DX 覆盖 340,000+ 工程师、500+ 组织的观察，以及「10 月 AI 占合并代码 70%」这一数字，并追问留存多少，但摘录里没有答案。

rss · Latent Space · 12月18日 15:00

**「为什么重要」** 给 coding agent 喂项目上下文是当前落地难点，Atlassian 把 Jira 里的规格与决策当成上下文源，对接三家主流 agent，是一个具体的产品方向。它实际能提升多少，目前只有 CEO 的说法，摘录里没有数据支撑。

**「可关注」** 可关注：Teamwork Graph 按 issue 选上下文、再由 Rovo 跨应用检索的做法，但摘录没写挑选规则，也没有效果数字，需要看完整访谈或官方文档才能判断。

**标签**: `#coding-agent`, `#orchestration`, `#memory`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [GPT-Live-1.2 加入全双工视频](https://openai.com/index/introducing-gpt-live-1-2) ⭐️ 9.3/10

OpenAI 发布 GPT-Live-1.2，为 ChatGPT 和 OpenAI API 带来全双工视频能力：模型在实时听和回应的同时，能看到用户分享的内容。官方公告只有两句话，未给出延迟、分辨率、帧率、支持模型列表、地区与套餐范围，也没有对比基线或评测数据。

rss · OpenAI Blog · 12月18日 08:00

**「为什么重要」** 以往视频输入多为分轮上传再回答，这次公告称：边听边说时也能持续看到画面。对做实时语音 agent 和 harness 的团队来说，输入形态从单帧快照变成持续视频流；不过具体开放范围与性能指标尚未给出。

**「可关注」** 可关注：API 侧以什么形式接入视频流，以及全双工下的延迟预算和打断后的回调机制；这两项原文都没有交代。

**标签**: `#model`, `#lab`, `#product`

---

<a id="item-ai-daily-2"></a>
### [OpenAI 测量 Codex 研究人工监督](https://openai.com/index/human-oversight-of-ai-research) ⭐️ 7.3/10

OpenAI 发布文章，讨论 AI 研究中的人工监督，并测量 Codex 在设计实验时做出的决策，以及研究者识别这些决策的频率。当前可见内容只有一句摘要，未披露方法、样本量或结果。

rss · OpenAI Blog · 12月18日 11:30

**「为什么重要」** 这项测量把监督问题落到具体决策：研究者能否认出 agent 在实验设计中的选择，而不是只停留在原则讨论。

**标签**: `#eval`, `#policy`, `#lab`, `#product`

---

<a id="item-ai-daily-3"></a>
### [OpenAI 拆解 ChatGPT 智能界面架构](https://openai.com/index/how-we-built-intelligent-ui) ⭐️ 6.8/10

OpenAI 发布工程文章，介绍 ChatGPT 的 Intelligent UI 由四部分组成：新的响应格式、服务端编译器、客户端运行时和平台原生渲染器。原文目前仅有一句架构概述，未给出性能数字、版本号、上线时间或改动前后的对比。文章定位偏工程细节，不是模型或产品发布。

rss · OpenAI Blog · 12月18日 08:00

**「为什么重要」** 这条给出了 ChatGPT 渲染交互界面的分层方式：响应格式由服务端编译，渲染交给平台原生组件。对需要为 agent 输出设计结构化协议的读者，这是一个可用于对照的官方实现样本。

**「可关注」** 可关注：响应格式与服务端编译器之间的分工，以及客户端运行时如何把编译结果交给平台原生渲染器。

**标签**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [Claude 提出 270 条生物学猜想](https://mp.weixin.qq.com/s?__biz=MzIwNzc2NTk0NQ==&amp;mid=2247624457&amp;idx=1&amp;sn=58388cb52a3ac8acdcb9d789879aa62b) ⭐️ 5.0/10

据微信公众号「夕小瑶科技说」报道，Anthropic 公开了 270 条由 Claude 提出的生物学猜想（Claude Conjectures），并设最高 1 亿美元悬赏，邀请高校与非营利实验室验证。报道称其中 4 条已获初步实验支持；团队让数千个 Claude 直接读取原始 DNA 序列窗口，并称将底层模型换成内部模型 Model 7 后，每十亿输出 token 的高分线索产出提升 10 倍。该文未给出 Anthropic 官方一手链接，相关数字及「Model 7 接入 4 周找出 75% 猜想」等说法仍属媒体转述，待官方材料核实。

rss · 夕小瑶科技说 · 12月18日 02:44

**「为什么重要」** 若获官方确认，这会是 AI 从证明已有猜想走向提出可检验生物学假说的案例。报道还称 Anthropic 自家实验室难以独立完成验证，需借助外部实验室，悬赏规模也反映这一缺口。

**「可关注」** 可关注：报道描述的系统撤掉现成生信软件，让模型直接读原始序列，并用大量并行 Claude 分工、互查来筛假说；若一手材料公布，重点看其打分标准、假说筛选流程和外部复现结果。

**标签**: `#model`, `#lab`, `#industry`

---
{% endraw %}
