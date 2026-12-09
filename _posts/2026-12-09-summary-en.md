---
layout: default
title: "Horizon Summary: 2026-12-09 (EN)"
date: 2026-12-09
lang: en
---

{% raw %}
> From 226 items, 18 important content pieces were selected

---

**Agent Harness Architecture**
1. [OpenAI Agents SDK v1.0.0-alpha.6](#item-harness-arch-1) ⭐️ 8.3/10
2. [Agent Framework 1.27.0 发布](#item-harness-arch-2) ⭐️ 8.3/10
3. [Codex rust-v0.175.0](#item-harness-arch-3) ⭐️ 7.8/10

**AI Agent Engineer**
1. [SPECTER3 科学嵌入模型与基准发布](#item-agent-engineer-1) ⭐️ 7.3/10
2. [RSI-Exam 1.0 基准发布](#item-agent-engineer-2) ⭐️ 6.5/10
3. [Anthropic 收紧密码分析类使用政策](#item-agent-engineer-3) ⭐️ 6.0/10
4. [OSCP turns successful RL rollouts into ordered state-change targets](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Datasette 1.0a48 新增 trust-query 权限](#item-agent-engineer-5) ⭐️ 5.8/10
6. [Google 发布 Nano Banana 3](#item-agent-engineer-6) ⭐️ 5.5/10
7. [Cloudflare CLI 1.0 正式发布](#item-agent-engineer-7) ⭐️ 5.5/10
8. [Earshot 把语音模型压到 290MB 跑进浏览器](#item-agent-engineer-8) ⭐️ 5.5/10
9. [Apify CEO: agents paying for MCP tools](#item-agent-engineer-9) ⭐️ 5.5/10
10. [时点网页检索进入模型后训练](#item-agent-engineer-10) ⭐️ 5.5/10
11. [HF paper: Sophon-Realtime v2 splits anchor and producer](#item-agent-engineer-11) ⭐️ 5.5/10

**AI Daily**
1. [OpenAI uses Codex for vulnerability response](#item-ai-daily-1) ⭐️ 6.8/10
2. [OpenAI customer story: Perplexity uses GPT-6 Astra, Sol and Codex](#item-ai-daily-2) ⭐️ 5.8/10
3. [GitHub Security Lab ships gh secure CLI extension](#item-ai-daily-3) ⭐️ 5.8/10

**AI Deals**
1. [Themby 上架国区送 5 个 Pro 码](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [OpenAI Agents SDK v1.0.0-alpha.6](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6) ⭐️ 8.3/10

OpenAI released openai-agents-python v1.0.0-alpha.6 with per-agent model providers, local ChatGPT sign-in, server-managed Responses conversation history, Classic SQLite conversation import, and handoff scoping of visible messages and trusted runtime guidance. The release removes the alpha.5 default cap of 10 model calls per run: \`max\_turns\` now defaults to \`None\`, while Classic still defaults to 10. Callers must pass \`max\_turns=10\` to keep the old bound, and the SDK raises \`MaxTurnsExceeded\` with code \`max\_turns\_exceeded\` before the 11th call. Other behavior changes include Guardian review for MCP-discovered tools, 401 errors ending runs without \`RunRetrying\`, and stricter local-workspace cache checks.

github · markstuart-oai · Dec 9, 05:58

**「Design notes」** Provider selection is per agent: \`Agent.provider\` overrides the run or session default, a handoff receiver uses its own provider or the session default, and ChatGPT mode requires the provider on the session for handoffs. Conversation state can live on the Responses API via \`store\_response=True\` and \`previous\_response\_id\`, while saved sessions carry versioned settings that older workers may reject.

**「What changed」** Since alpha.5: added \`Agent.provider\` plus \`ResponsesProvider\`, \`ChatCompletionsProvider\`, \`CallbackProvider\`, and \`ChatGPTProvider\`; added local ChatGPT sign-in; added Responses history and Classic SQLite import; scoped handoff context to visible messages and trusted runtime guidance. Removed the default 10-call cap \(\`max\_turns=None\`\), a breaking change.

**Tags**: `#runtime`, `#memory`, `#subagents`, `#permissions`, `#tools`

---

<a id="item-harness-arch-2"></a>
### [Agent Framework 1.27.0 发布](https://github.com/microsoft/agent-framework/releases/tag/python-1.27.0) ⭐️ 8.3/10

Microsoft agent-framework shipped Python 1.27.0. The release preserves MCP server information-flow labels on generated tool results and keeps those restrictions through retries, persistence, and replay, and adds a Freehand-inspired harness sample. It also introduces breaking changes: FileCheckpointStorage rejects absolute, rooted, and drive-prefixed IDs before path resolution, while configured shells and Docker runtimes require full paths and reject relative PATH entries. Monty guest code now runs in worker processes under a 30-second default execution limit; calls sharing writable mounts are serialized.

github · eavanvalkenburg · Dec 8, 15:16

**「设计要点」** MCP information-flow labels travel with generated tool results and survive persistence and replay, so restrictions stay attached to tool output state. Checkpoints are forced to relative IDs, shell and Docker tools resolve only absolute binaries, and Monty isolates guest execution in worker processes with a default 30 s limit, overlapping independent calls and serializing calls that share writable mounts.

**「改了什么」** The release adds MCP information-flow label preservation across retries, persistence, and replay, plus a Freehand-inspired harness sample. It tightens checkpoint IDs and tool-runtime path handling and moves Monty guest execution onto worker processes with a 30 s default limit; several client-ownership and hosting defaults also change in breaking fashion.

**Tags**: `#mcp`, `#tools`, `#sandbox`, `#permissions`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [Codex rust-v0.175.0](https://github.com/openai/codex/releases/tag/rust-v0.175.0) ⭐️ 7.8/10

openai/codex released rust-v0.175.0. The release adds scriptable Cloud task execution through \`codex exec --cloud\`, including resuming existing Cloud threads and streaming results as JSON; \`/diff\` now covers staged, unstaged, and untracked changes across the whole worktree, including from a subdirectory. Agent Plugins can declare hooks in \`plugin.json\` using the existing hook approval flow, and the TUI gains Unicode keybindings, a configurable \`tui.max\_conversation\_width\`, and fixes for image preview and clipboard paste responsiveness. The release removes \`codex cloud\` and \`codex apply\`, and deprecates \`-c\`/\`--config\` outside legacy configuration keys.

github · github-actions\[bot\] · Dec 9, 01:53

**「Design notes」** The runtime boundary moves toward scripted Cloud runs: \`codex exec --cloud\` handles non-interactive Cloud tasks with JSON output, while the older Cloud commands are removed. Plugin hooks remain inside the existing approval flow, and \`/diff\` now reads worktree-wide Git state rather than only the current directory.

**「What changed」** Versus rust-v0.174.0, non-interactive Cloud execution moves to \`codex exec --cloud\`; \`codex cloud\` and \`codex apply\` are removed. \`-c\` and \`--config\` are deprecated and restricted to legacy configuration keys, with dedicated flags or \`config.toml\` for other settings.

**Tags**: `#runtime`, `#tools`, `#permissions`, `#plugins`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [SPECTER3 科学嵌入模型与基准发布](https://huggingface.co/blog/allenai/specter3) ⭐️ 7.3/10

AllenAI 发布 SPECTER3 科学论文与专利嵌入模型家族，含四个模型，并开放训练数据、评测代码与技术报告。SPECTER3-small/base 基于 Microsoft Harrier 270M/0.6B，large 基于 Octen-Embedding-4B，late 基于 Perplexity pplx-embed-v2-late-0.6b。上下文从 SPECTER2 的 512 token 扩到 32,000 token，改用任务指令，训练加入 Asta 真实查询、引用/点击/引用段落信号和专利数据。SPECTER-Bench 的检索任务数为上一代两倍，覆盖专利、最新论文、RAG 查询和长上下文，并用 LLM 过滤假负例；材料未给出相对 SPECTER2 或通用嵌入模型的具体性能数字。

rss · Hugging Face Blog · Dec 8, 20:06

**「为什么重要」** 对做科研检索或 RAG agent 的工程师，这次发布把训练信号从引用关系扩到真实查询和专利，并提供可复现的评测集；不过材料没有性能表，实际检索收益仍要等报告或独立评测确认。

**「可关注」** 可关注：SPECTER3 把任务指令放在查询侧、文档只嵌入一次；检索管线要同时维护查询指令模板和单一文档索引，并验证 32,000 token 长文本与压缩选项的取舍。

**Tags**: `#eval`, `#retrieval`, `#embeddings`, `#scientific-search`, `#rag`

---

<a id="item-agent-engineer-2"></a>
### [RSI-Exam 1.0 基准发布](https://huggingface.co/papers/2612.12838) ⭐️ 6.5/10

Hugging Face 日榜收录 RSI-Exam 1.0，一个含 80 项可执行研究任务的基准，覆盖 6 个领域，其中 35 项公开、45 项私有，单任务最长给 12 小时。Agent 先在可见输入上自检，改进一个已经能跑的方法；随后由独立 verifier 执行验证，看增益能否落在未见输入上。目前公开内容只有被截断的摘要：没有实验结果、没有基线数字，也没有代码或数据链接，日榜点赞 27。

rss · Hugging Face Daily Papers · Dec 9, 00:00

**「为什么重要」** 现有评测多问「能否按规格完成任务」，很少问「能否把已能跑的方法改得更好，且增益在未见输入上仍然成立」。作者把自检与判分拆开，针对的正是 agent 提高可见指标、方法却在新输入上失效的情形；这一判断来自论文自述，尚无公开数据佐证。

**「可关注」** 可关注：让 agent 只看可见输入自检、判分交给独立 verifier，这个拆分可以直接搬进 agent eval harness；不过还没有公开结果说明它能否把真实改进和指标投机区分开。

**Tags**: `#eval`, `#coding-agent`, `#orchestration`, `#harness`

---

<a id="item-agent-engineer-3"></a>
### [Anthropic 收紧密码分析类使用政策](https://claude.com/changelog/cyber-safeguards-cryptanalysis) ⭐️ 6.0/10

Anthropic 在 changelog 发布使用政策（Usage Policy）更新，并配套针对密码分析的 cyber safeguards，限制相关模型用途，条目日期为 2026-12-08。公告没有说明判定机制、分类器细节，也没有给出任何评估数据。受影响的是一批安全、密码学与红队工作负载的 agent 和 harness：这类请求可能被拒答，或触发账号层面的处置。

hackernews · meetpateltech · Dec 8, 17:19 · [Discussion](https://news.ycombinator.com/item?id=50811208)

**「为什么重要」** 这是已经发生的政策变化，不是传闻：限制写进了官方使用政策，执行层面还挂了额外防护。对日常编码 agent 影响很窄，但如果 harness 会接触密码学、协议或安全研究类请求，拒答路径从此需要显式处理。

**「可关注」** 可关注：公告没有交代拦截的触发边界，靠外部推测无法确定哪些请求会命中，只能在自己的 agent 里补上拒答与降级路径，并把失败原因记进日志。

**「评论」** 有评论者称自己逐项试过椭圆曲线秩、类群、同源图、费马数、单向函数等数论与复杂度话题，在 Opus 5.5 上均未被拦截，这只是未经核实的个人实测。另有评论者表示蓝队防护用途可获得访问权限，也有人贴出相关讨论串链接，并认为闭源与开源模型都在收紧这类研究能力。

**Tags**: `#permissions`, `#coding-agent`, `#safety-policy`, `#eval`

---

<a id="item-agent-engineer-4"></a>
### [OSCP turns successful RL rollouts into ordered state-change targets](https://huggingface.co/papers/2612.13675) ⭐️ 6.0/10

A paper posted to Hugging Face Daily Papers on 2026-12-09 \(10 upvotes\) proposes OSCP, Ordered State-Change Prediction, an auxiliary prediction method for RL of foundation-model agents. The stated motivation: existing auxiliary environment-prediction methods train the agent to reconstruct the next textual observation, so their targets carry redundant feedback and cover only one transition of a long-horizon task. Each policy update iteration, OSCP reuses the rollouts collected by the current policy, extracts task-relevant state changes from successful trajectories, and orders them in time to form auxiliary prediction targets spanning multiple interaction steps. The supplied content is abstract-level only — no empirical results, benchmark comparisons, code, or implementation details.

rss · Hugging Face Daily Papers · Dec 9, 00:00

**「Why it matters」** Getting more supervision out of a limited number of environment interactions is the stated bottleneck for RL of foundation-model agents, and the target design here differs from next-observation reconstruction. Whether ordered multi-step targets actually yield better agents is not shown in the available material.

**「Watch for」** Watch for: whether ordered state-change targets beat next-observation reconstruction at a matched interaction budget — the abstract makes the comparison the point, but supplies no numbers.

**Tags**: `#reinforcement-learning`, `#agent-training`, `#orchestration`, `#eval`

---

<a id="item-agent-engineer-5"></a>
### [Datasette 1.0a48 新增 trust-query 权限](https://github.com/simonw/datasette/releases/tag/1.0a48) ⭐️ 5.8/10

simonw 发布 Datasette 1.0a48，日期为 2026-12-09，仍是 1.0 的 alpha 版本。此次新增 \`trust-query\` 权限：拥有该权限的 actor 可在创建或编辑存储查询时勾选「Trusted」，或在 JSON API 里传 \`&quot;is\_trusted&quot;: true\`，把查询标记为受信任；受信任查询由用户创建后，即使调用方缺少所需权限也会执行。此前受信任存储查询只能在配置文件里定义。同一版本重做了 \`/-/create-token\` 页面，令牌过期可选「Never」或具体分钟、小时、天数，权限按数据库、表、视图、存储查询逐项勾选，并新增「选了 Only what I choose 却没选任何项即报错」的限制。此外，表过滤表单在 \`=\`、\`\!=\`、\`in\`、\`not in\` 下按行数提示列值，\`datasette.yaml\` 新增 \`cors\` 块按来源列表发放 CORS 头，数据库页支持拖放或粘贴 CSV、TSV、JSON 建表，后台任务改为只保留最近 100 条。

github · simonw · Dec 9, 05:52

**「为什么重要」** 受信任查询的授权方式从配置文件搬到运行时，权限模型的边界随之变化：\`trust-query\` 实际授予的是「创建可绕过调用方权限检查的 SQL」的能力。已发生的变化是这条路径存在且可被非配置文件的方式写入；至于部署方会不会因此放宽权限分配，材料没有给出证据。

**「可关注」** 可关注：release notes 写明受信任查询可由同时具备 \`update-query\` 和 \`trust-query\` 的 actor 编辑，但删除只要求 \`delete-query\`，没有要求 \`trust-query\`。审查自身权限分配时，这两个动作的准入条件并不对称。

**Tags**: `#permissions`, `#sql`, `#data-tooling`, `#release-notes`

---

<a id="item-agent-engineer-6"></a>
### [Google 发布 Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) ⭐️ 5.5/10

Google 在官方博客发布 Nano Banana 3 图像生成模型；HN 条目时间为 2026 年 12 月 8 日。材料未给出 API、延迟、成本或工具调用细节，可见讨论集中在图像质量和社区演示。HN 上有人用 30 组随机动物动作提示词搭了 NB3 对 2.1 的 A/B 投票页，并称新模型似乎仍有旧版类似的怪癖。另有 Google 员工展示把透明图生成和网页视差滚动串成 skill 的演示；评论者称拉链式并道示意图变合理，但帆船绳结测试仍失败。

hackernews · ollin · Dec 8, 17:03 · [Discussion](https://news.ycombinator.com/item?id=50810966)

**「为什么重要」** 图像模型迭代不会直接改动 coding agent 的 harness；可验证的变化是社区用 30 条提示词做了新旧模型 A/B 对比。材料没有给出 API、延迟或成本数据，因此对 agent 工具链的影响仍未证实。

**「可关注」** 可关注：用 30 条随机提示词搭轻量 A/B 投票页，能快速暴露新旧图像模型的差异；材料未证明它能替代可复现基准。

**「评论」** 评论者称拉链式并道示意图明显改善，也有人贴出帆船绳结测试仍失败；A/B 搭建者说新模型似乎延续了上一代的类似怪癖。Google 员工的透明图加网页视差演示属于个人 skill 展示，不是基准结果。

**Tags**: `#eval`, `#multimodal`, `#tool-use`, `#image-generation`, `#model-release`

---

<a id="item-agent-engineer-7"></a>
### [Cloudflare CLI 1.0 正式发布](https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability/) ⭐️ 5.5/10

Cloudflare 发布 CLI（cf）1.0 正式版，官方 changelog 标注日期为 2026-12-08。HN 讨论里，Simon Willison 引用产品经理帖称，cf 应能完成所有通常需登录 Cloudflare dashboard 完成的操作，并据此推断所有 Cloudflare 功能都可由 Claude Code 等 agent 配置；这一覆盖范围未在给定材料中核实。另有评论称 cf 便于 agent 调试，可轻松创建只读 token 限权，但做 IaC 应改用 alchemy.run。条目没有给出 CLI 的 API 覆盖、权限模型或架构细节。

hackernews · qainsights · Dec 8, 20:39 · [Discussion](https://news.ycombinator.com/item?id=50814250)

**「为什么重要」** 若 cf 真覆盖 dashboard 的全部配置面，agent 就多了一条调用 Cloudflare 的稳定入口；目前这只是转述的产品经理说法，缺少独立验证。

**「可关注」** 可关注：给 agent 配 Cloudflare 凭据时，先用只读 token 限权，并核实 cf 实际覆盖的 API；IaC 需求另看 alchemy.run 或 Terraform 模块。

**「评论」** 评论认可 CLI 对 agent 调试的价值，并提到只读 token 便于限权；分歧在于它是否只是公开 API 的包装，以及 IaC 是否该交给 alchemy.run 或 Terraform 模块。覆盖 dashboard 全部功能的说法只来自转述的产品经理帖，讨论中无人给出验证。

**Tags**: `#coding-agent`, `#permissions`, `#orchestration`

---

<a id="item-agent-engineer-8"></a>
### [Earshot 把语音模型压到 290MB 跑进浏览器](https://simonwillison.net/2026/Dec/8/earshot/) ⭐️ 5.5/10

Robert Wittams 借助 Opus 5.5 把 Cohere Transcribe 2 Nano 移植到 ONNX，并做 4-bit 量化，模型体积从 933MB 降到约 290MB。他放出 Hugging Face Spaces 上的 Earshot demo；Simon Willison 在 iPhone 的 Mobile Safari 上打开该 demo，实时转写跑通。这是能力演示，不是基准测试：没有公布准确率或 WER，没有延迟测量，也没有量化与 WASM 实现细节或 release notes。

rss · Simon Willison · Dec 8, 22:38

**「为什么重要」** Simon Willison 前一天才在 Mac 上跑通同一个 933MB 模型，认为它太大、不适合放进浏览器 WebAssembly；同一天之内体积被压到约 290MB，并在手机上实测可用。已发生的变化是浏览器内实时转写被独立目击；精度损失与端到端延迟尚未证实。

**「可关注」** 可关注：4-bit 量化把 933MB 压到约 290MB，跨过了浏览器内运行的门槛，语音前端可以不离开设备。材料未给 WER 与延迟，若要把这条路径接进 agent 的语音入口，需要自己测这两项。

**Tags**: `#speech-to-text`, `#on-device-inference`, `#quantization`, `#onnx`, `#wasm`

---

<a id="item-agent-engineer-9"></a>
### [Apify CEO: agents paying for MCP tools](https://latent.space/p/apify/) ⭐️ 5.5/10

At AI Engineer CODE, Latent.Space&\#x27;s swyx interviewed Jan Čurn, cofounder and CEO of Apify, in an episode published 2026-12-08 covering agentic commerce and MCP tool monetization. Apify&\#x27;s own figure: it paid developers over $2 million in October alone, four times the payout a year earlier. The episode includes a recorded demo \(YouTube, 11:21\) of an agent paying for a Luma events scraper, and chapters on x402 and the Machine Payments Protocol, when an agent needs a wallet despite holding an API key, pricing a job whose cost is unknown up front, and building the billing system. The supplied excerpt is podcast framing and chapter titles, not an engineering writeup, so no architecture, evaluation, or reliability detail is available here.

rss · Latent Space · Dec 8, 16:00

**「Why it matters」** The framing question is concrete: if an agent&\#x27;s first purchase is an API call, the buyer cannot know the cost before the call returns, which pushes pricing toward per-result metering rather than per-request. The payout number and the payment-protocol segments are Apify&\#x27;s account and a demo, not independently verified results.

**「Watch for」** Worth watching: Čurn cites a three-digit invoice number that capped Apify at 1,000 invoices a day, a billing-system ceiling rather than a demand one. Anyone wiring per-call payments into an agent harness inherits that class of limit.

**Tags**: `#mcp`, `#orchestration`, `#permissions`, `#agentic-commerce`

---

<a id="item-agent-engineer-10"></a>
### [时点网页检索进入模型后训练](https://latent.space/p/time-travel/) ⭐️ 5.5/10

Latent Space 梳理了四家厂商为后训练与预测提供带日期截断的网页检索。估值 20 亿美元的 Parallel 本月发布 Parallel for Model Labs，其中 Lookback API 按过去某个日期与时间返回 Search 和 Extract 结果；Perplexity 在 Search 与 Context API 上线 Time Machine；Exa 早在 9 月推出 Snapshot；新公司 Epochal 在 Perplexity 发布前一天公布 Time Portal。摘要内容没有代码、基准或 harness 细节，只有 Perplexity 给出一张对比图，称用 Time Machine 训练的模型在从训练集留出的 Polymarket 问题上得分高于用实时搜索训练的模型。

rss · Latent Space · Dec 8, 15:00

**「为什么重要」** 把检索截断在某个日期，直接压制奖励作弊：agent 无法上网查到它被要求预测事件的结局。该做法能否普遍提升预测能力，目前仍是厂商说法，除 Perplexity 那张留出集对比图外没有外部验证。

**「可关注」** 可关注：Exa 的 Snapshot 返回的是存档页面版本，但定位这些页面仍用当前搜索信号——如果日期截断只作用于返回文档、而不作用于检索链路，就是一条已知的泄漏路径。

**Tags**: `#eval`, `#retrieval`, `#post-training`, `#web-data`

---

<a id="item-agent-engineer-11"></a>
### [HF paper: Sophon-Realtime v2 splits anchor and producer](https://huggingface.co/papers/2612.12517) ⭐️ 5.5/10

A Hugging Face Daily Papers entry dated 2026-12-09 presents Sophon-Realtime v2, a 27B full-duplex audio-language model running on a single GPU that divides the work in two: an &quot;anchor&quot; that starts speaking clause by clause without dead air, and a private &quot;producer&quot; that reasons over the user&\#x27;s audio and feeds conclusions to the anchor as they arrive. The same model also judges when the user has finished speaking. The stated design problem is commitment — speech cannot be un-said, only retracted — so a commitment policy lets the anchor talk freely while barring it from stating a verdict or a number before the reasoning supports it. The supplied content is only the abstract: no repository, no benchmark numbers, no reproducible eval, and the 42 upvotes are not evidence of quality.

rss · Hugging Face Daily Papers · Dec 9, 00:00

**「Why it matters」** The anchor/producer split names a real tension for anyone building low-latency voice agents: sub-second first response versus multi-second reasoning. The abstract claims a working 27B single-GPU arrangement, but nothing in the supplied material verifies latency, accuracy, or how often the policy misfires.

**「Watch for」** Watch for the commitment policy itself: the paper frames the hard part as deciding which clauses may carry a verdict or a number, and the supplied evidence gives no eval for that boundary.

**Tags**: `#orchestration`, `#eval`, `#voice-agent`, `#inference-latency`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [OpenAI uses Codex for vulnerability response](https://openai.com/index/vulnerability-response-with-ai) ⭐️ 6.8/10

OpenAI published a blog post describing how it uses Codex internally to coordinate vulnerability response, assess risk across software products, and test defenses before patches are available. The post gives only a short use-case description and discloses no model version, process details, metrics, or external validation, so it is a workflow note rather than a new model or policy release.

rss · OpenAI Blog · Dec 8, 18:00

**「为什么重要」** It is a first-party account of a coding agent placed in a security-response workflow, where coordination and pre-patch testing matter. The post does not provide enough detail to judge how well the workflow performs.

**「可关注」** Watch: how Codex is positioned for vulnerability response and pre-patch defense testing; the post does not describe access controls, evaluation methods, or outcome data.

**Tags**: `#product`, `#lab`, `#industry`, `#security`

---

<a id="item-ai-daily-2"></a>
### [OpenAI customer story: Perplexity uses GPT-6 Astra, Sol and Codex](https://openai.com/business/customer-stories/perplexity-builds-and-secures-codex) ⭐️ 5.8/10

OpenAI published a customer story saying Perplexity users complete complex tasks with GPT-6 Astra and GPT-6 Sol, while Perplexity engineers build software with Codex and Daybreak. The published text is a single-sentence overview: it gives no deployment date, no benchmark or latency numbers, and no description of how the two GPT-6 variants differ. No details on how Daybreak is wired into Perplexity&\#x27;s engineering workflow were disclosed.

rss · OpenAI Blog · Dec 8, 08:00

**「为什么重要」** The post ties Codex to a named production engineering organization rather than a demo, and it introduces two separately named GPT-6 variants. Neither claim is backed with capability, cost, or adoption figures in the source.

**「可关注」** Worth watching: OpenAI names GPT-6 Astra and GPT-6 Sol as distinct models but publishes no split in capability, context, latency, or price — the difference is unverified until more detail appears.

**Tags**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [GitHub Security Lab ships gh secure CLI extension](https://blog.github.com/security/secure-your-repository-in-two-minutes-gh-secure/) ⭐️ 5.8/10

GitHub Security Lab released \`gh secure\`, a free GitHub CLI extension that inspects a repository&\#x27;s security settings and turns on missing protections. Install with \`gh extension install GitHubSecurityLab/gh-secure\` and run \`gh secure --yes\`. It covers five features: branch protection, private vulnerability reporting, secret scanning with push protection, Dependabot alerts and security updates, and code scanning with CodeQL. The extension needs admin access to a public repository, changes only repository settings and never source code, and \`--dry-run\` previews every change before it is applied. Code scanning findings arrive as alerts and do not block merges unless configured separately.

rss · GitHub Blog · Dec 8, 20:06

**「为什么重要」** The defaults most maintainers skip are the ones that decide whether a leaked credential or a malicious push lands. Automating them into one command lowers the setup cost that the post says keeps maintainers from starting at all.

**「可关注」** 可关注：\`gh secure\` 在仓库已有 active rulesets 时会先警告再启用 legacy branch protection，不会静默叠加规则；自动化只覆盖仓库设置，Dependabot 提的修复 PR 仍需人工 review、测试、合并和部署。

**Tags**: `#product`, `#industry`, `#security`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Themby 上架国区送 5 个 Pro 码](https://www.v2ex.com/t/1263163#reply20) ⭐️ 5.0/10

Themby 是支持 Emby、Jellyfin、WebDAV 的播放器，iOS 与 macOS 端已上架国区 App Store，另有 Android 端。免费版每月可播 15 次，不限媒体服务器数量；永久 Pro 为 ¥38 一次性买断，iOS / macOS 通用。开发者在 V2EX 帖中放出 5 个永久 Pro 兑换码，先到先得，未写截止时间；兑换路径为 App Store 右上角头像 → 兑换充值卡或代码，未立即生效可在 App 内点「恢复购买」。

rss · V2EX Hot · Dec 8, 12:32

**「可关注」** 可关注：免费版每月 15 次播放且不限服务器数量，Pro 为 ¥38 买断；5 个公开兑换码先到先得，未说明截止时间。

**Tags**: `#promo`, `#coupon`, `#limited-free`, `#free-tier`

---
{% endraw %}
