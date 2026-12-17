---
layout: default
title: "Horizon Summary: 2026-12-18 (EN)"
date: 2026-12-18
lang: en
---

{% raw %}
> From 204 items, 18 important content pieces were selected

---

**Agent Harness Architecture**
1. [OpenCode v2.6.0 换掉 Electron](#item-harness-arch-1) ⭐️ 8.8/10
2. [google/adk-python v2.17.0 released](#item-harness-arch-2) ⭐️ 8.3/10
3. [MCP TypeScript SDK 2.6.0 adds experimental Events and Tasks extensions](#item-harness-arch-3) ⭐️ 8.3/10
4. [openai/plugins hits GitHub trending](#item-harness-arch-4) ⭐️ 6.0/10

**AI Agent Engineer**
1. [Nemotron 3.5 Decision 预测交接时机](#item-agent-engineer-1) ⭐️ 8.8/10
2. [SmolSwarm 开源自蒸馏协作配方](#item-agent-engineer-2) ⭐️ 8.3/10
3. [Molmo 3 接地能力接入 vLLM](#item-agent-engineer-3) ⭐️ 7.3/10
4. [Mistral releases 5 Nano and Flash](#item-agent-engineer-4) ⭐️ 7.0/10
5. [LangChain 谈内部运行 Agent 经验](#item-agent-engineer-5) ⭐️ 7.0/10
6. [opencode v2.6.0 改用 Rune 客户端](#item-agent-engineer-6) ⭐️ 6.0/10
7. [BOXBOX 递归自改 harness](#item-agent-engineer-7) ⭐️ 6.0/10
8. [VideoFoundry: a self-evolving agentic data engine for video LLMs](#item-agent-engineer-8) ⭐️ 6.0/10
9. [Toy Challenge 提出 107 项视觉 Agent 基准](#item-agent-engineer-9) ⭐️ 6.0/10
10. [Anthropic publishes Claude Conjectures catalog](#item-agent-engineer-10) ⭐️ 5.8/10

**AI Daily**
1. [Anthropic 开放 Conjectures 目录](#item-ai-daily-1) ⭐️ 9.3/10
2. [Claude EFS zero data retention opens to public beta](#item-ai-daily-2) ⭐️ 8.3/10
3. [LiteRT gains desktop NPU backends](#item-ai-daily-3) ⭐️ 8.3/10
4. [Claude adds quick write and live translation](#item-ai-daily-4) ⭐️ 7.8/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [OpenCode v2.6.0 换掉 Electron](https://github.com/anomalyco/opencode/releases/tag/v2.6.0) ⭐️ 8.8/10

OpenCode v2.6.0 replaces Electron with a native Rust runtime on Rune, for both the desktop app and the embedded Web UI. The release presents it as up to 100× faster, using as little as 40 MB CPU and 90 MB GPU in Windows Task Manager, with installers up to 40% smaller; it also migrates v2.5.1 data automatically. The release also ships experimental Psychoscript GUI plugins: zero-build \`.js\` plugins described by a \`plugin.toml\` manifest, installed with \`opencode plugin add\`, with permission approval and \`--plugin-hot\` live reload. Other changes: an automations workbench that supports editing automations in place, auto-compaction thresholds aligned with Anthropic and OpenAI defaults, and a default subagent nesting depth of 2. Breaking: the \`beta\` desktop channel is retired, only \`latest\` and \`dev\` publish, and existing GUI plugins need an update.

github · github-actions\[bot\] · Dec 17, 08:44

**「设计要点」** Desktop and the embedded Web UI now share one Rune runtime, with no Chromium at launch. GUI plugins run on the same contract that built-in browser, terminal, and review plugins use, and load only from the local sidecar. Imports must move from \`@opencode/plugin/gui\*\` to \`@opencode/plugin/gui-experimental/\*\`, and \`GET /api/plugin/gui\` now returns local paths instead of \`code\`; \`server\` and \`tui\` entrypoints keep working. When the \`browser\` feature is enabled, the app downloads a ~134–186 MB browser engine in the background shortly after launch; this download is paused on metered or Low Power connections on Windows and macOS, but not on Linux. Subagents can now delegate to their own subagents, with a default nesting depth of 2, and \`general\` may spawn child subagents. Local sessions can create other sessions and message them without a flag.

**「改了什么」** Against v2.5.1: Electron/SolidJS shell is gone, legacy sidebar, Inbox layout, and old tab grouping are removed in favor of Tabs and a Pinned/Recent sidebar, and web links open in the OS browser by default \(Shift-click or the right-click menu opens them in OpenCode&\#x27;s browser\). \`generate\_image\` accepts up to 16 reference images \(was 8\) plus \`aspect\` and \`resolution\` \(\`1K\`, \`2K\`, \`4K\`\), and keeps every returned image instead of only the first. The 30-second cap on automations is removed, so automations can set an optional \`timeout\`, and automations can be edited in place without losing history or state. Auto-compaction fires near 367k tokens for 1M-context Claude models \(was 850k\) and caps GPT-6.1+ Sol/Terra at Codex&\#x27;s 500k window on direct OpenAI keys; config can opt out.

**Tags**: `#runtime`, `#tools`, `#permissions`

---

<a id="item-harness-arch-2"></a>
### [google/adk-python v2.17.0 released](https://github.com/google/adk-python/releases/tag/v2.17.0) ⭐️ 8.3/10

google/adk-python v2.17.0 \(2026-12-15\) batches classification in \`ClassifierNode\`, packing multiple questions — including dynamic ones and custom routing — into a single call, and authenticates \`GeminiDecisionsClassifier\` against the Vertex AI Decisions API with IAM/ADC \(\`vertexai=True\`\). \`to\_mcp\_server\` now exports full ADK \`App\` instances as MCP servers, and \`include\_output\_schema\` on \`McpTool\`, \`McpToolset\`, and \`McpToolsetConfig\` suppresses oversized MCP output schemas. \`RunConfig.enable\_live\_context\_updates\` \(on by default\) rebuilds and pushes updated system instructions and tools to active Gemini Live sessions on state change or turn end, without reconnecting; \`FsspecArtifactService\` adds \`get\_authenticated\_url\` and \`get\_signed\_url\`, and \`BaseEnvironment.release\(\)\` destroys session- or user-scoped resources. Late-turn multi-agent overhead drops 9–16%, and OpenAI SDK 3.x is now allowed.

github · gao-yuhan · Dec 17, 00:11

**「Design notes」** Permission boundaries moved out of mutable session state: \`AgentEngineSandboxCodeExecutor\` keeps sandbox bindings in per-instance memory, so pre-seeded \`session.state\[&\#x27;sandbox\_name&\#x27;\]\` is ignored and auto-created sandboxes are no longer shared across processes or replicas. \`ModelArmorPlugin\` withholds partial SSE chunks when output screening is configured and emits only the aggregated final response after screening.

**「What changed」** Both classifier backends default to \`gemini-decision-2\`; A2A file URIs are denied by default and become a text placeholder \(nested URIs in \`FunctionResponse.parts\` are stripped\) unless \`FileUriPolicy.allow\_prefixes\(...\)\` or \`allow\_all\(\)\` is set; \`LlmAgent\` OAuth2 resume now requires echoing \`oauth2.state\` from \`adk\_request\_credential\` or the OAuth redirect callback. \`FsspecArtifactService\` needs \`gcsfs &gt;= 2026.12.0\` for \`gs://\` saves, \`GkeCodeExecutor\(executor\_type=&quot;sandbox&quot;\)\` targets \`k8s-agent-sandbox &gt;= 0.5,&lt;2\` with \`sandbox\_warmpool\` replacing the deprecated \`sandbox\_template\`, and \`@a2a\_experimental\` is deprecated.

**Tags**: `#mcp`, `#tools`, `#runtime`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [MCP TypeScript SDK 2.6.0 adds experimental Events and Tasks extensions](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol/client%402.6.0) ⭐️ 8.3/10

modelcontextprotocol/typescript-sdk ships @modelcontextprotocol/client@2.6.0 with two experimental extensions reachable through new \`ext/\*\` subpaths; package root exports are unchanged and both may break in a minor release. The Events extension \(SEP-3415\) adds \`@modelcontextprotocol/server/ext/events\` with \`EventsExtension.registerEvent\(name, definition\)\`, returning a handle exposing \`update\(\)\`, \`remove\(\)\`, \`terminate\(\)\` and \`emit\(\)\` for emit-only types, and serves \`events/list\`, \`events/poll\`, \`events/stream\`, \`events/subscribe\` and \`events/unsubscribe\` on every \`McpServer\` that lists it in \`extensions\`. The client side adds \`EventsClientExtension\` with \`list\(\)\`, \`subscribe\(\)\` and \`createWebhookHandler\(\)\`, plus \`verifyWebhookRequest\(\)\` and \`generateWebhookSecret\(\)\`; a subscription prefers webhook, then push, then poll. Events run on protocol 2026-07-28 only, and \`notifications/events/list\_changed\` is not included. The release also lands the MCP Tasks extension \(\`io.modelcontextprotocol/tasks\`\) as server, client and core \`ext/tasks\` subpaths, with \`TasksExtension\(store\)\` serving \`tasks/get\`, \`tasks/update\` and \`tasks/cancel\` and \`TasksClientExtension\` exposing \`callTool\`, \`waitFor\` and the rest.

github · github-actions\[bot\] · Dec 17, 18:51

**「设计要点」** Clients now send \`Mcp-Name\` on \`events/poll\`, \`events/stream\`, \`events/subscribe\` and \`events/unsubscribe\`, and \`createMcpHandler\` requires it on 2026-07-28 \(400 / -32020 when missing or mismatched\), whether or not the server serves Events — SDK clients up to 2.5.0 do not send it, so self-hosted handlers should upgrade clients first. Webhook delivery turns on when \`webhookTtlMs\`, \`webhookSender\` and \`getPrincipal\` are all set; \`webhookRetryDelaysMs\` defaults to 5 seconds, 30 seconds, 2 minutes and 5 minutes, \`nodeWebhookSender\(\)\` requires \`https\`, resolves the host per send, refuses IANA special-purpose addresses and gives up after 5 seconds. With several replicas sharing a \`WebhookSubscriptionStore\`, \`emit\(\)\` reaches push streams and the poll buffer only on the emitting process, the webhook \`check\` loop may run on more than one replica, and \`maxSubscriptions\` plus endpoint verification limits are counted per process. Tasks are bound to the creating request&\#x27;s principal \(by default the OAuth client id plus token subject\), and a tool&\#x27;s \`scopeChallenge\` is not re-run on \`tasks/\*\`.

**「改了什么」** Relative to 2.5.0: new \`server/client/core ext/events\` and \`ext/tasks\` subpaths; \`Mcp-Name\` added to the four Events methods; \`McpServer\` no longer validates a non-final tool result such as a task handle against the tool&\#x27;s \`outputSchema\`. Patch changes make \`readResource\(\)\` and the list methods refetch a cached result, including from a shared \`responseCacheStore\`, when the HTTP transport&\#x27;s \`authProvider\` returns a different token on a live connection — so \`token\(\)\` is called on cache hits, and a slow or failing provider delays or fails the call. Clients sharing a cache store stop reusing each other&\#x27;s results after a token change unless \`cachePartition\` is set; \`&\#x27;public&\#x27;\` results are unaffected.

**Tags**: `#mcp`, `#runtime`, `#protocol`, `#streaming`

---

<a id="item-harness-arch-4"></a>
### [openai/plugins hits GitHub trending](https://github.com/openai/plugins) ⭐️ 6.0/10

openai/plugins, an official OpenAI repository, appeared on GitHub trending: a curated collection of Codex plugin examples. Each plugin sits under plugins/&lt;name&gt;/ with a required \`.codex-plugin/plugin.json\` manifest and optional companion surfaces — \`skills/\`, \`.app.json\`, \`.mcp.json\`, plugin-level \`agents/\`, \`commands/\`, \`hooks.json\`, \`assets/\`. A default marketplace lives at \`.agents/plugins/marketplace.json\` pointing at the standard \`plugins/\` directory, with a separate marketplace for API key login users \(source text truncated\). The listing carries no version number, release notes, or hook/permission semantics.

rss · GitHub Trending Daily · Dec 17, 23:00

**「设计要点」** The extension model is manifest-first: one \`plugin.json\` declares the plugin, and capability surfaces \(skills, MCP servers, agents, commands, hooks\) attach as sibling files or directories. Distribution is decoupled into a marketplace index file, so a plugin directory can be registered by any marketplace manifest rather than discovered by convention alone.

**Tags**: `#tools`, `#mcp`, `#subagents`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Nemotron 3.5 Decision 预测交接时机](https://huggingface.co/blog/nvidia/nemotron-decide-handoff) ⭐️ 8.8/10

NVIDIA 报告称，在 Switchyard 中把微调后的 Nemotron 3.5 Decision 用作交接分类器，使 coding agent 的 actor API 开销在 Terminal-Bench 2.1 上降低 44.2%，解题率基本持平（两轮共 89 题中平均解出 70 题，单用强模型为 69 题）；在 DeepSWE 1.1 上开销降低 39.0%，解题率下降 2.95 个百分点（66.08% 对 69.03%）。做法是让一个教师模型审查 1,338 个 SWE-rebench 任务上的 1,727 条轨迹，标出最早可交接的轮次；经 LoRA 微调后，在 52,260 条正负各半的训练样本上，验证集准确率从 76.00% 升到 86.95%。READY 阈值取 0.9 时，高效模型承担了 72.9% 的请求，只占 15.4% 的 actor 开销。该 LoRA adapter 训练于内部版本的 Nemotron 3.5 Decision，基座权重与公开版本不同；READY 分数是可调阈值，不是校准过的正确率概率。

rss · Hugging Face Blog · Dec 17, 22:51

**「为什么重要」** 如果这些数字能在 NVIDIA 自己的环境之外复现，那么只看截至当前轮的轨迹，一个小决策模型就足以判断昂贵模型何时可以退场，省的是 harness 层面的钱，actor 模型本身不用改。微调前后决策准确率差 10.9 个百分点，也说明收益来自用交接标签训练，而不是基座模型的零样本判断。

**「可关注」** 可关注：每个训练样本只用当前轮为止的任务与历史，更早的决策一律填 NOT\_READY，模型因此能学会在被错过首个时机后仍识别出交接点；若自建同类判定器，样本格式可以照搬。阈值则必须按自己的负载重新调，0.9 是在 113 个 DeepSWE 任务上选出来的。

**Tags**: `#coding-agent`, `#orchestration`, `#eval`, `#harness`

---

<a id="item-agent-engineer-2"></a>
### [SmolSwarm 开源自蒸馏协作配方](https://huggingface.co/blog/smolswarm) ⭐️ 8.3/10

Hugging Face 于 12 月 17 日发布 SmolSwarm：一套开源配方，用自蒸馏把 Qwen3.5-9B 微调成通过共享消息板协作的 agent，并在最多 16 个 agent 的 swarm 上评测数学任务。作者称，4 个后训练 agent 的准确率与 16 个基座模型 agent 相当，token 消耗明显更少；训练只用 4 agent 队伍，扩展到 16 agent 后收益仍在，在最难的 AoPS 题目上，训练版与基座的准确率差距为 11.2 个百分点。配方开源 SmolSwarm-9B、成功协作轨迹数据集、训练与评测代码，以及可在终端运行 swarm 的 Pi Swarm 扩展；执行框架沿用为 PyBot 开发的 Legion，此前 1,000 个 agent 构建 PyBot 消耗近 50 万亿 token。评测以 Team@k 为主指标，并给出固定推理速度下的 derived latency；原文在协作动态指标处截断，完整实验数据尚未看到。

rss · Hugging Face Blog · Dec 17, 00:00

**「为什么重要」** 多 agent swarm 的成本大头在 token，SmolSwarm 试图用训练而非加人换准确率；这对编排与评测口径都有直接参考价值。作者在茶报告中声称，4 个 agent 达到 16 个基座 agent 的水平，并在相同 token 预算下用 4 个 agent 胜过单 agent，derived latency 提速超过 2.4×。这些数字来自作者自建的两个数学基准，原文截断，具体 token 数与任务细节尚未核实。

**「可关注」** 可关注：Team@k 把协作收益与独立多采样分开计量，可用于任何可验证答案的任务；另一个对照是，用个体解答微调会提升单 agent 准确率却压低队伍表现，说明数据形态与评估口径需要成对设计。

**Tags**: `#orchestration`, `#eval`, `#multi-agent`, `#self-distillation`, `#token-efficiency`

---

<a id="item-agent-engineer-3"></a>
### [Molmo 3 接地能力接入 vLLM](https://huggingface.co/blog/allenai/molmo3-vllm) ⭐️ 7.3/10

AllenAI 发文记录如何把 Molmo 3 的 attention-based 指向与分割头接入 vLLM，并以开源 vLLM 插件形式放出。vLLM 的请求管线被拆成 pre\_process、embed\_multimodal、embed\_input\_ids、forward、compute\_logits、post\_process 六段，而 Molmo 3 需要在这些段之间传递 ViT patch 与视觉 token 的映射、像素坐标、原始图像尺寸、每个 grounding token 的 location ID，以及 forward 中的接地状态，作者只能用旁路和「hacks」把这些信息送到位，办法之一是在 tokenizer 里加入 &lt;\|PATCH\_591\|&gt; 这类模型不会真正生成的假 token，把 location ID 捎进 token 序列。文中未给出吞吐、延迟或精度数据。

rss · Hugging Face Blog · Dec 17, 19:24

**「为什么重要」** 作者的论点是：推理代码库的结构会影响哪些模型设计可行——指向头和分割头只增加少量参数，却让六个阶段全部产生新的依赖。这对今天要在 vLLM 上服务 grounding VLM 的团队是直接相关的工程细节，对 agent harness 或框架层的更广泛影响文中没有证明。

**「可关注」** 可关注：当模型输出不是纯文本坐标而是经过头的结构化结果时，vLLM 这类分段管线的阶段边界就成了真正的改造成本，本例用假 token 和侧信道把状态搬过去，值得对照自己推理栈的传递方式看一眼。

**Tags**: `#vllm`, `#inference`, `#vision-language`, `#open-source`, `#orchestration`

---

<a id="item-agent-engineer-4"></a>
### [Mistral releases 5 Nano and Flash](https://mistral.ai/news/mistral-5/) ⭐️ 7.0/10

Mistral published a first-party announcement for Mistral 5 Nano and Flash on 2026-12-17. The supplied item carries only the announcement link, so benchmark methodology, pricing, context limits and license are not verified here. On Hacker News, commenters report a Pareto-frontier placement for Flash in their own data-analytics exam \(41/43 questions correct\) and put Nano at 64 on an AA cyber index, runnable locally at 5–6 bit quantization on a DGX Spark or Strix Halo. Skepticism is explicit too: one commenter says Mistral&\#x27;s previous four models did not live up to their benchmarks, another says Flash loses to the latest DeepSeek.

hackernews · terramex · Dec 17, 18:33 · [Discussion](https://news.ycombinator.com/item?id=50940325)

**「Why it matters」** Nano and Flash are being weighed for agent workloads — commit-time security scanning, long RFC review, document search — where price per token and local runnability matter more than a headline eval. All numbers circulating in the thread are commenter-reported and untested; treat them as leads, not as published results.

**「Worth noting」** Worth noting: the practical question in the thread is quantization loss, not index score — Flash and Nano are being compared against Mistral Large 4, GPT Astra 6.2 and DeepSeek Flash 1017 on the same agent task, and a 5–6 bit local run is only useful if it holds up on real commits.

**「Discussion」** The thread splits between hands-on reports and benchmark distrust: Flash lands in the top band of one commenter&\#x27;s exam comparison, marginally ahead of Haiku 5.5, DeepSeek V4.1 Flash and Muse Ember 1.1, and Nano&\#x27;s cyber scores look useful for always-on auditing. The dissent notes a track record problem — previous Mistral releases scored well and performed worse — and expects the new models to be checked against real usage before the benchmarks are believed.

**Tags**: `#coding-agent`, `#eval`, `#model-release`, `#cost-efficiency`

---

<a id="item-agent-engineer-5"></a>
### [LangChain 谈内部运行 Agent 经验](https://latent.space/p/langchain-agents/) ⭐️ 7.0/10

Latent.Space 于 2026-12-17 发布对 LangChain 的 Harrison Chase 与 Julia Schottenstein 的访谈，主题是公司在内部运行 agent 的实践。两个细节值得注意：开源内部编码 agent 框架 Open SWE 现已改名 Robin，在它能调用公司工具之后，团队不得不判断它该接下多少销售 agent 的活；Chase 在 34:41 提出的工作假设是，用一个通才还是三个专才，取决于人是否在场——守在键盘前时可以给通才上下文、随时改方向、当场纠错，不在场时则倾向让每个任务带自己的指令和权限。访谈还涉及 agent 的花费上限、哪些修正进 memory、哪些进 skill，以及 LangSmith Engine 如何找出反复无人应答的请求；所给节选没有基准数据，也没有实现细节。

rss · Latent Space · Dec 17, 14:07

**「为什么重要」** 访谈点出一个 harness 作者反复遇到的裂缝：能看到 agent 读了哪些文档、调了哪些工具，仍然判断不了这份工作是否真的交付（写作 agent 交出好稿子，却看不出有没有人发布）；而授权粒度则跟“人是否在场”绑定。这是 LangChain 自述的运营经验，不是发布，也不是实测结果。

**「可关注」** Worth tracking：LangChain 如何把修正分派到 memory 和 skill，以及无人值守时从单一通才切到按任务配 agent 的判据——这两处都是 harness 必须显式编码的取舍。

**Tags**: `#coding-agent`, `#orchestration`, `#eval`, `#harness`

---

<a id="item-agent-engineer-6"></a>
### [opencode v2.6.0 改用 Rune 客户端](https://opencode.ai/changelog/v2.6.0) ⭐️ 6.0/10

opencode v2.6.0 changelog announces a native Rune desktop and web client replacing Electron, with the commenter citing PRs for both implementations. Looking for evidence of a 100x speedup, the commenter found only Windows warm-start data: first paint 556 ms on Electron vs 38.1 ms on Rune \(14.6x\), input-ready 597 ms vs 40.0 ms \(14.9x\). Another commenter reports shifted menus and calls the change a substantial accessibility downgrade. The supplied material does not substantiate the 100x figure.

hackernews · wondersky · Dec 17, 15:01 · [Discussion](https://news.ycombinator.com/item?id=50936753)

**「为什么重要」** The rewrite changes the client shell coding-agent users touch daily, not the agent or protocol core. If the two warm-start measurements hold, startup and input latency improve by roughly 15x; the accessibility regression and unverified 100x claim remain unresolved.

**「可关注」** Watch: a roughly 15x client-start improvement does not settle the native rewrite&\#x27;s cost, since the same thread reports accessibility behavior being lost; check menu and keyboard semantics before adopting.

**「评论」** Commenters agree Electron is unnecessary for these harnesses and welcome memory-efficient native clients. The split is over direction: one argues real native apps such as SwiftUI or a Windows equivalent would preserve accessibility and platform behavior better than a Rune/Rust rewrite.

**Tags**: `#coding-agent`, `#harness`, `#tooling`, `#memory`

---

<a id="item-agent-engineer-7"></a>
### [BOXBOX 递归自改 harness](https://huggingface.co/papers/2611.09218) ⭐️ 6.0/10

Hugging Face Daily Papers 上有一篇预印本，提出 BOXBOX：任务进行中由 agent 触发改写自身 harness，并由 kernel 托管热重载，同时保留执行上下文。作者同时发布 PerfRace，一个面向软件项目长时性能优化的基准，用来研究离线 harness 优化之外的问题——现有离线方法依赖参考答案、优化后复用到留出任务，而长跑会曝出离线阶段没覆盖的难点。条目只有被截断的摘要：评价一节停在「under matched」，没有结果数字、对比基线，也没有确认代码仓库或完整论文链接，HF 上为 27 upvotes。

rss · Hugging Face Daily Papers · Dec 17, 00:00

**「为什么重要」** 做 harness 的人通常把优化放在任务外做，这条件把改动搬进任务内，并声称不丢上下文。热重载在长跑优化中是否真的稳住性能，摘要片段还没给出任何数据。

**「可关注」** 可关注：热重载如何保住执行上下文——改写 harness 时状态、日志与工具调用栈怎么迁移，是判断这类在线自改能否复现的关键细节，值得翻全文确认。

**Tags**: `#harness`, `#eval`, `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-8"></a>
### [VideoFoundry: a self-evolving agentic data engine for video LLMs](https://huggingface.co/papers/2612.26190) ⭐️ 6.0/10

Hugging Face Daily Papers listed VideoFoundry \(paper 2612.26190, dated 2026-12-17, 18 upvotes\), a self-evolving agentic data engine that jointly automates YouTube video collection and annotation to build domain-relevant training data for VideoLLMs. The abstract says the pipeline adapts its collection and annotation policy from the target VideoLLM&\#x27;s benchmark feedback, instead of drawing on a pre-collected video pool with fixed annotation policies. The supplied abstract text is truncated, and there is no linked repository, code, or quantitative result, so the performance claims stay unverified.

rss · Hugging Face Daily Papers · Dec 17, 00:00

**「为什么重要」** The idea that an agent pipeline&\#x27;s data policy should be steered by the target model&\#x27;s eval feedback, rather than by hand-written rules, is a pattern that carries over to harness and pipeline design beyond video. As listed today there is nothing to reproduce: no code and no eval numbers in the supplied material.

**「可关注」** 可关注：把标注质量控制接到目标模型的 benchmark 反馈上，而不是写死策略；VideoFoundry 目前只有 truncated abstract，先当作设计模式，等代码与量化结果。

**Tags**: `#orchestration`, `#eval`, `#agentic-pipeline`, `#data-annotation`, `#video-llm`

---

<a id="item-agent-engineer-9"></a>
### [Toy Challenge 提出 107 项视觉 Agent 基准](https://huggingface.co/papers/2612.26079) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 Toy Challenge，提出一个含 107 项交互任务的视觉 Agent 基准。它把基础动作能力拆成两级信息使用，即 L1 感知（识别可见属性）和 L2 控制（执行精确动作），以及两级信息获取，即 L3 探索（发现隐藏状态）和 L4 归纳（从反馈推出可复用规则）；理由是现有基准要么只测被动感知、不涉操作，要么把基础动作和领域知识、长程规划、机器人形态混在一起。条目只有 16 个赞，摘要文本在「107 interactive tasks derived fr」处被截断，没有基线分数、任务构成或代码链接，简介中的「表现明显吃力」这一说法在给定材料中无法验证，编号 2612.26079 的发布日期也与当前日报流不符，需要核实。

rss · Hugging Face Daily Papers · Dec 17, 00:00

**「为什么重要」** 该基准把「用已知信息」和「获取新信息」分开，是一个可用于诊断交互 Agent 在哪一级失效的评价维度。但给定材料没有给出任何基线数字或人工对照结果，因此该基准是否已可用、能区分多少能力差异，目前仍未证实。

**「可关注」** 可关注：L1–L4 这套标注可以直接用来标注失败样本；尤其在判断某次交互失败应归到感知、控制、探索还是规则归纳时。等基线和代码公开后，再用它衡量 coding agent 的视觉工具链。

**Tags**: `#eval`, `#benchmark`, `#visual-agents`, `#agent-evaluation`

---

<a id="item-agent-engineer-10"></a>
### [Anthropic publishes Claude Conjectures catalog](https://www.anthropic.com/conjectures) ⭐️ 5.8/10

Anthropic published Claude Conjectures, an open catalog of several hundred biology leads that teams of Claude agents produced by mining public genomics and protein-structure data over roughly two months; the company says the same runs generated tens of thousands of candidates. The agents received only high-level guidance, organized themselves into coordinators and short-lived specialists, and worked through custom sequence analyses, folding models, an internal mgdb lookup, and a &quot;genome gazing&quot; mode given up to 64,000 letters of raw DNA with no specialist software. Each lead was then critiqued, cited against the literature, reproduced and scored for importance by other agents before human scientists refined it, and Anthropic released an mgdb connector plus an open-source shape-comparison tool, VIA-align. It is offering up to $100 million in grants and reports preliminary lab support for four of the conjectures in a paper posted the same day. The post is high-level: it publishes no harness architecture, orchestration detail or evaluation methodology, and the supplied text is truncated.

rss · Anthropic Research · Dec 17, 00:00 · [Discussion](https://news.ycombinator.com/item?id=50938868)

**「为什么重要」** The writeup documents a working division of labor: agents propose, cross-critique, attempt reproduction, grade importance, then hand off to human review. The conjectures themselves are still unconfirmed candidates, and the absence of orchestration and evaluation detail means nothing here can be reproduced as a benchmark today.

**「可关注」** Watch: the review chain \(agent critique, literature check, analysis reproduction, importance grading, monitored forum\) is the transferable piece; the biology claims and the grant program hinge on wet-lab experiments the agents cannot run.

**「评论」** Commenters concentrated on validation, not the pipeline: one argued data centers cannot run experiments, so bottlenecks shift to labs and partner organizations; another read the grant program as funding that legitimizes Anthropic&\#x27;s claims through academics. A commenter with lab experience said the stated $120,000 in cash plus $100,000 in Claude credits per conjecture is thin for wet-lab consumables.

**Tags**: `#orchestration`, `#multi-agent`, `#agentic-research`, `#scientific-discovery`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Anthropic 开放 Conjectures 目录](https://www.anthropic.com/conjectures) ⭐️ 9.3/10

Anthropic 发布 Claude Conjectures：一个开放目录，收录数百条候选生物学发现。这些发现由 Claude agent 团队在两个月内扫描公开基因组与蛋白质结构数据筛出，初筛产出数万条候选。目录中每条都给出具体论断、支撑证据、潜在意义与后续研究建议，但都尚未经实验确认。Anthropic 同时启动最高 1 亿美元的资助计划，供研究者申请验证；公司称已有四条得到初步实验证据，并同日发布技术报告。

rss · Anthropic News · Dec 17, 00:00

**「为什么重要」** 一家前沿实验室把 agent 生成的科学线索连同证据和反驳路径一起公开，并出钱请外部研究者去证伪。这为 agent 产出如何被审阅、验证提供了一个可参照的流程，而不是直接当作结论宣布。

**「可关注」** 可关注：Anthropic 同日开源蛋白质形状比对工具 VIA-align，并把内部蛋白与 DNA 数据库 mgdb 的公开版做成 Claude connector；文中描述的流水线是——大量 agent 分头搜索，另一些 agent 负责批评、查文献、复现分析并给重要性打分，最后由人类科学家追问和挑战推理。

**Tags**: `#lab`, `#product`, `#industry`, `#open-source`

---

<a id="item-ai-daily-2"></a>
### [Claude EFS zero data retention opens to public beta](https://claude.com/resources/articles/offer-zero-data-retention-with-enterprise-frontier-safeguards) ⭐️ 8.3/10

Anthropic says Enterprise Frontier Safeguards \(EFS\) with zero data retention is now in public beta, letting companies building on the Claude Platform offer ZDR plus automated safety monitoring to their own eligible customers. EFS has been developed with over 100 customers, including a quarter of the Fortune 100; before this, ZDR under EFS covered only a company&\#x27;s internal use of Claude. The capability is offered on the native Claude Platform, Claude Platform on AWS, Amazon Bedrock, and Claude on Google Cloud, with Microsoft Foundry support stated as coming soon. Both the builder and its customers must be eligible, and customers who are not yet eligible stay under the default data retention policy. Blitzy, Grok Build, and Harvey worked on bringing EFS ZDR to their customers in private beta.

rss · Claude Blog · Dec 17, 00:00

**「Why it matters」** ZDR is moving down the stack: instead of Anthropic holding the safety data, the storage owner — the builder or its customer — keeps inputs and outputs in its own Amazon S3 or Google Cloud Storage account, and Anthropic and the cloud provider keep no copy after delivery. Automated safety monitoring analyzes that storage rather than a stored copy on Anthropic&\#x27;s side, and the post states inputs and outputs are never used for model or classifier training.

**「Watch for」** Worth tracking: the implementation adds two operational pieces to a Claude Platform integration — a User Profile ID sent with each request on a customer&\#x27;s behalf \(so Anthropic can restrict one customer rather than the whole org\), and Safety Cases raised by automated safety monitoring that the storage owner reviews, either from its own cloud storage or through an API where supported. The post names legal, banking, financial, and coding-agent products as intended fits.

**Tags**: `#product`, `#policy`, `#industry`, `#lab`

---

<a id="item-ai-daily-3"></a>
### [LiteRT gains desktop NPU backends](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/) ⭐️ 8.3/10

Google AI Edge added three desktop accelerator backends to LiteRT: NVIDIA TensorRT RTX on Windows and Linux, Apple Core AI on the Neural Engine, and Intel OpenVINO on Core Ultra Series 3 NPUs. Google claims up to 1.6x faster Gemma 4 inference through the same portable API, with no vendor-specific rewrites. The published numbers are Google&\#x27;s own warm-cache benchmarks: on an RTX 5080 at 64k context, prefill reaches 7,157 tokens/s and time to first token falls from 15.1 s on llama.cpp to 9.0 s; on an M4 Pro, running Gemma 4 E2B on the Neural Engine uses 13.2x less energy and finishes long-context summarization 1.5x faster than LiteRT&\#x27;s default GPU backend.

rss · Google Developers AI · Dec 17, 00:00

**「Why it matters」** Desktop apps can now move Gemma 4 work onto NPUs and RTX GPUs without custom CUDA or device-specific builds, keeping inference offline and cutting per-token cloud cost. The backends are opt-in, so existing CPU and GPU paths remain the default.

**「可关注」** 可关注：LiteRT exposes these accelerators as opt-in backends behind one API; on first load, TensorRT RTX JIT-compiles and caches engines for the user&\#x27;s GPU, while Core AI specializes the model for Apple silicon and OS version. A free portability claim still needs verification on your own hardware.

**Tags**: `#product`, `#model`, `#open-source`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [Claude adds quick write and live translation](https://claude.com/resources/articles/talk-instead-of-type) ⭐️ 7.8/10

Anthropic launched quick write in beta for the Claude desktop app on Mac, Windows and Linux: hold a shortcut, speak, and text appears in almost any app, with Claude able to clean up wording or draft and edit text. Live translation also enters beta on iPhone and Android, translating aloud between two people sharing one phone for Pro, Max and Ultra plans across the 50 voice mode languages. Dictation expands to 60 languages from 23, and voice mode to 50 from 15, with non-English languages in beta. Limits: quick write is not on Team or Enterprise plans, does not work in terminals or password fields, and may need IT approval on managed machines; audio is not stored, but requests and cleaned-up dictations are saved as text and not used for training unless flagged for safety review.

rss · Claude Blog · Dec 17, 00:00

**「为什么重要」** Voice input now works outside Claude, inside other apps, and across far more languages than before — useful where typing is slower than speaking. The feature remains beta, excludes terminals and password fields, and is unavailable on Team and Enterprise plans.

**「可关注」** 可关注：quick write 只在按住快捷键时收音，且不截图；Claude 读取未选中文本前会先询问。这些限制说明桌面端语音输入仍受权限与敏感字段约束。

**Tags**: `#product`, `#lab`, `#voice`

---
{% endraw %}
