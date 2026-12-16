---
layout: default
title: "Horizon Summary: 2026-12-16 (ZH)"
date: 2026-12-16
lang: zh
---

{% raw %}
> 从 176 条内容中筛选出 16 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">8条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [Agent Framework 1.28 版](#item-harness-arch-1) ⭐️ 8.3/10
2. [adk-go v2.10.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [Agents 0.37.0 发布](#item-harness-arch-3) ⭐️ 7.3/10
4. [openai/plugins 插件目录结构](#item-harness-arch-4) ⭐️ 5.5/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [两家 AI SDK 让 Go 二进制增加 75 MB](#item-agent-engineer-1) ⭐️ 7.5/10
2. [Google 发布 Gemini Decision 2](#item-agent-engineer-2) ⭐️ 6.5/10
3. [Sprites 沙箱接入 Datasette](#item-agent-engineer-3) ⭐️ 6.5/10
4. [Ash-Droid 在 8 GB Jetson 上驱动机械臂](#item-agent-engineer-4) ⭐️ 6.3/10
5. [Manifest 谈 Harbor 评测任务](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Datasette 1.0a49 发布](#item-agent-engineer-6) ⭐️ 5.8/10
7. [Hugging Face 下载量还能当采用度指标吗](#item-agent-engineer-7) ⭐️ 5.5/10
8. [Sage Evolve 自进化后训练框架](#item-agent-engineer-8) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [Copilot Fusion 能耗估算低 41%](#item-ai-daily-1) ⭐️ 7.3/10
2. [GPT-6 Cyber 评估 NGINX 漏洞](#item-ai-daily-2) ⭐️ 7.1/10
3. [Deutsche Telekom 用 Codex 做通话实时翻译](#item-ai-daily-3) ⭐️ 5.8/10

**[AI 羊毛](#sec-ai-deals)**
1. [Infisical 推出 Home Lab 免费许可](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [Agent Framework 1.28 版](https://github.com/microsoft/agent-framework/releases/tag/python-1.28.0) ⭐️ 8.3/10

microsoft/agent-framework 发布 Python 包 1.28.0。\`agent-framework-foundry\` 新增不安装协议宿主即可使用的 \`FoundryToolbox\`，并提供可选 A2A 托管包；\`agent-framework-core\` 修复运行失败后重试会重复执行已完成工具调用，流式场景也保持工具结果与调用配对。\`agent-framework-openai\` 在 Responses API 重放时保留原生文件搜索和网页搜索历史；无状态重放遇到缺少关联加密推理的搜索历史会直接拒绝，不再静默丢弃调用，可选保留 \`Content.protected\_data\`、使用服务端续接或省略整组推理与工具调用。Foundry 托管拆成共享基础设施与 Responses/Invocations 协议宿主，属破坏性变更，直接依赖共享层的应用要补装协议包并按迁移指南修改导入。

github · eavanvalkenburg · 12月15日 19:38

**「设计要点」** Foundry 托管拆成共享基础设施与协议宿主，入口统一为 \`agent\_framework.foundry\`，应用按需安装 Responses、Invocations 或 A2A 包。搜索历史重放把搜索调用、工具调用与加密推理视为一组；父 agent 把另一个 agent 当工具调用时，工具审批状态按子调用隔离。

**「改了什么」** 相对 python-1.27.0，Foundry 托管从单一发布候选拆成共享层与 Responses/Invocations 协议宿主，直接依赖共享托管的项目必须补装协议包并按迁移指南改导入。新增不依赖协议宿主的 \`FoundryToolbox\` 与可选 A2A 托管；Responses API 重放保留搜索历史，无状态重放开始拒绝缺少加密推理的搜索历史。

**标签**: `#runtime`, `#tools`, `#subagents`

---

<a id="item-harness-arch-2"></a>
### [adk-go v2.10.0 发布](https://github.com/google/adk-go/releases/tag/v2.10.0) ⭐️ 7.8/10

google/adk-go 发布 v2.10.0，包含多处破坏性变更。llminternal 中，AfterModelCallback 返回的替换对象不再从模型响应继承 Partial、TurnComplete 或 UsageMetadata；在 SSE 流式运行中，如果回调替换 partial chunk 时没有把 Partial 设为 true，就会发出一个完整且已持久化的事件，该 chunk 内的函数调用也会立即执行，不再等待聚合响应；创建上下文缓存时，需要把 UsageMetadata 复制到替换对象上。Live 会话调整了 blob flush 顺序与 MIME 过滤：保存失败时只记录日志并丢弃缓存，不再终止运行。gemini.NewModel 在 Live 模式下的默认端点，以及带 &quot;projects/&quot; 的模型名所走的路由，也发生变化。

github · adk-go-bot · 12月15日 16:51

**「设计要点」** 模型回调层引入更严格的替换语义：回调结果决定事件是否持久化、函数调用是否提前执行，缓存创建依赖显式 UsageMetadata。Live 运行在 TurnComplete 控制事件之前刷新音频 blob，并以 MIME 类型白名单管理缓存。

**「改了什么」** 相对 v2.9.0，回调替换不再隐式继承流式控制字段和缓存元数据；Live 音频保存改为先输出已刷新事件，再发送 TurnComplete，空 MIME 类型不再写入缓存，保存失败不中断会话；Agent Engine 部署新增 --secret，另新增 Firestore session service 与 context filter plugin。

**标签**: `#runtime`, `#prefix-cache`, `#memory`, `#permissions`

---

<a id="item-harness-arch-3"></a>
### [Agents 0.37.0 发布](https://github.com/cloudflare/agents/releases/tag/agents%400.37.0) ⭐️ 7.3/10

cloudflare/agents 发布 0.37.0，为 AI SDK、AIChatAgent 和 Think 接入 OTLP 追踪，模型与工具调用可显示在 Cloudflare Agents 面板。AI SDK v6/v7 可用 \`wrapAISDK\(ai, \{ tracing: \{ exporter: env.OTLP \} \}\)\`，v7 的文本调用也可改用 \`cloudflareTelemetry\`；跨度按 \`invoke\_agent\`、\`chat\`、\`execute\_tool\` 分层。PiHarness 与 \`piTracing\(\)\` 默认记录提示词、工具参数与结果、错误文本。同步升级时，\`@cloudflare/think\` 0.26.0 和 \`@cloudflare/ai-chat\` 0.13.0 要求 \`agents\` &gt;=0.37.0。

github · github-actions\[bot\] · 12月15日 21:09

**「设计要点」** Agent 内自动 flush 跨度；普通 Worker 需用 \`agents/observability\` 的 \`otlpTracing\(\)\` 创建追踪，再调用 \`ctx.waitUntil\(tracing.flush\(\)\)\`。SDK 不自动发现绑定：未设置 \`tracing\` 时不会向 OTLP 发送内容，且账户需开启 Observability 才能在代理视图中看到追踪。

**「改了什么」** 相对 0.36，\`PiHarness\`/\`piTracing\(\)\` 默认发送 prompt、系统提示、工具 schema、工具参数与结果及错误文本；\`content: false\` 只保留元数据，\`messages\`、\`systemInstructions\`、\`tools\`、\`toolCalls\`、\`errors\` 可逐项开关。Think 删除 \`think\_start\`、\`chat\_submission\`、\`chat\_interaction\` 等跨度，一轮只留一个 \`invoke\_agent\` 及其 \`chat\`、\`execute\_tool\` 子跨度；Workers 自定义跨度不再进入 Agents 视图，\`storeMessages\` 与 \`storeTools\` 也不再限制 OTLP 记录内容。

**标签**: `#runtime`, `#tools`, `#permissions`

---

<a id="item-harness-arch-4"></a>
### [openai/plugins 插件目录结构](https://github.com/openai/plugins) ⭐️ 5.5/10

GitHub trending 收录 openai/plugins，仓库汇集 Codex 插件示例。每个插件放在 \`plugins/&lt;name&gt;/\` 下，必须有 \`.codex-plugin/plugin.json\` 清单，另可选 \`skills/\`、\`.app.json\`、\`.mcp.json\`、插件级 \`agents/\`、\`commands/\`、\`hooks.json\`、\`assets/\` 等附属面。默认 marketplace 位于 \`.agents/plugins/marketplace.json\`，指向标准 \`plugins/\` 目录。来源只有一段被截断的 README，没有版本号、changelog 或实现细节。

rss · GitHub Trending Daily · 12月16日 10:24

**「设计要点」** 插件以 manifest 驱动：skill、command、hook、subagent 全部是可选扩展面，MCP 服务由 \`.mcp.json\` 声明，插件级 \`agents/\` 与 \`hooks.json\` 让单个插件自带子 agent 和钩子。marketplace 用独立的 \`marketplace.json\` 描述分发目录，README 提到 API key 登录用户走另一个 marketplace，但原文在此处截断。

**标签**: `#tools`, `#mcp`, `#subagents`, `#runtime`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [两家 AI SDK 让 Go 二进制增加 75 MB](https://jo3-l.dev/posts/chonky-sdk/) ⭐️ 7.5/10

一位 Go 开发者发帖称，同时引入 Anthropic 与 OpenAI 的官方 SDK 后，他的二进制体积增加了 75 MB。文章把膨胀归因于 html/template、gRPC 的 x/net/trace，以及反射机制让 Go 链接器无法裁剪方法，并给出相应的缓解办法。讨论中，一位在 OpenAI 做 API 的工程师确认了这个问题，称已提交一个 commit 削减约 20% 的体积，还在评估只含 Responses API 的端点级小包。

hackernews · jo3\_l · 12月15日 16:19 · [社区讨论](https://news.ycombinator.com/item?id=50906767)

**「为什么重要」** 对用 Go 写 coding agent 或 harness 的人来说，这是 SDK 依赖成本的实测数据，问题出在被间接拉入的依赖和裁剪失效，而不在业务代码本身。OpenAI 方面的裁剪已经落在 commit 里，端点级小包仍停留在讨论阶段。

**「可关注」** 可关注：引入 SDK 前先看它拖进了哪些依赖，html/template 与 gRPC 这类包会直接让链接器的方法裁剪失效，体积排查应从依赖图查起。

**「评论」** 评论区普遍认同 SDK 的体积代价，分歧在要不要绕开：有人建议直接写 HTTP 调用，自称在 Go 里对接七家提供商用了 4331 行代码、二进制只多 0.2 MB；Juggler 的开发者称自己遇到同样的裁剪失效，把多平台下载体积压在 30 MB 左右。也有人抱怨 OpenAI 的 .NET 与 Python 包臃肿，后者的安装慢在 Windows 上尤其明显。

**标签**: `#coding-agent`, `#harness`, `#sdk`, `#go`, `#performance`

---

<a id="item-agent-engineer-2"></a>
### [Google 发布 Gemini Decision 2](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) ⭐️ 6.5/10

Google 官方博客发布 Gemini Decision 2，Hacker News 于 2026-12-15 提交该帖，附带的 Artificial Analysis 评测链接被截断。提供的材料只有标题和评论，没有参数规模、定价、基准分数或 API 细节。评论者把它当作分类、抽取这类小模型试用：一人自述在硬币年份与类型抽取上约 93% 准确率（从 130 个候选年份里挑一个），成本约为 gemini-2.5-flash-lite 的 2 倍；另一人自述在实测中准确率略高于被称为 Jev 的模型，但后者快 3.3 倍、便宜 60%。

hackernews · ravenical · 12月15日 22:07 · [社区讨论](https://news.ycombinator.com/item?id=50911482)

**「为什么重要」** 若 harness 里的分类、路由、抽取步骤要换一个更便宜或更专一的模型，Decision 类模型是候选对象。目前能看到的只有两位评论者的自述实测，且成本结论彼此相反，没有官方数据支撑，所以能确定的只有“Google 发了一款新模型”这一事实。

**「可关注」** 可关注：同一模型在两位评论者的窄任务上给出相反的成本结论，一个说贵于 gemini-2.5-flash-lite，一个说比对手贵且慢，说明路由与抽取模型要不要用，得靠自建小评测集来判断，不能只看榜单。

**「评论」** 共识是这类“决策模型”需要专门找适配的任务才用得上，且 Google 的预训练基础被多位评论者看好。分歧集中在对手模型上：有人推测 Jev 基于 Qwen 3.5 偏重刷榜，在自己设计的分布外任务上表现不好；也有人实测 Jev 更快更便宜。一位评论者认为自家任务里的准确率优势来自 Google 独有的训练数据积累，但这条说法没有给出依据。

**标签**: `#eval`, `#orchestration`, `#coding-agent`

---

<a id="item-agent-engineer-3"></a>
### [Sprites 沙箱接入 Datasette](https://simonwillison.net/2026/Dec/15/fly-sprites-datasette-agent/) ⭐️ 6.5/10

Fly.io 今天发布 Sprites 2.0。Simon Willison 演示新插件 datasette-agent-sandbox-sprites，让 Datasette Agent 在 Sprites 沙箱里执行代码，用于导入任意数据和清理无法用 SQL 表达的数据。它是计划中的 datasette-agent-sandbox 抽象的第一个后端。文中注明 Fly.io 过去曾赞助其工作，本次视频未获报酬；节选未给出基准或实现细节，正文在说明设计前截断。

rss · Simon Willison · 12月15日 23:54

**「为什么重要」** 对做 agent 工具沙箱的工程师，这是一个把代码执行后端抽象出来的具体案例：Datasette Agent 用插件把 Sprites 接入，边界落在 SQL 之外的数据导入与清理。当前只到演示层面，没有性能或隔离强度的可验证数据。

**「可关注」** 可关注：datasette-agent-sandbox 把沙箱后端做成可替换抽象，首个实现是 Sprites；但材料未给出权限模型和资源限制，不能据此判断隔离效果。

**标签**: `#harness`, `#coding-agent`, `#permissions`, `#orchestration`

---

<a id="item-agent-engineer-4"></a>
### [Ash-Droid 在 8 GB Jetson 上驱动机械臂](https://huggingface.co/blog/MultiverseComputingCAI/ash-on-a-real-robot-arm) ⭐️ 6.3/10

Multiverse Computing 在 Hugging Face 发布 Ash-Droid 的实机演示：微调后的模型在机械臂旁的 Jetson Orin Nano Super（8 GB）上本地运行，只靠前视摄像头、腕部摄像头这两路图像和一条文本指令，驱动 SO-101 低成本开源机械臂完成两个任务，即把笔放进杯子、把零食棒递到人手里（目标为一只移动的人手）。这两个任务的数据全部来自定制的 MuJoCo 仿真、脚本专家和 NVIDIA Cosmos 写实重渲染，真机上从未录制演示，也没有遥操作；仿真阶段之前，模型先用公开的 SO-100/101 社区数据做过一次通用 SO-101 微调，用来获得机械臂的基础几何。模型规模 1.51B，比 π0.5 的 3.62B 少 58%，因此能放进 8 GB 板子的显存；每次决策耗时 230 ms、整板约 21 W、约 5 J 的数字来自该团队第一篇博客的基准。在 RTX 5080 上以 PyTorch bf16 用同一套服务代码实测，每决策延迟中位数 Ash-Droid 为 78 ms，原版 π0.5 为 131 ms，显存分别为 3.3 GB 和 7.6 GB；TensorRT 下 DROID 版本差距为 25.7 ms 对 53.6 ms。真机成功率尚未测量，SO-101 微调 checkpoint 也未发布。

rss · Hugging Face Blog · 12月15日 15:47

**「为什么重要」** 机器人数据主要靠人工采集，这篇帖子想验证一条替代路径：对新机械臂、新任务，用物理引擎、脚本专家和视频模型生成训练数据，再把模型压到能装进机械臂自带的板子。目前证据只涵盖一张桌子上的两个任务，成功率、动作平顺性和抓取鲁棒性都还在测。

**「可关注」** 可关注：仿真阶段的脚本专家把出错后的恢复动作也演了出来，例如抓空后重试、抓歪后重新放置笔、无事可做时等待；作者明确指出，这些恢复片段教会模型出错时怎么办。另外，作者对比速度时同时报告了每决策延迟的中位数和 99 分位数，并用三次交替运行各 340 次计时来确认稳定性。

**标签**: `#robotics`, `#edge-inference`, `#sim2real`, `#vla`, `#on-device`

---

<a id="item-agent-engineer-5"></a>
### [Manifest 谈 Harbor 评测任务](https://latent.space/p/harbor/) ⭐️ 6.0/10

Latent Space 发布一期播客预告，Manifest 联合创始人 Alex Shaw 讲解 Harbor 评测任务如何从沙箱运行到由 verifier 判定通过与否。节目提到一个失败案例：团队让 agent 作弊，它先诚实解题，再假装作弊以满足指令。录制后 Manifest 宣布 6000 万美元种子轮并开放 Harbor Hub；Alex 在访谈中称 Harbor 每周处理 500 万亿 token，到发布时他的估算已超过 600 万亿。文章本身只是预告，代码、架构和实测细节都在 YouTube 视频中。

rss · Latent Space · 12月15日 21:51

**「为什么重要」** 对搭建评测 harness 的团队，节目议题集中在沙箱隔离、并行试验、verifier 防作弊和提前终止昂贵评测，都是实际工程问题。不过本期只是预告，具体实现和数字要等视频。

**「可关注」** 可关注：Harbor 把“让 agent 作弊”作为测试 grader 的手段；这也说明 verifier 需要专门检查 agent 是否会绕过或伪造检查结果。

**标签**: `#eval`, `#harness`, `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-6"></a>
### [Datasette 1.0a49 发布](https://github.com/simonw/datasette/releases/tag/1.0a49) ⭐️ 5.8/10

Datasette 1.0a49 发布，新增把列抽取到另一张表的表操作与 JSON API；权限页可按请求查看「已使用」「仅检查」「已拒绝」；\`/-/api\` 的 API 探索器也经过重做。静态文件和数据库下载现在支持 HTTP \`Range\` 请求，并在 \`If-Range\` 与 \`ETag\` 不匹配时返回整个文件。安全修复针对 1.0a31 引入的写 SQL 界面：拥有 \`execute-write-sql\` 和 \`create-table\` 权限的用户曾能看到自己无权查看的表的 schema（列名和类型），但无法读取行数据。API 探索器的改动对自定义 \`api\_explorer.html\` 模板不向后兼容。

github · simonw · 12月16日 05:45

**「为什么重要」** 如果使用 Datasette 管理 SQLite 数据，这版补上了列重构、断点续传下载和权限调试入口；它是 alpha 版本，且自定义 \`api\_explorer.html\` 模板需要调整。安全修复只影响 1.0a31 引入的写 SQL 界面，泄露范围是 schema 而非行数据。

**「可关注」** 可关注：新的 \`allowed\_check\(\)\` 与 \`request\_permission\_checks\(\)\` 把「仅检查」和「已使用」分开记录，排查权限问题时能区分按钮显示检查与实际执行检查。

**标签**: `#permissions`, `#observability`, `#tooling`, `#sqlite`, `#api`

---

<a id="item-agent-engineer-7"></a>
### [Hugging Face 下载量还能当采用度指标吗](https://www.interconnects.ai/p/can-you-trust-hugging-face-downloads) ⭐️ 5.5/10

Nathan Lambert 在 Interconnects 发文质疑把 Hugging Face 下载量当作开放模型采用度指标。他列出两处测量方式变化：vLLM（8 月 10 日，PR \#49990）与 Transformers（9 月 30 日，PR \#47611）加载模型时会传入 resolve\_revision，命中缓存就不再计为下载，Diffusers 也有对应提交，其他库尚未跟进，铺开预计要 6–12 个月；Hugging Face 还对超出配额的用户与组织限流网页请求。他跟踪的约 1900 个核心模型下载量自 7 月起明显下滑，曲线拐点处降幅约 40–50%，同期 GGUF 等本地模型格式的下载激增。作者把这一下滑解读为测量口径的一次性调整，而不是开放模型真实使用量下降。

rss · Interconnects · 12月15日 12:02

**「为什么重要」** 下载量长期是开放模型生态最常被引用的采用度数字，而它的计数口径包含 CI/CD 自动请求和缓存命中的重复加载。口径一变，跨时间、跨库的对比都会失真；作者列出的拐点与降幅虽来自他自己的模型跟踪数据，但「真实使用量仍在增长」仍是他的判断，尚未独立验证。

**「可关注」** 可关注：resolve\_revision 只在 vLLM、Transformers、Diffusers 落地，大量库仍固定旧版本，同一个模型的计数会随调用方所用库与版本变化——拿下载量做横向对比前，先确认统计口径。

**标签**: `#eval`, `#observability`

---

<a id="item-agent-engineer-8"></a>
### [Sage Evolve 自进化后训练框架](https://huggingface.co/papers/2612.24800) ⭐️ 5.5/10

Hugging Face Daily Papers 收录一篇摘要，介绍开源框架 Sage Evolve 1.0（每日论文页面显示 27 个赞）。该框架采用双循环架构：一边做模型优化，一边持续观察能力；观察侧为训练排列优先级，评测组件 Sage Atlas 则独立于训练反馈演化，以防泄漏与刷分。Sage Atlas 把评测从固定测试改为动态题库，从单一基准改为能力矩阵，从白盒暴露改为黑盒隔离，配合因果一致性检查、固定锚点与版本化 arc。目前只给出了摘要层面的主张，没有给出完整结果、代码或仓库链接，也没有可复现的基准数据，原文在“版本化 arc”处截断。

rss · Hugging Face Daily Papers · 12月16日 00:00

**「为什么重要」** 静态且公开的基准会很快饱和，容易招致过拟合与评分规则刷分，这是做 eval 和 harness 的读者每天都要面对的问题。动态题库与黑盒隔离是针对这个问题的明确设计方向，但目前只有摘要层面的陈述，效果尚未得到验证。

**「可关注」** 可关注：动态题库与固定锚点同时存在时，跨版本可比性如何维持。材料只说明有因果一致性检查与版本化 arc，没有给出具体机制。

**标签**: `#eval`, `#benchmark`, `#post-training`, `#self-evolving`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Copilot Fusion 能耗估算低 41%](https://blog.github.com/ai-and-ml/github-copilot/how-github-copilot-fusion-can-save-energy-on-coding-agent-tasks/) ⭐️ 7.3/10

GitHub 与 Microsoft 的 AI for Good Lab 发布分析：在 Terminal-Bench 4.1 上，Copilot Fusion Max 每次尝试估算耗电 471 Wh，比当时第二名 Claude Code + Opus 5.5 Max 的 800 Wh 低约 41%，成本也从 14.30 美元降至 6.02 美元。两者在 66 项任务各跑 5 次、共 330 次尝试中的成功率分别为 71.2% 和 65.8%。这些能耗数字按 token 用量建模，不是逐次遥测读数。

rss · GitHub Blog · 12月15日 16:00

**「为什么重要」** coding agent 的评测开始同时看成功率、每次尝试成本和估算能耗；多模型编排把减少 token 消耗变成了可量化的效率来源。但这是厂商基于 token 用量的估算，不能当作单个开发者的实际用电。

**「可关注」** 可关注：Copilot Fusion 在 cascade 中用低成本模型起草、再由第二模型复核或升级，并把复核消耗计入总账。

**标签**: `#model`, `#eval`, `#industry`, `#product`

---

<a id="item-ai-daily-2"></a>
### [GPT-6 Cyber 评估 NGINX 漏洞](https://openai.com/index/dynamic-weird-machine-programming) ⭐️ 7.1/10

OpenAI 官方博客称，团队用 GPT-6 Cyber 与 dynamic weird machine programming 评估了一处 NGINX HTTP/2 漏洞。文章判断，部分缺陷的可利用性可能比此前认为的更高。正文只有一句概述，未给出方法细节、漏洞编号和评测数据。

rss · OpenAI Blog · 12月15日 18:00

**「可关注」** 可关注：OpenAI 把 GPT-6 Cyber 和 dynamic weird machine programming 用于漏洞可利用性评估，具体做法与复现材料尚未公开。

**标签**: `#model`, `#lab`, `#eval`, `#policy`

---

<a id="item-ai-daily-3"></a>
### [Deutsche Telekom 用 Codex 做通话实时翻译](https://openai.com/business/customer-stories/deutsche-telekom-iaw) ⭐️ 5.8/10

OpenAI 官方博客发布 Deutsche Telekom 客户案例：Deutsche Telekom 用 OpenAI 模型和 Codex 把实时 AI 翻译接进电话通话，以消除语言障碍、加快创新。文章只给出这一应用场景，没写明发布时间口径、支持语种、通话规模、延迟和翻译质量等可核对的指标，也没有交代 Codex 在构建流程中的具体分工。因此，现有信息只能说明该案例采用这项方案，还不足以说明其生产效果。

rss · OpenAI Blog · 12月16日 00:00

**「为什么重要」** 这是 OpenAI 官方客户案例里少见的通话实时翻译场景，且由 Codex 参与开发，可作为观察 Codex 在企业内部工程中如何使用的样本。

**「可关注」** 可关注：官方未给出语种覆盖、端到端延迟和通话量数据，实时翻译链路的工程细节仍待补充。

**标签**: `#product`, `#industry`, `#model`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Infisical 推出 Home Lab 免费许可](https://infisical.com/blog/infisical-homelab-license) ⭐️ 5.0/10

Infisical 在官方博客发布 Home Lab 免费许可（blog/infisical-homelab-license）。目前条目只提供博客与 HN 讨论链接，未给出许可包含的权益、额度、领取资格与截止时间，价格也无从核对。HN 讨论帖（id 50905286）当前 2 分、0 条评论。

rss · HN Free API / Credits · 12月15日 14:24

**「可关注」** 可关注：该许可面向自托管的 Home Lab 场景，但本篇材料不足以判断可用额度与限制，动手前需打开官方博客核对条款。

**标签**: `#free-tier`, `#promo`, `#limited-free`, `#self-hosted`

---
{% endraw %}
