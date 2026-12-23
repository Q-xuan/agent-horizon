---
layout: default
title: "Horizon Summary: 2026-12-23 (ZH)"
date: 2026-12-23
lang: zh
---

{% raw %}
> 从 217 条内容中筛选出 21 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">11条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">3条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [Codex rust-v0.180.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [pydantic-ai v2.84.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [Agents 0.38.0 发布](#item-harness-arch-3) ⭐️ 6.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [代码检索基准漏标大量正例](#item-agent-engineer-1) ⭐️ 7.5/10
2. [CyberPlayground 漏洞审计基准](#item-agent-engineer-2) ⭐️ 7.0/10
3. [DeepMind 谈 agent 内置安全监督](#item-agent-engineer-3) ⭐️ 6.8/10
4. [Gradiated 谈自训练决策模型](#item-agent-engineer-4) ⭐️ 6.5/10
5. [Claude 5.6 双模型发布](#item-agent-engineer-5) ⭐️ 6.5/10
6. [Ichnia 35B-A3B 研究智能体](#item-agent-engineer-6) ⭐️ 6.5/10
7. [Datasette 用 OTel 定位慢 SQL](#item-agent-engineer-7) ⭐️ 6.0/10
8. [Datasette 导出插件 0.3a3 修复代码执行漏洞](#item-agent-engineer-8) ⭐️ 5.8/10
9. [asgi-gzip 0.4 发布](#item-agent-engineer-9) ⭐️ 5.8/10
10. [Anthropic 公开 crypto-notes 仓库](#item-agent-engineer-10) ⭐️ 5.5/10
11. [Google 谈 Gemini 后训练](#item-agent-engineer-11) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [ChatGPT 金融服务版升级 GPT-6.3 Astra](#item-ai-daily-1) ⭐️ 8.3/10
2. [OpenAI 更新 safety cases](#item-ai-daily-2) ⭐️ 7.8/10
3. [GitHub Qubot 在请求间学习](#item-ai-daily-3) ⭐️ 7.8/10
4. [LongBanana 拆解多图参考生成错误](#item-ai-daily-4) ⭐️ 5.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [Google Antigravity 手机版发布](#item-ai-deals-1) ⭐️ 6.0/10
2. [XLLM 新人领 ￥6 API 额度](#item-ai-deals-2) ⭐️ 5.0/10
3. [黄龙岛 Token 自由岛：登岛领一年会员](#item-ai-deals-3) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [Codex rust-v0.180.0 发布](https://github.com/openai/codex/releases/tag/rust-v0.180.0) ⭐️ 7.8/10

openai/codex 发布 rust-v0.180.0。\`codex exec\` 与 \`codex review\` 新增 \`--effort\`，本地运行另有 \`--verbosity\` 与 \`--reasoning-summary\`。本地 \`codex exec\` 可直接设置 service tier、审批 reviewer、web search 与 memory 读取。符合条件的 \`workspace-write\` 会话默认改用自动审批 review，同时尊重显式指定的 reviewer 与托管策略。MCP 长任务可被跟踪至完成，TUI 与 \`codex exec\` 会显示实时进度；turn 运行中可开新会话、按名称或 ID 恢复会话、打开设置。

github · github-actions\[bot\] · 12月23日 01:47

**「设计要点」** 权限语义上，自动审批只在未显式选 reviewer、未被托管策略覆盖时生效，默认值没有绕过显式选择。MCP 侧支持返回 task 的工具调用，由运行时持续拉取进度。turn 开始前的自动上下文压缩会先计入待处理的用户输入，以减少溢出。

**「改了什么」** 相对 rust-v0.179.0，推理参数与本地 exec 的控制面扩展了，\`workspace-write\` 默认审批行为改为自动审批 review。新增 MCP task 式长任务跟踪与运行中会话操作。修复 \`/export\` 在历史未完整加载时漏消息、重连 Cloud 会话重复发送已确认消息，以及 Linux 沙箱在符号链接、bind mount 上的权限执行问题。

**标签**: `#permissions`, `#mcp`, `#memory`, `#tools`

---

<a id="item-harness-arch-2"></a>
### [pydantic-ai v2.84.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.84.0) ⭐️ 7.8/10

pydantic-ai 发布 v2.84.0。工具可用性新增 \`ToolAvailabilityDeltaPart.tools\_removed\`：记录一次运行中被撤下的工具，向所有模型广播这一情况，并拒绝后续对这些工具的调用；对尚未加载的能力，其工具在 compaction 后仍保持撤下状态（\#16804）。能力部件可用 \`compaction\_survival=CompactionSurvival\(keep\_latest\_by=...\)\` 在 compaction 后保留最新的部件，或用 \`lifetime=&\#x27;run&\#x27;\` 把保留范围限定在记录该部件的那一次运行（\#18146、\#19533）。状态默认记录在用户提示之前，\`placement=&\#x27;append&\#x27;\` 可以把状态放回用户提示之后；\`sanitize\_messages\(max\_authority=...\)\` 会把权威级别高于该上限的已存储 \`SystemPromptPart\` 降为按框架数据发出的内容（\#18692、\#16263）。

github · dsfaccini · 12月22日 23:46

**「设计要点」** 运行时把工具可用性、能力部件与上下文权威都当作可追踪状态处理：被撤下的工具按模型生效，并拒绝后续调用；compaction 按 \`keep\_latest\_by\` 保留最新部件；已存储的 \`SystemPromptPart\` 按 authority 上限降级。

**「改了什么」** 相对上一版，这一版把工具撤下记录进了运行状态，并让部件在 compaction 后可以保留；状态放置的默认位置改为用户提示之前；已存储的 \`SystemPromptPart\` 多了按 authority 上限进行的清洗。

**标签**: `#tools`, `#memory`, `#runtime`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [Agents 0.38.0 发布](https://github.com/cloudflare/agents/releases/tag/agents%400.38.0) ⭐️ 6.8/10

Cloudflare 的 agents SDK 发布 0.38.0：Pi 支持升到 1.11，\`session.abort\(\)\` 和 \`harness.abort\(\{ session \}\)\` 在没有 operation id 时改为返回 \`\{ withdrawn \}\`，把被撤回的排队输入交还调用方重新提交。Pi 代码模式里的 \`web\_fetch\`、\`web\_search\`、\`activate\_skill\`、\`read\_skill\_resource\` 调用新增 \`subject\` 字段，用来标明实际操作对象。MCP 的 client/server peer 范围放宽到 \`^2.4.0\`，另修复技能脚本空错误信息、被中断工具调用残留字段等问题。

github · github-actions\[bot\] · 12月22日 11:12

**「设计要点」** \`abort\(\)\` 的返回值承载被撤回的排队输入，调用方可重新提交或放回发送端消息框。Pi 代码模式给每个嵌套工具调用补 \`subject\` 元数据，供 UI 逐项展示；Pi 1.11 下脚本只等待待审批等 parked call 时会停掉 VM，稍后恢复。

**「改了什么」** Pi 依赖必须升到 \`~1.11.0\`（1.9/1.10 不再支持）；无 operation id 的 \`abort\(\)\` 改为返回 \`\{ withdrawn \}\`，不再返回 \`true\`；pi-ai 删除的模型 id（如 \`openai/gpt-5\`、\`anthropic/claude-sonnet-4.5\`）在 \`ai\(\)\` 中直接抛 \`TypeError\`，已存会话下次运行以 \`no\_model\` 结束。升级说明要求前向修复而非回滚，因为旧版 Pi 未必能读新版写入的数据。

**标签**: `#runtime`, `#tools`, `#mcp`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [代码检索基准漏标大量正例](https://huggingface.co/papers/2612.33656) ⭐️ 7.5/10

Hugging Face Daily Papers 收录一篇代码检索基准审计论文。作者检查六个基准、11,861 对查询与代码样本，发现被 GPT-5.4 判为相关的候选中，58.9%–92.6% 不在原始正例标签里。论文提出统一协议：用单一 LLM 判官在固定提示下重标每个模型检索到的前 10 个候选，替代不一致的标注流程。目前仅见摘要，结论限于代码检索评测，未涉及 agent/harness 行为。

rss · Hugging Face Daily Papers · 12月23日 03:01

**「为什么重要」** 如果正例漏标普遍存在，跨模型检索分数会受标注差异干扰，比较结果不稳定；统一判官协议提供了可复现的对照基线。该发现尚未证明会改变 agent/harness 的评测结论。

**「可关注」** 可关注：设计或复用代码检索评测时，先检查负例里是否混入有效替代实现；论文给出的做法是用固定提示的单一 LLM 判官重标 top-10 候选，减少不同标注协议带来的偏差。

**标签**: `#eval`, `#coding-agent`, `#retrieval`, `#benchmark-audit`

---

<a id="item-agent-engineer-2"></a>
### [CyberPlayground 漏洞审计基准](https://huggingface.co/papers/2612.18102) ⭐️ 7.0/10

Hugging Face Daily Papers 收录 CyberPlayground，一个面向仓库级 agent 漏洞发现的基准。它包含 178 个审计任务、501 个合成漏洞，覆盖 90 个真实开源项目。作者称，该基准通过可控设计减少预训练污染和合成数据失真问题，并把评估从只看结果扩展到审计过程。摘要尚未给出结果、代码或复现细节；页面显示 166 个赞。

rss · Hugging Face Daily Papers · 12月23日 03:01

**「为什么重要」** 现有基准多依赖已知 CVE，存在预训练污染风险；评估方式只看结果，也只能说明哪个模型找到的漏洞更多，难以解释它为什么漏掉其他漏洞。CyberPlayground 针对这两点设计了任务和过程级观察。

**「可关注」** 可关注：该基准把审计任务和合成漏洞设为可控变量，便于检查 agent 的审计过程，而不只统计发现数量；但当前缺少结果和复现材料，引用前需要核实。

**标签**: `#eval`, `#coding-agent`, `#benchmark`, `#security`

---

<a id="item-agent-engineer-3"></a>
### [DeepMind 谈 agent 内置安全监督](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) ⭐️ 6.8/10

Google DeepMind 于 2026 年 12 月 22 日发布博文，主题是给 AI agent 加内置的实时安全监督 agent。给出的原文只有一句：这是对该内置安全监督 agent 的「早期评估」。博文没有给出架构、威胁模型、评测数据、代码或可复现产物，也看不出监督 agent 与主 agent 之间的权限边界如何划分。现有材料不足以判断它是否已进入产品或仅停留在内部自评阶段。

rss · Google DeepMind · 12月22日 14:02

**「为什么重要」** agent 的运行期权限与可观测性，是 harness 层一直缺默认答案的部分。大厂公开谈内置监督，说明这条线被当作产品能力而非纯研究课题；但当前信息只到方向，没有可对照的设计。

**「可关注」** 可关注：如果后续放出监督 agent 的具体机制，先看它拦的是工具调用、文件写入还是网络出口，以及拦截由谁裁决、日志留给谁审计。这三点决定它能否接进现有 harness。

**标签**: `#permissions`, `#observability`, `#harness`, `#eval`

---

<a id="item-agent-engineer-4"></a>
### [Gradiated 谈自训练决策模型](https://www.gradiated.com/library/train-your-own-decision-model/) ⭐️ 6.5/10

Gradiated 的一篇实践文章（Hacker News，2026-12-22，作者 joshsny）认为决策模型本质是分类器，能否做好取决于领域标注数据，并分享了对比现成方案与微调的产线经验。文中没有发布新模型，也没有给出正式基准。作者在评论区补充：在生产环境用了一阵 Jev 效果不佳，于是转向训练自己的模型。

hackernews · joshsny · 12月22日 16:53 · [社区讨论](https://news.ycombinator.com/item?id=51009503)

**「为什么重要」** 如果现成决策 API 在业务里表现不稳，瓶颈可能不在模型规模，而在缺少贴合场景的标注数据和概率校准。这给自建还是调用提供了可对照的工程视角，但文章结论尚无公开基准验证。

**「可关注」** 可关注：微调分类器之前，先确认标注数据量够、噪声可控；评论指出交叉熵损失默认校准不佳，可用温度缩放修正。

**「评论」** senko 实测了 Jev、Haiku、Luna Decision、Gemma、D3、Qwen 与微调 BERT、TF-IDF/LR，结论是数据充足且干净时微调最好，否则现成模型已够用。articulatepang 指出文章没谈概率校准，低置信样本可转人工；dpweb 表示 Gemma 4 31B 加轻量 LoRA 与校准读出头已接近最优，且 Gemma 优于 Qwen。

**标签**: `#decision-models`, `#fine-tuning`, `#eval`, `#calibration`

---

<a id="item-agent-engineer-5"></a>
### [Claude 5.6 双模型发布](https://latent.space/p/ainews-claude-opus-sonnet-5-6/) ⭐️ 6.5/10

Anthropic 于 12 月 21 日发布 Claude Opus 5.6 与 Sonnet 5.6，维持 Opus $4/$20、Sonnet $2/$10 的每百万 token 定价和 1M 上下文。AINews 引述 Artificial Analysis 数据：Opus 5.6 以 65 分居 Intelligence Index 首位，低成本档 59 分对应 $1.42/任务，对比 Opus 5.5 最高档 55 分、$12.22/任务；所给摘要未附完整基准与定价明细。发布距限制外部 LLM 预训练研究的公告三天，处于 \#DeClaude 争议中；材料还提到预训练研究任务遭拒、严格 JSON schema 保证取消、Opus 5.6 默认 30 天提示/输出留存，以及电路板设计检查 5 次通过 3 次。

rss · Latent Space · 12月22日 03:18

**「为什么重要」** Opus 5.6 若以更低每任务成本维持前沿评分，会影响 coding agent 的模型路由与预算；同时预训练限制、结构化输出保证变化和留存政策，是自动化研究与工具调用需要重新核验的约束。

**「可关注」** 可关注：成本数字来自榜单转述、缺少独立复测，预训练用途拒答、严格 JSON schema 保证取消和 30 天留存条款也会改变 agent 工作流的可用边界。

**标签**: `#coding-agent`, `#eval`, `#permissions`, `#model-release`

---

<a id="item-agent-engineer-6"></a>
### [Ichnia 35B-A3B 研究智能体](https://huggingface.co/papers/2612.34550) ⭐️ 6.5/10

Hugging Face Daily Papers 收录 Ichnia 论文：一套 35B-A3B 的通用与医学 deep research agent，分别为 Ichnia-base 和 Ichnia-med。两者维护结构化 research state，记录候选答案、支持与冲突证据、开放问题，并在每次状态更新时对照工具输出校验一致性，以便在上下文压缩后保留关键信息和来源可追溯性。训练结合 SFT 与 RL，面向多步检索推理。目前材料只有摘要级信息，缺 benchmark 数字、消融对比和代码链接，效果仍待原文核实。

rss · Hugging Face Daily Papers · 12月23日 03:01

**「为什么重要」** 结构化 research state 把候选答案、冲突证据和开放问题显式保存，状态更新再与工具输出对账；这为 agent memory 设计和幻觉抑制提供了可迁移机制。论文尚未给出量化结果，实际收益需要看完整数据。

**「可关注」** 可关注：把 research state 的每次更新绑定到可核对的工具输出，作为上下文压缩后保真和来源追溯的校验点。

**标签**: `#orchestration`, `#memory`, `#eval`, `#coding-agent`, `#observability`

---

<a id="item-agent-engineer-7"></a>
### [Datasette 用 OTel 定位慢 SQL](https://simonwillison.net/2026/Dec/22/opentelemetry-traces/) ⭐️ 6.0/10

Simon Willison 介绍 Datasette Advent 第 22 天的视频：Alex Garcia 用 Datasette 内置的 OpenTelemetry 追踪，定位一个基于 700 万条航班数据的仪表盘里的慢 SQL，再用索引修复。视频还展示 Alex 写的三个插件：本地调试用的 datasette-otel-viewer、发往 OTLP 端点的 datasette-otel-otlp-exporter，以及把 trace 导出为 JSON 或 Parquet（本地或 S3）的 datasette-otel-file-exporter。Datasette 的 OTel 支持由 Alex Garcia 在今年早些时候加入。

rss · Simon Willison · 12月22日 23:58

**「为什么重要」** 对用 Datasette 查大表的人，trace 能落到具体 SQL 语句，慢查询定位比泛化的性能面板更直接；影响范围仍在 Datasette 生态内。

**「可关注」** 可关注：trace 采集与导出拆成三个插件，本地查看、OTLP 和文件导出各自独立；演示里先用 trace 找到慢 SQL，再补索引。

**标签**: `#observability`, `#tracing`, `#datasette`, `#sql`, `#tooling`

---

<a id="item-agent-engineer-8"></a>
### [Datasette 导出插件 0.3a3 修复代码执行漏洞](https://github.com/datasette/datasette-export-database/releases/tag/0.3a3) ⭐️ 5.8/10

simonw 发布 datasette-export-database 0.3a3，修复导出数据库时恶意文件名可能触发代码执行的漏洞（\#8）。这是一个 alpha 插件，发布说明中只列出这一项修复。

github · simonw · 12月22日 23:57

**「为什么重要」** 这是一项可验证的安全修复，但影响范围仅限于使用该 alpha 插件的 Datasette 数据库导出流程。

**「可关注」** 可关注：数据库文件名可能来自外部输入，该插件导出路径上的代码执行漏洞正是由恶意文件名触发。

**标签**: `#security`, `#toolchain`

---

<a id="item-agent-engineer-9"></a>
### [asgi-gzip 0.4 发布](https://github.com/simonw/asgi-gzip/releases/tag/0.4) ⭐️ 5.8/10

simonw 发布 asgi-gzip 0.4，同步 Starlette GZipMiddleware 的最新改动。响应体和流式分块达到 128 KiB 时改在工作线程中压缩，可用 thread\_minimum\_size= 调整阈值；anyio 成为依赖，Pyodide 无法启动线程，仍全部内联压缩，并已纳入 CI 测试。默认排除范围扩至常见图片、音频、视频、WOFF 字体、zip/gzip 与 gRPC；新增的 exclude\_content\_types= 会替换默认列表，需自行保留 text/event-stream；206 响应不再压缩。流式响应每发送一个压缩块就立即 flush；因内容类型、已有 Content-Encoding 或 206 状态而不压缩的响应会立即发送头部，不再等待首个响应体分块。另放弃 Python 3.10，新增 Python 3.15 测试。

github · simonw · 12月22日 23:49

**「为什么重要」** 大响应压缩被移出事件循环，内容类型排除与 206 处理也已补齐，作用面是使用该中间件的 ASGI 服务。材料未给出吞吐或延迟数据，收益幅度尚不明确。

**「可关注」** 可关注：升级到 0.4 前核对 exclude\_content\_types= 的替换语义和 206 响应行为；Pyodide 环境下压缩仍内联执行，无法利用线程。

**标签**: `#tooling`, `#performance`, `#python`, `#asgi`

---

<a id="item-agent-engineer-10"></a>
### [Anthropic 公开 crypto-notes 仓库](https://github.com/anthropics/crypto-notes) ⭐️ 5.5/10

Anthropic 在 GitHub 公开 anthropics/crypto-notes，收录 Claude 探索密码学函数可验证下界的研究笔记，条目于 2026-12-22 出现在 Hacker News（提交者 madars）。评论引用其中一条结论：存在 c &gt; 0，对所有充分大的 n，有一类公钥加密方案加密耗 n 个门、破解需超过 n\(log n\)^c 个门；差距仅 \(log n\)^c 因子，实用密码学用不上。笔记 221 篇，自带索引被提交者形容为「相当简陋」，仓库外随后出现两份社区整理件。分析认为它缺少 agent 工程可复用的 harness、评测或工具链细节。

hackernews · madars · 12月22日 19:56 · [社区讨论](https://news.ycombinator.com/item?id=51012335)

**「为什么重要」** 这是少见的、公开完整的长程 agent 研究产出样本，可以观察 Claude 处理复杂度理论问题时的输出形态。材料中没有提示配置、工具链或评测口径，它对自家 agent 工程的迁移价值尚未得到证实。

**「可关注」** 可关注：这类公开笔记只给结果，不给 harness 与提示配置，复现要靠自己补；自带索引读不了，社区还得另建全文检索，说明研究型 agent 产出的可检索性是一项独立工作。

**「评论」** madars 自述用 Gemini 做了带全文的搜索索引，并打趣 Claude 大概不会让他这么做；另有 alexcarterhq 用「6.3 Astra」总结了 221 篇中的 187 篇。retrac 把话题引向 LPN（二进制非结构化随机线性编码），并自我提醒可能偏离正经理论。

**标签**: `#coding-agent`, `#eval`, `#agentic-research`

---

<a id="item-agent-engineer-11"></a>
### [Google 谈 Gemini 后训练](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/) ⭐️ 5.5/10

Hacker News 上一条帖子指向 Google DeepMind 的问答，由 Melvin Johnson 谈 Gemini 的后训练环节。原文为访谈式说明，不是模型发布、论文或可复现的评测结果；帖子里「回到前沿」的说法来自提交者解读，官方没有这样宣布。评论区没有给出可核实的架构、评测数据或工具变更。

hackernews · xnx · 12月22日 19:47 · [社区讨论](https://news.ycombinator.com/item?id=51012173)

**「为什么重要」** 后训练是模型能力差异的主要来源之一，第一方团队直接讲这块的公开材料不多。这次没有给出可复现的评测，读者只能了解大致流程，无法据此判断能力位置。

**「可关注」** 可关注：第一方访谈能补充后训练流程的背景，但缺少评测口径和限制说明时，不适合当作能力对比的依据引用。

**「评论」** 评论分歧在于 Google 是否真在前沿：有评论认为其内部模型长期更强，公开版本只是刚追到中档前沿；另一条评论引用 Zapier 的第三方报告，称 Neon 在业务工作流上胜过 Opus 5.6，但承认这与其余榜单表现不一致。也有评论讨论按模型拆分订阅档位（Helium、Neon、Carbon），以及用 Pangram 判定原文为 AI 生成，这两点都没有给出可核实的依据。

**标签**: `#post-training`, `#eval`, `#google-deepmind`, `#coding-agent`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [ChatGPT 金融服务版升级 GPT-6.3 Astra](https://openai.com/index/chatgpt-financial-services-updates) ⭐️ 8.3/10

OpenAI 发布 ChatGPT for Financial Services 更新，模型换成 GPT-6.3 Astra。官方给出的变化有四项：财务推理更强、财务搜索改进、新增公司筛选工具、财务数据范围扩大。正文只有一句宣传式描述，没有基准测试、可用时间或技术细节。

rss · OpenAI Blog · 12月22日 19:00

**「为什么重要」** 这是 OpenAI 面向单一行业的产品与模型同步升级。金融场景属于高风险领域，模型能力的说法更依赖外部评测来验证，而当前材料未提供任何量化结果。

**「可关注」** 可关注：官方提到的新增能力是公司筛选工具与扩大的财务数据接入，这两项都指向工具接口与数据源，而非纯模型能力。在拿到具体接口说明前，暂不宜按能力提升来规划实现。

**标签**: `#model`, `#lab`, `#product`, `#industry`

---

<a id="item-ai-daily-2"></a>
### [OpenAI 更新 safety cases](https://openai.com/index/openai-safety-cases-update) ⭐️ 7.8/10

OpenAI 发文更新其 safety cases 做法，说明 safety cases 用于决定何时启动或暂停一次训练运行。文章介绍，团队分别评估 alignment、containment 和 monitoring 三项内容。给出的源内容只有一段概述，没有列出具体规则变动、指标阈值或时间表。

rss · OpenAI Blog · 12月22日 12:00

**「为什么重要」** 训练启动与暂停的判断标准，是前沿实验室安全流程的一部分；对外说明评估维度，也让外部能按同一口径去核对。

**「可关注」** 可关注：alignment、containment、monitoring 这三项被写成训练启停的判断项，可作为自建 eval 清单的参照；原文未给出具体判定规则与节奏。

**标签**: `#policy`, `#lab`, `#eval`

---

<a id="item-ai-daily-3"></a>
### [GitHub Qubot 在请求间学习](https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream/) ⭐️ 7.8/10

GitHub 介绍其内部 Copilot 数据分析 agent Qubot 的两条自动学习回路，均在用户请求之间运行。夜间任务从查询历史中筛出可复用查询，生成按意图检索的查询库；每周任务审查会话日志，并通过 pull request 提交修正建议。所有产物须满足三条原则：可操作、可泛化、非显而易见，否则被视为噪声。GitHub 用离线评测发现，启用查询库后难题准确率提升约 20 个百分点，响应时间无显著增加；此前加入的 curated context layer 曾让准确率更高、速度快三倍。提供的原文内容在介绍每周回路时被截断，未给出该回路的量化结果。

rss · GitHub Blog · 12月22日 16:00

**「为什么重要」** Qubot 不在每次请求时翻查数月历史，而是先把历史查询和失败轨迹沉淀成离线产物，这会增加时间与成本。上下文需要被筛选，不够可操作、可泛化或不够新的内容会挤占 token，甚至误导 agent。

**「可关注」** 可关注：把 agent 的长期改进拆成离线任务，用可操作、可泛化、非显而易见三条标准过滤产物，而不是持续堆积上下文。

**标签**: `#product`, `#industry`, `#agent`

---

<a id="item-ai-daily-4"></a>
### [LongBanana 拆解多图参考生成错误](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651082263&amp;idx=3&amp;sn=a37c020b23069b97a9237a15ac8418b4) ⭐️ 5.0/10

据机器之心报道，可灵 AI 联合华南师范大学、滑铁卢大学 TIGER Lab 提出 LongBanana，获 NeurIPS 2026 Evaluations &amp; Datasets Track 录用。该工作构建 90 个专家设计任务、4670 个原子检查项，并提出 LongBanana-Eval 与 LongBanana-Gen，分别用于诊断多参考图生成错误、通过智能体工作流改进生成。固定 Nano Banana 2 后端时，OpenClaw 配合 RPR 工作流的总体平均分为 78.4，任务通过率 47.8%，较获得额外任务结构信息的静态编排基线高 12.2 个百分点。报道同时称，该优势未覆盖所有任务类型，工作流在不同框架上也并非同样有效。

rss · 机器之心 · 12月22日 09:02

**「为什么重要」** 多张参考图中的对象、属性、关系和排除条件分散在不同素材里，单一整体分难以说明要求在哪一步丢失。LongBanana 让指令和检查清单共用同一份实体—关系图，可把错误对应到对象遗漏、错误选择或绑定关系。

**「可关注」** LongBanana 让指令和检查清单共用同一份实体—关系图，使对象遗漏、错误选择和材质绑定错误可分别落到具体检查项，而不是汇总成一个整体质量分。

**标签**: `#model`, `#eval`, `#product`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Google Antigravity 手机版发布](https://www.appinn.com/antigravity-mobile-app/) ⭐️ 6.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图产生偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/antigravity-mobile-app/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br&gt;&lt;br&gt;谷歌发布 Google Antigravity 的 Android、iOS 原生客户端，并在前一天向免费用户开放云端 Agent（Remote Agents），可在 App Store 与 Google Play 获取。手机版支持远程控制电脑端 Antigravity 或 CLI，也可直接在谷歌云端运行任务。此前云端 Agent 仅向付费 Google AI Pro 和 Ultra 用户开放，现在所有个人套餐用户包括免费用户都可用，但免费版仍有额度限制，基础额度每周刷新。

rss · 小众软件 · 12月22日 03:06

**「为什么重要」** 此前云端 Agent 只向 Google AI Pro 和 Ultra 付费用户开放，现在免费用户也可使用；具体免费额度未在素材中给出。

**「可关注」** 可关注：免费用户可用云端 Agent，但免费版有额度限制且基础额度每周刷新；远程控制需将桌面端 Antigravity 更新到 2.11.0+，CLI 更新到 1.1.18+。

**标签**: `#free-tier`, `#cloud-agents`, `#google`, `#mobile-app`

---

<a id="item-ai-deals-2"></a>
### [XLLM 新人领 ￥6 API 额度](https://www.v2ex.com/t/1266774#reply34) ⭐️ 5.0/10

推广帖称，XLLM 在 12 月 22 日 16:00 至 12 月 28 日开放新人体验额度：活动期间注册后，在帖内回复站内用户名或 UID，核对后发放 ￥6 API 额度，每人限领一次，不需充值，也不用加 QQ。12 月 24 日前已注册并使用过 XLLM 的老用户，可在帖内分享一次真实体验，之后把「XLLM 用户名＋体验反馈」提交工单，核实后同样可取 ￥6，每人限领一次，按符合条件的回帖顺序发放。帖主称站内模型全部为自部署，并移除了审查变量，建议用 deepseek、Glm 跑一笔小任务。注册入口带 aff 参数，帖内另有下游合作与 API 接入的招揽。

rss · V2EX Hot · 12月22日 13:39

**「为什么重要」** 门槛低：注册后回帖即可，不用先充值，也不用加外部联系方式。额度只有 ￥6，发放依赖人工核对或工单核实，适合先记一笔、按需试接口，不宜当作稳定供给。

**「可关注」** 可关注：这是第三方小站的自推广帖，注册链接带 aff 参数，额度和账号行为都绑定在对方平台。若要接入，先把数据合规和稳定性当作风险项评估；帖中「无审查、破甲」只是站方自述，未提供第三方验证。

**标签**: `#credits`, `#free-tier`, `#promo`, `#api`, `#limited-free`

---

<a id="item-ai-deals-3"></a>
### [黄龙岛 Token 自由岛：登岛领一年会员](https://www.ifanr.com/1703561?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 5.0/10

阿里公益与千问办公联合浙江嵊泗黄龙岛推出全国首个「Token 自由岛」。每位登岛游客可免费领取一年千问办公会员，离岛后仍可继续使用。长期旅居的创业者可申请额外 AI 权益，参与海岛建设、用 AI 解决当地问题的开发者另有 Token 奖励。领取需本人登岛，材料未给截止时间、额外 Token 数量及申请入口。

rss · 爱范儿 · 12月22日 03:32

**「为什么重要」** 会员有效期一年，且不绑定在岛停留时长，回北京、上海或深圳后仍能用。额外 Token 按参与海岛建设发放，但只对能上岛的人有意义。

**「可关注」** 可关注：免费会员必须本人登岛领取，额外 Token 奖励未写数量和入口；适合本来就有嵊泗行程的人，专程前往需自行核对权益。

**标签**: `#promo`, `#limited-free`, `#free-tier`, `#credits`

---
{% endraw %}
