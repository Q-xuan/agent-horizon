---
layout: default
title: "Horizon Summary: 2026-12-30 (EN)"
date: 2026-12-30
lang: en
---

{% raw %}
> From 183 items, 8 important content pieces were selected

---

**Agent Harness Architecture**
1. [OpenCode v2.7.0 发布](#item-harness-arch-1) ⭐️ 8.8/10
2. [OpenAI 2025 developer retrospective: agent-native APIs and Codex](#item-harness-arch-2) ⭐️ 5.8/10

**AI Agent Engineer**
1. [Deepgram 语音基准：p95 首答 1.5 秒](#item-agent-engineer-1) ⭐️ 6.5/10
2. [Apple Silicon 本地多路采样成本实测](#item-agent-engineer-2) ⭐️ 6.0/10
3. [Inspect AI 0.3.299 release](#item-agent-engineer-3) ⭐️ 5.5/10
4. [FocalRL：局部修复长程信用分配](#item-agent-engineer-4) ⭐️ 5.5/10
5. [CodeWorld-Bench 评测代码生成视频管线](#item-agent-engineer-5) ⭐️ 5.5/10

**AI Daily**
1. [Mythos 模型揪出 27 年前 OpenBSD 漏洞](#item-ai-daily-1) ⭐️ 5.8/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [OpenCode v2.7.0 发布](https://github.com/anomalyco/opencode/releases/tag/v2.7.0) ⭐️ 8.8/10

OpenCode v2.7.0 reworks the tool surface and permission model. The standalone \`webfetch\` tool is removed: web fetching now runs through Code Mode \`fetch\(\)\`, still gated by the \`webfetch\` permission, and the built-in \`explore\` agent allows \`execute\` by default. Scripts can call allowlisted internal routes with \`fetch\(&quot;opencode:///api/...&quot;\)\` under a new \`opencode\_api\` permission, which the built-in \`plan\` agent denies by default. Subagents now wait for their background work before reporting, \`persistent: true\` keeps long-running servers alive afterward, and compaction checkpoints retain subagents and active jobs.

github · github-actions\[bot\] · Dec 29, 08:51

**「设计要点」** Permission checks turn route- and capability-scoped: \`opencode\_api\` matches the specific route pattern, cross-directory targets fall through to \`external\_directory\`, and session/worktree tools enforce new checks such as \`edit\` on \`worktree\_create\`. Code Mode shell commands default to a 10-minute timeout \(pass \`0\` to disable\), \`fetch\` accepts an \`AbortSignal\`, and SSE streams now carry events up to 64 MiB.

**「改了什么」** \`opencode\_api\` replaces the old \`shell\` rules for \`opencode api\`, so restricted \`shell\` setups and locked-down custom agents need an explicit rule; custom agents denying \`execute\` must allow it to fetch URLs directly. The flags \`subagent\_join\`, \`codemode\_shell\_timeout\`, \`opencode\_api\`, \`compaction\_jobs\`, and \`litellm\_gateways\` are always on, and leftover \`experimental.&lt;flag&gt;\` entries are ignored, so \`false\` opt-outs no longer apply. Git project IDs are normalized for mixed-case remotes and userless SCP remotes, migrating sessions, automations, and saved permissions; \`opencode api\` no longer appends a trailing newline when stdout is not a TTY, and custom provider/model \`headers\` override default auth and \`content-type\` headers.

**Tags**: `#tools`, `#permissions`, `#subagents`, `#runtime`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [OpenAI 2025 developer retrospective: agent-native APIs and Codex](https://developers.openai.com/blog/openai-for-developers-2025) ⭐️ 5.8/10

OpenAI&\#x27;s developer blog recaps 2025 as the year its stack turned agent-native, with no version-level engineering detail. The retrospective points to three pillars: reasoning models folded into the GPT-5.x line \(GPT-5.2-Codex the default for code generation, review, and repo-scale reasoning\), multimodal endpoints extended to audio, image, video, and PDF via the Realtime API \(GA\), GPT Image 1.5, and Sora 2 with a \`v1/videos\` endpoint, and agent building blocks — Responses API, open-source Agents SDK, and AgentKit — plus the open-source Codex CLI, web/cloud, and IDE surfaces. It also carries a September 5, 2026 update: the Codex MCP server has been removed, so the earlier path of orchestrating Codex from the Agents SDK by running the CLI as an MCP server no longer applies.

rss · OpenAI Developer · Dec 30, 00:00

**「Design notes」** The Response API layer is where the agent machinery sits: multi-modal in/out, reasoning controls and summaries, tool calls during reasoning, and a Conversations API for durable threads and replayable state, with hosted primitives for web search, file search \(vector stores\), and a sandboxed Code Interpreter. On the Codex side the harness depends on sandboxing and approval modes to keep humans in the loop, \`AGENTS.md\` for repo-level instruction, and MCP for third-party tools and context.

**Tags**: `#tools`, `#runtime`, `#planning`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Deepgram 语音基准：p95 首答 1.5 秒](https://latent.space/p/dailygram/) ⭐️ 6.5/10

Latent.Space 采访 Deepgram 开源负责人、Daily 联合创始人 Kwindla Hultman Kramer，他围绕 AI Engineer World&\#x27;s Fair 的会场问询场景搭了一套语音 agent 基准，代码开在 \`github.com/kwindla/aiewf-eval\`。目标是在第 95 百分位把首个答案 token 压进 1.5 秒；材料称部分准确率最高的模型达不到这条线，而且首个 token 出现后，调用方还要再等第一段音频。评测同时覆盖被打断和噪声环境：播客提到电话中途暂停不能像 coding agent 那样压缩上下文，以及救护车经过时转写文本看上去正常、但调用方是否听清答案仍需单独检验。

rss · Latent Space · Dec 29, 21:57

**「为什么重要」** 语音 agent 的时延预算通常按端到端首段音频算，这套基准把它拆到 p95 首答 token，并把打断与噪声鲁棒性放进同一评测。材料未给出具体模型的对比数字，因此只能确认指标口径与仓库，不能确认差距大小。

**「可关注」** 可关注：首答 token 与首段音频之间的空隙要单独计量；电话场景没有停下来压缩上下文的时间，打断和噪声测试应作为常规项进入语音 agent 的评测集。

**Tags**: `#eval`, `#observability`, `#voice-agents`, `#latency`, `#benchmark`

---

<a id="item-agent-engineer-2"></a>
### [Apple Silicon 本地多路采样成本实测](https://huggingface.co/papers/2612.40754) ⭐️ 6.0/10

Hugging Face Daily Papers 收录的一篇论文在 Apple Silicon 笔记本上实测 test-time scaling 的成本结构。测试覆盖 Qwen3 与 DeepSeek-R1-Distill 的 11 组配置（0.6B–14B 参数），在较难的 MATH 题上，8 路并行采样耗时只有单次采样的 2.7–6.1 倍，并非 8 倍，论文把原因归为权重读取占主导。在 Qwen3 上，如果按实际耗时（墙钟时间）相等来比较，多数投票仍是用时最低效的选择：在完整 MATH-500 与 GPQA-Diamond 上，更大的模型或更长的 CoT 更划算。作者据此提醒，在大量请求分摊权重读取的服务场景中总结出的成本模型（如 Kinetics）未必适用于本地。证据覆盖面窄：测试基准是封闭式基准，设备限于个人设备，也没有代码发布。

rss · Hugging Face Daily Papers · Dec 30, 00:00

**「为什么重要」** 「并行采样成本近似线性」这一判断，建立在权重读取可被多请求分摊的服务假设上。本地设备上权重读取占主导，因此并行采样的实际成本会更低，harness 中并行采样与更长推理之间的取舍也随之改变。

**「可关注」** 可关注：本地推理中，8 路并行采样的实测代价为 2.7–6.1 倍，并非 8 倍；但该数字来自 0.6B–14B 小模型与 MATH/GPQA 这类封闭式基准，能否迁移到 agent 场景尚未验证。

**Tags**: `#eval`, `#orchestration`, `#memory`, `#test-time-scaling`

---

<a id="item-agent-engineer-3"></a>
### [Inspect AI 0.3.299 release](https://github.com/UKGovernmentBEIS/inspect_ai/releases/tag/0.3.299) ⭐️ 5.5/10

Inspect AI 0.3.299 \(2026-12-29\) makes local atomic log writes fail when the target path is a symlink, instead of writing through to the linked file. On Linux and macOS the same applies to \`logs.json\`, \`eval-set.json\`, \`.eval-set-id\`, \`listing.json\` and embedded viewer files; several other writes, including streamed log conversion and uncompressed files written with \`fs\_options\`, are unchanged. The release also makes \`grouped\(\)\` raise \`ValueError\` for metrics declared with \`@metric\(scores=&quot;unreduced&quot;\)\`, refuses \`eval\_retry\(\)\` and \`inspect score\` on logs whose saved MCP config has redacted credentials \(\`TASK\_IDENTIFIER\_VERSION\` is now 6\), and removes the \`web\_search\(&quot;google&quot;\)\` provider.

github · github-actions\[bot\] · Dec 29, 21:36

**「为什么重要」** It turns a silent symlink-following write path into an explicit error for pipeline owners, and changes how metrics consume per-epoch scores under \`grouped\(\)\`. Both affect existing eval setups, though only those using symlinked output paths or unreduced custom metrics.

**「可关注」** 可关注：audit log and eval-set output paths for symlinks before upgrading, and check custom metrics using \`scores=&quot;unreduced&quot;\` with \`grouped\(\)\`.

**Tags**: `#eval`, `#harness`, `#permissions`, `#observability`

---

<a id="item-agent-engineer-4"></a>
### [FocalRL：局部修复长程信用分配](https://huggingface.co/papers/2612.37570) ⭐️ 5.5/10

Hugging Face Daily Papers 收录预印本《Focal Credit Assignment for Ultra Long-Horizon Agentic Reinforcement Learning》，提出 FocalRL。作者用策略梯度分析指出，GRPO 给整条轨迹的所有动作分配同一优势值，与理想的动作级信用存在两处偏差：来自前序历史的价值漂移，以及后续交互中的随机性；实证观察显示，剧烈价值变化只集中在少数动作上。FocalRL 据此先由 LLM 定位器找出关键动作，再做局部动作修复。摘要在此处截断，材料未给出基准数字、代码或复现材料，该条目目前有 4 个赞同。

rss · Hugging Face Daily Papers · Dec 30, 00:00

**「为什么重要」** 如果结论成立，长程 Agent 的 outcome-based RL 可以直接少改动作，而不是重新加权整条轨迹，这为 GRPO 一类方法提供了明确的问题描述。但本次只看到机制分析与方法设想，没有训练结果支撑，暂不足以改变现有的 harness 或评测做法。

**「可关注」** 可关注：LLM 定位器本身要进 RL 训练循环，多一层推理开销和一个新的失败点；局部修复能否优于轨迹级优势分配，材料里没有数据。

**Tags**: `#orchestration`, `#agentic-rl`, `#credit-assignment`, `#long-horizon`, `#eval`

---

<a id="item-agent-engineer-5"></a>
### [CodeWorld-Bench 评测代码生成视频管线](https://huggingface.co/papers/2612.45348) ⭐️ 5.5/10

Hugging Face Daily Papers 收录 CodeWorld-Bench，一个面向代码到视频管线的端到端评测基准，覆盖六类任务。每条样本把目标镜头的录制视频与可编辑的场景程序配对：程序渲染出统一 guide，供同一镜头下比较不同视频生成器；回放帧用于检查请求的动作是否发生，以及相机在采样时刻拍到什么。评测把成片拆成任务满足度与对 guide 的忠实度两项单独打分，涉及 12 组 coding agent 配置与 10 个视频生成器。页面摘要在「支持直接生成的 6 个生成器」处截断，未给出结果数据；该条目是 2 个赞的 HF 论文列表，编号 2612.45348 无法确认为标准 arXiv ID，也未提及代码或数据发布。

rss · Hugging Face Daily Papers · Dec 30, 00:00

**「为什么重要」** 已发生的变化是把代码产物的检查与成片评价拆成两层：先用程序渲染和回放帧核对动作与镜头，再给视频打分。这套打分结构对做 agent 评测的人可直接借用，但基准本身是否站得住，仍要看论文没有展示的结果数据。

**「可关注」** 可关注：给 coding agent 的中间产物单独设检查点，再评下游生成质量，两项分数分开记，避免只看最终画面。

**Tags**: `#eval`, `#coding-agent`, `#benchmark`, `#video-generation`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Mythos 模型揪出 27 年前 OpenBSD 漏洞](https://blog.github.com/security/niels-provos-on-bcrypt-honeypots-ai-agents-and-imagining-how-things-go-wrong/) ⭐️ 5.8/10

In an interview published on the GitHub blog, Niels Provos says Anthropic&\#x27;s Mythos model found a serious vulnerability in OpenBSD that traces to his own November 1998 commit adding TCP selective and forward acknowledgements. The bug stayed undiscovered for 27 years; Provos says anyone who knows about it &quot;can bring any of these machines down with just a packet.&quot; The finding is relayed secondhand in the interview, with no Anthropic primary link, model details, or disclosure timeline given.

rss · GitHub Blog · Dec 29, 16:00

**「为什么重要」** A frontier model surfacing a 27-year-old flaw in a security-focused OS is a concrete data point for whether AI agents can find latent bugs in code nobody has reviewed for decades. The interview also makes the limits plain: it reports the outcome, not how the model found the bug.

**「可关注」** 可关注：code age is not a safety signal. A remote DoS in a 1998 commit sat in OpenBSD for 27 years, so old, widely deployed code deserves the same scrutiny as new code.

**Tags**: `#model`, `#lab`, `#industry`, `#security`

---
{% endraw %}
