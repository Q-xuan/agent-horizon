---
layout: default
title: "Horizon Summary: 2026-12-23 (ZH)"
date: 2026-12-23
lang: zh
---

{% raw %}
> 从 233 条内容中筛选出 17 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">3条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [Codex rust-v0.180.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [pydantic-ai v2.84.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [opencode-native p8 发布](#item-harness-arch-3) ⭐️ 6.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [DeepMind 试水 Agent 安全监督](#item-agent-engineer-1) ⭐️ 6.8/10
2. [代码检索基准混入大量隐藏正样本](#item-agent-engineer-2) ⭐️ 6.5/10
3. [Google 发文谈 Gemini 后训练](#item-agent-engineer-3) ⭐️ 6.0/10
4. [自训决策分类器对比 Jev 与 Haiku](#item-agent-engineer-4) ⭐️ 6.0/10
5. [CyberPlayground 漏洞基准](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Datasette OTel 查慢 SQL](#item-agent-engineer-6) ⭐️ 5.5/10
7. [SIMON：编码 Agent 合成人形动作](#item-agent-engineer-7) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [ChatGPT 金融服务版接入 GPT-6.3 Astra](#item-ai-daily-1) ⭐️ 8.8/10
2. [OpenAI 更新 safety cases 方法](#item-ai-daily-2) ⭐️ 7.3/10
3. [GitHub Qubot 引入自动学习回路](#item-ai-daily-3) ⭐️ 7.3/10
4. [LongBanana 拆解多图生成错误](#item-ai-daily-4) ⭐️ 5.5/10

**[AI 羊毛](#sec-ai-deals)**
1. [黄龙岛 Token 自由岛开服，登岛领一年会员](#item-ai-deals-1) ⭐️ 6.0/10
2. [XLLM 新老用户可领 ¥6 API 额度](#item-ai-deals-2) ⭐️ 5.0/10
3. [V2EX 用户晒 Claude 节日双倍额度](#item-ai-deals-3) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [Codex rust-v0.180.0 发布](https://github.com/openai/codex/releases/tag/rust-v0.180.0) ⭐️ 7.8/10

openai/codex 发布 rust-v0.180.0。\`codex exec\` 与 \`codex review\` 新增 \`--effort\` 控制推理档位，本地运行还支持 \`--verbosity\` 与 \`--reasoning-summary\`（\#68370、\#68374、\#68378）。本地 \`codex exec\` 可直接设置 service tier、审批审查器、web search 与 memory 读取（\#68914、\#68935、\#68944、\#68947）。符合条件的 \`workspace-write\` 会话默认改为自动审批审查，同时保留显式指定的审查器与管理策略（\#68884）。Codex 还能跟踪长耗时 MCP 任务直到完成，在 TUI 与 \`codex exec\` 中显示实时进度（\#68372、\#68972）。

github · github-actions\[bot\] · 12月23日 01:47

**「设计要点」** 审批默认值按会话沙箱模式分档：\`workspace-write\` 默认走自动审查，显式审查器选择与管理策略优先于该默认值。长耗时 MCP 调用被当作可轮询任务处理，进度通过 app-server 协议下发给 TUI 与 \`codex exec\` 客户端。

**「改了什么」** 相对 rust-v0.179.0，主要变化有三点：本地 \`exec\`/\`review\` 新增 \`--effort\`、\`--verbosity\`、\`--reasoning-summary\`，并把 service tier、审批审查器、web search、memory 读取暴露为命令级控制；\`workspace-write\` 会话的默认审批行为切为自动审查；MCP 返回任务类型后可持续跟踪并显示进度。修复侧：\`/export\` 在历史仅部分加载时静默漏消息（\#68976），回合开始前的自动压缩现在把待发送的提示文本计入，降低上下文溢出（\#68618），Linux 沙箱修好符号链接与 bind mount 上的权限执行、并避免并发运行删除仍在用的挂载点（\#68890、\#68907）。

**标签**: `#runtime`, `#tools`, `#mcp`, `#permissions`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [pydantic-ai v2.84.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.84.0) ⭐️ 7.8/10

pydantic-ai v2.84.0 发布，变更集中在 harness 的工具、压缩和提示权级三块。新增 \`ToolAvailabilityDeltaPart.tools\_removed\` 记录离开运行的工具，同步给每个模型，拒绝对这些工具的调用，并在压缩后保留未加载能力的撤回状态。新增 \`compaction\_survival=CompactionSurvival\(keep\_latest\_by=...\)\` 让能力部件的最新一条跨压缩保留，状态默认记录在用户提示之前，可用 \`placement=&\#x27;append&\#x27;\` 改到之后。\`sanitize\_messages\(max\_authority=...\)\` 会把权级超过阈值的已存 \`SystemPromptPart\` 降为受框定的数据。发布说明摘录在中途截断，其余条目未能核实。

github · dsfaccini · 12月22日 23:46

**「设计要点」** 工具撤回以增量部件传播并跨压缩持久化；压缩存活策略和状态放置位置都做成能力部件级参数；提示权级在消息层用 \`max\_authority\` 统一降级，把高权级文本转为数据。

**标签**: `#tools`, `#memory`, `#runtime`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [opencode-native p8 发布](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.8) ⭐️ 6.8/10

anomalyco/opencode 发布 opencode-native cli-rs-v0.1.0-preview.8，这是用 Rust 重写的 OpenCode 终端客户端预览版，复用同一 opencode 服务端并随包附带 2.6.7。此版在 Subagents/Active 视图里直接显示运行中的 Code Mode 脚本和 subagent worker，并加入嵌套子代理、代码查看与停止确认。仅验证 Linux x64；macOS、Windows 与 Linux arm64 构建未测试，也没有 musl 构建。

github · github-actions\[bot\] · 12月22日 13:31

**「设计要点」** 客户端是 Rust 重写的 TUI，复用同一 OpenCode 服务端、会话和设置；安装包同时带 \`opencode\` 服务端，只应链接 \`opencode-native\`。子代理与 Code Mode 脚本以会话为归属显示在 Subagents/Active 视图，\`ctrl+d\` 停止带活跃子代理的脚本前会确认。

**「改了什么」** 相对 0.1.0-preview.7，Subagents 弹窗内联显示运行中的 Code Mode 脚本，\`agent\(\)\` 子项可折叠，\`Enter\` 打开完整 \`execute\` 代码视图，\`ctrl+d\` 在停止带活跃子代理的脚本前确认；Active 保留空闲 \`agent.start\(\)\` worker，depth ≥ 2 的 subagent 可被可靠发现。held \`subagent\_join\` 任务保持活跃到 \`experimental.job.updated\` 结算，弃用 \`model.dialog.usage\` 键位，并同步 LiteLLM 命名网关的标志与类型；内置服务端从 2.6.6 升到 2.6.7。

**标签**: `#subagents`, `#tools`, `#runtime`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [DeepMind 试水 Agent 安全监督](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) ⭐️ 6.8/10

Google DeepMind 在官方博客发布一篇关于 AI agent 内置安全监督代理的文章，称对其做了早期评估，定位是实时监控 AI agent 的运行。目前给出的材料只有标题和一句描述（&quot;An early assessment of Google DeepMind&\#x27;s built-in security oversight agent.&quot;），没有架构细节、代码、基准数据或发布信息。该代理是否已对外可用、支持哪些 agent 框架、能否执行拦截，材料均未说明，只能确认这是一次早期阶段的公开。

rss · Google DeepMind · 12月22日 14:02

**「为什么重要」** 运行时安全监督属于权限控制和可观测性两层，是 harness 侧绕不开的问题；由模型厂商在 agent 内部直接内置这一层，可能改变现有外部护栏的分工。不过本次材料不足以判断它究竟做了什么，影响仍待原文补充。

**「可关注」** 可关注：材料只交代了「实时监控」这一定位，未提拦截动作与误报数据；评估这套监督代理时，先看它是否触发动作，再看触发后的可观测记录。

**标签**: `#permissions`, `#observability`, `#harness`, `#coding-agent`

---

<a id="item-agent-engineer-2"></a>
### [代码检索基准混入大量隐藏正样本](https://huggingface.co/papers/2612.33656) ⭐️ 6.5/10

一项针对代码检索基准的审计覆盖 6 个基准、11,861 对采样查询-代码对，发现被 GPT-5.4 判为相关的候选中有 58.9%–92.6% 不在原始正例标签里。论文称，基准把合法的替代实现当作负例，导致跨模型比较不稳定，并压低测得性能。作者提出统一协议：用同一个 LLM 裁判和固定 prompt，对每个模型检索出的前 10 个候选重新标注。摘要到训练阶段部分被截断，训练时贡献仍不清楚；该论文在 Hugging Face Daily Papers 获 76 个赞。

rss · Hugging Face Daily Papers · 12月23日 03:27

**「为什么重要」** 代码检索评测常被用来比较 embedding 和代码模型；若负例里混入合法实现，模型排名和绝对分数都可能失真。论文给出了误标比例和可复用的重标注流程，但摘要未说明重标注后排名如何变化。

**「可关注」** 可关注：使用或复现代码检索评测时，先抽查负例中是否混有合法替代实现；跨模型比较应固定同一个 LLM 裁判与 prompt，并保留原始标签作对照。

**标签**: `#eval`, `#coding-agent`, `#llm-as-judge`

---

<a id="item-agent-engineer-3"></a>
### [Google 发文谈 Gemini 后训练](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/) ⭐️ 6.0/10

Hacker News 上一则投稿链接到 Google DeepMind 的一篇问答，受访者是 Melvin Johnson，主题是 Gemini 的后训练流程，投稿标题把这次发布描述为「Google 让 Gemini 重回前沿」。材料里没有给出可复现的基准、代码、架构细节或变更说明，内容停留在访谈层面；评论区以质疑和猜测为主，没有共同的验证结论。

hackernews · xnx · 12月22日 19:47 · [社区讨论](https://news.ycombinator.com/item?id=51012173)

**「为什么重要」** 对跟踪 Gemini 的人，这篇问答提供了一手口径；对做 coding agent 的工程师，它目前只提供叙述，没有可复测的能力变化，因此「回到前沿」仍只是投稿标题和评论区的说法，没有被材料证实。

**「可关注」** 可关注：把「前沿」当成可验证结论的做法在这里缺位。官方受访者讲后训练，评论区讲体验和价格分层，两套证据都没落到可复现的评测上；如果要用这类材料判断模型能力，仍需对照自己的评测。

**「评论」** 多数评论持怀疑态度：有人称 Google 公开的模型只到「中端前沿」，内部另有更强的版本；也有人认为其定价按模型分层（提到 £20/m 的 Neon、£80/m 的 Carbon），与 OpenAI、Anthropic 的单一高级档不同。另有一类说法互相冲突：一位评论者引用第三方基准称 Neon 在业务工作流上胜过 Opus 5.6，却在其他基准上落后；还有评论者称用 Pangram 检测得出受访者措辞「100% 为 AI 生成」，这一判断无法核实。

**标签**: `#gemini`, `#post-training`, `#frontier-models`, `#model-evaluation`, `#community-discussion`

---

<a id="item-agent-engineer-4"></a>
### [自训决策分类器对比 Jev 与 Haiku](https://www.gradiated.com/library/train-your-own-decision-model/) ⭐️ 6.0/10

一篇从业者博客与 HN 讨论认为，所谓 decision model 本质是分类器，常用于 LLM 应用的路由或门控。作者称自己在生产中使用 Jev 效果不佳，随后对比了 Jev、Haiku、Luna Decision、本地 Gemma/D3/Qwen，以及 fine-tuned BERT 和 TF-IDF+LR；结论是标注数据充足且干净时 fine-tune 最好，否则现成模型可能更合适。材料未给出可复核的数据规模与 benchmark 细节。

hackernews · joshsny · 12月22日 16:53 · [社区讨论](https://news.ycombinator.com/item?id=51009503)

**「为什么重要」** 对需要做路由或门控的团队，选现成 decision model 还是自训分类器，会直接影响标注数据投入和上线方式。评论还指出，自训时常忽略概率校准，而低置信度样本需要被单独处理。

**「可关注」** 可关注：自训分类器的收益取决于标注数据量与噪声；若要把低置信样本转人工，需额外做概率校准，如 temperature scaling。

**「评论」** 多名评论者认为现成模型已能覆盖不少场景，自训只在标注数据充足且干净时占优；作者也称 Jev 在其生产环境中效果不理想。补充意见集中在概率校准：有评论者称交叉熵训练不会自然得到好校准，可加一个温度缩放参数；另有从业者称 Gemma 4 31B 配轻量 LoRA 和校准后的 option-token 读出已接近头部表现。

**标签**: `#orchestration`, `#eval`, `#harness`

---

<a id="item-agent-engineer-5"></a>
### [CyberPlayground 漏洞基准](https://huggingface.co/papers/2612.18102) ⭐️ 6.0/10

HF Daily Papers 收录预印本 CyberPlayground，作者称这是面向仓库级 agentic 漏洞发现的可控基准，包含 178 个审计任务、501 个合成漏洞，覆盖 90 个真实开源项目。其出发点有二：已知 CVE 评测存在预训练污染风险，现有合成语料又缺真实感；同时，结果导向的评分只能看模型找到多少漏洞，难以解释为何漏报。当前仅见摘要，未给出代码、数据集发布、基线结果或污染验证细节，因此“可控”“真实”等说法仍待核实。

rss · Hugging Face Daily Papers · 12月23日 03:27

**「为什么重要」** 它把评测重点放在漏报归因，而不仅是发现数量，对安全审计 agent 的评测设计有参考价值。影响面目前限于这一细分领域，且缺少基线结果与污染验证，尚不能判断实际区分度。

**「可关注」** 可关注：该基准把 178 个审计任务、501 个合成漏洞和 90 个开源项目摆在一起，尝试从“找到多少”推进到“为何漏报”。

**标签**: `#eval`, `#coding-agent`, `#benchmark`, `#security`

---

<a id="item-agent-engineer-6"></a>
### [Datasette OTel 查慢 SQL](https://simonwillison.net/2026/Dec/22/opentelemetry-traces/) ⭐️ 5.5/10

Alex Garcia 今年早些时候为 Datasette 加入 OpenTelemetry 支持。12 月 22 日的 Datasette Advent Day 22 视频中，他用 trace 定位一条慢 SQL；查询跑在 700 万条航班记录的仪表盘上，修复方式是加索引。Simon Willison 的帖子列出演示用的三个插件：datasette-otel-viewer 本地调试 trace，datasette-otel-otlp-exporter 发往 OTLP 端点，datasette-otel-file-exporter 导出 JSON 或 Parquet，支持本地或 S3。

rss · Simon Willison · 12月22日 23:58

**「为什么重要」** Datasette 的 OTel 接入把慢查询 trace 和索引修复串成可复现的演示。三个插件分别覆盖本地查看、OTLP 发送、文件导出，可按现有后端选择 trace 的去向。

**「可关注」** 可关注：数据库访问层接入 OTel trace 后，慢查询能落到具体 SQL；Datasette 的插件已覆盖本地调试、OTLP 导出和文件导出三条路径。

**标签**: `#observability`, `#coding-agent`, `#tooling`, `#datasette`, `#opentelemetry`

---

<a id="item-agent-engineer-7"></a>
### [SIMON：编码 Agent 合成人形动作](https://huggingface.co/papers/2612.35514) ⭐️ 5.5/10

Hugging Face 日报收录论文《Do as SIMON Says》，提出 SIMON：让编码 Agent 编写 50 Hz 全身动作程序，经物理验证器 HERO-S（带里程计的全局跟踪器）执行后诊断失败，再把验证过的反思、工具与技能蒸馏进可迁移上下文，全程不更新权重。作者给出三条前提：高自由度全身动作可由可编辑代码生成；对比运动学参考与实际执行能暴露运动学与动力学的失配；纯语言的递归自改进足以沉淀经验。设定是从零开始，只给语言规格，不给动作先验。目前只有摘要，没有仓库链接与量化结果，HF 日报 11 个赞。

rss · Hugging Face Daily Papers · 12月23日 00:00

**「为什么重要」** 验证器驱动的失败诊断加文本技能沉淀，属于 agent 自改进的少见具体实现。但论文属机器人窄域，摘要未给量化结果，对通用 agent 或 harness 工具链的影响尚未证实。

**「可关注」** 可关注：用可执行的物理检查做裁判，替代模型自评；技能以文本写回上下文，避开权重更新这条重路径。

**标签**: `#coding-agent`, `#eval`, `#memory`, `#orchestration`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [ChatGPT 金融服务版接入 GPT-6.3 Astra](https://openai.com/index/chatgpt-financial-services-updates) ⭐️ 8.8/10

OpenAI 官方博客发布 ChatGPT for Financial Services 的更新，并把新模型命名为 GPT-6.3 Astra。博客列出四项变化：财务推理更强、财务搜索改进、新增公司筛选工具、财务数据覆盖扩大。原文只有一段宣传式描述，没有基准分数、上线时间和定价，也没有说明 GPT-6.3 Astra 是否会面向更广的产品线或 API 发布。

rss · OpenAI Blog · 12月22日 19:00

**「为什么重要」** 金融是模型落地的核心专业场景，GPT-6.3 Astra 这个模型名首次出现在产品更新说明里，可以作为观察后续模型发布节奏的参照。

**「可关注」** 可关注：财务搜索和公司筛选被做成产品内工具，而不是靠对话提示，这对做检索增强和多步工具调用的 harness 有参考价值；GPT-6.3 Astra 是否开放 API，目前没有材料可证。

**标签**: `#model`, `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-2"></a>
### [OpenAI 更新 safety cases 方法](https://openai.com/index/openai-safety-cases-update) ⭐️ 7.3/10

OpenAI 在官方博客发文，介绍其 safety cases 方法：用 safety cases 决定何时启动或暂停一次训练运行；团队从 alignment、containment 与监控三方面展开评估。该文为方法概述，未给出新的具体机制、时间点，也未说明与旧做法的差异。

rss · OpenAI Blog · 12月22日 12:00

**「为什么重要」** 把训练启动与暂停的判据写进 safety case，等于给训练设置一个可审查的前置门槛。

**「可关注」** 可关注：文中把启动或暂停训练的决策拆成 alignment、containment、监控三项评估，可作为自建训练 gate 时的对照清单。

**标签**: `#policy`, `#lab`, `#eval`

---

<a id="item-ai-daily-3"></a>
### [GitHub Qubot 引入自动学习回路](https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream/) ⭐️ 7.3/10

GitHub 在第二篇 Qubot 博客中披露，这套 Copilot 驱动的内部数据分析 agent 新增两条在请求之间运行的自动学习回路：每晚从历史查询构建可按意图检索的查询库，每周审阅会话日志并通过 PR 提交修复建议。每条产出须满足可执行、可泛化、非显而易见三条原则。离线评测显示，启用查询库后困难问题准确率提升约 20 个百分点，响应时间没有明显增加。每周回路的效果在摘录中未给出；这是内部工具复盘，不是模型或平台发布。

rss · GitHub Blog · 12月22日 16:00

**「为什么重要」** GitHub 将其称为迈向自改进 agent 的第一步。把长历史检索放到请求之外，再用三条原则把经验压成少量上下文，为 coding agent 的记忆与纠错设计提供了可参考的工程样本。

**「可关注」** 可关注：查询库按意图描述检索，而非按 SQL 文本；描述按引擎、指纹、提示词版本和模型存储复用，避免每晚重复消耗 token。

**标签**: `#product`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [LongBanana 拆解多图生成错误](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651082263&amp;idx=3&amp;sn=a37c020b23069b97a9237a15ac8418b4) ⭐️ 5.5/10

可灵 AI 联合华南师范大学、滑铁卢大学 TIGER Lab 提出 LongBanana，获 NeurIPS 2026 Evaluations &amp; Datasets Track 录用。该工作构建 90 个专家设计任务与 4670 个原子检查项，包含 LongBanana-Eval 和 LongBanana-Gen，分别用于诊断错误与改进生成。固定 Nano Banana 2 图像后端后，OpenClaw 配合 RPR 工作流的总体平均分为 78.4，任务通过率 47.8%，较获得额外任务结构信息的静态编排基线高 12.2 个百分点。优势未覆盖所有任务类型，工作流也并非在不同框架上都同样有效。

rss · 机器之心 · 12月22日 09:02

**「为什么重要」** 多参考图生成中，对象遗漏、错误选择和属性漂移很难靠一个整体质量分定位。LongBanana 将创作要求拆成可核验的原子检查项，让错误能落到具体实体、属性或关系约束上。

**「可关注」** 可关注：让合成指令、参考图与原子检查项共享同一份实体—关系图，使「应该生成什么」与「应该检查什么」对应；但文中结果依赖固定 Nano Banana 2 后端，且工作流并非跨框架通用。

**标签**: `#model`, `#eval`, `#product`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [黄龙岛 Token 自由岛开服，登岛领一年会员](https://www.ifanr.com/1703561?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 6.0/10

阿里公益、千问办公联合浙江舟山嵊泗县黄龙岛推出「Token 自由岛」。每位登岛游客可免费领取一年千问办公会员，离岛后仍可继续使用；长期旅居的创业者可申请额外 AI 权益，参与海岛建设还能获得额外 Token 奖励。领取须实际登岛，材料未给出领取入口、截止时间、具体额度与价格。

rss · 爱范儿 · 12月22日 03:32

**「为什么重要」** 对已计划前往黄龙岛的人，这是一项离岛后仍可继续使用的一年会员；不实际登岛则无法领取。

**「可关注」** 可关注：一年会员离岛后仍可用，但领取须实际登岛；材料未说明领取入口、截止时间和是否需绑定账号，非登岛者不适用。

**标签**: `#free-tier`, `#promo`, `#limited-free`, `#credits`

---

<a id="item-ai-deals-2"></a>
### [XLLM 新老用户可领 ¥6 API 额度](https://www.v2ex.com/t/1266774#reply41) ⭐️ 5.0/10

XLLM 在 V2EX 发布推广帖：12 月 22 日 16:00 至 28 日，新用户注册后回帖报站内用户名或 uid，经核对可领 ¥6 API 体验额度，每人限一次，无需充值或加 QQ。12 月 24 日前已注册并使用过 XLLM 的老用户，回帖分享真实体验并把「用户名＋反馈」提交工单，也可领 ¥6。帖子称可用其自部署的 deepseek、Glm 模型跑小任务，并宣传已移除审查与拒绝变量。

rss · V2EX Hot · 12月22日 13:39

**「为什么重要」** 额度仅 ¥6，但无需充值或加 QQ，可用于低成本试跑；领取需回帖并等待人工核对，注册链接带 aff 参数。

**「可关注」** 可关注：¥6 只适合小额试跑，领取要回帖并人工核对；「无审查、破甲」和单用户 200 并发均为发帖方说法，材料未提供独立验证。

**标签**: `#credits`, `#promo`, `#api`, `#limited-free`

---

<a id="item-ai-deals-3"></a>
### [V2EX 用户晒 Claude 节日双倍额度](https://www.v2ex.com/t/1266583#reply27) ⭐️ 5.0/10

V2EX 用户 tinywind 发帖称收到 Claude 节日双倍额度，并附了三张截图。正文没有给出额度数字、适用订阅档位、活动起止时间或官方公告，也没有领取链接。作者询问其他用户是否收到，以及各自拿到什么档位。

rss · V2EX Hot · 12月22日 03:44

**「可关注」** 可关注：目前只有用户晒图，活动是否覆盖所有订阅档位、现在是否仍可领取，均未确认。

**标签**: `#promo`, `#limited-free`, `#credits`

---
{% endraw %}
