---
layout: default
title: "Horizon Summary: 2026-12-20 (EN)"
date: 2026-12-20
lang: en
---

{% raw %}
> From 155 items, 4 important content pieces were selected

---

**Agent Harness Architecture**
1. [pydantic-ai v2.83.0 发布](#item-harness-arch-1) ⭐️ 6.8/10
2. [google-gemini/gemini-skills 登上 GitHub 趋势榜](#item-harness-arch-2) ⭐️ 5.5/10

**AI Agent Engineer**
1. [Live-duplex models: GPT-Live-1.2, Gemini, Inkling](#item-agent-engineer-1) ⭐️ 5.5/10

**AI Deals**
1. [AIask 上线 Gemini Helium，回帖 ID 领试吃额度](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [pydantic-ai v2.83.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.83.0) ⭐️ 6.8/10

pydantic-ai v2.83.0 lands a batch of incremental harness changes, not an architectural rewrite. Guardrails decisions now record spans through the shared telemetry helpers and name the deciding guard, and \`DetectLoops\`, \`ToolBudgets\`, \`WrapUpAtLimits\`, \`RequireVerification\`, \`PromptInjectionDefender\`, \`Permissions\`, \`PlanMode\`, \`Memory\`, \`Skills\` and \`ComputerUse\` route their decision spans through \`ctx.instrumentation\`. Tooling and provider behavior shift in a few concrete spots: \`InstructionPart\(on\_change=&\#x27;append&\#x27;\)\` appends \`ManagedPrompt\` changes, \`CodeMode\`&\#x27;s \`max\_duration\_seconds\` now warns when a durable engine replays orchestrator code, and mid-conversation system prompts go to Gemini 4 as \`system\_input\` steps on \`GoogleInteractionsModel\`. Pax&\#x27;s \`auto\` permissions can ask the run&\#x27;s model about calls the rules leave undecided via \`Permissions\(review=...\)\`.

github · dsfaccini · Dec 19, 13:25

**「Design notes」** Capabilities get \`on\_activate\` / \`on\_deactivate\` hooks that also fire for mid-run loads, typed per-run state via \`CapabilityState\`, a \`get\_state\(\)\` hook sending keyed state as \`StatePart\` changes the model sees, and \`ctx.unload\_capability\(\)\` for unloading during a run; \`RunContext.attributed\_capability\_id\` is now public read-only. Authority moves to a path-to-level mapping on \`AuthorityWorkspace\`, \`LocalWorkspace\` and the harness workspace capabilities \(\`path\_authority\` deprecated\), with \`Skills\` and disk sub-agents read from a \`&\#x27;user&\#x27;\` workspace and MCP servers at \`&\#x27;none&\#x27;\` authority exposed as framed data through bridge tools rather than instructions.

**「What changed」** New public surface: \`ClaudeAgentModel\` runs Pydantic AI agents through Claude Code, \`Agent37Sandbox\` backs persistent Harness workspaces, and \`Transcriber\` / \`TranscriptionModel\` add batch speech-to-text. Model support adds \`gemini-decision-2\` and \`gemini-helium\` on \`GoogleModel\` and \`GoogleInteractionsModel\`, plus image input on \`TypeSafeModel\`; \`pax sessions compact\` compacts pre-v2.58 inline step snapshots.

**Tags**: `#tools`, `#permissions`, `#runtime`, `#eval`

---

<a id="item-harness-arch-2"></a>
### [google-gemini/gemini-skills 登上 GitHub 趋势榜](https://github.com/google-gemini/gemini-skills) ⭐️ 5.5/10

The official \`google-gemini/gemini-skills\` repository appeared on GitHub Trending Daily. It describes a library of reusable skills covering the Gemini API, SDK, and model/agent interactions. The stated motivation is the knowledge cutoff: models are trained at a fixed point and miss newly launched libraries and evolving best practices. The feed carries only the README abstract, so no code paths, skill format spec, versioning, or harness integration details are available.

rss · GitHub Trending Daily · Dec 20, 02:02

**Tags**: `#tools`, `#memory`, `#mcp`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Live-duplex models: GPT-Live-1.2, Gemini, Inkling](https://latent.space/p/ainews-gpt-live-1-2/) ⭐️ 5.5/10

Latent Space 的 AINews 汇总三天内三场 live-duplex 发布：Google Gemini 4 Live 与 Live Translate（Dec 2，称首音频时延 0.39s，比 3.8 Live 快 3 倍以上），Gemini Live Duplex 1 在 Artificial Analysis 语音到语音榜排第一（90.9），同期商业版 Live 1 支持 70+ 语言与 2,000+ 音色（Dec 16）；Thinking Machines 的 Inkling Interaction 为 410B 总参、11.6B 激活，美国区 playground 每天 15 次六分钟会话，API 仅限设计伙伴（Dec 17）。GPT-Live-1.2 把 GPT-Live-1 的全双工音频扩展到视频：系统卡称实时前端看、听、说，无直接工具权限，把请求交给后端推理模型，并新增 \`speech\_eagerness\` 控制插话倾向。委派可带最多 8 帧采样视频与 15 秒近期音频（后者需显式开启）；上下文用到 128K 窗口的 90% 时，会换上新语音引擎并保留最多 8,192 tokens 对话历史，此前视频帧丢失。Artificial Analysis 估算每小时输入音频成本：Meta Muse Realtime Voice $1.41、Gemini Live 1 $3.59、Gemini 4 Live $4.15、GPT-Live-1.2（Astra High）$7.50、Gemini Live Duplex 1（Medium）$8.12；OpenAI 基础会话价为音频 $3/小时、带视频 $4.20/小时、standby $1.20/小时，后端推理与工具另计。该条目是聚合摘要，事实来自厂商公告与榜单，未给方法学或复现细节。

rss · Latent Space · Dec 19, 06:17

**「为什么重要」** 这类实时音视频模型正把「对话」和「后台任务」拆成两层：前端负责看听说，后端 harness 保留工具与推理，应用决定中断时是否取消任务。榜上每小时成本从 $1.41 到 $8.12，跨度远超时延差异，预算会先于基准分数影响选型。

**「可关注」** 可关注：上下文到 90% 触发的切换会丢掉早先视频帧，只留最多 8,192 tokens 历史；长会话需要的视觉状态得由应用自己存。若接入自有 agent harness，画面里发生的事和用户的打断都不再由模型自行收拾，取消与恢复逻辑写在应用侧。

**Tags**: `#multimodal`, `#realtime-voice`, `#eval`, `#benchmarks`, `#coding-agent`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [AIask 上线 Gemini Helium，回帖 ID 领试吃额度](https://www.v2ex.com/t/1265868#reply14) ⭐️ 5.0/10

V2EX 用户 tianmenshan 发帖推广 AIask（aiask.me）上线的新模型 Gemini Helium。领取方式：新老用户在该帖下回复自己的用户 ID，ID 位于网页左上角 LOGO 旁。官方标价按次计费为 $0.00874/次，按量计费为输入 $0.1725/M、输出 $0.8625/M、缓存命中 $0.008625/M。帖子另列两个推荐分组：「可用sol」GPT-跑量 1，倍率 0.006x；「赶工神器」GPT\_Codex\_Ultrafast\_极速组\_8x 速度，倍率 0.055x。试吃额度的金额、有效期、是否限新用户或需绑卡，帖中均未说明。

rss · V2EX Hot · Dec 19, 03:09

**「Why it matters」** 领取前不用充钱，先跑几轮即可比对按次与按量两种计费的差别。帖子里唯一的质量材料是一张 IQ 测试截图，模型来源与合规性无法从帖子核对。

**「What to watch」** 可关注：这是一条平台自荐的推广帖，试吃额度的金额和有效期未公布。是否值得投入取决于领取后实际能跑多少次；在应用到正式项目之前，请先自行验证输出质量。

**Tags**: `#credits`, `#promo`, `#free-tier`, `#api`

---
{% endraw %}
