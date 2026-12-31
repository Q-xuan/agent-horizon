---
layout: default
title: "Horizon Summary: 2026-12-31 (EN)"
date: 2026-12-31
lang: en
---

{% raw %}
> From 185 items, 11 important content pieces were selected

---

**Agent Harness Architecture**
1. [cloudflare/agents 0.39.0](#item-harness-arch-1) ⭐️ 6.8/10
2. [OpenCode Native cli-rs-v0.1.0-preview.11](#item-harness-arch-2) ⭐️ 6.8/10
3. [gemini-cli v0.76.0 nightly 发布](#item-harness-arch-3) ⭐️ 6.3/10

**AI Agent Engineer**
1. [HF paper: coding agents edit LLM weights without gradients](#item-agent-engineer-1) ⭐️ 6.5/10
2. [DECAF: budget-aware agent planning on a plan graph](#item-agent-engineer-2) ⭐️ 6.0/10
3. [CodeWorld-Bench：代码到视频管线评测](#item-agent-engineer-3) ⭐️ 5.5/10
4. [PixelWorld: LLM code emits RGB frames directly](#item-agent-engineer-4) ⭐️ 5.5/10
5. [Pragmatic Engineer collects 80 essays on AI and software building](#item-agent-engineer-5) ⭐️ 5.5/10

**AI Daily**
1. [Sand.ai 开源视频模型 MAGI-2](#item-ai-daily-1) ⭐️ 5.0/10

**AI Deals**
1. [Korgino 送 30 个 Mac 终身 License](#item-ai-deals-1) ⭐️ 6.0/10
2. [appidge: open-source Mac per-app proxy, 100% off code](#item-ai-deals-2) ⭐️ 6.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [cloudflare/agents 0.39.0](https://github.com/cloudflare/agents/releases/tag/agents%400.39.0) ⭐️ 6.8/10

cloudflare/agents 0.39.0 adds Pi 1.12 support beside Pi 1.11 and accepts capnweb 0.13 alongside 0.12, so an app on 0.13 no longer bundles a second copy. \`ai.decision\(\)\` now suggests Clef 2 and Clef Omni, accepts more than four images, and Clef Omni also takes audio and video. Workers AI replies through \`agents/models/pi-ai\` and the Pi harness no longer stop at 256 tokens when \`maxTokens\` is unset, and \`WorkersAINova3STT\` no longer drops or merges utterances that Deepgram never marks final. The release is breaking: it removes \`agents/schedule\`, four old chat import paths and \`agents/experimental/webmcp\`, and tells Think and AI Chat users to pair it with \`@cloudflare/think\` 0.26.2 and \`@cloudflare/ai-chat\` 0.13.1.

github · github-actions\[bot\] · Dec 30, 14:50

**「Design notes」** Model access runs through \`ai.decision\(\)\` and \`agents/models/pi-ai\`; AI Gateway dynamic routes can opt into Workers AI request settings with \`ai\(&quot;dynamic/&lt;route&gt;&quot;, \{ workersAI: true \}\)\`. Chat lives in the separate \`@cloudflare/ai-chat\` package, where 0.13.1 preserves reply text, attachments and annotations when converting chats stored by AI SDK v4.

**「What changed」** Adds Pi 1.12 and capnweb 0.13 compatibility, Clef 2 and Clef Omni in \`ai.decision\(\)\`, and removes the 256-token default cap for Workers AI models on the Pi path. Breaking: \`agents/schedule\`, the old \`agents/ai-chat-agent\`, \`agents/ai-react\`, \`agents/ai-types\` and \`agents/ai-chat-v5-migration\` paths, and \`agents/experimental/webmcp\` are gone; \`Browser.close\(\)\` now cancels an in-progress launch; \`@modelcontextprotocol/sdk\` is pinned at peer version 1.32.3, and a pre-upgrade \`Last-Event-ID\` now gets a 400.

**Tags**: `#runtime`, `#tools`, `#models`

---

<a id="item-harness-arch-2"></a>
### [OpenCode Native cli-rs-v0.1.0-preview.11](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.11) ⭐️ 6.8/10

OpenCode ships \`cli-rs-v0.1.0-preview.11\`, a preview of \`opencode-native\`, a Rust terminal client that mirrors the \`opencode\` TUI and talks to the same server, bundled here at opencode 2.7.0 \(up from 2.6.7\). The changelog is mostly sign-in and onboarding work: a reworked OpenCode connect picker and device auth flow, a Claude Agent setup dialog with readiness check, a signed-out \`/connect\` tip on Home, and a \`sign in\` action in \`/usage\`. Provider connectivity checks now ignore MCP and errored connections. It is still a preview: run interactively on Linux x64 only, with the full test suite in Linux and Windows CI; macOS, Windows, and Linux arm64/musl builds are signed and verified but not interactively tested. Upgrades from \`0.1.0-preview.5\` or newer run in place via \`opencode-native update\`.

github · github-actions\[bot\] · Dec 30, 21:05

**「设计要点」** The client is a Rust-native TUI over the existing OpenCode server, sharing sessions, settings, and the background server with the separate \`opencode\` install; the download ships both binaries and they must stay in one folder. Version skew between the two restarts the server on launch, and a session continues but the model may repeat its current step, so a command can run twice. Server-created \`/btw\` side threads are kept out of session lists, \`/open\`, and pins; the update check sends its \`User-Agent\` only to \`opencode.ai\`.

**「改了什么」** Since \`0.1.0-preview.10\`: bundled server moves to opencode 2.7.0; the provider check skips MCP and errored connections; the TUI shows finished reply text while tools in the same step still run, and reverts messages while keeping file changes; \`/side\` becomes an alias for \`/btw\`; always-allow permission patterns scroll instead of collapsing. ACP changes send session modes alongside the mode config option, report the default agent&\#x27;s pinned model variant for new sessions, give each assistant text part its own message ID, and remove a closed session&\#x27;s MCP servers.

**Tags**: `#runtime`, `#mcp`

---

<a id="item-harness-arch-3"></a>
### [gemini-cli v0.76.0 nightly 发布](https://github.com/google-gemini/gemini-cli/releases/tag/v0.76.0-nightly.20261230.g4b0312ccb) ⭐️ 6.3/10

google-gemini/gemini-cli ships nightly v0.76.0-nightly.20261230.g4b0312ccb, a bundle of permission and sandbox fixes plus build and CI changes. The listed PRs synchronize initial IDE trust before workspace trust is evaluated, apply folder trust to project sandbox files and adjust launch defaults, harden local subagent execution with better failure feedback, and require confirmation for shell file reads outside the workspace. Two more core fixes stop headless exit\_plan\_mode from escalating to YOLO and extend shell policy checks to ANSI-C quoting and parsed substitutions. The release note is PR titles only, with no code paths, design detail, or breaking-change notes.

github · gemini-cli-robot · Dec 31, 00:15

**「设计要点」** Trust is evaluated as an ordered gate: IDE trust syncs first, then workspace trust, and folder trust now feeds into project sandbox files and launch defaults. Shell policy checks parse ANSI-C quoting and command substitutions, and out-of-workspace reads route through explicit confirmation rather than silent approval.

**「改了什么」** Against v0.76.0-nightly.20261218.gd2cc59adf, this build adds folder-trust gating on project sandbox files, confirmation for out-of-workspace shell reads, hardened subagent execution, blocked YOLO escalation from headless exit\_plan\_mode, and ANSI-C quoting handling in shell policy checks. It also clears bundle/ before esbuild and moves npm publishing to an OSS Exit Gate workflow.

**Tags**: `#permissions`, `#sandbox`, `#subagents`, `#runtime`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [HF paper: coding agents edit LLM weights without gradients](https://huggingface.co/papers/2612.44245) ⭐️ 6.5/10

An HF Daily Papers abstract \(89 upvotes, published 2026-12-31\) reports that coding agents edited LLM weights directly, without gradients, and improved format compliance, training-fault repair, and architecture restructuring. GPT-6.3 reached 95.6% mean compliance across five output rules, and across twelve damaged RL runs recovered 78.2% of the lost score against 23.5% for a fixed script; in an 800M model, editing about a thousand weights nearly eliminated post-answer restarts. The same abstract walks back an earlier MATH-500 reasoning gain, attributing much of it to a fixed repetition bug, and says GPT-5.6 failed almost completely without gradients, so the ability reportedly emerged only in recent months. The snippet carries no code, artifacts, hyperparameters, or harness detail, truncates mid-sentence, and the GPT-6.3 and GPT-5.6 labels are not independently verifiable from what is supplied.

rss · Hugging Face Daily Papers · Dec 31, 03:20

**「Why it matters」** The negative result is the sharper part: a reported reasoning improvement shrinks once a repetition bug is accounted for, which is a reminder to check eval deltas for harness-level artifacts before crediting weight edits. The positive results on format compliance and RL fault repair are self-reported in an abstract and have not been reproduced here.

**「What to watch」** What to watch: recovery of 78.2% lost score across twelve damaged RL runs, versus 23.5% for a fixed script, is a concrete baseline to test against — but only once the harness and hyperparameters are published.

**Tags**: `#coding-agent`, `#eval`, `#harness`, `#research`

---

<a id="item-agent-engineer-2"></a>
### [DECAF: budget-aware agent planning on a plan graph](https://huggingface.co/papers/2612.47551) ⭐️ 6.0/10

A Hugging Face Daily Papers entry \(arXiv 2612.47551, dated 31 Dec 2026\) presents DECAF, a plan-graph controller that makes three decisions under one budget: it reserves funds for execution before expanding the graph, prices feasible paths, and asks for repairs when progress falls far enough behind its own predictions. On five benchmarks, DECAF is compared with baselines that received an equal tuning budget. In this comparison, controllers see only public tasks, observations and their own histories, and every online call is charged. DECAF reports lower spend, with native success gains on four benchmarks and a tie on the fifth; in a separate uncapped comparison against fixed-breadth TAPE, it reports a 4.2-point mean accuracy gain at 0.65 times TAPE&\#x27;s token cost. The item had 0 upvotes, and the provided material is abstract-only: the benchmarks are unnamed, and neither the method details nor any code are available.

rss · Hugging Face Daily Papers · Dec 31, 00:00

**「为什么重要」** For anyone building harnesses that plan and then act, the stated tension is concrete: searching for a cheaper plan can consume the budget needed to execute it. DECAF&\#x27;s framing keeps spending inside the controller&\#x27;s accounting, charging every online call and equalizing tuning budgets across baselines, which is stricter than comparing raw accuracy. The reported gains remain unverified, because the supplied material contains only the abstract, with no benchmark names and no implementation.

**「可关注」** 可关注：摘要称，重放 100 个 AppWorld 决策显示选择性修复优于全量重规划。值得注意的对比设计是分开报告 capped 与 uncapped 两组基线。

**Tags**: `#orchestration`, `#eval`, `#agent-planning`, `#cost-control`

---

<a id="item-agent-engineer-3"></a>
### [CodeWorld-Bench：代码到视频管线评测](https://huggingface.co/papers/2612.45348) ⭐️ 5.5/10

Hugging Face Daily Papers 收录 CodeWorld-Bench（2026-12-31，23 赞）。该工作面向代码到视频生成：coding agent 先写场景程序，再由渲染结果引导视频合成。基准把目标镜头的录制画面与可编辑的参考程序配对，覆盖六个任务族；同一镜头的程序渲染同一份 guide，便于用相同条件比较各生成器。Replay 用来检查请求的动作是否发生、相机在采样时刻拍到什么；最终视频分别按任务完成度和与 guide 的保真度评分。评测覆盖 12 种 coding agent 配置和 10 个视频生成器；关于其中 6 个支持直接生成的生成器的说法，在给出的摘要里被截断。目前材料中没有代码链接、结果表或完整方法说明。

rss · Hugging Face Daily Papers · Dec 31, 03:20

**「为什么重要」** 代码到视频这条路线把「写场景程序」和「渲染成视频」两段拆开评分，可以区分任务没有完成和画面偏离 guide 这两类失败。对做 coding-agent harness 的人，它提供了一个把可执行中间产物纳入评测框架的样例；不过只有摘要片段，尚未证实其在真实配置上的区分度。

**「可关注」** 可关注：任务完成度与 guide 保真度分开打分，加上对场景程序做 replay，这类检查观察点可迁移到其他「先产出代码、再产出非代码产物」的 agent 评测；在代码和结果公布前，先不要引用它的数值。

**Tags**: `#eval`, `#coding-agent`, `#benchmark`, `#multimodal`

---

<a id="item-agent-engineer-4"></a>
### [PixelWorld: LLM code emits RGB frames directly](https://huggingface.co/papers/2612.47147) ⭐️ 5.5/10

The Hugging Face Daily Papers entry \(posted 2026-12-31, 21 upvotes\) covers PixelWorld, a training-free &quot;pixel programming&quot; framework: an LLM writes and executes Python code that computes scene dynamics and outputs raw RGB frames directly, with no external physics engine, 3D renderer, or diffusion model. The abstract frames this as a response to hybrid pipelines that decouple 3D simulation from diffusion rendering, where scene construction can distort geometry or materials and the diffusion stage can still alter prescribed motion. The abstract states evaluation &quot;across 9 benchmarks covering physical video&quot; and then truncates; the item contains no benchmark numbers, no code or project link, and no runtime or cost figures.

rss · Hugging Face Daily Papers · Dec 31, 03:20

**「Why it matters」** If the claim holds, code execution would replace both the simulation and rendering stages of the video pipeline, which shifts the reliability question onto code the model writes. That link is stated in the abstract only; no measurements back it up yet.

**「Takeaway」** Watch: whether the 9-benchmark results and any released code appear, since the current entry gives no numbers, failure cases, or per-frame cost to check physical consistency against the diffusion baselines it describes.

**Tags**: `#coding-agent`, `#eval`, `#video-generation`, `#simulation`

---

<a id="item-agent-engineer-5"></a>
### [Pragmatic Engineer collects 80 essays on AI and software building](https://blog.pragmaticengineer.com/how-is-ai-changing-the-way-we-build-software-essays-from-software-engineers/) ⭐️ 5.5/10

The Pragmatic Engineer published a roundup of roughly 80 engineer essays submitted for its fifth-anniversary contest on how AI is changing software building. Neil Kakkar’s “How software engineering changed: a tale of two eras” won the $10,000 grand prize, while six category winners received $2,500 each. The roundup’s stated themes include teams spending 2026 learning to use AI agents, rising PR and code volume, more documentation and refactors, blurred PM, engineer, and designer roles, and few mentions of top-down AI mandates—though the author notes possible self-selection. The post collects practitioner anecdotes rather than toolchain or evaluation data.

rss · The Pragmatic Engineer · Dec 30, 13:10

**「为什么重要」** It offers practitioner-level signal on how agentic coding changes team workflows and role boundaries. The evidence is anecdotal and self-selected, not a benchmark.

**「可关注」** Watch for: essays describing shifts in PR volume, documentation practice, and unblocking behavior as workflow signals—not measured outcomes.

**Tags**: `#coding-agent`, `#workflow`, `#orchestration`, `#practitioner-essays`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Sand.ai 开源视频模型 MAGI-2](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651084024&amp;idx=1&amp;sn=5ad4d020dd93269779be1b3c017ad01c) ⭐️ 5.0/10

据机器之心报道，Sand.ai 于 12 月 29 日开放 MAGI-2 基础模型权重和推理代码。该模型有 4800 亿参数，单次推理激活约 270 亿参数，BF16 主模型权重约 965 GB，支持多模态参考与音画同步生成。报道还称，正式版参数规模是今年 8 月预览版（约 1140 亿）的四倍多，预训练数据扩展至 4 万亿 Token。报道未附官方发布博文，细节以机器之心转述为准。

rss · 机器之心 · Dec 30, 04:00

**「为什么重要」** 同时具备多模态参考、音画同步生成和数千亿参数规模，并开放权重与推理代码的视频模型仍然有限。研究者可在此基础上做推理加速、模型修改和继续训练，不必从零训练基础模型。

**「可关注」** 可关注：4800 亿总参数、单次激活约 270 亿参数、BF16 权重约 965 GB，意味着推理与实验对显存和 GPU 基础设施要求很高，更偏向研究团队和基础设施团队，而非轻量本地部署。

**Tags**: `#model`, `#open-source`, `#industry`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Korgino 送 30 个 Mac 终身 License](https://www.v2ex.com/t/1268781#reply67) ⭐️ 6.0/10

开发者 irvinglove 在 V2EX 发帖，Korgino 此前在 TestFlight 分发，现推出公证版本并正式上架，同时送出 30 个终身 License，先到先得。每个 License 可绑定 3 台 Mac；超出绑定数量时，会移除最先绑定的机器，也可以自行解绑。激活码请在购买页 https://store.sliuu.app/products/korgino 兑换；如果都兑完了，可以在帖里留下邮箱，或通过应用账号页的联系方式联系作者。帖子未说明失效时间。

rss · V2EX Hot · Dec 30, 06:46

**「为什么重要」** 门槛低：30 个终身码直接贴在帖子里，先到先得。Korgino 为纯 Swift 原生应用，支持 40+ 服务和 Ollama 离线运行，官网写明无遥测、无统计，仅保留激活验证所需的传输。

**「可关注」** 可关注：一个码绑 3 台 Mac，超限会移除最先绑定的机器；多机用户需手动解绑。码无标注截止时间，兑完即止。

**Tags**: `#limited-free`, `#promo`, `#license`, `#ai-tool`

---

<a id="item-ai-deals-2"></a>
### [appidge: open-source Mac per-app proxy, 100% off code](https://www.v2ex.com/t/1268737#reply43) ⭐️ 6.0/10

V2EX user jojow released appidge, a Mac tool that routes traffic per app, described as Proxifier-like and built because configuring proxies one tool at a time was tedious and Proxifier was paid and opaque. The author open-sourced the full stack: the website, the macOS app, the Creem payment integration, and the Cloudflare deployment. Advertised features include a no-trace mode, per-app call-chain visibility, abnormal-traffic notifications, no performance or user-behavior reporting, and published CPU, memory, and latency benchmarks. The post offers 10 coupons at 100% off with code 100OFF10; no expiry date is stated, and availability is limited to 10 uses.

rss · V2EX Hot · Dec 30, 04:29

**「为什么重要」** The stated pain point is local tooling: configuring proxies for coding agents such as Codex and Claude, and knowing whether the processes those agents spawn actually go through the proxy. The source is public, so the routing logic and the absence of telemetry can be checked directly rather than taken on trust.

**「可关注」** 可关注：the discount is 10 coupons at 100% off with code 100OFF10, published in the thread with no expiry given, so validity needs to be checked before relying on it. The tool targets Mac users who need per-app proxy routing for agent workflows; benchmarks are self-published by the author.

**Tags**: `#promo`, `#coupon`, `#limited-free`, `#open-source`

---
{% endraw %}
