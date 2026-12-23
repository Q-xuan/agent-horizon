---
layout: default
title: "Horizon Summary: 2026-12-23 (EN)"
date: 2026-12-23
lang: en
---

{% raw %}
> From 217 items, 21 important content pieces were selected

---

**Agent Harness Architecture**
1. [Codex rust-v0.180.0: exec/review reasoning flags and default auto-review](#item-harness-arch-1) ⭐️ 7.8/10
2. [pydantic-ai v2.84.0 release](#item-harness-arch-2) ⭐️ 7.8/10
3. [cloudflare/agents 0.38.0 bumps Pi to 1.11, abort\(\) returns withdrawn inputs](#item-harness-arch-3) ⭐️ 6.8/10

**AI Agent Engineer**
1. [代码检索基准把有效实现误标为负例](#item-agent-engineer-1) ⭐️ 7.5/10
2. [CyberPlayground: benchmark for agent vulnerability discovery](#item-agent-engineer-2) ⭐️ 7.0/10
3. [DeepMind 称已内置安全监督 agent](#item-agent-engineer-3) ⭐️ 6.8/10
4. [Train your own decision model](#item-agent-engineer-4) ⭐️ 6.5/10
5. [Claude Opus 5.6 与 Sonnet 5.6 发布](#item-agent-engineer-5) ⭐️ 6.5/10
6. [Ichnia：35B-A3B 研究 agent](#item-agent-engineer-6) ⭐️ 6.5/10
7. [Datasette OTel traces debug slow SQL](#item-agent-engineer-7) ⭐️ 6.0/10
8. [datasette-export-database 0.3a3 fixes code execution via malicious filename](#item-agent-engineer-8) ⭐️ 5.8/10
9. [asgi-gzip 0.4 同步 Starlette 压缩逻辑](#item-agent-engineer-9) ⭐️ 5.8/10
10. [Anthropic publishes Claude crypto-notes](#item-agent-engineer-10) ⭐️ 5.5/10
11. [Google DeepMind 谈 Gemini 后训练](#item-agent-engineer-11) ⭐️ 5.5/10

**AI Daily**
1. [OpenAI adds GPT-6.3 Astra to ChatGPT for Financial Services](#item-ai-daily-1) ⭐️ 8.3/10
2. [OpenAI updates its safety-case practice](#item-ai-daily-2) ⭐️ 7.8/10
3. [Qubot learns between requests](#item-ai-daily-3) ⭐️ 7.8/10
4. [LongBanana 拆解多图生成错误](#item-ai-daily-4) ⭐️ 5.0/10

**AI Deals**
1. [Antigravity 移动版上线，免费用户可用云端 Agent](#item-ai-deals-1) ⭐️ 6.0/10
2. [XLLM 新用户领 ￥6 API 额度](#item-ai-deals-2) ⭐️ 5.0/10
3. [阿里公益推 Token 自由岛 登岛送一年会员](#item-ai-deals-3) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [Codex rust-v0.180.0: exec/review reasoning flags and default auto-review](https://github.com/openai/codex/releases/tag/rust-v0.180.0) ⭐️ 7.8/10

openai/codex ships rust-v0.180.0. \`codex exec\` and \`codex review\` gain \`--effort\`, and local runs add \`--verbosity\` and \`--reasoning-summary\`. Local exec can also set service tier, approval reviewer, web search, and memory reads directly. Eligible \`workspace-write\` sessions now default to automatic approval review while honoring explicit reviewer choices and managed policies. MCP tool calls that return tasks are followed to completion, with live progress shown in the TUI and \`codex exec\`.

github · github-actions\[bot\] · Dec 23, 01:47

**「设计要点」** Permission behavior is layered: host feature policy is enforced before config layers merge, and the new auto-review default applies only to eligible \`workspace-write\` sessions. Linux sandbox enforcement now covers symlinks and bind mounts, and pre-turn auto-compaction accounts for pending prompt text before a turn starts.

**「改了什么」** Compared with rust-v0.179.0: reasoning controls reach local exec/review, \`workspace-write\` sessions switch to automatic approval review by default, and MCP task-returning calls can be tracked to completion. Sessions can also be started, resumed by name or ID, or sent to settings while a turn is running.

**Tags**: `#permissions`, `#mcp`, `#memory`, `#tools`

---

<a id="item-harness-arch-2"></a>
### [pydantic-ai v2.84.0 release](https://github.com/pydantic/pydantic-ai/releases/tag/v2.84.0) ⭐️ 7.8/10

pydantic-ai v2.84.0 is out. A run now records tools it drops in \`ToolAvailabilityDeltaPart.tools\_removed\`, reports the removal to every model, and refuses calls to those tools; an unloaded capability&\#x27;s tool stays withdrawn after compaction. Compaction survival becomes configurable: \`CompactionSurvival\(keep\_latest\_by=...\)\` keeps a capability part kind&\#x27;s latest part across any compaction, and \`CompactionSurvival\(lifetime=&\#x27;run&\#x27;\)\` limits that to the run that recorded it. Run state is recorded before the user prompt by default, with \`placement=&\#x27;append&\#x27;\` as the opt-in alternative.

github · dsfaccini · Dec 22, 23:46

**「Design notes」** Authority lowering is the through-line: \`sanitize\_messages\(max\_authority=...\)\` demotes a stored \`SystemPromptPart\` to framed data, and \`with\_authority\(\)\` lowers a capability&\#x27;s tool definitions, exposing its tools through a gate tool instead. Prompt authority also applies to \`RepoContext\` nested instruction files, which are sent in the voice their own authority grants; \`vendor\`, \`third\_party\`, and submodules are skipped.

**「What changed」** New in this release: tool withdrawal that survives compaction, compaction survival keyed by part kind and bounded to a run, default pre-prompt state placement, prompt-sanitization authority caps, and \`MCPToolset\` preserving tool result \`\_meta\` and \`annotations.audience\`. Provider coverage widens with Fish Audio realtime \(\`FishAudioProvider\`, \`FishAudioAgentsRealtimeModel\`\) and transcription \(\`FishAudioTranscriptionModel\`\), plus Claude Opus 5.6 \(\`claude-opus-5-6\`\) and Claude Sonnet 5.6 \(\`claude-sonnet-5-6\`\). Pydantic AI Harness and Pax are released at 1.0 with a fixed minor offset from Pydantic AI.

**Tags**: `#tools`, `#memory`, `#runtime`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [cloudflare/agents 0.38.0 bumps Pi to 1.11, abort\(\) returns withdrawn inputs](https://github.com/cloudflare/agents/releases/tag/agents%400.38.0) ⭐️ 6.8/10

cloudflare/agents 0.38.0 moves its optional Pi support to Pi 1.11.0 \(\`chord\`, \`pi-ai\`, \`pi-durable\`, \`pi-schema\` peers at \`~1.11.0\`; Pi 1.9 and 1.10 dropped\) and makes \`PiSession.abort\(\)\` and \`PiHarness.abort\(\)\` without an operation id resolve with \`\{ withdrawn \}\` — the queued inputs the abort removed — instead of \`true\`, so callers can re-submit them. It also adds a \`subject\` field to nested code-mode calls \(\`web\_fetch\`, \`web\_search\`, \`activate\_skill\`, \`read\_skill\_resource\`\) and widens the \`@modelcontextprotocol/client\` and \`server\` peers to \`^2.4.0\`. Upgrade notes flag three more breaking points: certain model ids \(\`anthropic/claude-sonnet-4.5\`, \`openai/gpt-5\`, \`openai/o3-mini\` and others\) now make \`ai\(\)\` throw a \`TypeError\`, stored sessions on them end with \`no\_model\`, and bad deploys should be fixed forward because older Pi cannot always read what a newer Pi stored. The release states non-Pi users have little to do; Think users need \`@cloudflare/think\` 0.26.1 upgraded alongside \`agents\`.

github · github-actions\[bot\] · Dec 22, 11:12

**「设计要点」** Abort now reports the queued inputs it withdrew, and a Pi code-mode script that is only waiting on parked calls — such as one awaiting approval — stops its VM and resumes later instead of holding it. Versionless Gemini ids like \`gemini-helium\` get Google&\#x27;s placeholder thought signature on tool calls made by other models, read from pi-ai catalog flags.

**「改了什么」** Beyond the Pi 1.11 bump, abort semantics changed from a boolean to \`\{ withdrawn \}\` \(with an operation id it still returns a boolean\), code-mode calls carry per-call \`subject\` metadata for UI display, model ids pi-ai dropped fail fast, and \`@cloudflare/think\` 0.26.1 surfaces \`onChatError\` text to connected tabs. Fixes cover tool calls interrupted after reporting progress \(stale \`output\`/\`preliminary\` on \`output-error\` made the AI SDK reject the whole message\), skill scripts throwing empty error messages being reported as successful, and truncation splitting emoji.

**Tags**: `#runtime`, `#tools`, `#mcp`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [代码检索基准把有效实现误标为负例](https://huggingface.co/papers/2612.33656) ⭐️ 7.5/10

Hugging Face 每日论文收录《Hidden Positives: Why Code Retrieval Benchmarks Underestimate Model Quality》。作者审计六个代码检索基准、抽样 11,861 对查询-代码，发现 GPT-5.4 判为相关的候选中有 58.9%–92.6% 不在原始正例标签里。论文提出统一协议：对每个模型检索出的 top-10 候选，用同一个 LLM judge、固定提示词重新标注，替换原先各基准不统一的标注方式。摘要还提到在训练阶段用较小的 LLM 监督者做类似处理，但正文在此截断；目前仅有摘要可见，该条目在 HF 上获得 76 次投票。

rss · Hugging Face Daily Papers · Dec 23, 03:01

**「为什么重要」** 代码检索评测是代码智能系统与 agent 取代码环节的上游指标。原始正例标签漏掉大量有效替代实现，会压低测得的性能，也让不同模型之间的对比不稳定。已发生的变化只是这篇论文给出的审计结果和一套重标注协议；它能否让跨模型排名更可靠，还没有独立验证。

**「可关注」** 如果沿用这些基准的正例标签做评测或训练，先抽查一小批被标为负例的候选，看其中有多少其实是有效实现；固定提示词加单一 LLM judge 的重标注流程可以直接作为对照基线。

**Tags**: `#eval`, `#coding-agent`, `#retrieval`, `#benchmark-audit`

---

<a id="item-agent-engineer-2"></a>
### [CyberPlayground: benchmark for agent vulnerability discovery](https://huggingface.co/papers/2612.18102) ⭐️ 7.0/10

CyberPlayground, a paper posted to Hugging Face Daily Papers on 2026-12-23, proposes a controllable benchmark for repository-level agentic vulnerability discovery, comprising 178 audit tasks and 501 synthesized vulnerabilities across 90 real-world open-source projects. The authors argue existing evaluation is constrained by its data sources: known-CVE sets risk pre-training contamination, and synthetic corpora often lack realism. They also fault earlier benchmarks&\#x27; inflexible designs and outcome-only scoring, which show which models find more vulnerabilities but give little insight into why auditing agents find some and miss others. The supplied abstract stops mid-sentence and contains no results, code, or reproducibility details; the Daily Papers listing had 166 upvotes.

rss · Hugging Face Daily Papers · Dec 23, 03:01

**「Why it matters」** The benchmark targets process-level evaluation rather than a hit count, which is the gap that matters for teams diagnosing why an auditing agent misses a bug. Whether the synthesized vulnerabilities actually resist contamination and discriminate between agents is not yet shown in the available material.

**「What to watch」** 可关注: the design claim is synthesized, controllable vulnerabilities over real repositories; no results, harness code, or reproduction details are in the supplied abstract, so treat the scope numbers as the only verifiable part so far.

**Tags**: `#eval`, `#coding-agent`, `#benchmark`, `#security`

---

<a id="item-agent-engineer-3"></a>
### [DeepMind 称已内置安全监督 agent](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/) ⭐️ 6.8/10

Google DeepMind published a post dated 2026-12-22, &quot;Bringing real-time security oversight to AI agents&quot;, which it describes as an early assessment of a built-in security oversight agent. The supplied text is a single-sentence teaser: there is no architecture, threat model, eval data, code, or reproducible artifact attached. It is a first-party self-assessment, so the claim that oversight runs in real time is unverified from the material at hand. No community comments were provided.

rss · Google DeepMind · Dec 22, 14:02

**「为什么重要」** Real-time oversight touches harness concerns such as permissions and observability, which many coding agent teams are still wiring up themselves. What has changed here is only the publication of a teaser; any effect on practice cannot be judged yet.

**「可关注」** 可关注：这是 early assessment，未附威胁模型或复现材料；若要引用其结论，应先等带技术细节的版本。

**Tags**: `#permissions`, `#observability`, `#harness`, `#eval`

---

<a id="item-agent-engineer-4"></a>
### [Train your own decision model](https://www.gradiated.com/library/train-your-own-decision-model/) ⭐️ 6.5/10

A practitioner post argues that decision models are essentially classifiers, so beating an off-the-shelf option requires domain-specific labeled data rather than more parameters. The author says hosted Jev did not work well in production for them, which led them to train their own model. In the HN thread, one commenter reports testing Jev, Haiku and Luna Decision via API against local Gemma, D3 and Qwen plus fine-tuned BERT and TF-IDF/LR, finding fine-tuning wins only when the labeled data is plentiful and clean. A commenter notes the post does not cover probability calibration, which they treat as a large part of the value of Jev-style models.

hackernews · joshsny · Dec 22, 16:53 · [Discussion](https://news.ycombinator.com/item?id=51009503)

**「Why it matters」** The thread frames the build-versus-buy choice for decision endpoints around labeling cost and output calibration, not model capability. The production experience cited is anecdotal, from one author and several commenters; no benchmark or release is supplied.

**「Worth watching」** 可关注：calibration——a commenter states that cross-entropy training alone yields poorly calibrated probabilities, and suggests temperature scaling \(Guo et al 2017\) as a single-parameter fix so low-confidence inputs can be routed to a human.

**「Discussion」** Commenters agree that labeled data quality decides whether fine-tuning pays off. They split on general-purpose decision models: one says ready-made models get you pretty far, another reports Jev underperforming in production. A third reports Gemma 4 31B as their strongest base with a light LoRA and calibrated option-token readout, and that dense models have beaten MoE models for them.

**Tags**: `#decision-models`, `#fine-tuning`, `#eval`, `#calibration`

---

<a id="item-agent-engineer-5"></a>
### [Claude Opus 5.6 与 Sonnet 5.6 发布](https://latent.space/p/ainews-claude-opus-sonnet-5-6/) ⭐️ 6.5/10

Anthropic shipped Claude Opus 5.6 and Sonnet 5.6 on December 21 with 1M context and unchanged list prices: Opus $4/$20, Sonnet $2/$10 per million input/output tokens, per the AINews roundup. The newsletter cites an Artificial Analysis Intelligence Index score of 65 for Opus 5.6 at first place, and puts cost at matched intelligence far below the 5.5 generation: Opus 5.6 at low effort reported at $1.42/task scoring 59, against Opus 5.5 at max effort scoring 55 at $12.22/task. The &quot;10x drop in cost of intelligence&quot; framing comes from the vendor and newsletter aggregation; the source carries no benchmark methodology, no pricing table, and no independent measurement. The launch landed three days after Anthropic&\#x27;s restrictions on external LLM pretraining research and amid the \#DeClaude backlash, with reports of Opus 5.6 refusing ML research tasks and of dropped strict JSON-schema guarantees plus 30-day prompt retention for Opus 5.6 unless exempted.

rss · Latent Space · Dec 22, 03:18

**「为什么重要」** If the cost-at-matched-intelligence numbers hold, the same capability tier gets roughly an order of magnitude cheaper per task, which changes where effort tiers and model routing sit in an agent harness. The reported refusals on pretraining-adjacent tasks and the structured-output policy change are separate, already-observed costs for anyone running ML-research or schema-dependent workloads on these models.

**「可关注」** Watch: low-effort Opus 5.6 is reported to beat last-generation max-effort scores at a fraction of per-task cost, so effort-level sweeps may be worth revisiting before paying for xhigh or max — and note that the strict JSON-schema guarantee is reported as dropped on these releases.

**Tags**: `#coding-agent`, `#eval`, `#permissions`, `#model-release`

---

<a id="item-agent-engineer-6"></a>
### [Ichnia：35B-A3B 研究 agent](https://huggingface.co/papers/2612.34550) ⭐️ 6.5/10

Ichnia 由两个 35B-A3B deep research agent 组成：通用版 Ichnia-base 和医疗版 Ichnia-med。据 Hugging Face Daily Papers 收录的论文摘要，两者共同维护结构化 research state，记录候选答案、支持与冲突证据以及开放问题，目的是在上下文压缩时保留关键信息；每次 state 更新都要对照工具输出做一致性校验，以维持来源可追溯。训练方式为监督微调加强化学习，数据是多步检索推理轨迹。给到的材料只到摘要级：没有 benchmark 数字、没有消融实验、也没有代码链接；页面显示 46 个 upvote，只反映关注度。《Ichnia: From General to Medical Deep Research》于 2026-12-23 出现在 HF Daily Papers。

rss · Hugging Face Daily Papers · Dec 23, 03:01

**「为什么重要」** 跨上下文压缩时如何保留关键信息、抑制虚构，是 deep research agent 普遍会遇到的问题，而「每次 state 更新都与工具输出核对」是一条具体的约束机制，可以迁移到其他 agent 的 state 和 memory 层设计。摘要只是提出了这项做法，是否真的有效，目前的材料里没有数据。

**「可关注」** 可关注：state schema 的划分方式（候选答案、支持与冲突证据、开放问题）以及每次更新与工具输出的核对步骤，是这份材料里最可以直接借鉴的部分。采纳前先到原文中核对消融实验和评测数字，因为当前材料里还没有这些内容。

**Tags**: `#orchestration`, `#memory`, `#eval`, `#coding-agent`, `#observability`

---

<a id="item-agent-engineer-7"></a>
### [Datasette OTel traces debug slow SQL](https://simonwillison.net/2026/Dec/22/opentelemetry-traces/) ⭐️ 6.0/10

Alex Garcia added OpenTelemetry support to Datasette earlier this year. In a Datasette Advent Day 22 video, he uses the built-in tracing to locate a slow SQL query in a dashboard backed by 7 million flights, then fixes it with indexes. The walkthrough features three plugins he created: datasette-otel-viewer for local trace debugging, datasette-otel-otlp-exporter for OTLP endpoints, and datasette-otel-file-exporter for JSON or Parquet export locally or to S3. Simon Willison&\#x27;s post links the video, the official docs, and the plugin repositories.

rss · Simon Willison · Dec 22, 23:58

**「为什么重要」** The video shows a concrete query-level debugging loop: instrumentation, trace inspection, then an index fix on a 7M-row dataset. Its scope is Datasette-specific, so the immediate value to agent harness work is as a reference workflow, not a protocol or benchmark change.

**「可关注」** 可关注：Datasette&\#x27;s built-in OTel support and the three plugins split local trace inspection, OTLP export, and file export into separate pieces.

**Tags**: `#observability`, `#tracing`, `#datasette`, `#sql`, `#tooling`

---

<a id="item-agent-engineer-8"></a>
### [datasette-export-database 0.3a3 fixes code execution via malicious filename](https://github.com/datasette/datasette-export-database/releases/tag/0.3a3) ⭐️ 5.8/10

simonw released datasette-export-database 0.3a3 on 2026-12-22. The release notes list one fix \(\#8\): exporting a database whose filename is malicious could trigger code execution. This is an alpha release of a Datasette plugin. The notes give no CVE, no exploit detail, and no description of how the filename reaches execution, so the affected surface can only be inferred from the plugin&\#x27;s export path.

github · simonw · Dec 22, 23:57

**「为什么重要」** Filename-derived paths stay a live injection surface even in small tools: one plugin export path was enough to reach code execution. The fix is published, but only in a 0.3 alpha of a narrow Datasette plugin, so exposure is limited to installations that run it.

**「可关注」** Watch for: any tool that turns a user-supplied database filename into a filesystem path or shell argument, and check whether the plugin version you run predates 0.3a3.

**Tags**: `#security`, `#toolchain`

---

<a id="item-agent-engineer-9"></a>
### [asgi-gzip 0.4 同步 Starlette 压缩逻辑](https://github.com/simonw/asgi-gzip/releases/tag/0.4) ⭐️ 5.8/10

simonw/asgi-gzip 0.4 于 2026-12-22 发布，把 Starlette \`GZipMiddleware\` 的最新改动带进这个独立包（\#9）。响应体与流式分片达到 128 KiB 起改在工作线程里压缩，避免阻塞事件循环，阈值可用新选项 \`thread\_minimum\_size=\` 调整；\`anyio\` 成为依赖，Pyodide 例外——那里无法起线程，因此全部内联压缩，CI 也新增了 Pyodide 测试。默认排除的内容类型从只有 \`text/event-stream\` 扩到常见图片、音频、视频、WOFF 字体、zip/gzip 与 gRPC，新选项 \`exclude\_content\_types=\` 是整体替换默认列表而非追加。\`206 Partial Content\` 响应不再压缩；流式响应每压缩一片就 flush 一片，而不压缩的响应头也改为立即发出。Python 3.10 支持被移除，新增 3.15 测试。

github · simonw · Dec 22, 23:49

**「为什么重要」** 这是一个窄范围的中间件发布，不涉及 agent、harness 或评测。但 206 处理和内容类型默认值会改变已有服务在链路上的实际行为，且 \`exclude\_content\_types=\` 会替换默认列表，原先依赖那组隐式排除的调用方需要显式写回 \`text/event-stream\`。

**「可关注」** 可关注：128 KiB 阈值是唯一的线程化开关，低于它的响应仍在事件循环内内联压缩；Pyodide 下没有线程这条路径可选，代价是压缩会占用主线程。

**Tags**: `#tooling`, `#performance`, `#python`, `#asgi`

---

<a id="item-agent-engineer-10"></a>
### [Anthropic publishes Claude crypto-notes](https://github.com/anthropics/crypto-notes) ⭐️ 5.5/10

The \`anthropics/crypto-notes\` repository, posted to Hacker News on 22 Dec 2026, collects Claude&\#x27;s research notes on finding verifiable lower bounds for cryptographic functions. Commenter samuelknight quotes a theorem from the notes: for some c &gt; 0 and all large n, there is a public-key encryption scheme that takes n gates to use and more than n\(log n\)^c gates to break — he notes the gap is too weak for real cryptography. The repo&\#x27;s own index markdown is bare, so readers built their own: madars published a searchable full-text index \(built with Gemini\), and alexcarterhq published summaries of 187 of 221 notes. The material contains no harness design, protocol, eval, or tooling detail.

hackernews · madars · Dec 22, 19:56 · [Discussion](https://news.ycombinator.com/item?id=51012335)

**「Why it matters」** It is a rare public sample of long-horizon research output attributed to Claude. The subject is complexity theory rather than agent engineering, so the transferable detail is thin for now.

**「What to watch」** Watch: a 221-note research corpus shipped with only a bare index, and two readers had to build search and summarization themselves — the same retrieval problem agents hit on large note dumps.

**「Discussion」** Commenters agree that cryptography&\#x27;s dependence on unproven hardness assumptions is the real gap; retrac&\#x27;s own LPN-adjacent proposal carries a self-labelled crackpottery warning. htrp asked whether Claude refuses to summarize the repo.

**Tags**: `#coding-agent`, `#eval`, `#agentic-research`

---

<a id="item-agent-engineer-11"></a>
### [Google DeepMind 谈 Gemini 后训练](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/gemini-post-training-qa-melvin-johnson/) ⭐️ 5.5/10

HN 上一条帖子指向 Google DeepMind 博客的一篇 Q&amp;A，受访者是 Melvin Johnson，主题是 Gemini 的后训练。文章是访谈式解释，没有配套的模型发布、论文或可复现的评测数据。帖子标题里的「回到前沿」是提交者的解读，并非 Google 的公告。评论多为推测：有人用 Pangram 检测访谈文本，判为 100% AI 生成；有人质疑 Google 公开模型是否处于前沿；也有人按价格档位讨论其模型分层。

hackernews · xnx · Dec 22, 19:47 · [Discussion](https://news.ycombinator.com/item?id=51012173)

**「为什么重要」** 这是少见的由 Google 一方讲 Gemini 后训练流程的材料，但信息层级停留在访谈。没有架构细节，也没有评测基线，短期内难据此调整 harness 或评测口径。

**「可关注」** 可关注：后训练流程的一手描述已经公开，但缺可复现数据，相关说法仍需等评测或论文佐证。

**「评论」** 讨论整体偏怀疑：一位评论者称 Pangram 判定访谈文本 100% 为 AI 生成；另一位认为 Google 内部模型早就在、公开版本才刚追到中段前沿；还有人提到其按 £20/£80 月费切分 Helium、Neon、Carbon 三档模型。另有评论引用 Zapier 的基准报告，称 Neon 在业务工作流上胜过 Opus 5.6，但在其他基准上落后。

**Tags**: `#post-training`, `#eval`, `#google-deepmind`, `#coding-agent`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [OpenAI adds GPT-6.3 Astra to ChatGPT for Financial Services](https://openai.com/index/chatgpt-financial-services-updates) ⭐️ 8.3/10

OpenAI announced an update to ChatGPT for Financial Services that brings in GPT-6.3 Astra. The post lists four changes: stronger financial reasoning, improved financial search, company screening tools, and expanded financial data. The supplied text is a one-paragraph product blurb with no benchmarks, availability dates, pricing, or technical detail.

rss · OpenAI Blog · Dec 22, 19:00

**「Why it matters」** The update pairs a new model version with domain tooling — search, screening, expanded data — rather than shipping the model alone. That packaging is the part worth tracking, since the post itself gives no evidence for the reasoning claims.

**「What to watch」** What to watch: whether GPT-6.3 Astra and the screening and search tools appear in the API, and any published benchmarks behind the financial reasoning claim. The announcement provides neither.

**Tags**: `#model`, `#lab`, `#product`, `#industry`

---

<a id="item-ai-daily-2"></a>
### [OpenAI updates its safety-case practice](https://openai.com/index/openai-safety-cases-update) ⭐️ 7.8/10

OpenAI published a post on how it uses safety cases to decide whether to start or pause a training run. The post says teams assess three areas: alignment, containment, and monitoring. The available excerpt gives no specific thresholds, rule changes, or timeline, so the operational details are not yet visible.

rss · OpenAI Blog · Dec 22, 12:00

**「Why it matters」** Safety cases tie evaluation work directly to a gate on training runs, which is the layer where lab policy becomes an engineering constraint.

**「Takeaway」** Worth tracking: how alignment, containment, and monitoring assessments map to concrete start or pause conditions, and whether the criteria are published in enough detail to be checked.

**Tags**: `#policy`, `#lab`, `#eval`

---

<a id="item-ai-daily-3"></a>
### [Qubot learns between requests](https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream/) ⭐️ 7.8/10

GitHub’s internal Copilot-powered analytics agent Qubot now uses two automated learning loops between requests: a nightly job that curates proven warehouse queries into a searchable library, and a weekly review of session logs that proposes focused fixes through pull requests. In offline tests, the query library raised accuracy on hard questions by about 20 percentage points with no meaningful increase in response time. GitHub calls this a first step toward a self-improving agent; the provided excerpt does not report results for the weekly loop.

rss · GitHub Blog · Dec 22, 16:00

**「Why it matters」** The loops mine months of query and session history offline, avoiding the time and cost of searching that history during each request. They also define artifact rules—actionable, generalizable, non-obvious—to stop learned context from becoming token-heavy noise.

**「Watch」** Watch: curate learned artifacts for actionability, generalizability, and non-obviousness; otherwise they waste tokens and can misdirect the agent.

**Tags**: `#product`, `#industry`, `#agent`

---

<a id="item-ai-daily-4"></a>
### [LongBanana 拆解多图生成错误](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651082263&amp;idx=3&amp;sn=a37c020b23069b97a9237a15ac8418b4) ⭐️ 5.0/10

可灵 AI 联合华南师范大学、滑铁卢大学 TIGER Lab 提出 LongBanana，论文获 NeurIPS 2026 Evaluations &amp; Datasets Track 录用。该工作构建 90 个专家设计任务和 4670 个原子检查项，分为 3 个能力套件、9 个子类别，并提供评测集 LongBanana-Eval 与智能体工作流 LongBanana-Gen。典型案例包含约 32 张异构参考图、约 20 项约束和约 50 个评价项。固定 Nano Banana 2 图像后端时，OpenClaw 配合 RPR 工作流平均分 78.4、任务通过率 47.8%，比获得额外任务结构信息的静态编排基线高 12.2 个百分点；报道指出该优势未覆盖所有任务类型，工作流在不同框架上的效果也不一致。

rss · 机器之心 · Dec 22, 09:02

**「为什么重要」** 多图生成出错时，单一整体质量分很难说明错在对象、属性还是绑定关系。LongBanana 把指令、参考图和检查项挂到同一份实体—关系图上，便于把失败定位到具体约束。

**「可关注」** 可关注：LongBanana 用实体—关系图同步生成指令与检查项，可用来诊断多图生成里的对象遗漏、错误选择和属性转移。

**Tags**: `#model`, `#eval`, `#product`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Antigravity 移动版上线，免费用户可用云端 Agent](https://www.appinn.com/antigravity-mobile-app/) ⭐️ 6.0/10

Google released native Android and iOS clients for Google Antigravity in the early hours of Dec 22, 2026 Beijing time, a day after opening cloud Remote Agents to free users. The app has two modes: Remote Control, which drives Antigravity on your own Windows/macOS/Linux desktop and needs desktop 2.11.0+ or CLI 1.1.18+, and Remote Agents, which run tasks in Google&\#x27;s hosted environment linked to a GitHub repo, run tests, and preview pages even while the phone is locked. Cloud Remote Agents were previously restricted to paid Google AI Pro and Ultra subscribers; free users now get access with a base quota that refreshes weekly, though the source gives no quota figures, region or account requirements.

rss · 小众软件 · Dec 22, 03:06

**「为什么重要」** Cloud agents no longer require a paid tier, so a free account can queue work that runs off-device with no local machine involved. Useful for anyone who wanted to try remote agent workflows without upgrading.

**「可关注」** 可关注：The blog notes several overlapping installs \(Antigravity inside the Gemini app, the standalone client, Antigravity IDE, CLI\) and says only the standalone client supports Remote Control fully; check which build you have before pairing. Free-tier quota numbers are not stated in the source.

**Tags**: `#free-tier`, `#cloud-agents`, `#google`, `#mobile-app`

---

<a id="item-ai-deals-2"></a>
### [XLLM 新用户领 ￥6 API 额度](https://www.v2ex.com/t/1266774#reply34) ⭐️ 5.0/10

XLLM 在 V2EX 发帖推广：12 月 22 日 16:00 至 12 月 28 日注册的新用户，在本帖回复站内用户名或 UID，核对后发放 ￥6 API 体验额度。每人限领一次，不需要充值，也不用加 QQ。12 月 24 日前已注册并用过 XLLM 的老用户，回帖分享一次真实使用体验，再把「XLLM 用户名＋体验反馈」提交工单，核实后可再领 ￥6。发帖人称所有模型均为自部署，移除了审查与拒绝变量，并给出了带 aff 参数的注册链接。

rss · V2EX Hot · Dec 22, 13:39

**「为什么重要」** 额度虽只有 ￥6，但不用充值、不用加群，回帖即可核对发放，适合先跑一笔小任务验证自部署模型的实际表现再决定是否接入。

**「可关注」** 可关注：这是第三方小站的自推广，额度需人工回帖或工单核对后才发放，注册链接带 aff 参数；￥6 只够少量试跑，是否长期用于下游接入需自行评估稳定性与合规风险。

**Tags**: `#credits`, `#free-tier`, `#promo`, `#api`, `#limited-free`

---

<a id="item-ai-deals-3"></a>
### [阿里公益推 Token 自由岛 登岛送一年会员](https://www.ifanr.com/1703561?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 5.0/10

阿里公益、千问办公联合浙江舟山嵊泗县黄龙岛推出「Token 自由岛」，登岛游客可免费领取一年千问办公会员，离岛后仍可继续使用。参与海岛建设、用 AI 帮助当地居民解决实际问题的创业者，还可申请额外 AI 权益和 Token 奖励。领取前提是本人登岛，材料未给出活动截止时间、额外 Token 数量与领取入口。

rss · 爱范儿 · Dec 22, 03:32

**「为什么重要」** 会员一年且离岛可用，顺路登岛即可领取。不过，额外 Token 仅面向参与海岛建设者，且额度与入口未公布。

**「可关注」** 可关注：黄龙岛计划开放持续更新的公益任务池，面向用 AI 参与测绘、导览、民宿管理等真实需求的登岛者；需经专业审核和实际验证，额外 Token 数量与申请入口尚未公布。

**Tags**: `#promo`, `#limited-free`, `#free-tier`, `#credits`

---
{% endraw %}
