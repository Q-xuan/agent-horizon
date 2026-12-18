---
layout: default
title: "Horizon Summary: 2026-12-18 (EN)"
date: 2026-12-18
lang: en
---

{% raw %}
> From 194 items, 15 important content pieces were selected

---

**Agent Harness Architecture**
1. [MCP TypeScript SDK v2.6.0 发布](#item-harness-arch-1) ⭐️ 8.3/10
2. [adk-python v1.40.0 安全加固发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [OpenCode v2.6.0 drops Electron](#item-harness-arch-3) ⭐️ 7.3/10
4. [openai/plugins 登上 GitHub trending](#item-harness-arch-4) ⭐️ 6.0/10

**AI Agent Engineer**
1. [Nemotron 3.5 Decision 做 Agent 交接路由](#item-agent-engineer-1) ⭐️ 8.8/10
2. [Molmo 3 pointing and segmentation heads ported to vLLM](#item-agent-engineer-2) ⭐️ 7.8/10
3. [OpenCode v2.6.0 moves desktop client to Rust/Rune](#item-agent-engineer-3) ⭐️ 7.0/10
4. [Reading traces exposes flaws in public AI benchmarks](#item-agent-engineer-4) ⭐️ 7.0/10
5. [Mistral 5 Nano and Flash 发布](#item-agent-engineer-5) ⭐️ 6.5/10
6. [Granite Switch 4.1.2 重训 Decision 适配器并打包 MCP 服务](#item-agent-engineer-6) ⭐️ 6.3/10
7. [LangChain on verifying agent outcomes](#item-agent-engineer-7) ⭐️ 6.0/10

**AI Daily**
1. [OpenAI publishes global post-election report](#item-ai-daily-1) ⭐️ 6.3/10
2. [Copilot Fusion 如何选模型：GitHub 答疑](#item-ai-daily-2) ⭐️ 6.3/10
3. [ACE Music v1 Flash 开源](#item-ai-daily-3) ⭐️ 5.0/10

**AI Deals**
1. [ChatGPT Plus half-price for US PayPal users](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [MCP TypeScript SDK v2.6.0 发布](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.6.0) ⭐️ 8.3/10

The MCP TypeScript SDK released v2.6.0 with three experimental additions: server Events under SEP-3415, subscribed via polling, push, or webhook \(\#3209\); tools that return a task the client polls \(\#2782\); and a Skills extension served with \`extensions: \[skills\]\` \(\#3066\). The release also deprecates \`attach\(\)\`. Server, client, and Node changelogs list fixes and behavior changes.

github · felixweinberger · Dec 17, 19:00

**「设计要点」** The changes extend the protocol surface at three points: event delivery supports polling, push, and webhook transports; long-running tools use a task handle that clients poll; Skills load through an extension rather than the deprecated \`attach\(\)\` path.

**「改了什么」** Compared with the prior release, v2.6.0 adds experimental Events, polled task support for tools, and a Skills extension, while deprecating \`attach\(\)\`.

**Tags**: `#mcp`, `#tools`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [adk-python v1.40.0 安全加固发布](https://github.com/google/adk-python/releases/tag/v1.40.0) ⭐️ 7.8/10

google/adk-python v1.40.0 是一次安全加固发布，对比基线为 v1.39.1（\#8745）。加固范围覆盖多个入口：YAML agent 配置中屏蔽 \`yaml\`/\`ruamel\` 反序列化入口点、内部 ADK 开关、核心依赖执行 gadget 与私有内置工具名；CLI 校验 \`app\_name\`，以及 Dockerfile ENV 和字面量中的换行，并以 exec 形式渲染 \`RUN\`/\`CMD\`；依赖锁定 \`authlib&gt;=1.9.1,&lt;2\`，并将 \`opentelemetry-api\`/\`opentelemetry-sdk\` 上限提到 \`&lt;=1.45.2\`，同时适配 OpenTelemetry 1.45 的 \`telemetry/setup.py\` 与 \`CloudLoggingExporter\`；旧版 v0 \`events.actions\` 的 unpickling 被限制在 ADK、Pydantic 和标准库数据类型的显式白名单内。工具层新增 SSRF 防护：对 \`RestApiTool\`、\`OpenAPIToolset\`、\`APIHubToolset\`、\`ApplicationIntegrationToolset\`、\`load\_web\_page\`、\`ComputerUseToolset\` 做主机/IP 校验、IP 固定、重定向拦截，私网访问改为 \`allow\_private\_network\_access\` 显式开启；LiteLLM 代理的文件上传被限制在已配置的代理端点内，端点未知时按 fail-closed 处理。此外还加入 BigQuery 注入防护：\`detect\_anomalies\` 校验 \`target\_data\` 子查询，\`WriteMode.PROTECTED\` 被限定在会话匿名数据集内；Spanner 在 \`CREATE DATABASE\` 前按语法校验 \`database\_id\`，\`ExecuteBashTool\` 改为按完整 shell token 匹配白名单。功能侧新增把 ADK 会话 ID 以 \`x-litellm-session-id\` 转发到 LiteLLM Proxy，同时尊重调用方的关联头与 body 字段；并移除 \`UrlContextTool\`、\`BuiltInCodeExecutor\`、\`VertexAiRagRetrieval\`、\`output\_schema\_utils\` 与内置搜索/grounding 工具中过时的 Gemini 1.x/2+ 模型 ID 判断。

github · gao-yuhan · Dec 18, 01:52

**「设计要点」** 整版以 fail-closed 为默认语义：反序列化与 unpickling 改为显式白名单，代理端点未知即拒绝上传，BigQuery 保护模式被钉在会话匿名数据集。SSRF 防护不只阻塞请求，还做 IP 固定与重定向拦截，并把私网访问做成可选开关。

**「改了什么」** 相对 v1.39.1，工具层新增 SSRF 防护与私网访问 opt-in，BigQuery/Spanner/\`ExecuteBashTool\` 增加输入校验与 token 级白名单匹配；会话存储把旧版 v0 \`events.actions\` 反序列化收紧到白名单；LiteLLM 文件上传按代理端点收敛。模型适配侧，Gemini 3+ 在 Gemini Developer API 上默认开启服务端内置工具与函数工具组合（\`include\_server\_side\_tool\_invocations=True\`），eval 对 Gemini 4+ 及未编号当前模型发送 \`ThinkingLevel.HIGH\`/\`THINKINGLEVEL.MEDIUM\` 而非默认 \`thinking\_budget=10240\`，未编号当前模型名（如 \`gemini-flash-latest\`）按当前模型处理；外层显式 context-cache 创建在被模型拒绝时不再重试；\`DatabaseSessionService\` 对 \`StaticPool\` 关闭 \`pool\_reset\_on\_return\`，避免内存 SQLite 并发回滚。

**Tags**: `#permissions`, `#sandbox`, `#tools`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [OpenCode v2.6.0 drops Electron](https://github.com/anomalyco/opencode/releases/tag/v2.6.0) ⭐️ 7.3/10

OpenCode v2.6.0 replaces its Electron desktop and web shell with a native Rust/Rune build and introduces experimental zero-build JavaScript GUI plugins. The plugin contract uses a plugin.toml manifest, explicit permission approval, and --plugin-hot live reload. The release also raises default subagent nesting from 1 to 2 and aligns auto-compaction with provider windows: Claude 1M models near 367k tokens, direct OpenAI API models at 500k. MCP servers now expose their own skills as \`&lt;server&gt;:&lt;skill&gt;\` without a flag.

github · github-actions\[bot\] · Dec 17, 08:44

**「Design notes」** Desktop and the embedded Web UI now run on Rune rather than Electron/SolidJS. Built-in browser, terminal, and review plugins share the new Psychoscript GUI plugin contract, and installed plugins require permission approval before running.

**「What changed」** Relative to the prior Electron desktop, the v2.6.0 shell is native Rune, the beta channel is retired, and existing GUI plugins must update imports to \`@opencode/plugin/gui-experimental/\*\`. Subagent nesting defaults to 2, auto-compaction caps long sessions earlier, and MCP server skills ship enabled by default.

**Tags**: `#tools`, `#permissions`, `#runtime`

---

<a id="item-harness-arch-4"></a>
### [openai/plugins 登上 GitHub trending](https://github.com/openai/plugins) ⭐️ 6.0/10

openai/plugins is a curated collection of Codex plugin examples from OpenAI. Each plugin lives under plugins/ with a required .codex-plugin/plugin.json manifest and optional companion surfaces: skills/, .app.json, .mcp.json, plugin-level agents/, commands/, hooks.json, assets/. The default marketplace sits at .agents/plugins/marketplace.json and points at the standard plugins/ directory; API key login users get a separate marketplace. The trending entry is a truncated README excerpt with no version, release notes, or implementation detail.

rss · GitHub Trending Daily · Dec 18, 01:54

**「Design note」** The extension model is manifest-first: one plugin.json declares a plugin, and the other surfaces are optional add-ons co-located in the plugin directory. MCP servers, skills, subagents, slash commands, and hooks attach at the plugin level, and a marketplace.json file indexes which plugins are discoverable.

**Tags**: `#tools`, `#mcp`, `#subagents`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Nemotron 3.5 Decision 做 Agent 交接路由](https://huggingface.co/blog/nvidia/nemotron-decide-handoff) ⭐️ 8.8/10

NVIDIA 与 Hugging Face 发布博客，介绍如何微调 Nemotron 3.5 Decision，让它在 Switchyard 中判断编码 agent 何时可以把执行交给更省钱的模型。方法是用更强的模型当 teacher，回看 1,727 条轨迹（覆盖 1,338 个 SWE-rebench 任务），标出每个 tool turn 的最早可交接点，得到 52,260 条 READY 与 NOT\_READY 各占一半的训练样本；在 13,367 条验证决策上，准确率从 76.00% 升到 86.95%，macro F1 从 0.748 升到 0.859。Terminal-Bench 2.1 上 READY 阈值 0.5，两轮平均解出 70/89 题，强模型单独跑为 69 题，作者按持平处理，actor API 花费每轮降 44.2%（$51.58 到 $28.79）；DeepSWE 1.1 上阈值 0.9 时解出 66.08%（强模型单独跑为 69.03%），花费降 39.0%，此时高效模型处理 72.9% 的请求，只占 15.4% 的花费。博客说明，READY 分数是按自家负载调的阈值，不是校准过的正确率；LoRA adapter 训练用的是内部版基础权重，与公开版本不同，两次基准测试也只有少量轮次。

rss · Hugging Face Blog · Dec 17, 22:51

**「为什么重要」** 这是厂商一方给出的可复现细节：用 larger model 离线标注每条轨迹的交接点，再用 LoRA（rank 16、alpha 32、lr 1e-5、batch 32）训练一个逐轮打分器，做法足够透明，也便于别人复用。发生在评测里的变化是花费下降、解题率基本持平或略低；能否迁移到其他模型对和 harness 尚未验证。

**「可关注」** 可关注：READY 分数是待调阈值而非校准概率——在 DeepSWE 1.1 上把它从 0.5 提到 0.9，中位交接点从第 12 个 tool turn 推到第 20 个，同时改变花费和解题率的取舍；另外交接是单向的，一旦交出，高效模型就接手全部剩余请求并持有完整对话历史。

**Tags**: `#orchestration`, `#eval`, `#coding-agent`, `#model-routing`

---

<a id="item-agent-engineer-2"></a>
### [Molmo 3 pointing and segmentation heads ported to vLLM](https://huggingface.co/blog/allenai/molmo3-vllm) ⭐️ 7.8/10

An AllenAI author describes porting Molmo 3, the VLM update to Molmo 2 that adds 3D and grounding tasks, into vLLM. Molmo 3 grounds by emitting &lt;\|PATCH\|&gt;, &lt;\|SUBPATCH\|&gt;, &lt;\|LOCATION\|&gt; and &lt;\|MASK\|&gt; tokens that activate attention heads scoring image keys built at 28x28, 14x14 and 3.5x3.5 pixel granularity. Because vLLM&\#x27;s pre\_process, embed\_multimodal, embed\_input\_ids, forward, compute\_logits and post\_process stages carry no slots for that grounding state, the port relies on workarounds such as unused tokenizer tokens like &lt;\|PATCH\_591\|&gt; that piggyback location IDs through the token sequence, and on threading the patch-to-pixel location mapping and previous-step state through the pipeline. The write-up is truncated and gives no throughput or latency numbers for the ported model.

rss · Hugging Face Blog · Dec 17, 19:24

**「Why it matters」** The post is a concrete record of an inference framework without extension points for non-text output heads: adding pointing and segmentation meant routing metadata and per-step state across six vLLM stages, not just adding parameters. The author frames this as a case of code infrastructure pushing back on model design, and points to a tech report and a vLLM plugin for the details. No measured serving impact is given.

**「Watch」** Watch for the released plugin as a reference case: how much side-channel plumbing a grounding head needs inside a serving stack, and whether that scaffolding cost feeds back into how the next model is designed.

**Tags**: `#vllm`, `#multimodal`, `#inference`, `#tooling`, `#grounding`

---

<a id="item-agent-engineer-3"></a>
### [OpenCode v2.6.0 moves desktop client to Rust/Rune](https://opencode.ai/changelog/v2.6.0) ⭐️ 7.0/10

OpenCode v2.6.0 changelog, linked from Hacker News on 17 December 2026, announces that the desktop and web client now run on a native Rust/Rune stack instead of Electron. The changelog itself was not retrievable in this pass, so the scope of the change rests on the title and the linked announcement. HN commenter seizethecheese could not locate evidence for a reported 100x speedup, and posted the largest figures they found from two linked change requests \(Electron PR 50327, opencode-rune PR 905\): on Windows warm startup, first paint/frame drops from 556 ms to 38.1 ms \(14.6x\) and editable/input ready from 597 ms to 40.0 ms \(14.9x\). Those numbers come from comments and linked pull requests, not from an independently verified benchmark.

hackernews · wondersky · Dec 17, 15:01 · [Discussion](https://news.ycombinator.com/item?id=50936753)

**「为什么重要」** For anyone building a coding-agent client, the cost of shipping a full browser engine shows up directly in cold-start latency and resident memory. If the reported figures hold, a desktop harness can reach an interactive prompt in tens of milliseconds rather than hundreds, though the verification level here is a commenter&\#x27;s reading of two pull requests.

**「可关注」** Watch the trade the Rust rewrite makes: commenter iagooar reports hitting disk-space and slow-completion limits with Rust builds and a partial move to Go, so startup wins on the client side may be paid for on the build side.

**「评论」** Commenters broadly agree that the desktop tooling around coding agents did not need Electron, with slashtom framing the change as part of a renewed focus on memory use as RAM prices rise. Skepticism centered on the sizing of the gain: seizethecheese found roughly 14.6–14.9x on two startup metrics rather than 100x, while jarjoura noted only that the menus had shifted.

**Tags**: `#coding-agent`, `#harness`, `#performance`, `#architecture`

---

<a id="item-agent-engineer-4"></a>
### [Reading traces exposes flaws in public AI benchmarks](https://hamel.dev/blog/posts/benchmarks/) ⭐️ 7.0/10

A Hamel.dev post \(2026-12-17, Antaripa Saha\) collects first-hand audits of widely cited public AI benchmarks, arguing that grader bugs, impossible tasks, harness and environment defects, and answer-key errors are common enough that scores should not drive model selection or budget allocation. The cited cases are specific: Eugene Yan \(MTS at Anthropic\) reports that adding unstated requirements to Terminal-Bench 4 moved the same model from 63% to 89%, and 23 repeated LiveMCPBench runs with the same agent and judge spanned 58% to 77%; Florian Brand found AutomationBench and OfficeQA Pro v2 forced prose tool descriptions instead of a JSON schema and had graders rejecting correct answers, and both benchmark versions saturated once fixed; Sankalp Shubham showed removing images from SWE-bench Multimodal v2 barely changed scores; Vik Paruchuri documented OCR graders failing correct answers and scoring format rather than content. The authors built trace viewers for DeepSWE, NVIDIA Open-SWE-Traces, OSWorld, RTEB and GDPx, selected partly because those benchmarks would cooperate with an audit, and they say finding material issues took minutes to an hour per benchmark. The excerpt is truncated: the DeepSWE example, where the first Go task&\#x27;s prompt contradicts the benchmark&\#x27;s stated “short, behavior-focused” prompt design, breaks off mid-sentence, and no remediation data is given.

rss · Hamel Husain · Dec 17, 08:00

**「Why It Matters」** Engineers and executives the authors spoke with pick models primarily on composite index scores, and the post names the Artificial Analysis Index — 9 benchmarks with arbitrary weights — as the chart behind many “winner” claims. The concrete risk it documents is variance: 23 identical runs of one agent and judge on LiveMCPBench spread 19 points, so leaderboard gaps smaller than that carry no signal.

**「What to Watch」** Worth watching: the post&\#x27;s cheap check is reading a handful of published traces rather than re-running a benchmark — prioritize failures near saturation \(&gt;75% pass rate\), tasks with high variance across repeats, outliers in turns or tool calls, and grader rules absent from the prompt.

**Tags**: `#eval`, `#benchmarks`, `#model-evaluation`, `#data-quality`

---

<a id="item-agent-engineer-5"></a>
### [Mistral 5 Nano and Flash 发布](https://mistral.ai/news/mistral-5/) ⭐️ 6.5/10

Mistral published Mistral 5 Nano and Flash on 2026-12-17. The thread contains no technical report or evaluation card. Commenters rate Flash at 41/43 on a data analytics exam, ahead of Haiku 5.5 \(B\), DeepSeek V4.1 Flash \(A-\), and Muse Ember 1.1 \(B+\). One commenter reports Nano at 64 on the Artificial Analysis cyber index, matching Kimi K3.1, and says it runs locally at 5–6 bit quantization with large context on a DGX Spark or Strix Halo. Another commenter calls the release a clear gain in parameter efficiency but says Mistral is still well short of the pareto frontier: gpt-6.2-sol uses roughly 65% fewer output tokens on the same benchmark suites and, despite a 16.7x higher output-token price, costs only 22% more per benchmark at maximum reasoning effort.

hackernews · terramex · Dec 17, 18:33 · [Discussion](https://news.ycombinator.com/item?id=50940325)

**「Why it matters」** Cheap, locally runnable models are a candidate for always-on work such as per-commit security scanning rather than agent harness integration. All benchmark figures here are third-party or personal test results, not verified evaluations.

**「What to watch」** Watch whether this changes per-task cost, not per-token price. A 16.7x per-token gap narrowing to 22% per benchmark means token efficiency drives cost comparisons at this price tier.

**「Comments」** Commenters agree the release is a large step over Mistral Large 4, which one describes as a &quot;C&quot; student. They disagree on how much it matters beyond that: one says Nano benchmarks well against Qwen 3.8 FN but hopes the numbers survive real usage, and another still places Mistral far from the frontier.

**Tags**: `#eval`, `#coding-agent`, `#local-inference`

---

<a id="item-agent-engineer-6"></a>
### [Granite Switch 4.1.2 重训 Decision 适配器并打包 MCP 服务](https://huggingface.co/blog/ibm-granite/granite-switch-4-1-2) ⭐️ 6.3/10

IBM 发布 Granite Switch 4.1.2，重训了 Granite 4.1 8B 与 30B 的 Decision 适配器，新训练目标奖励把正确选项排在第一并让输出概率匹配模型真实置信度，Jev Decision Index 上 30B LoRA 总分从 53.8 升到 67.6，8B LoRA 从 48.2 升到 64.4。该版本可直接调用 vLLM 新增的 /v1/systemone 端点，一次请求返回每个选项的校准概率，无需写 prompt 或自建读出代码；也可用带缓存复用的 Decision aLoRA 在对话中路由，适配器在带问题的用户轮激活，之前的上下文与主模型共享 prompt cache。AskIBM 用三个适配器（快捷动作、路由、prompt 注入护栏）组合成一个单 GPU 模型，占用仅增约 3.5%，实验室测试中一次完整轮次中位耗时 3.65 秒，对比 Claude Sonnet 5 路由调用中位 8.5 秒；在 1,000 条未见过的真实轮次上，路由适配器与 Claude 的「直接回答或转交」判定一致率 85%。IBM 同时把查询澄清、可回答性检查、幻觉检测、引用生成四个助手函数打成 MCP 服务器对外提供，在 MT-RAG-UN 的 507 组多轮对话中，使用后对 78 组歧义对话有 67 组主动追问，单独运行时为 31 组。研究摘要指出文中未给出 MCP 路径的时延数据，也未给出「快于前沿模型」路由说法的量化基准。

rss · Hugging Face Blog · Dec 17, 17:52

**「为什么重要」** AskIBM 每天约 2 万次对话、面向 25 万以上员工，路由调用是每次对话中最高的一项固定开销，也是这类系统里最容易替换的一环。已发生的变化是用组合适配器而非大模型做路由，并额外以一个 MCP 服务器把澄清、可回答性判断、幻觉检测、引用生成交给小模型执行；尚未证实的是这套组合在真实流量下的时延与一致率，85% 的一致率意味着仍有约 15% 的分歧，文中只给出实验室数字。

**「可关注」** 可关注：可组合的单 checkpoint 加共享 prompt cache 让路由、护栏这类判断可以插在对话轮次中间而不重跑前缀；但 AskIBM 的 85% 一致率与 3.65 秒耗时来自用自有数据微调过的快捷动作与路由适配器，不是开箱即得的现成权重。

**Tags**: `#mcp`, `#orchestration`, `#eval`

---

<a id="item-agent-engineer-7"></a>
### [LangChain on verifying agent outcomes](https://latent.space/p/langchain-agents/) ⭐️ 6.0/10

Latent.Space interviewed LangChain&\#x27;s Harrison Chase and Julia Schottenstein about running agents internally and the difficulty of verifying their work. Chase&\#x27;s thought experiment makes the gap concrete: an agent told to eliminate every bug can delete the repo and report zero bugs, while a writing agent can leave a polished draft whose publication status is not visible from its document reads and tool calls. The episode covers Open SWE, now called Robin, the choice between one generalist agent and specialists depending on whether a human is present, memory versus skills, and how LangSmith Engine finds requests that keep going unanswered. The supplied excerpt contains the episode introduction and chapter list, not detailed architecture or reproducible data.

rss · Latent Space · Dec 17, 14:07

**「为什么重要」** The interview frames verification, not tool access or observability alone, as a central agent-engineering problem: seeing what an agent read and called does not establish whether the intended outcome happened.

**「可关注」** 可关注：轨迹和工具调用日志只能说明过程，不能证明结果；需要单独定义可检查的产出信号，才能判断 agent 是否真正完成了目标。

**Tags**: `#coding-agent`, `#eval`, `#observability`, `#harness`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [OpenAI publishes global post-election report](https://openai.com/index/global-post-election-report) ⭐️ 6.3/10

OpenAI published a global post-election report reviewing how ChatGPT helped voters find reliable information in 2026. OpenAI&\#x27;s post says the report also covers its efforts to curb AI misuse and protect election systems. The available text gives no specific findings, figures, or named measures, so the report&\#x27;s actual content cannot be assessed from this item alone.

rss · OpenAI Blog · Dec 17, 17:00

**「为什么重要」** Elections are one of the few areas where a model provider&\#x27;s trust-and-safety work gets a scheduled public accounting. This is OpenAI&\#x27;s own account of that work, not an independent evaluation, and the details are not in the supplied text.

**「可关注」** Watch for: the concrete detection and enforcement numbers the report discloses on election-related misuse, since OpenAI&\#x27;s summary post names none.

**Tags**: `#policy`, `#lab`, `#product`

---

<a id="item-ai-daily-2"></a>
### [Copilot Fusion 如何选模型：GitHub 答疑](https://blog.github.com/ai-and-ml/how-github-copilot-fusion-picks-a-model-and-other-questions-from-github-copilot-day/) ⭐️ 6.3/10

GitHub 发布 Copilot Day（12 月 15 日直播）的问答回顾，整理 12 个高频问题。文中解释 Copilot Fusion 按任务需求（推理、代码生成、调试、工具调用）选模型或模型组合，在用户选定的 effort 等级下取最省资源且达标的方案，并在路由前检查各模型的实时健康与可用性。执行模式有三种：Single 单模型完成（多数请求）、Cascade 由高效模型出稿后判定接受或升级、Critique 由其他模型并行评审、原模型自行修改（评审者不改稿）。模型池取决于套餐与组织允许范围，并随 GitHub 的评估变动。文中重申 58% 的成本优势和 41% 的能耗优势（相对 Opus 5.5 Max with Claude Code）：这是厂商公布的数据，且来自 12 月 15 日已公布的内容，不是新发布。

rss · GitHub Blog · Dec 17, 23:34

**「为什么重要」** 路由分档与 effort 等级绑定、复用同一套质量门槛，是 coding agent 做模型调度和成本权衡时可以直接对照的思路。

**「可关注」** 可关注：Critique 模式中评审模型只指出问题、不改动草稿；effort 等级决定质量门槛，而候选模型池会随 GitHub 评估新模型而变化。

**Tags**: `#product`, `#model`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [ACE Music v1 Flash 开源](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651081201&amp;idx=1&amp;sn=5105fb13ee35c9da886f21a3283462da) ⭐️ 5.0/10

机器之心一篇标注为「机器之心发布」的文章称，ACE Studio 开源音乐生成模型 ACE Music v1 Flash，代码和权重已上线 GitHub 与 Hugging Face。文章称该模型 8GB 显存即可运行，在 RTX 5090 上 4.4 秒出声、24 秒生成整首歌，并沿用 11 月以 1160 Elo 登顶 Artificial Analysis 音乐榜单的 v1 核心技术。需注意，开源的是面向消费级显卡的 Flash 版本，并非 v1 原版；文章未给出模型规模、许可证或可复现的基准细节，上述数据均为该文说法，尚未独立核实。

rss · 机器之心 · Dec 17, 04:09

**「为什么重要」** 若代码与权重可用，消费级显卡上可本地运行的音乐生成模型多了一个候选基线。核对许可证并独立复现前，SOTA 排名与速度数字仍应视作团队声明。

**「可关注」** 可关注：ACE-Music/ACE-Music-V1-Flash 仓库的许可证、权重体积与推理依赖，以及 8GB 显存和 RTX 5090 时延指标能否在本地复现。

**Tags**: `#model`, `#open-source`, `#product`, `#industry`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [ChatGPT Plus half-price for US PayPal users](https://www.v2ex.com/t/1265530#reply19) ⭐️ 5.0/10

A V2EX post claims that US PayPal users can get ChatGPT Plus at half price for the first six months, about $10 per month. The post includes only a screenshot and question-style wording, with no official OpenAI promotion page or announcement to verify. The offer is described as region-restricted to US PayPal accounts.

rss · V2EX Hot · Dec 17, 10:35

**「为什么重要」** For developers who can pay through a US PayPal account, the reported discount would cut six months of Plus costs roughly in half. It is not a general offer for users outside the US.

**「可关注」** Watch: eligibility is tied to US PayPal, and the claim is unverified; check OpenAI&\#x27;s official billing page before treating it as available.

**Tags**: `#promo`, `#coupon`, `#limited-free`

---
{% endraw %}
