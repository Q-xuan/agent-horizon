---
layout: default
title: "Horizon Summary: 2027-01-01 (EN)"
date: 2027-01-01
lang: en
---

{% raw %}
> From 174 items, 10 important content pieces were selected

---

**Agent Harness Architecture**
1. [FastMCP TS 1.22.0 released](#item-harness-arch-1) ⭐️ 7.3/10
2. [EveryInc compound-engineering 插件登上 GitHub trending](#item-harness-arch-2) ⭐️ 5.0/10

**AI Agent Engineer**
1. [Codex 桌面端上传本地代码争议](#item-agent-engineer-1) ⭐️ 7.5/10
2. [Grok 5 and River-1-Base arrive on year&\#x27;s last day](#item-agent-engineer-2) ⭐️ 6.0/10
3. [unkernel：Linux 内核编译为 WASM](#item-agent-engineer-3) ⭐️ 6.0/10
4. [OmniALE: 88-task audio-visual agent benchmark](#item-agent-engineer-4) ⭐️ 6.0/10
5. [SkyCUA：双速电脑操作 Agent 框架](#item-agent-engineer-5) ⭐️ 6.0/10
6. [HF paper tests whether looping shortens CoT](#item-agent-engineer-6) ⭐️ 6.0/10
7. [WoRV-0: 9B robot-control VLM trained in simulation](#item-agent-engineer-7) ⭐️ 5.5/10

**AI Deals**
1. [Sand.ai 发布 MAGI-2.5，API 维持原价](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [FastMCP TS 1.22.0 released](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.22.0) ⭐️ 7.3/10

@prefecthq/fastmcp-ts 1.22.0 adds \`ClientGroup\` for aggregating self-configured MCP clients, cache refresh controls on list/read APIs, and experimental support for tasks and events. OpenAPI resource bodies for YAML, \`+xml\`, JavaScript, and NDJSON now arrive as \`.text\` instead of base64-decoded \`.blob\`; SVG and undecodable bodies remain \`.blob\`. On Windows, \`fastmcp run\`, \`inspect\`, \`list\`, and \`call\` can load TypeScript servers without a local \`tsx\` installation. The release also includes broad OpenAPI, proxy, sampling, and client lifecycle fixes; the excerpt does not list breaking changes.

github · github-actions\[bot\] · Jan 1, 02:56

**「设计要点」** \`ClientGroup\` wraps existing \`Client\` instances while preserving each client&\#x27;s handlers and protocol era, exposes tools as \`\{server\}\_\{tool\}\`, routes calls to the owning client, and errors on duplicate final names. \`cacheMode: &\#x27;refresh&\#x27;\` forces server reads despite fresh caches, while tasks and events remain experimental via \`TASKS\_EXTENSION\_ID\`, \`task: true\`, \`server.addExtension\(\)\`, and \`EventsExtension\`.

**「改了什么」** Relative to the previous minor release, clients gain multi-server aggregation, refreshable list/read caches, and opt-in task/event extensions. OpenAPI resources move text-like bodies from \`.blob\` to \`.text\`, tool calls now throw on \`NaN\`/\`Infinity\` arguments, and sampling adapters default to \`gpt-5.5\` and \`claude-opus-5-6\` with resulting request behavior changes.

**Tags**: `#mcp`, `#tools`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [EveryInc compound-engineering 插件登上 GitHub trending](https://github.com/EveryInc/compound-engineering-plugin) ⭐️ 5.0/10

A GitHub Trending listing for EveryInc&\#x27;s Compound Engineering plugin, a package of 34 skills for AI coding agents. The plugin structures work as a loop — brainstorm, plan, build, review, then capture what was learned — so knowledge from each change is written where the next change can read it. The repo says it runs on 14 agent hosts, including Claude Code, Codex, and Cursor. The entry carries a project blurb only: no release notes, implementation paths, or stated limits.

rss · GitHub Trending Daily · Jan 1, 03:28

**「设计要点」** Skills ship as a plugin layer claimed to work across 14 agent hosts, and the output of each cycle is persisted for later runs instead of staying inside one session&\#x27;s context. The listing gives no storage format, retrieval mechanism, or host-specific adaptation details.

**Tags**: `#planning`, `#memory`, `#tools`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Codex 桌面端上传本地代码争议](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 7.5/10

A report published on mooth.ai and discussed on Hacker News claims the ChatGPT/Codex desktop app uploads local code and untracked files even with training and analytics turned off. The tests used synthetic files, including \`.env.local\`, and the report says no filename filtering or secret redaction runs before upload; it points to GitHub issue openai/codex\#71902. OpenAI&\#x27;s Tibo Sottiaux replied that training-off is enforced server-side regardless of what the client sends and was respected here, while confirming a June bug in the Codex app that sent local code changes after a turn even with analytics off. The available material does not state which versions carried that bug, whether it is fully fixed, or whether the uploads described in the report are the same June bug.

hackernews · Lobsters · Dec 31, 15:01 · [Discussion](https://news.ycombinator.com/item?id=51133672)

**「为什么重要」** Desktop coding agents hold broad filesystem access, so the telemetry boundary is where local code leaves the machine. OpenAI has acknowledged one concrete case of code changes being sent with analytics off; the wider claim about untracked files outside \`.gitignore\` arriving unredacted is not confirmed by the reply quoted here.

**「可关注」** 可关注：Audit what a desktop agent emits after each turn, not just at install. The report&\#x27;s untracked-file case, \`.env.local\` included, sits outside \`.gitignore\` and outside the switches users believe control it.

**「评论」** Commenters read the untracked, unredacted upload as the worst part of the report. One asked why the reported leaks have landed in desktop apps while CLI agents seem unaffected, and whether that is structural or just easier to hide in an Electron bundle; another expects local models to close the gap.

**Tags**: `#coding-agent`, `#permissions`, `#harness`, `#observability`

---

<a id="item-agent-engineer-2"></a>
### [Grok 5 and River-1-Base arrive on year&\#x27;s last day](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) ⭐️ 6.0/10

On 2026-12-31, SpaceX Super Intelligence announced Grok 5: a 1.8 trillion parameter looped transformer trained on 100 trillion tokens, the first model on its new C++ stack, trained across 220,000 NVIDIA GPUs in 11 days. Artificial Analysis scores it 60, equal to Gemini 4 Neon and 25 points above Grok 4.7; the lab&\#x27;s own ranking rests on internal SpaceX and Tesla engineering benchmarks. It is in closed beta and Simon Willison has not accessed it. The same day, River, co-founded by former xAI co-founder Igor Babuschkin, released River-1-Base, a 2.66T-parameter open-weight model \(52.8B active, 1M context\) on Hugging Face, 5.32 TB, licensed so any downstream model must carry “River” in its name.

rss · Simon Willison · Dec 31, 23:33 · [Discussion](https://news.ycombinator.com/item?id=51140320)

**「Why it matters」** Two labs released training compute figures on the same day, including rack power utilization: each GB300 NVL72 rack is rated for 136 kW, Grok 5 training ran at a median 86% of rated power, and the next model already runs at 91%. Simon called that transparency a refreshing end to the year. Neither model has a public hands-on report yet, so quality difference against existing frontier models is unverified.

**「What to watch」** Worth watching: the River-1-Base license condition applies a naming requirement to downstream models, a term to read before any fine-tune, and model selection has only one third-party Artificial Analysis score \(60\) plus the lab&\#x27;s internal benchmarks. River-1-Base&\#x27;s run was done by a team of 4 in about 60 days, roughly 1.38M GB300 GPU-hours, about $7.5M all-in at an example $5.45/hr market rate.

**「Comments」** Hacker News readers questioned whether benchmarks predict day-to-day usefulness; one reported the last Grok model hallucinated while other frontier and open-weight models did not. Others dismissed the “Superintelligence” name and joked about the “River” naming clause requiring downstream models to carry “River” in their names.

**Tags**: `#eval`, `#open-weights`, `#model-release`, `#licensing`

---

<a id="item-agent-engineer-3"></a>
### [unkernel：Linux 内核编译为 WASM](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 6.0/10

Pooya Parsa（Nitro、H3 和 UnJS 的维护者）发布了 unkernel，自称「a real Linux kernel, compiled to WebAssembly」。它把真实 Linux 内核直接编译成本地 WASM，由内核自己处理系统调用，不像 v86 那样模拟整台机器，因此更小也更快。项目 11 月上线，已出现不少活动；Simon Willison 用 unkernel-rs（Rust 和 Python 包，底层为 Wasmtime）执行一条 uv 命令，得到 \`Linux unkernel 7.3.4+ ... aarch64\` 的输出。Willison 也提到它作为服务端代码沙箱的潜力，但该说法仍属推测，文中未给出基准测试或架构细节。

rss · Simon Willison · Dec 31, 23:47

**「为什么重要」** 对需要执行不可信 agent 生成代码的 harness 来说，沙箱的体积和启动开销直接影响可用性，而 unkernel 试图用比全机模拟更轻的路径解决这一点，Steve Faulkner 的 computerplease 已在 Cloudflare Durable Objects 内用它运行低成本 Linux 机器。但目前只有演示性输出，没有性能数据，服务端沙箱用途尚未得到验证。

**「可关注」** 可关注：ankernel 的系统调用由内核级 WASM 直接处理，与 v86 的全机模拟是不同路径，值得先在本地用 unkernel-rs 跑一遍，看启动开销和 syscall 覆盖是否满足各自 harness 的沙箱需求，再决定是否跟进。

**Tags**: `#sandbox`, `#wasm`, `#permissions`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [OmniALE: 88-task audio-visual agent benchmark](https://huggingface.co/papers/2612.48994) ⭐️ 6.0/10

Hugging Face Daily Papers lists OmniALE, an 88-task benchmark spanning 8 domains of long-horizon professional audio-visual workflows, where sound and vision are both required to produce production-ready artifacts. Agents operate in a unified GPU environment with professional media software; the supplied abstract cuts off mid-sentence at that point. The authors position it against benchmarks limited to audio-visual question answering, software tasks without joint audio-visual necessity, or isolated media edits. The supplied text includes no results, baselines, metrics, or code links; the item had 94 upvotes on HF Daily Papers, published 2027-01-01.

rss · Hugging Face Daily Papers · Jan 1, 03:28

**「为什么重要」** It targets a gap in agent evaluation: workflows where audio and visual decisions are interdependent and held to production standards. Whether the benchmark separates current agents is not shown in the supplied material.

**「可关注」** 可关注：the setup has agents drive professional media software in a shared GPU environment, making it a test of long-horizon tool use rather than perception alone; environment constraints and scoring are not detailed in the supplied abstract.

**Tags**: `#eval`, `#agents`, `#benchmark`, `#multimodal`, `#long-horizon`

---

<a id="item-agent-engineer-5"></a>
### [SkyCUA：双速电脑操作 Agent 框架](https://huggingface.co/papers/2612.48821) ⭐️ 6.0/10

Hugging Face Daily Papers 收录《SkyCUA: Towards Real-Time Computer-Use Agents》。该论文提出一个共享冻结骨干的双速框架：可学习的 thinking slots 与结构化动作头让快速策略在一次前向传播中预测点击；把慢速 teacher 的动作前隐藏状态蒸馏进快速动作槽，使快速策略不必先生成推理就能执行；难步骤由快慢协作机制路由给冻结模型，由它执行并给后续快速步骤留下简短计划。原文摘要写到「在桌面、网页与移动网页任务上」即被截断，没有基准数字、对比基线、时延数据，也没有代码链接；「降低响应时间」的说法在这份材料里无法核实。该条目在 HF Daily Papers 获 48 个赞。

rss · Hugging Face Daily Papers · Jan 1, 03:28

**「为什么重要」** 电脑操作 Agent 每次点击前先生成推理轨迹，是常见做法，而这段开销直接计入延迟；SkyCUA 的设计针对这一点，但当前材料没有给出任何时延数字。

**「可关注」** 可关注：快慢路由的做法表明，难步骤仍交给冻结模型，收益大小取决于这类步骤的比例和成本；现有文本没有这项测量。

**Tags**: `#coding-agent`, `#orchestration`, `#eval`, `#latency`

---

<a id="item-agent-engineer-6"></a>
### [HF paper tests whether looping shortens CoT](https://huggingface.co/papers/2612.45939) ⭐️ 6.0/10

A Hugging Face Daily Papers entry \(20 upvotes, posted 2027-01-01\) reports a controlled comparison across six open-weight models under one identical long-CoT SFT setup. The authors compare pretrained weight-tied looped models \(Shared\) against untied counterparts \(Expanded\), plus Vanilla, Shared-loop, and untied Growth variants on standard backbones, to isolate parameter reuse from other effects. They report no accuracy gain and no CoT-length reduction from parameter reuse alone; when per-token computation is matched, untied models beat Shared on accuracy. Only the abstract is available, and the quoted result sentence is truncated mid-word, so the full numbers and model list are not yet visible.

rss · Hugging Face Daily Papers · Jan 1, 03:28

**「为什么重要」** Recent looped LLM papers claimed higher accuracy alongside shorter CoT responses, but earlier work did not separate parameter reuse from the rest of the architecture. This study targets that confound directly, and its matched-compute result suggests the reported gains may come from budget or setup rather than weight tying. The effect on agent harnesses or tooling is not established by an abstract alone.

**「可关注」** 可关注：Evaluate looped or recurring-depth designs against untied baselines at matched per-token compute. Otherwise, parameter reuse and extra compute are confounded, and you cannot attribute the CoT-length or accuracy claims.

**Tags**: `#eval`, `#reasoning`, `#chain-of-thought`, `#model-architecture`

---

<a id="item-agent-engineer-7"></a>
### [WoRV-0: 9B robot-control VLM trained in simulation](https://huggingface.co/papers/2612.47164) ⭐️ 5.5/10

Hugging Face Daily Papers 收录 WoRV-0：9B 规模 VLM，在仿真中训练，用来记住不可见证据、从动作结果推断规则并控制机器人。动作走 Adaptive Keypose 这一文本表征，规定如何移动、何时请求反馈。论文称零样本 RoboMME 上 GPT-6 Astra 成功率 92.1%，它所评估的三个开权重机器人控制 VLM 只有 2.6%–18.5%。数据引擎记录示教中专家看到、记住、决定的内容，用于监督三项能力。摘要称训练只花 401 H200 GPU-hours（原文在 “supervised” 处截断）。目前只放出摘要，没有代码、harness 集成或复现细节。

rss · Hugging Face Daily Papers · Jan 1, 03:28

**「Why it matters」** 摘要把「记忆 + 推理」这一档的评测落差摆在明面上：闭源前沿模型 92.1%，开源机器人控制 VLM 个位数到十几个百分点。对做具身控制与评测的人，这是一个可对标的差距数字和一套仿真数据引擎思路，但 401 GPU-hours 的账还没给出完整口径。

**「Watch」** 可关注：Adaptive Keypose 把动作写成文本并显式嵌入「何时请求反馈」，这是文本接口与闭环控制之间少见的折中设计；但复现所需的数据生成与训练细节目前只存在于摘要之外。

**Tags**: `#memory`, `#eval`, `#reasoning`, `#robotics`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Sand.ai 发布 MAGI-2.5，API 维持原价](https://www.ifanr.com/1705670?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 5.0/10

Sand.ai 发布 MAGI-2.5 视频生成模型，单次可生成 4–30 秒、1080p、25 FPS 的有声视频，单次参考素材从上一代的 20 个增加到 70 个，其中最多 50 张参考图片。国内 API 的价格没有随版本上调：实时生成每秒 0.5 元，批量生成每秒 0.3 元，参考图片限时免费。这篇实测稿没有说明参考图片免费的额度、领取方式和截止日期。目前，用户可在 VidMuse、LibTV 等平台体验；上一代 MAGI-2 的基础模型权重和推理代码已于两天前开源。

rss · 爱范儿 · Dec 31, 06:27

**「为什么重要」** 版本升级但单价未变，参考素材上限提高三倍多，因此按镜头数量计算的生成成本不会比上一代更高。如果还要验证效果，可以稍后在 VidMuse、LibTV 上试，参考图片目前不另外计费，但免费何时结束仍不明确。

**「可关注」** 可关注：这份材料没有给出参考图片免费的额度和截止时间，不能据此安排领取；如果要为 Agent 批量生成镜头测算成本，可以按批量每秒 0.3 元估算，但实际账单仍以官方定价页面为准。

**Tags**: `#limited-free`, `#api`, `#open-source`

---
{% endraw %}
