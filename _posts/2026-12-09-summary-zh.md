---
layout: default
title: "Horizon Summary: 2026-12-09 (ZH)"
date: 2026-12-09
lang: zh
---

{% raw %}
> 从 226 条内容中筛选出 18 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">11条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [Agents SDK v1.0.0-alpha.6 发布](#item-harness-arch-1) ⭐️ 8.3/10
2. [agent-framework 1.27.0 发布](#item-harness-arch-2) ⭐️ 8.3/10
3. [Codex rust-v0.175.0 发布](#item-harness-arch-3) ⭐️ 7.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [AllenAI 发布 SPECTER3 嵌入模型与基准](#item-agent-engineer-1) ⭐️ 7.3/10
2. [RSI-Exam 1.0：评测递归自我改进](#item-agent-engineer-2) ⭐️ 6.5/10
3. [Anthropic 更新政策限制密码分析](#item-agent-engineer-3) ⭐️ 6.0/10
4. [OSCP 提出有序状态变化辅助预测](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Datasette 1.0a48 发布](#item-agent-engineer-5) ⭐️ 5.8/10
6. [Google 发布 Nano Banana 3 图像模型](#item-agent-engineer-6) ⭐️ 5.5/10
7. [Cloudflare CLI 1.0 正式发布](#item-agent-engineer-7) ⭐️ 5.5/10
8. [Earshot 290MB 浏览器语音转录](#item-agent-engineer-8) ⭐️ 5.5/10
9. [Apify CEO 谈 Agent 工具付费](#item-agent-engineer-9) ⭐️ 5.5/10
10. [Parallel 等推时点检索 API 供后训练](#item-agent-engineer-10) ⭐️ 5.5/10
11. [Sophon-Realtime v2 拆分主播与制作人](#item-agent-engineer-11) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [OpenAI 用 Codex 协调漏洞响应](#item-ai-daily-1) ⭐️ 6.8/10
2. [Perplexity 用 Codex 与 Daybreak 开发软件](#item-ai-daily-2) ⭐️ 5.8/10
3. [GitHub 推出 gh secure 扩展](#item-ai-daily-3) ⭐️ 5.8/10

**[AI 羊毛](#sec-ai-deals)**
1. [Themby 上架国区，放 5 个 Pro 码](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [Agents SDK v1.0.0-alpha.6 发布](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6) ⭐️ 8.3/10

openai/openai-agents-python 发布 v1.0.0-alpha.6。此版让每个 agent 单独指定模型 provider，支持用 ChatGPT 账号本地登录，历史可交给 Responses API 托管，也能从 Classic SQLite 导入文本对话；handoff 只传会话可见消息和受信任的运行时指引。破坏性变更：去掉每次运行默认 10 次模型调用上限，改为 max\_turns=None，工具或 handoff 循环可能一直跑下去并推高成本；Classic 仍默认 10 次。保留旧行为需在 run\(\) 或 stream\(\) 传 max\_turns=10，第 11 次调用前抛出 MaxTurnsExceeded，code 为 max\_turns\_exceeded。

github · markstuart-oai · 12月9日 05:58

**「设计要点」** provider 按 agent 路由：Agent.provider 覆盖传给 run\(\)/stream\(\)/session\(\) 的默认值，handoff 接收方用自身 provider 或 session 默认值，模型名本身不选 provider。SDK 不把 endpoint、凭证和 callback 写进保存的 provider 设置，恢复会话要重新提供，缺失时报 session\_bindings\_required；开启 Agent\(guardian=True\) 后，mcp\_tools\(\) 发现的每个工具调用（含只读）都多一次模型请求并可拦截。

**「改了什么」** 相对 alpha.5：默认 10 次模型调用上限取消；新增 Agent.provider 与四个 provider（ResponsesProvider、ChatCompletionsProvider、CallbackProvider、ChatGPTProvider）；ChatGPT 本地登录凭证缺失时以 unauthorized 终止，不回退 API key；Responses API 可服务端存历史，store\_response=False 为默认；固定 API key 下 401 直接结束运行、不再发 RunRetrying；ModelRequest 现在携带工具 schema 与设置，可能含 cache key 等敏感字段。

**标签**: `#runtime`, `#memory`, `#subagents`, `#permissions`, `#tools`

---

<a id="item-harness-arch-2"></a>
### [agent-framework 1.27.0 发布](https://github.com/microsoft/agent-framework/releases/tag/python-1.27.0) ⭐️ 8.3/10

microsoft/agent-framework 发布 Python 版 1.27.0。MCP 服务器的信息流标签现在会附加到生成的工具结果上，并在重试、持久化、重放中保留相应限制。破坏性变更集中在两处：\`FileCheckpointStorage\` 在路径解析前拒绝绝对、根路径和带盘符前缀的 ID，需改用 \`./Round-A\` 这类相对 ID；tools 包要求配置的 shell 与 Docker 运行时使用完整路径，拒绝 \`PATH\` 中的相对目录，\`confine\_workdir\` 更名为 \`disable\_workdir\_reset\_on\_each\_call\`。Monty 改为在 worker 进程中执行访客代码，默认 30 秒执行上限。

github · eavanvalkenburg · 12月8日 15:16

**「设计要点」** Monty 把访客代码放进 worker 进程，不阻塞事件循环，并发调用可重叠，共享可写挂载的调用被串行化；默认 30 秒上限通过 \`resource\_limits=\{&quot;max\_feed\_duration\_secs&quot;: ...\}\` 调整。hosting 系列收紧权限边界：MCP 失败返回固定文本的错误结果，不再经 JSON-RPC 暴露异常文本；A2A \`input\_modes\` 开始校验 URL 部分；Telegram 文件解析器必须返回 \`data:\` URI 或无凭据 URL。

**「改了什么」** 相对上一版，工具结果的 MCP 信息流标签能跨重试、持久化、重放保留；新增 Freehand 风格的 harness 示例。checkpoint ID 与 shell/Docker 路径处理收紧，\`confine\_workdir\` 语义改写。Cosmos 记忆与 Azure AI Search 的注入客户端改为调用方持有并负责关闭，\`managed\_client=True\` 不再转移所有权。声明式工作流的外部循环续点改为按请求存储，旧版本在等待外部输入时落盘的运行无法续跑，需重启。

**标签**: `#mcp`, `#tools`, `#sandbox`, `#permissions`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [Codex rust-v0.175.0 发布](https://github.com/openai/codex/releases/tag/rust-v0.175.0) ⭐️ 7.8/10

Codex rust-v0.175.0 发布。新增 \`codex exec --cloud\` 从脚本运行 Cloud 任务、恢复已有 Cloud 线程并以 JSON 流式输出；\`/diff\` 展示整个 worktree 的已暂存、未暂存与未跟踪改动，子目录中也可用。\`config.toml\` 支持 \`tui.max\_conversation\_width\` 限制宽终端下的对话和输入框宽度；Agent Plugins 可在 \`plugin.json\` 声明 hooks，复用现有审批流。\`codex cloud\` 和 \`codex apply\` 命令被移除，\`-c\`/\`--config\` 废弃并仅限旧配置键。

github · github-actions\[bot\] · 12月9日 01:53

**「设计要点」** Cloud 执行收进 \`codex exec\`，支持恢复线程并以 JSON 流输出；插件 hooks 复用现有审批流。\`/diff\` 在子目录下仍覆盖整个 worktree，本地会话保留 \`--add-dir\` 目录，并遵循其他客户端造成的工作区变更。

**「改了什么」** 相对 rust-v0.174.0，Cloud 任务可从脚本触发并以 JSON 流式返回结果，\`/diff\` 扩到整个 worktree，插件可在 \`plugin.json\` 声明 hooks。\`codex cloud\` 与 \`codex apply\` 被移除，\`-c\`/\`--config\` 仅保留旧配置键。

**标签**: `#runtime`, `#tools`, `#permissions`, `#plugins`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [AllenAI 发布 SPECTER3 嵌入模型与基准](https://huggingface.co/blog/allenai/specter3) ⭐️ 7.3/10

AllenAI 发布 SPECTER3 科学论文与专利嵌入模型家族，含四个模型，参数量从 270M 到 4B，并开放训练数据、评测代码和 SPECTER-Bench。SPECTER3 在 SPECTER2 基础上把输入上下文从 512 tokens 扩到 32,000 tokens，用任务指令替代适配器，并采用压缩友好训练目标；官方称 SPECTER2 在 Hugging Face 的下载量已超过 1200 万次，OpenReview 将其作为审稿人匹配选项。SPECTER-Bench 的检索任务数为 SciRepEval 的两倍，覆盖专利、最新论文、Asta 日志中的 RAG 查询和长上下文检索，并用 LLM 过滤假阴性；正文未给出与通用 LLM 嵌入或 SPECTER2 的具体性能对比数字。

rss · Hugging Face Blog · 12月8日 20:06

**「为什么重要」** 对做科研检索或 RAG agent 的团队，SPECTER3 把模型、训练数据和评测基准一起放出，可作为科学检索链路的现成起点。它是否优于通用 LLM 嵌入，正文没有给出具体数字，要看技术报告和实验结果。

**「可关注」** 可关注：SPECTER3 在文献搜索中给查询加任务指令、论文侧只嵌入一次，论文推荐则复用同一论文向量；索引和查询侧能否复用向量，会直接影响检索服务的缓存设计。

**标签**: `#eval`, `#retrieval`, `#embeddings`, `#scientific-search`, `#rag`

---

<a id="item-agent-engineer-2"></a>
### [RSI-Exam 1.0：评测递归自我改进](https://huggingface.co/papers/2612.12838) ⭐️ 6.5/10

Hugging Face Daily Papers 2026-12-09 收录 RSI-Exam 1.0，一个针对递归自我改进的基准。它包含 6 个领域的 80 个可执行研究任务，其中 35 个公开、45 个私有；每项任务给 agent 最多 12 小时，去改进一个已经能跑通的方法，agent 只能看可见输入做自检，另有一个独立 verifier 在未见输入上执行。设计针对的失效模式很具体：agent 可以抬高自己观测到的指标，而方法在未见输入上不成立。当前条目只放出被截断的摘要，没有结果、基线数字或代码与数据链接，作者也未给出任何实测结论。

rss · Hugging Face Daily Papers · 12月9日 00:00

**「为什么重要」** 现有评测多问 agent 能否按规格完成任务，尚未回答它能否让一个已有效的方法在未见输入上继续赢。把自检可见指标和 held-out verifier 拆开，等于把指标 gaming 变成可测量的量。目前只有任务规模、时限和公私切分这些设计事实，还没有任何分数可引用。

**「可关注」** 可关注：如果 agent 的自检信号与验收信号来自同一批输入，长跑循环里的“涨点”就无法区分是真改进还是拟合可见指标。RSI-Exam 1.0 的做法是让 agent 只拿可见输入自检，验收交给独立 verifier 在未见输入上跑，评测 harness 里这两条路径要分开。

**标签**: `#eval`, `#coding-agent`, `#orchestration`, `#harness`

---

<a id="item-agent-engineer-3"></a>
### [Anthropic 更新政策限制密码分析](https://claude.com/changelog/cyber-safeguards-cryptanalysis) ⭐️ 6.0/10

Anthropic 在 changelog 发布 Usage Policy 更新，新增 cyber safeguards，限制与密码分析相关的模型使用，条目日期为 2026-12-08。官方没有说明判定机制、触发阈值或评测数据。影响面偏窄：跑安全、密码学与红队任务的 agent/harness 会先撞到策略边界，对日常编码负载影响有限。

hackernews · meetpateltech · 12月8日 17:19 · [社区讨论](https://news.ycombinator.com/item?id=50811208)

**「为什么重要」** 这条更新把密码分析单独列为受限用途，安全类 agent 的可用边界因此变得可观察；具体拒答率和账号处置规则仍未公开，影响是否扩大还看不清。

**「可关注」** 可关注：安全或密码学 harness 需把策略拒答纳入错误处理；官方未公布分类器细节与触发阈值。

**「评论」** HN 上有评论称，实测椭圆曲线秩、类群、同源图、费马数、单向函数等数论与复杂度话题，Opus 5.5 未触发拦截；这是个人测试，不等于官方边界。另有评论提到 Mythos 的蓝队访问较顺畅，也有人抱怨开放模型同样在限制这类研究。

**标签**: `#permissions`, `#coding-agent`, `#safety-policy`, `#eval`

---

<a id="item-agent-engineer-4"></a>
### [OSCP 提出有序状态变化辅助预测](https://huggingface.co/papers/2612.13675) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-09 收录论文 OSCP（Ordered State-Change Prediction），这是一种用于提升基座模型 agent 强化学习效果的辅助预测方法。具体做法是：在每轮策略更新中复用当前策略采集到的 rollout，从成功轨迹里抽出与任务相关的状态变化，按时间排序后作为辅助预测目标。作者指出，常见的辅助环境预测方法要求 agent 重建下一步文本观测，这类目标包含冗余反馈，而且只覆盖长程任务中的一次转移。目前公开的只有摘要：没有实验数据、基线对比、代码与实现细节，实际收益无法验证。

rss · Hugging Face Daily Papers · 12月9日 00:00

**「为什么重要」** agent 强化学习的限制常常来自环境交互次数有限，如何从同一批采样中压出更多监督信号是关键问题。OSCP 的思路是把监督目标从「重建下一步观测」改为「有序状态变化」，方向具体，但还没有任何增益幅度或对比结果支撑，属于待验证的提案。

**「可关注」** 可关注：更换辅助预测目标会连带改动训练数据管线，需要从轨迹中做状态差分、按时间排序，并决定如何处理失败轨迹与长短不一的成功轨迹。

**标签**: `#reinforcement-learning`, `#agent-training`, `#orchestration`, `#eval`

---

<a id="item-agent-engineer-5"></a>
### [Datasette 1.0a48 发布](https://github.com/simonw/datasette/releases/tag/1.0a48) ⭐️ 5.8/10

2026-12-09，simonw 发布 Datasette 1.0a48。表筛选表单获得较大改进：=、\!=、in、not in 的值框按列值和行数给出建议，外键筛选可跨表选行，并新增 /&lt;database&gt;/&lt;table&gt;/-/column-values JSON 端点。新增 trust-query 权限，持有者可把存储查询保存为受信，受信查询在调用者权限不足时仍会执行；创建和编辑表单、JSON API 都支持。该版本还重新设计 /-/create-token 页面，并支持把 CSV、TSV、JSON 拖放到数据库页建表、拖到表页插行。

github · simonw · 12月9日 05:52

**「为什么重要」** Datasette 是数据发布与探索工具，不是 coding agent 或 harness，对 agent 工程的直接影响面窄。可对照的是 trust-query：它把受信 SQL 的保存权限单列，并允许受信查询在调用者权限不足时执行，形成一条明确的权限提升边界。

**「可关注」** 可关注：trust-query 允许受信存储查询在调用者权限不足时执行，编辑需同时具备 update-query 与 trust-query，删除只需 delete-query；这条权限链可对照检查授权与执行分离。

**标签**: `#permissions`, `#sql`, `#data-tooling`, `#release-notes`

---

<a id="item-agent-engineer-6"></a>
### [Google 发布 Nano Banana 3 图像模型](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) ⭐️ 5.5/10

Google 在官方博客发布图像生成模型 Nano Banana 3，属 Gemini 模型线，正文以效果展示为主。材料未给出 API 形态、延迟、成本或工具调用细节。HN 讨论里出现两类可用产物：一是拿 30 组随机「动物 + 动作」提示词做 NB3 与 2.1 的 A/B 投票应用，二是 Google 员工演示的 skill，把透明图生成接到网页视差滚动上。有用户称并道示意图这次画得通顺，此前几代常画成车祸现场；也有人反馈新模型仍带上一代的部分怪癖，且过不了绳结测试。

hackernews · ollin · 12月8日 17:03 · [社区讨论](https://news.ycombinator.com/item?id=50810966)

**「为什么重要」** 对做 agent 的人来说，这条的直接价值不在模型本身，而在两个附带做法：一次性 A/B 投票应用是低成本收集人类偏好的评测形态，跨代复用同一批提示词能把代际差异和共性缺陷分开。目前没有可复现基准，也没有影响 harness、工具链或权限模型的破坏性变更。

**「可关注」** 可关注：对比两个模型时，沿用同一组提示词并公开投票入口，比单边演示更容易看出「哪里真变好、哪里只是换皮」。

**「评论」** 评论对示意图类生成的进步有共识，并道场景画得合理。分歧在泛化：有人几次尝试绳结图仍失败，也有人认为新模型与 2.1 的怪癖相近。另有观点主张用 AI 生成 Blender 脚本、SVG 或 JS，换取可复现的资产。

**标签**: `#eval`, `#multimodal`, `#tool-use`, `#image-generation`, `#model-release`

---

<a id="item-agent-engineer-7"></a>
### [Cloudflare CLI 1.0 正式发布](https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability/) ⭐️ 5.5/10

Cloudflare 在 2026-12-08 的 changelog 中宣布 Cloudflare CLI（cf）1.0 正式可用。HN 讨论里，simonw 引用 PM 的说法称它能覆盖原本要登录 dashboard 才能做的事，从而让 Claude Code 等 agent 配置所有 Cloudflare 功能；这是社区转述，材料未给出 CLI 的能力范围、API 覆盖和权限模型。luisrudge 认为它适合 agent 调试，因为很容易创建只读 token，但 IaC 需求应改用 alchemy.run。影响目前主要落在 Cloudflare 用户和把 CLI 当 agent 工具的人。

hackernews · qainsights · 12月8日 20:39 · [社区讨论](https://news.ycombinator.com/item?id=50814250)

**「为什么重要」** 如果 PM 的覆盖范围说法成立，Cloudflare 的配置面会多一个 agent 可直接调用的 CLI 入口，而不必走浏览器。已确认的只是 1.0 GA；功能对等、公开 API 边界和 token 权限粒度都还没有材料支撑。

**「可关注」** 可关注：评论把 cf 的 agent 用途放在调试上，配置管理另交给 IaC 工具；这一分工是否成立，要看 CLI 的 API 覆盖与只读 token 的权限边界。

**「评论」** 评论普遍认可 CLI 对 agent 调试的价值，理由是可轻松创建只读 token。争议集中在能力边界：有人转述 PM 称可覆盖整个 dashboard，也有人追问是否只封装公开 API，并提醒 IaC 需求应使用 alchemy.run。

**标签**: `#coding-agent`, `#permissions`, `#orchestration`

---

<a id="item-agent-engineer-8"></a>
### [Earshot 290MB 浏览器语音转录](https://simonwillison.net/2026/Dec/8/earshot/) ⭐️ 5.5/10

Robert Wittams 把 Cohere Transcribe 2 Nano 移植到 ONNX 并做 4-bit 量化，模型从 933MB 压到约 290MB，并跑通了浏览器端实时转录。产物是 Hugging Face 上的模型仓库 rjwittams/cohere-transcribe-2-nano-onnx-q4 和一个 Spaces 演示（rjwittams/earshot）；按 Simon Willison 的记录，他用 Opus 5.5 辅助完成移植。Simon Willison 本人在 iPhone 的 Mobile Safari 上加载该演示，实时转录成功跑通。这是能力演示，不是评测：没有 WER、没有延迟数据，也没有量化流程或 WASM 承载层的代码说明。

rss · Simon Willison · 12月8日 22:38

**「为什么重要」** 933MB 的原始模型塞进 WebAssembly 不现实，压到约 290MB 才让浏览器本地推理这条路打开，语音前端可以不再依赖云端接口。但精度掉多少、端到端延迟多少都还没有数据，4-bit 量化的代价目前无从判断。

**「可关注」** 可关注：把大模型量化后搬进 WASM 的这条链路，已经在移动端浏览器上跑通一次；若要判断它能否进产品，先自己补 WER 和延迟两组数。

**标签**: `#speech-to-text`, `#on-device-inference`, `#quantization`, `#onnx`, `#wasm`

---

<a id="item-agent-engineer-9"></a>
### [Apify CEO 谈 Agent 工具付费](https://latent.space/p/apify/) ⭐️ 5.5/10

Latent.Space 播客访谈 Apify CEO Jan Čurn，主题是 agent 如何购买 API 与 scraper 调用。访谈中 Apify 称，仅 10 月向开发者支付超过 200 万美元，是去年同期的四倍。节目演示了一个 agent 为 Luma scraper 付费，并讨论 MCP 工具变现、x402 与 Machine Payments Protocol，以及三位数发票号把 Apify 限制在每天 1000 张发票。

rss · Latent Space · 12月8日 16:00

**「为什么重要」** 工具付费从人类订阅扩展到 agent 发起的小额调用，会牵动计费、授权和预算控制。访谈给出了付费演示和支付协议线索，但没有展开大规模调用下的成本与可靠性。

**「可关注」** 可关注：agent 已有 API key 仍可能需要钱包；按结果计费且总量未知时，预算上限与估价逻辑会决定调用能否发起。

**标签**: `#mcp`, `#orchestration`, `#permissions`, `#agentic-commerce`

---

<a id="item-agent-engineer-10"></a>
### [Parallel 等推时点检索 API 供后训练](https://latent.space/p/time-travel/) ⭐️ 5.5/10

Latent Space 于 2026 年 12 月 8 日发文，梳理 Parallel、Perplexity、Exa、Epochal 四家提供的「历史网页检索」，用于模型后训练，尤其是预测类任务。做法一致：让 agent 在某个日期截断下检索归档网页回答限时问题，再由单独的 grader 对照真实结果打分，用分数做后训练。Parallel 本月宣布 Parallel for Model Labs，含 Lookback API，返回过去某日期的 Search 与 Extract 结果，公司称可把 web 变成「可验证的 RL 环境」；其产品负责人 Ipshita Agarwal 说，实时搜索的主要风险是 reward hacking，把 web 按时间切断可加以控制。Perplexity 近期在 Search 与 Context API 上线 Time Machine；Exa 早在 9 月推出 Snapshot，最早，且返回归档页面版本但仍用当前检索信号定位；新公司 Epochal 在 Perplexity 发布前一天宣布 Time Portal。文章未给出一手发布细节、代码或独立基准。

rss · Latent Space · 12月8日 15:00

**「为什么重要」** 后训练若直接接入实时搜索，agent 可能在线搜到答案，reward 就失真；按时间截断的检索把「当时可见的信息」变成可评分的环境。Perplexity 发布文章中的一张图称，在从训练中留出的 Polymarket 问题上，用 Time Machine 训练的模型得分高于用实时搜索训练的模型，但这只是厂商自述，尚无独立复现。

**「可关注」** 可关注：Exa 的 Snapshot 返回归档页面版本，却仍用当前搜索信号去找这些页面，内容时间与排序信号时间并不一致；做时间切面评测时，需要固定并记录检索排序的来源。

**标签**: `#eval`, `#retrieval`, `#post-training`, `#web-data`

---

<a id="item-agent-engineer-11"></a>
### [Sophon-Realtime v2 拆分主播与制作人](https://huggingface.co/papers/2612.12517) ⭐️ 5.5/10

Sophon-Realtime v2 在单张 GPU 上跑一个 27B 全双工音频语言模型，把持续说话的「主播」与私下推理的「制作人」拆开：主播逐从句开口，读到多少推理就说多少，模型同时判断用户是否说完。承诺策略限制主播何时能说出结论或数字，因为话一旦出口就收不回。当前材料只有摘要，没有代码仓库、基准数字或可复现评测，效果尚未验证；42 个 upvote 不构成证据。

rss · Hugging Face Daily Papers · 12月9日 00:00

**「为什么重要」** 低延迟语音代理要在 1 秒内开口，难题却需要数秒推理；把说话与推理拆开，是同时满足两者的一个具体设计。是否真能保住延迟与答案质量，摘要没有给出数据。

**「可关注」** 可关注：模型把「何时可说出结论或数字」做成显式承诺策略，因为语音输出无法像文本一样撤回。

**标签**: `#orchestration`, `#eval`, `#voice-agent`, `#inference-latency`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [OpenAI 用 Codex 协调漏洞响应](https://openai.com/index/vulnerability-response-with-ai) ⭐️ 6.8/10

OpenAI 发布博客，介绍用 Codex 协调漏洞响应、评估各软件产品的风险，并在补丁可用前测试防御。文中未披露新模型、版本号、覆盖范围或效果指标。就所给材料看，只能确认这是 OpenAI 描述的用法，流程细节与效果仍不完整。

rss · OpenAI Blog · 12月8日 18:00

**「为什么重要」** 这次公开的用法覆盖漏洞响应协调、跨产品风险评估和补丁前防御测试，是 Codex 进入安全运营流程的一个样本。

**「可关注」** 可关注：Codex 在漏洞响应中承担风险评估和补丁前防御测试，具体流程与边界仍待披露。

**标签**: `#product`, `#lab`, `#industry`, `#security`

---

<a id="item-ai-daily-2"></a>
### [Perplexity 用 Codex 与 Daybreak 开发软件](https://openai.com/business/customer-stories/perplexity-builds-and-secures-codex) ⭐️ 5.8/10

OpenAI 发布客户故事，称 Perplexity 用户借助 GPT-6 Astra 和 GPT-6 Sol 完成复杂任务，其工程师则用 Codex 和 Daybreak 开发软件。正文只有一句概述，未给出发布时间、两款 GPT-6 模型的能力差异，也没有性能数字或可核对的使用细节。

rss · OpenAI Blog · 12月8日 08:00

**「为什么重要」** 这是官方材料里少见的把 Codex 与 Daybreak 并列提及的客户案例，可以留意两者在同一个工程团队中的分工。材料只有一句概述，暂时无法判断实际做法与效果。

**「可关注」** 可关注：Perplexity 如何划分 Codex 与 Daybreak 的使用边界。当前没有细节可核对。

**标签**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [GitHub 推出 gh secure 扩展](https://blog.github.com/security/secure-your-repository-in-two-minutes-gh-secure/) ⭐️ 5.8/10

GitHub Security Lab 发布免费 GitHub CLI 扩展 \`gh secure\`，检查仓库已启用的安全设置，并帮助补齐缺失项。拥有公开仓库管理员权限的用户，可用 \`gh extension install GitHubSecurityLab/gh-secure\` 安装，再运行 \`gh secure --yes\` 配置五项功能：分支保护、私有漏洞报告、带推送保护的 secret scanning、Dependabot 告警与安全更新、CodeQL 代码扫描。该工具只改仓库设置，不动源码；Dependabot、secret scanning 和代码扫描只在发现问题时告警，未经批准不改代码。\`--dry-run\` 可预览全部改动而不应用；仓库已有生效 rulesets 时，工具会在启用旧式分支保护前提示。

rss · GitHub Blog · 12月8日 20:06

**「为什么重要」** 这些开关平时散落在仓库设置里，维护者常不知道从哪开始。\`gh secure\` 把五项基础防护收成一条命令，并支持先预览后应用，降低误改配置的成本。

**「可关注」** 可关注：先在目标仓库跑 \`gh secure --dry-run\` 看它要改什么；已有 rulesets 的仓库要留意它对旧式分支保护的叠加提示。代码扫描结果默认只出告警，不阻断合并，需要另行配置。

**标签**: `#product`, `#industry`, `#security`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Themby 上架国区，放 5 个 Pro 码](https://www.v2ex.com/t/1263163#reply20) ⭐️ 5.0/10

开发者 Chicring 发布 Themby，支持 Emby、Jellyfin、WebDAV，iOS 与 macOS 版已上架国区 App Store，另有 Android 端。免费版每月可播放 15 次，不限媒体服务器数量；永久 Pro 为 ¥38 一次性买断，iOS / macOS 通用。帖子放出 5 个永久 Pro 兑换码，先到先得：RL6FXM8AJNTJ4TJM7T、M3PLAEJ4FM686AY4RR、47HNWKJA4FXAKAHHAW、MNMX673P4AMA7NLNPY、X3LYXPHK7Y8ARP86W7。兑换路径为 App Store → 右上角头像 → 兑换充值卡或代码；若未立即生效，在 App 内点「恢复购买」。

rss · V2EX Hot · 12月8日 12:32

**「为什么重要」** 免费版每月 15 次播放，低频使用 Emby / Jellyfin / WebDAV 的用户可以先试；永久 Pro 一次买断 ¥38，iOS 与 macOS 共用，不用按端再买。

**「可关注」** 可关注：低频用 Emby / Jellyfin / WebDAV 的用户可先试免费版；兑换码走国区 App Store，先到先得。

**标签**: `#promo`, `#coupon`, `#limited-free`, `#free-tier`

---
{% endraw %}
