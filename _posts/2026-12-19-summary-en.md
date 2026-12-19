---
layout: default
title: "Horizon Summary: 2026-12-19 (EN)"
date: 2026-12-19
lang: en
---

{% raw %}
> From 246 items, 16 important content pieces were selected

---

**Agent Harness Architecture**
1. [Mastra @mastra/core 1.91.0](#item-harness-arch-1) ⭐️ 8.8/10
2. [MCP Python SDK v2.4.0 发布：OAuth 客户端、Skills 与中间件](#item-harness-arch-2) ⭐️ 8.3/10
3. [openai-agents-python v0.28.0 发布](#item-harness-arch-3) ⭐️ 7.8/10
4. [OpenAI details ChatGPT Intelligent UI](#item-harness-arch-4) ⭐️ 6.8/10
5. [openai/plugins 登上 GitHub Trending](#item-harness-arch-5) ⭐️ 6.5/10

**AI Agent Engineer**
1. [Google 发布 Gemini Helium 模型](#item-agent-engineer-1) ⭐️ 7.5/10
2. [GPT-Live-1.2 adds full-duplex video](#item-agent-engineer-2) ⭐️ 7.5/10
3. [Muse Glimmer 1.5: Meta&\#x27;s 30B open-weights release](#item-agent-engineer-3) ⭐️ 6.0/10
4. [Atlassian CEO on dark factories](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Anthropic 开放生物学假说的悬赏验证](#item-agent-engineer-5) ⭐️ 6.0/10
6. [llm-openai-via-codex 0.1a1 fixes schema and empty prompt bugs](#item-agent-engineer-6) ⭐️ 5.8/10
7. [Databricks 开源 Unity 本体](#item-agent-engineer-7) ⭐️ 5.5/10

**AI Daily**
1. [GPT-Live-1.2 adds full-duplex video](#item-ai-daily-1) ⭐️ 7.8/10
2. [OpenAI 衡量 Codex 研究决策的人类监督](#item-ai-daily-2) ⭐️ 6.8/10
3. [ChatGPT 智能 UI 架构拆解](#item-ai-daily-3) ⭐️ 6.8/10
4. [Claude 提出 270 条生物学猜想](#item-ai-daily-4) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [Mastra @mastra/core 1.91.0](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.91.0) ⭐️ 8.8/10

Mastra released @mastra/core 1.91.0, adding an optional accessibility-tree layer to SandboxComputer so agents can read a Linux desktop&\#x27;s control tree and click or set text by ref instead of pixel coordinates. The release also gives knowledge importers read-only access to their own writes via \`ctx.items.lookup\(sourceIds\)\` and \`ctx.knowledge\`, backed by new body-hash columns in @mastra/pg and @mastra/libsql, and adds \`vault.recoverBindingToken\(\)\` so multi-replica brokers can reuse a session token without rotating it. Experimental additions include the \`PlatformSandbox\` desktop template with screenshots, input control and a noVNC viewer, plus a \`pauseOnError\` option on \`Knowledge.reembed\(\)\`. @mastra/playground-ui has a breaking change: the \`appearance\` prop and related exports were removed.

github · PaulieScanlon · Dec 18, 11:00

**「Design notes」** The accessibility capability is opt-in and gated by \`supportsComputerAccessibility\`, emitting \`mastra\_workspace\_computer\_accessibility\_tree\`, \`\_act\` and \`\_set\_text\` tools. Importer read APIs are optional read-only hooks \(\`readItems\`, \`readKnowledge\`\) that stay undefined on hosts without them, and body-hash columns let a binding detect human edits after its last upsert. Token recovery is scoped to trusted brokers and returns null after lease expiry, leaving rotation to \`renew\(\)\`.

**「What changed」** New since the previous minor: accessibility-tree desktop control in SandboxComputer, importer read-back APIs, and binding-token recovery without rotation. Patch fixes cover durable runs streaming the starting message across processes, a memory leak on deleted AgentController sessions, evented workflow results, model spans retaining \`reasoningText\` and provider tool results, and concurrent listener unsubscribe in \`stopWorkers\(\)\`.

**Tags**: `#sandbox`, `#memory`, `#tools`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [MCP Python SDK v2.4.0 发布：OAuth 客户端、Skills 与中间件](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0) ⭐️ 8.3/10

MCP Python SDK v2.4.0 新增四块能力：内置 OAuth 客户端、Agent Skills、扩展的 extensions API，以及客户端与服务端双侧中间件。\`mcp.client.oauth\` 提供 \`BrowserAuth\`、\`OAuthApp\`、\`ClientCredentialsAuth\`、\`BearerAuth\` 四个类，把令牌存储、重定向与回调、刷新和增量授权收进 SDK；\`OAuthApp\` 让多用户 Web 应用共用一个 store，任一进程都能处理回调。Skills 扩展（SEP-2640）让服务端在工具旁发布 Agent Skills，客户端按服务端公布的体积和 SHA-256 校验每个文件，该扩展处于 Beta，API 可能在 2.x 小版本变更。extensions API（SEP-3371）引入 \`Method\`，一次定义方法名、params 类型与 result 类型，服务端和客户端共用；扩展可挂中间件、绑定启停钩子、声明依赖。该版本新增 Python 3.15 支持，移除 Python 3.10 支持，并修复若干 bug，官方提示部分既有行为改变，需看 &quot;Upgrading from 2.3&quot;。

github · maxisbey · Dec 18, 23:33

**「Design notes」** OAuth 的令牌经可替换的 \`OAuthStore\`（默认内存、\`FileOAuthStore\` 或自建数据库）共享，回调不再绑定单个进程，Web 场景下用户登录由 \`AuthorizationRequiredError\` 抛出授权 URL。Skills 走文件级发布与校验：客户端先看名称与描述，再按大小与 SHA-256 读取 \`SKILL.md\` 等文件。服务端中间件改为按方法的类型化钩子（\`MethodMiddleware\` 的 \`on\_call\_tool\`、\`on\_list\_tools\` 等），出站通知与请求用 \`OutgoingMiddleware\` 拦截。

**「What changed」** 相对 2.3，签名登录原本需要自己写令牌存储、重定向处理器和回调处理器，现在由 \`mcp.client.oauth\` 承担，\`mcp.client.auth\` 里的 \`OAuthClientProvider\` 等 provider 标记为弃用但仍可用。扩展此前无法只用 SDK 公共 API 写成独立包，现在可以。客户端新增中间件入参，服务端新增类型化中间件。运行环境上增加 Python 3.15、移除 Python 3.10；Windows 与 macOS 使用新 OAuth 客户端需 \`truststore\` 0.10.5 及以上。

**Tags**: `#mcp`, `#permissions`, `#runtime`, `#tools`

---

<a id="item-harness-arch-3"></a>
### [openai-agents-python v0.28.0 发布](https://github.com/openai/openai-agents-python/releases/tag/v0.28.0) ⭐️ 7.8/10

openai-agents-python 发布 v0.28.0（2026-12-18）。新增一个可选的 typed A2A 客户端，给 Python agent 提供 A2A 协议互通；流式运行中能识别模型失败与 guardrail 失败；集成方可检查并移除 trace processor；VoicePipeline 增加可选的语音合成限制。MCP 侧新增两项：Streamable HTTP 会话过期后的 opt-in 续期（\#6658），以及本地 MCP 工具调用的按 agent 审批（\#6660）。

github · openai-sdks\[bot\] · Dec 18, 17:02

**「设计要点」** MCP Streamable HTTP 会话续期为 opt-in，本地 MCP 工具调用按 agent 走审批；run 恢复时会重新校验 shell 与 patch 工具审批。

**「改了什么」** 相对 v0.27.0，这一版全部是增量能力：A2A 客户端、流式运行的失败识别、trace processor 的检查与移除、VoicePipeline 合成限制、MCP 会话续期与 per-agent 审批。修复方面：恢复运行时重新检查 shell 与 patch 工具审批（\#6692），嵌套审批查找不再重复遍历（\#6638），Codex 显式工具环境不再带出宿主凭据（\#6685），内存存储被取消时清理 sandbox 会话（\#6771），teardown 取消后 runner 清理继续执行（\#6775），A2A 在拷贝消息字段前先校验请求大小（\#6784），读取嵌套回复时降低内存占用（\#6783）。

**Tags**: `#runtime`, `#subagents`, `#mcp`, `#tools`

---

<a id="item-harness-arch-4"></a>
### [OpenAI details ChatGPT Intelligent UI](https://openai.com/index/how-we-built-intelligent-ui) ⭐️ 6.8/10

OpenAI Engineering detailed Intelligent UI, a ChatGPT system that lets the model return an answer-specific interface rather than a text-only response. The format is MDX-like: the model composes interfaces from low-level JSX primitive components \(such as box and text\) and adds interactivity with JavaScript state, bindings, and callbacks. It required a new server-side compiler, client runtime, and platform-native renderers in ChatGPT&\#x27;s response stack. Details on the compiler, protocol, and latency limits were not included in the supplied excerpt.

rss · OpenAI Engineering · Dec 18, 08:00

**「设计要点」** Intelligent UI adds a new response format to ChatGPT&\#x27;s response stack: a server-side compiler and client runtime translate model-authored JSX and JavaScript into platform-native renderers, rather than relying on inline HTML in WebViews or fixed answer cards. The model gets React-style state and callbacks through primitives low-level enough to compose unseen interfaces, but abstract enough to avoid rebuilding a full UI system each time.

**Tags**: `#runtime`, `#tools`, `#planning`

---

<a id="item-harness-arch-5"></a>
### [openai/plugins 登上 GitHub Trending](https://github.com/openai/plugins) ⭐️ 6.5/10

openai/plugins 于 2026-12-19 进入 GitHub Trending。仓库收录 Codex 插件示例：每个插件放在 \`plugins/&lt;name&gt;/\` 下，必带 \`.codex-plugin/plugin.json\` 清单，可选带 \`skills/\`、\`.app.json\`、\`.mcp.json\`、插件级 \`agents/\`、\`commands/\`、\`hooks.json\` 和 \`assets/\` 等扩展面。默认市场文件 \`.agents/plugins/marketplace.json\` 指向标准 \`plugins/\` 目录，原文另提到 API key 登录用户有独立市场，但摘录在此截断。目前只有 Trending RSS 抓到的 README 片段，没有 release 说明、完整规范或代码路径，这些文件名之外的插件契约尚未确认。

rss · GitHub Trending Daily · Dec 19, 02:24

**「设计要点」** 插件通过一份清单加上若干同级可选目录声明自身能力，MCP、子代理、命令和 hooks 均由各插件自选是否提供。发现依赖 \`.agents/plugins/marketplace.json\` 这个索引文件；摘录还显示 API key 登录用户使用另一个市场，但该机制的实现细节未给出。

**Tags**: `#tools`, `#mcp`, `#subagents`, `#runtime`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Google 发布 Gemini Helium 模型](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) ⭐️ 7.5/10

Google 于 2026-12-18 在官方博客发布 Gemini Helium，定位为面向 agent 场景的新模型。材料中没有该公告的技术细节或可复现数字，因此具体规格、限制与基线均无法核实。HN 讨论里，vikrum 称在团队自建的 Minecraft 多智能体长时程基准 KradleBench 上，Helium 是他们测过表现最好的 Google 模型，速度与智能的组合适合低延迟任务；simonw 则观察到同一题的 pelican 渲染结果在不同 thinking level 间差异比近期任何模型都大。

hackernews · \_hmj · Dec 18, 16:33 · [Discussion](https://news.ycombinator.com/item?id=50953587)

**「为什么重要」** 对做 agent 的人来说，模型选择的依据是长时程任务表现和 thinking level 之间的行为差异，而不是发布会的整体说法。目前的正面结论来自一条评论者的自建基准，尚未看到可复现的公开数据。

**「可关注」** 可关注：thinking level 之间的输出差异在 Helium 上被明显放大，按档位分别做评测比只测默认配置更可靠。

**「评论」** 评论区的共识集中在命名：多位读者表示 Gemini 的型号名难以横向对比，甚至影响对 Google 模型的整体观感。分歧在价值判断上，vikrum 给出正面的长时程多智能体结果，simonw 强调不同 thinking level 下输出差异异常明显。

**Tags**: `#model-release`, `#agent`, `#eval`, `#orchestration`

---

<a id="item-agent-engineer-2"></a>
### [GPT-Live-1.2 adds full-duplex video](https://openai.com/index/introducing-gpt-live-1-2/) ⭐️ 7.5/10

OpenAI 发布 GPT-Live-1.2，为实时模型与 API 加入全双工视频，可同时流式接收和输出视频。随附材料未给出基准数据、延迟或首字延迟、定价，也未说明破坏性变更，增益尚未量化。受益者是构建语音与视频 agent 的开发者。这是 1.2 修订版，未引入新协议。

hackernews · ilkkao · Dec 18, 16:04 · [Discussion](https://news.ycombinator.com/item?id=50953208)

**「为什么重要」** 一位评论者说它把旧流程换成一次 MCP 集成：不再抽屏幕录制帧、先用启发式、再升级到 LLM，而是直接拿到原始 H.264 流。这说明 API 已能实际使用，不只是演示。质量与时延影响仍未验证。

**「可关注」** 设计 harness 时，关键点是原始 H.264 输入路径：能否去掉视频编码器依赖，取决于 OpenAI 尚未公布的时延和帧率条件。

**「评论」** 评论者一致认为把流式视频接入 agent 已可行，但方向有分歧：一人原以为会出现类人化身视频流。另一位用 OpenAI 音频模型一年半，称最近几版性能明显下降：首个 live 模式 App 版本不能联网搜索、延迟更高，但能连续聊一小时。还有人说看不清目标用户和要解决的问题。

**Tags**: `#multimodal`, `#realtime-api`, `#mcp`, `#voice-agents`, `#openai`

---

<a id="item-agent-engineer-3"></a>
### [Muse Glimmer 1.5: Meta&\#x27;s 30B open-weights release](https://dev.meta.ai/models/muse-glimmer) ⭐️ 6.0/10

Meta released Muse Glimmer 1.5, a 30B dense open-weights model, surfaced via an HN thread; a commenter notes Meta did not list the model directly and links the Hugging Face repo. The thread carries no first-party benchmark numbers, architecture details, or tech report. A commenter testing a Swift HN-client prompt reports a strong custom context-menu solution after a few hundred tokens at low reasoning, but calls the model much slower than Qwen 4 35B and says v1.0 was not quick on an M1 Max. The only linked evaluation is a third-party image-to-HTML run finding a large improvement over 1.0 while still calling it &quot;barely usable&quot; for that work. Another commenter compares benchmark performance to Mistral 5 Nano, a 95B MoE model with 7B active, and expects the dense 30B to run slower on the same hardware.

hackernews · giancarlostoro · Dec 18, 21:24 · [Discussion](https://news.ycombinator.com/item?id=50957517)

**「Why it matters」** For local coding-agent setups, a 30B dense open-weights model is easier to fit on memory-constrained machines than 95B MoE models, and one commenter pairs it with a 48 GB MacBook. The quality and speed claims, including parity with Mistral 5 Nano, come from commenters and one third-party eval, not official numbers.

**「What to watch」** What to watch: run Muse Glimmer 1.5 against your own prompts and hardware before swapping it in for a local model; the thread reports slower inference and offers no official benchmarks.

**「Discussion」** Commenters agree open-weights are advancing and that the 30B dense footprint suits a 48 GB machine. They split on quality: one calls the model &quot;good&quot; on a Swift task, while the image-to-HTML evaluator still rates it barely usable. The Mistral 5 Nano comparison remains unverified.

**Tags**: `#eval`, `#coding-agent`, `#open-weights`, `#local-inference`

---

<a id="item-agent-engineer-4"></a>
### [Atlassian CEO on dark factories](https://latent.space/p/atlassian/) ⭐️ 6.0/10

Latent Space published an interview with Atlassian CEO Mike Cannon-Brookes on 2026-12-18. He describes connecting Jira issues and team decisions to Claude Code, Codex and Cursor through Teamwork Graph, and making that context searchable across apps with Rovo. He also raises the option of bringing an agent to a meeting instead of sending it in your place, and pushes back on fully autonomous &quot;dark factory&quot; software development. The episode cites DX data from 340,000+ engineers across 500+ organizations and a claim that AI&\#x27;s share of merged code hit 70% in October, but the supplied material contains no reproducible code, benchmark or measured results. Atlassian sponsored the episode and arranged the interview.

rss · Latent Space · Dec 18, 15:00

**「为什么重要」** Selecting the context that one task needs from Jira, then making it searchable across apps, is the same context-supply problem coding agents hit inside a harness. The episode is a conversation with vendor positioning built in; no measurements accompany the claims yet.

**「可关注」** 可关注：the episode separates pairing, delegation and autonomy as distinct modes, and it names the 70% AI-merged-code figure while asking how much of that code survived review — a follow-up it raises but does not show.

**Tags**: `#coding-agent`, `#orchestration`, `#memory`, `#context-engineering`

---

<a id="item-agent-engineer-5"></a>
### [Anthropic 开放生物学假说的悬赏验证](https://latent.space/p/ainews-claude-conjectures/) ⭐️ 6.0/10

Anthropic 宣布 Claude Conjectures，沿用其数学证明项目的做法来推进生物学：Claude agent 生成候选研究线索，由外部研究者验证。随附技术论文记录了一次 11 周的研究行动，基于公开基因组与蛋白质数据运行：agent 生成约 230 万条不重复线索，其中 331,000 条被标记为有希望并由其他 agent 调查，60,000 条提交到供人类审阅的论坛（科学家实际参与约 2,000 条），690 条由 17 位科学家审阅，最终 270 条被人工精选，约为原始线索量的 0.012%。Anthropic 称其中若干早期例子已有实验证据，但未给出整体实验成功率。资金上限 1 亿美元：首批资助每项 12 万美元现金（含最高 2 万美元机构管理费），外加 12 个月内有效的 10 万美元 Claude 额度，每条假说资助一项，2027 年 1 月起滚动评审，要求六个月内公开结果（包括无结论的结果），知识产权归受资助机构，Anthropic 不保留发表审批权。论文 Figure S7b 还显示，一个未发布的 Model 7 agent 在 24 小时内产出的一流线索数量超过 100 个 Opus 5.5 agent；一流线索由 Model 7 在不知生成模型的情况下按五点量表多次打分判定，参照约 50 个由科学家评估的样本，分数衡量的是「若该主张成立」的影响量级。

rss · Latent Space · Dec 18, 03:39

**「为什么重要」** 对做 harness 的人来说，这里可看的是筛选漏斗和评审设计：对生成模型盲评、用少量科学家标注做校准，再用模型给大规模 agent 产出排序。但已核实的范围有限：只有四个早期例子有实验证据，整体成功率未知，Figure S7b 的对比对象也只描述为未发布模型。

**「可关注」** Worth watching: 研究者在论文报告的再推导测试中，隐藏物种名后 Model 7 在 99.7% 的尝试里复原出核心主张（Model 4 为 97%，Mythos 5.2 为 91%），而不给数据时只复原出一条——这类测试衡量的是从证据推断主张的能力，和主张本身是否成立是两件事，评估 agent 产出时值得分开记录。

**Tags**: `#eval`, `#orchestration`, `#research`

---

<a id="item-agent-engineer-6"></a>
### [llm-openai-via-codex 0.1a1 fixes schema and empty prompt bugs](https://github.com/simonw/llm-openai-via-codex/releases/tag/0.1a1) ⭐️ 5.8/10

simonw published alpha release \`0.1a1\` of the \`llm-openai-via-codex\` plugin on 2026-12-18, with three changes. Upgrading to \`llm&gt;=0.32\` fixes a bug where applications such as Datasette Agent could send Codex an empty prompt \(\#9\). The release also adds \`-o reasoning\_effort none\` and \`-o reasoning\_effort max\` for models that support them, and fixes Codex rejecting schemas generated by \`llm --schema\` and \`llm --schema-multi\` because they omitted \`additionalProperties\` \(commit \`41d670b\`\). This is an alpha; the impact is limited to users of this specific \`llm\` plugin.

github · simonw · Dec 18, 07:10

**「为什么重要」** The \`additionalProperties\` fix names a concrete failure mode: generated JSON schemas can be rejected outright by Codex. That class of bug is worth noting for anyone whose harness hands model-generated schemas to Codex, though the fix is demonstrated only inside this plugin.

**「可关注」** Check that generated schemas carry \`additionalProperties\` before sending them to Codex, and note the \`llm&gt;=0.32\` dependency bump, which is what unblocks the empty-prompt case from Datasette Agent.

**Tags**: `#coding-agent`, `#harness`, `#tooling`

---

<a id="item-agent-engineer-7"></a>
### [Databricks 开源 Unity 本体](https://latent.space/p/databricks-unity-ontology/) ⭐️ 5.5/10

Databricks announced it is open-sourcing Unity Ontology, the semantic context layer formerly known as Genie Ontology, with an initial implementation released on a branch in Unity Catalog OSS. The package includes Ontology Manager as a control plane, a Unity Ontology MCP, and APIs, and Databricks says it plans import and export in formats including RDF, OWL, OKF, and Apache Ossie. The move follows a new Genie release and $4B in strategic funding at a $236B valuation, with Databricks reporting more than $8 billion in revenue run-rate, up more than 70% year-over-year. The supplied Latent Space write-up is secondhand and truncated, with no architecture detail, benchmarks, or code.

rss · Latent Space · Dec 18, 17:59

**「为什么重要」** Databricks CTO Matei Zaharia calls context layers an increasing bottleneck for enterprise AI and says they need to be open and easy for every company to extend. The write-up places Unity Ontology against Snowflake, Palantir, Microsoft, and NVIDIA, noting only NVIDIA has also open-sourced its product, but it offers no independent evaluation of the branch.

**「可关注」** 可关注：The initial implementation sits on a Unity Catalog OSS branch, and the listed RDF, OWL, OKF, and Apache Ossie import/export formats are described as plans.

**Tags**: `#memory`, `#orchestration`, `#context-layer`, `#coding-agent`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [GPT-Live-1.2 adds full-duplex video](https://openai.com/index/introducing-gpt-live-1-2) ⭐️ 7.8/10

OpenAI&\#x27;s blog post says GPT-Live-1.2 brings full-duplex video to ChatGPT and the OpenAI API, letting the model see what a user shares while listening and responding in real time. The post is a single sentence: it gives no release date, availability window, pricing, benchmarks, or comparison with the previous version.

rss · OpenAI Blog · Dec 18, 08:00

**「Why it matters」** Full-duplex video means seeing and speaking share one continuous stream instead of alternating turns, and OpenAI is putting it into both the ChatGPT product and the API at once. That makes the API surface the part worth tracking for anyone building real-time voice or video agents.

**「What to watch」** What to watch: how the API exposes full-duplex video, such as session structure, latency and rate limits, since the announcement provides none of these details.

**Tags**: `#model`, `#lab`, `#product`

---

<a id="item-ai-daily-2"></a>
### [OpenAI 衡量 Codex 研究决策的人类监督](https://openai.com/index/human-oversight-of-ai-research) ⭐️ 6.8/10

OpenAI 发布博客，介绍如何衡量人类在 AI 研究中对 Codex 的监督，重点看 Codex 设计实验时做出的决策，以及研究者识别这些决策的频率。公开摘要只给出这一框架，未提供方法、样本或结果数据。

rss · OpenAI Blog · Dec 18, 11:30

**「为什么重要」** 当 agent 参与实验设计时，「研究者能否指出 agent 做了哪些决策」直接决定监督是否真的存在。把它做成可测的比率，监督才有可核对的依据，而不是停留在默认成立。

**「可关注」** 可关注：把「研究者能否识别 agent 的决策」当作指标来测，而不是假设人类始终在环内。

**Tags**: `#eval`, `#policy`, `#lab`, `#product`

---

<a id="item-ai-daily-3"></a>
### [ChatGPT 智能 UI 架构拆解](https://openai.com/index/how-we-built-intelligent-ui) ⭐️ 6.8/10

OpenAI 官方博客发布《How we built Intelligent UI in ChatGPT》，称 ChatGPT 的 Intelligent UI 由四部分构成：新的响应格式、服务端编译器、客户端运行时，以及平台原生渲染器。目前公开内容只有这一句摘要，没有说明各项具体能力、与旧方案的差异，也没有给出性能或效果数据。

rss · OpenAI Blog · Dec 18, 08:00

**「为什么重要」** 这篇文章公布了一套组件划分：响应格式、服务端编译、客户端运行时和平台原生渲染。对需要让 agent 输出结构化界面的团队来说，这组名称可以直接对照；但协议细节和实现方式尚未公开，因此不能据此推断其效果。

**「可关注」** 可关注：新响应格式与服务端编译器的分工；具体格式规范、运行时实现和跨平台渲染差异，还需等待原文或后续材料披露。

**Tags**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [Claude 提出 270 条生物学猜想](https://mp.weixin.qq.com/s?__biz=MzIwNzc2NTk0NQ==&amp;mid=2247624457&amp;idx=1&amp;sn=58388cb52a3ac8acdcb9d789879aa62b) ⭐️ 5.0/10

据夕小瑶科技说转述，Anthropic 公开了 270 条由 Claude 提出的生物学猜想，取名「Claude 猜想」，并称拿出最高 1 亿美元请高校和非营利实验室验证。文中描述的流程是撤掉现成的生信软件，把约 53 万个基因组与序列片段切成不超过 6.4 万碱基的窗口，直接把原始 DNA 交给模型。团队前 7 周使用 Model 4，第 8 周改用内部模型 Model 7，之后每十亿输出 token 产出的高分线索约为原来的 10 倍。该报道目前只有二手中文来源，没有附 Anthropic 官方公告链接，Model 7 与悬赏金额均未获核对；文中所称 270 条里已有 4 条拿到初步实验支持，同样待验。

rss · 夕小瑶科技说 · Dec 18, 02:44

**「为什么重要」** 跳过特征工程、直接读原始序列提出假设，若能复现，是把模型从「找模式」推到「提可验证猜想」的一步。验证被交给外部实验室，也说明这批猜想离结论还有距离。

**「可关注」** 可关注：报道里的 genome gazing 做法——按固定碱基窗口切分原始序列、多个 Claude 实例分工互查，以及用单位输出 token 的发现效率做度量。这些细节目前只有二手转述，需等官方材料再核。

**Tags**: `#model`, `#lab`, `#industry`

---
{% endraw %}
