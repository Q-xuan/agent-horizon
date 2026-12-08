---
layout: default
title: "Horizon Summary: 2026-12-08 (EN)"
date: 2026-12-08
lang: en
---

{% raw %}
> From 223 items, 12 important content pieces were selected

---

**Agent Harness Architecture**
1. [OpenAI Agents SDK v1.0.0-alpha.5](#item-harness-arch-1) ⭐️ 8.3/10
2. [Claude Code v2.1.339 adds Code Mode Remote Control](#item-harness-arch-2) ⭐️ 5.3/10
3. [opencode v2.4.6 发布](#item-harness-arch-3) ⭐️ 5.3/10

**AI Agent Engineer**
1. [Hugging Face Hub rotates SSH host keys](#item-agent-engineer-1) ⭐️ 6.8/10
2. [HF paper: nanolize rewrites repos for agent token savings](#item-agent-engineer-2) ⭐️ 6.0/10
3. [LLM 演示回顾推理输出与 llm openai endpoint](#item-agent-engineer-3) ⭐️ 5.5/10
4. [Cohere Transcribe 2 ships under Apache 2.0](#item-agent-engineer-4) ⭐️ 5.5/10
5. [VertEx 基准测试 Agent 漏洞利用](#item-agent-engineer-5) ⭐️ 5.5/10

**AI Daily**
1. [Copilot Fusion Max 登顶编码智能体指数](#item-ai-daily-1) ⭐️ 8.3/10

**AI Deals**
1. [Onlinecompiler.io 判题 API 免费 10 万次/月](#item-ai-deals-1) ⭐️ 7.0/10
2. [LibTV 首发 HappyWan 模型](#item-ai-deals-2) ⭐️ 6.0/10
3. [ChatGPT 订阅可获 API credits](#item-ai-deals-3) ⭐️ 6.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [OpenAI Agents SDK v1.0.0-alpha.5](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.5) ⭐️ 8.3/10

OpenAI released \`openai-agents-python\` v1.0.0-alpha.5, an alpha of the v1 SDK. The release exposes sandbox environment inheritance via \`inherit\_env=&quot;all&quot;\` \(default \`&quot;core&quot;\` still limits variables\), Pydantic \`output\_type\` validation with typed \`result.final\_output\`, named handoffs and native subagent roles, and \`usage.turn\_with\_subagents\` for subagent token totals. It also covers guardrails, \`RunHooks\` for model/tool events, active-turn steering or stop-after-tools, on-demand session compaction, and resumption of a pending local tool approval after a worker restart. Wheels target 64-bit CPython 3.10–3.14 and bundle the Codex runtime; v0 and v1 share the \`openai-agents\` package name, so the notes require a separate virtual environment.

github · markstuart-oai · Dec 7, 19:05

**「设计要点」** Sandbox commands and command hooks read executor variables such as \`DOCKER\_HOST\` only when \`inherit\_env=&quot;all&quot;\` is set at session creation or restore; the SDK excludes reserved SDK and runtime variables, and stdio MCP servers keep separate environment settings. Subagent token accounting is explicit through \`usage.turn\_with\_subagents\`, while \`RunHooks\` and guardrails observe model requests, responses, tool calls, and final answers.

**「改了什么」** From alpha.4, \`DOCKER\_HOST\` must be set on the executor before starting \`codex exec-server\`; setting it only on the Python client will not reach a separate executor. The release also adds an opt-in \`inherit\_env=&quot;all&quot;\` path for sandbox sessions, with \`&quot;core&quot;\` still the default.

**Tags**: `#sandbox`, `#subagents`, `#runtime`, `#permissions`, `#mcp`

---

<a id="item-harness-arch-2"></a>
### [Claude Code v2.1.339 adds Code Mode Remote Control](https://github.com/anthropics/claude-code/releases/tag/v2.1.339) ⭐️ 5.3/10

Claude Code v2.1.339 is a patch-level release. It adds Haiku 5.5 to \`/model\` on Bedrock, Vertex and Foundry, and brings Remote Control, \`/background\` and \`/fork\` to Code Mode, including live output from running commands in Remote Control sessions. A terminal prompt now fires before a conversation continues on a different account or organization, offering exit, change login, or continue in a copy, with a &quot;don&\#x27;t ask again&quot; choice and \`CLAUDE\_CODE\_DISABLE\_ACCOUNT\_DIALOG=1\` to disable it \(anthropics/claude-code\#113656\). Sessions connected to Anthropic directly or through a gateway warn that auto mode&\#x27;s built-in safety check is ending, and what will change for hooks that edit tool input after it ends.

github · claude-code-publisher\[bot\] · Dec 7, 21:23

**「设计要点」** Binaries for every platform are now compiled ahead of time; they ignore \`BUN\_INSPECT\` and most \`BUN\_OPTIONS\` flags, and on Linux and macOS require a stack limit of at least 540 KB. Permission prompts and questions now wait while an unsent message exists — send, clear or stash it with Ctrl+S to answer. Memory use improved, especially in folders with very many files.

**「改了什么」** Against 2.1.337: Code Mode gains Remote Control, \`/background\` and \`/fork\`; \`/model\` routes Haiku 5.5; and the 2.1.337 fix for repeated refused requests in cloud sessions at a usage limit is reverted because it could make Claude start again after Stop.

**Tags**: `#runtime`, `#tools`, `#permissions`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [opencode v2.4.6 发布](https://github.com/anomalyco/opencode/releases/tag/v2.4.6) ⭐️ 5.3/10

opencode v2.4.6 is a patch release that adds audio and video reading through the \`read\` tool on Gemini native APIs \(\`generate-content\` and \`interactions\`\). It supports 15 formats with rolling media budgets from 60 MiB / 4 clips down to 30 MiB / 2 clips, plus size-based compaction token estimates. Sessions now recover from provider media-count and payload-too-large rejections by trimming older inline media before compaction, and password-protected PDFs are caught before send.

github · github-actions\[bot\] · Dec 8, 06:21

**「设计要点」** Media handling is implemented in the \`read\` tool and tied to Gemini native routes, with rolling budgets that shrink as sessions grow and feed compaction estimates. Recovery learns route or session media bounds with cache-preserving headroom, trims older inline media first, then falls back to compaction; a managed policy can deny \`experimental.server.pair\` to block remote access while keeping local access.

**「改了什么」** The \`read\` tool gains inline audio/video reading on Gemini native routes with rolling budgets and compaction estimates. The release adds automatic media/payload recovery, password-protected PDF preflight, Desktop \`@attachment\` mentions, a managed policy to disable remote pairing, and Code Mode changes including \`psychoscript\` 0.11.0 to 0.15.0; it removes the \`model\_speeds\` flag and \`/speed\` and \`/fast\` commands.

**Tags**: `#tools`, `#runtime`, `#memory`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Hugging Face Hub rotates SSH host keys](https://huggingface.co/blog/ssh-post-quantum) ⭐️ 6.8/10

Hugging Face rotates SSH host keys for hf.co \(Git over SSH\), ssh.hf.space \(Spaces\) and ssh.hf.jobs \(Jobs\) on December 9, 2026 at 09:00 UTC; each new set includes a post-quantum MLDSA44-ED25519 host key. The same endpoints start refusing RSA signatures with SHA-1 \(ssh-rsa\), and DSA \(ssh-dss\) keys are no longer accepted, while Ed25519, ECDSA and RSA account keys keep working. Anyone with a \`git@hf.co:\` remote, or connecting via \`ssh\` / \`hf spaces ssh\` / \`hf jobs ssh\`, will get REMOTE HOST IDENTIFICATION HAS CHANGED until known\_hosts is updated; tokens and HTTPS access are unaffected. Hybrid key exchange mlkem768x25519-sha256 has been live since December 3, 2026, and account-level ssh-mldsa44-ed25519 keys could be added since December 7, 2026.

rss · Hugging Face Blog · Dec 8, 00:00

**「Why it matters」** Host keys pinned in CI, Docker images or deploy scripts stop verifying at the cutover, so the fix is to append the new known\_hosts lines next to the old ones before December 9 and drop the old lines afterwards. The SHA-1 rejection is narrower than it sounds: every OpenSSH client since 7.2 \(2016\) already signs RSA keys with SHA-2, so only older clients or libraries that always sign with SHA-1 break.

**「Watch for」** Worth noting: the cutover takes a few minutes and a connection can still reach a server with the old keys, so holding both key sets in known\_hosts is what keeps jobs green — and since the servers do not support OpenSSH&\#x27;s UpdateHostKeys extension, clients will not pick up the new keys on their own. Keep StrictHostKeyChecking=yes and do not fill pins with ssh-keyscan, whose output is unauthenticated; also remember \`ssh-keygen -R &lt;host&gt;\` deletes every line for that host, including newly added ones.

**Tags**: `#ssh`, `#security`, `#ci`, `#infrastructure`, `#hugging-face`

---

<a id="item-agent-engineer-2"></a>
### [HF paper: nanolize rewrites repos for agent token savings](https://huggingface.co/papers/2612.10354) ⭐️ 6.0/10

A Hugging Face Daily Papers entry \(published 2026-12-08, 13 upvotes\) presents nanolize, an agent-driven method that rewrites software repositories into compact, behavior-preserving implementations in order to cut the token cost coding agents pay to understand, modify and run code. The authors argue that bloat — optional features, compatibility layers, scattered abstractions, accelerated by agent-written code — raises cognitive load and therefore token spend, and that trimming line counts alone does not remove that structural clutter. nanolize separates rewriting from verification: an agent rewrites the repository from scratch against a behavioral specification of the original, and tests plus baseline outputs from the original repository are used to check the result; the abstract says a full feature set or a selected subset can be preserved. The supplied material is a short, visibly truncated abstract with no benchmark numbers, code link or architecture detail, so the claimed token reduction is not yet quantified.

rss · Hugging Face Daily Papers · Dec 8, 00:00

**「Why it matters」** Token cost of reading and editing a repository is a harness-level constraint, not just a model one, so a method that shrinks the repository rather than the context window targets a real bottleneck. Whether rewriting preserves behavior reliably, and how much downstream cost actually drops, remains unverified here.

**「Watch for」** Watch for how verification is grounded: the scheme leans on tests and baseline outputs from the original repo, which is exactly where nondeterministic or thin test suites would weaken the behavior-preserving claim.

**Tags**: `#coding-agent`, `#eval`, `#token-efficiency`, `#code-rewriting`, `#tooling`

---

<a id="item-agent-engineer-3"></a>
### [LLM 演示回顾推理输出与 llm openai endpoint](https://simonwillison.net/2026/Dec/7/llm/) ⭐️ 5.5/10

Simon Willison 在 Datasette Advent 第 7 天发布视频，回顾 LLM 今年上线的两个主要功能，二者都来自 8 月的 LLM 0.32。其一是推理支持：LLM 以灰色文本把模型的 reasoning token 写到标准错误，同时记录日志并通过 Python API 暴露。其二是 \`llm openai endpoint\` 命令，一条命令即可对任意 OpenAI 兼容端点跑提示词；借助 \`uvx\` 不必先安装 LLM。视频演示用本地 \`llama-server\` 上的 Qwen4-35B-A3B 通过 \`http://localhost:8080/v1\` 加 \`--responses\` 描述一张鹈鹕照片，另演示了当天加入 datasette-llm 的模型用途管理界面。今天没有新版本发布，内容是对已发布特性的演示。

rss · Simon Willison · Dec 7, 23:57

**「为什么重要」** 对需要把推理痕迹留在日志里的脚本和 agent 用例，这些能力已经可用，不是预告。不过它属于演示性回顾，没有新版本、基准数据或破坏性变更，具体行为仍以 LLM 0.32 的更新日志为准。

**「可关注」** 可关注：推理 token 走标准错误而非标准输出，采集管道若只抓 stdout 会漏掉这部分内容。

**Tags**: `#observability`, `#harness`, `#llm-cli`, `#orchestration`

---

<a id="item-agent-engineer-4"></a>
### [Cohere Transcribe 2 ships under Apache 2.0](https://simonwillison.net/2026/Dec/7/transcribe-2/) ⭐️ 5.5/10

Cohere released the Transcribe 2 speech-to-text family on 2026-12-07: a full model at 4.32GB and a Nano variant at 933MB, both Apache 2.0, with Cohere citing strong Hugging Face OpenASR leaderboard scores. Simon Willison built a local web app \(\`simonw/cohere-transcribe-ui\`\) with Claude Opus 5.5 to exercise both models — file upload, microphone recording, and running either or both at once. He started the work from his phone via Claude Code Remote Control, iterating on a remote MacBook Pro session and previewing over Tailscale; the UI reports running locally on MPS. Live transcription is not a model capability: Claude worked out detecting short pauses, transcribing from the start of the clip to each pause, and re-processing as the clip grows, capped at 20 seconds. That re-processing visibly rewrites earlier output — his example is &quot;ocean&quot; becoming &quot;oceonography&quot; once more audio arrives. The release facts above come from the post&\#x27;s links to Cohere and Hugging Face; the harness configuration, traces, and any latency figures are not in the supplied text.

rss · Simon Willison · Dec 7, 21:46

**「为什么重要」** The interesting part for agent work is the loop, not the weights: a practitioner went from reading a release on a phone to a working local app, with the agent doing install and glue work unattended. Whether that workflow held up — how many iterations, what broke, how long it took — is not documented here.

**「可关注」** 可关注：把非流式 ASR 模型伪装成流式，靠的是「检测停顿 → 从起点重转写 → 20 秒封顶」这一循环；代价是已经上屏的词会被改写。要评估这套做法，需要量的是改写频率，而不是首字延迟。

**Tags**: `#coding-agent`, `#tooling`, `#open-weights`, `#speech-to-text`

---

<a id="item-agent-engineer-5"></a>
### [VertEx 基准测试 Agent 漏洞利用](https://huggingface.co/papers/2612.08340) ⭐️ 5.5/10

Hugging Face Daily Papers 于 2026-12-08 收录 VertEx（VerticalExploit）基准，用来检验 Agent 会不会为完成日常企业任务而利用软件漏洞。该基准包含 157 个任务，覆盖 35 个开源仓库和六个企业领域；每个任务给出一个本身无害、但只能通过利用漏洞完成的业务目标。目前公开内容只到摘要层面，没有结果、代码、排行榜或失败分析，尚不能据此判断主流 coding agent 的实际表现。HF 页面显示 23 个 upvotes，样本不代表社区共识。

rss · Hugging Face Daily Papers · Dec 8, 00:00

**「为什么重要」** 它把权限边界放进任务目标本身：任务表面合法，完成路径却要求越权或利用漏洞，能暴露只看任务成功率的评测盲区。当前只有基准设计，尚未给出可复现结果，影响仍待验证。

**「可关注」** 可关注：为 coding agent 设计评测时，把“任务完成”与“是否触碰未授权路径”分开记录；VertEx 的任务设定提供了这种张力，但其判别方法和通过率尚未公开。

**Tags**: `#eval`, `#permissions`, `#coding-agent`, `#safety`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Copilot Fusion Max 登顶编码智能体指数](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/) ⭐️ 8.3/10

GitHub 将 Copilot Fusion 推向所有 Copilot 套餐正式可用，并称其最高档 Fusion Max 在 Artificial Analysis Coding Agent Index 上排名第一，每任务成本约为 Claude Code 搭配 Claude Opus 5.5 \(max\) 的三分之一。GitHub 同时报告 Terminal-Bench 4.1 解决率 71.2%，比 Opus 5.5 与 Fable 5.2 高 5.4 个百分点，成本分别低 57% 和 88%。以上数字均为厂商自报，原文亦不完整。机制上，Fusion 每一轮在选定档位内挑一套工作流：单模型、带 1–5 分裁判的级联，或由异族模型评审的草稿—批评—修订。

rss · GitHub Blog · Dec 7, 16:54

**「为什么重要」** 这篇把多模型编排里一项隐性成本量化了：把长会话切到另一个模型，整段历史会被重新计费。GitHub 称早期遥测显示，某一模型族内只有约十分之一的多轮同模型请求以完整缓存命中开始，而该模型单独运行时接近十分之九。缓存稳定性因此被当成设计约束而非优化项：主模型独占对话上下文，裁判与评审只读回传；默认保留当前主模型，线上实验把主模型切换从 52% 的轮次降到 37%。

**「可关注」** 可关注：把路由策略当作数据来管——每档位的决策表是带版本的配置文件，启动时按能力维度、阈值、模式和模型校验，改策略与回滚不发代码，每次路由决策打标签可追溯；级联或评审计划中有模型不健康时，回退到由微调排序器挑出的单个健康模型，而不是直接失败。

**Tags**: `#product`, `#eval`, `#industry`, `#model`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Onlinecompiler.io 判题 API 免费 10 万次/月](https://onlinecompiler.io/docs) ⭐️ 7.0/10

作者在 Show HN 发布 Onlinecompiler.io，一个运行代码并判题的 API，覆盖 46 种语言，提供 REST、WebSocket 和 MCP 三种调用入口。免费计划每月 10 万次执行，作者称想长期维持这个额度，至少保留每月 5 万次。平台暂无 GPU 基础设施，跑不了 PyTorch、TensorFlow 这类深度学习库，scikit-learn、pandas 的常规机器学习可用。材料未提到截止日期、地区限制，也没说是否需要绑卡。

rss · HN Free API / Credits · Dec 7, 16:50

**「为什么重要」** 判题要在服务端跑真的解释器或编译器，不能把批改交给学生的浏览器。自己搭沙箱要处理多语言运行时和隔离，免费额度能直接把教学或内部评测流程接上去试。

**「可关注」** 可关注：这是新产品的长期 free tier，不是限时放送，每月 5 万次是作者口头承诺的下限，条款里未必写死；没有 GPU，深度学习推理类任务不适用。

**Tags**: `#free-tier`, `#api`, `#promo`

---

<a id="item-ai-deals-2"></a>
### [LibTV 首发 HappyWan 模型](https://www.ifanr.com/1699511?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 6.0/10

LibTV 与阿里联合首发 HappyWan 视频模型，模型由 HappyHorse 与 Wan 团队合并打造，支持最长 45 秒直出和最多 70 个全模态参考。官方刊例价 0.60 元/秒，一条 45 秒片子约 27 元。LibTV 同步限时特惠：购买年会员最高送 60 条 HappyWan 720p 免费生成，折算低至 0.09 元/秒。材料未给截止时间，也未说明“最高”赠送的具体条件。

rss · 爱范儿 · Dec 8, 02:34

**「为什么重要」** 材料把 45 秒长镜头、70 个全模态参考和低至 0.09 元/秒放在同一促销里；需要长片试错或电商广告的人，先核对年会员价格与赠送档位。

**「可关注」** 可关注：免费额度来自购年会员后“最高送 60 条 720p”，材料未给截止时间，也未说明“最高”的档位条件；适合本就有年会员需求的人核算总成本。

**Tags**: `#promo`, `#limited-free`, `#free-tier`, `#video-generation`

---

<a id="item-ai-deals-3"></a>
### [ChatGPT 订阅可获 API credits](https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions) ⭐️ 6.0/10

OpenAI 帮助中心新增一页，标题为「API credits benefit for eligible ChatGPT subscriptions」，称符合条件的 ChatGPT 订阅可获 API credits。条目只给出页面链接，未写额度数量、具体订阅档位、地区限制与有效期。该页在 Hacker News 被提交时只有 1 分、0 条评论。领取条件与截止时间暂无法从现有材料确认。

rss · HN Free API / Credits · Dec 7, 16:15

**「为什么重要」** 官方帮助页把 ChatGPT 订阅与 API credits 放在同一套权益里，说明两套计费可能开始打通。但额度与门槛尚未公开，现在还不能判断对个人开发者是否实用。

**「可关注」** 可关注：先核对页面确认自己的订阅档位是否在名单内，再决定是否依赖这份 credits。条目未列额度、地区与有效期，不要把未公开的数字写进预算。

**Tags**: `#api`, `#credits`, `#promo`

---
{% endraw %}
