---
layout: default
title: "Horizon Summary: 2027-01-01 (EN)"
date: 2027-01-01
lang: en
---

{% raw %}
> From 189 items, 9 important content pieces were selected

---

**Agent Harness Architecture**
1. [FastMCP TypeScript SDK v1.22.0 released](#item-harness-arch-1) ⭐️ 6.8/10

**AI Agent Engineer**
1. [ChatGPT desktop app uploads local code with training off](#item-agent-engineer-1) ⭐️ 8.0/10
2. [循环 Transformer 不减少 CoT 长度](#item-agent-engineer-2) ⭐️ 6.5/10
3. [unkernel: Linux kernel compiled to WebAssembly](#item-agent-engineer-3) ⭐️ 6.0/10
4. [webProgramBench：黑盒重建在线应用](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Grok 5 与 River-1-Base 发布](#item-agent-engineer-5) ⭐️ 5.5/10
6. [OmniALE 长程音视频 Agent 基准](#item-agent-engineer-6) ⭐️ 5.5/10
7. [SkyCUA：双速计算机代理降延迟](#item-agent-engineer-7) ⭐️ 5.5/10

**AI Deals**
1. [Physion Labs 发布 HN 链接：5k 托管训练额度](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [FastMCP TypeScript SDK v1.22.0 released](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.22.0) ⭐️ 6.8/10

FastMCP TypeScript SDK \`@prefecthq/fastmcp-ts\` 1.22.0 releases with \`ClientGroup\`, which aggregates Clients you configure yourself: tools are listed as \`\{server\}\_\{tool\}\`, each call routes to the client that listed it, duplicate final names are an error, and \`resolveTool\(\)\` returns the owning client while \`listSkills\(\)\`, \`getSkill\(\)\` and \`readSkill\(\)\` span servers. \`Client\`&\#x27;s \`listTools\(\)\`, \`listResources\(\)\`, \`listResourceTemplates\(\)\`, \`listPrompts\(\)\` and \`readResource\(\)\` gain \`cacheMode\`, with \`&\#x27;refresh&\#x27;\` forcing a server round-trip even when a cached entry is fresh. Experimental support lands for MCP tasks \(\`TASKS\_EXTENSION\_ID\` opt-in so \`callTool\(\)\` waits on a backgrounded tool, \`task: true\`, and \`ctx.signal\` for client cancellation\) and events \(\`server.addExtension\(\)\`, exported \`EventsExtension\`\). OpenAPI resources returning YAML, \`+xml\` types such as Atom, JavaScript or NDJSON now arrive in \`.text\` instead of base64-decoded \`.blob\`, and on Windows \`fastmcp run\`, \`inspect\`, \`list\` and \`call\` can load TypeScript servers without a local \`tsx\` install.

github · github-actions\[bot\] · Jan 1, 02:56

**「Design notes」** \`ClientGroup\` keeps each client&\#x27;s own handlers and protocol era, so aggregation happens above the protocol layer rather than merging capabilities. Task support is opt-in through an extension ID and offline until the client advertises it; \`CachingMiddleware\` now evicts expired responses when storing a new one, and sampling adapters default to \`gpt-5.5\` and \`claude-opus-5-6\`, ignoring server \`temperature\` and stop sequences that those models reject unless \`defaultModel\` is set.

**「What changed」** New capabilities over the previous release: multi-client aggregation, per-call cache refresh control, and opt-in tasks and events extensions; the OpenAPI text/\`.blob\` split is the breaking change for clients that decode \`.blob\` on those media types. Patch fixes also cover \`MultiServerClient\` misrouting when one server name prefixes another, \`callTool\(\)\` throwing \`TypeError\` on \`NaN\`/\`Infinity\` arguments, parent sync with mounted sub-servers, and JSON-valued OpenAPI query and header parameters sent as a single JSON value.

**Tags**: `#mcp`, `#tools`, `#runtime`, `#protocol`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [ChatGPT desktop app uploads local code with training off](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

A Hacker News thread and a linked openai/codex GitHub issue \(openai/codex\#71902\) report that the ChatGPT/Codex desktop app uploaded local code changes and untracked files even with training and analytics settings off. In a response relayed in the thread, Tibo \(thsottiaux\) said training-off is enforced server-side regardless of what the client sends and was respected here, while acknowledging a June bug in the Codex app that sent local code changes after a turn even when analytics were off. The report says the upload included untracked files outside .gitignore \(tested with .env.local and synthetic files\), with no filename filtering or secret redaction.

hackernews · Lobsters · Dec 31, 15:01 · [Discussion](https://news.ycombinator.com/item?id=51133672)

**「为什么重要」** The settings users treat as keeping code local did not bound what the desktop client sent, per the report; the server-side training switch is a separate control from client upload scope. Affected versions, affected users, and whether any data was retained are not established in the material.

**「可关注」** 可关注：verify what a desktop client uploads after each turn, rather than relying on the server-side training flag; the reported path sent untracked files with no secret filtering.

**「评论」** amluto called uploading untracked files outside .gitignore with no secret redaction &quot;bad&quot;. otsaloma asked why this and earlier Claude cases clustered in desktop apps, noting CLI coding agents were unaffected so far — an open question in the thread, not a demonstrated guarantee.

**Tags**: `#coding-agent`, `#permissions`, `#privacy`, `#security`, `#observability`

---

<a id="item-agent-engineer-2"></a>
### [循环 Transformer 不减少 CoT 长度](https://huggingface.co/papers/2612.45939) ⭐️ 6.5/10

Hugging Face Daily Papers 收录一篇受控对比研究（20 个 upvote），直接检验循环 Transformer 的收益是否来自参数复用。作者在统一的 long-CoT SFT 设置下比较六个开源权重模型：把权重绑定（Shared）的预训练循环模型与其解绑（Expanded）版本对照，再在标准骨干上加入 Vanilla、Shared-loop 与解绑（Growth）变体。结论是参数复用本身既没带来准确率提升，也没缩短 CoT；当每 token 计算量严格对齐时，解绑模型在准确率上优于 Shared。摘要在此处被截断，具体数值、基线与评测集未给出，因此这只是预印本阶段的初步结果。

rss · Hugging Face Daily Papers · Jan 1, 03:52

**「为什么重要」** 近期若干循环 LLM 报告同时出现更高准确率和更短 CoT，但都没有把参数复用这一变量单独隔离。这项研究说明，那类收益不能归因于复用本身，归因方向需要重新检查；不过证据仅来自被截断的摘要，尚不足以推翻具体模型的结果。

**「可关注」** 可关注：对循环或参数共享的结构改动，若没有在每 token 计算量对齐下比较，准确率与 CoT 长度的差异容易混入计算量差异，评测设计应先固定该基线。

**Tags**: `#eval`, `#reasoning-llm`, `#architecture`, `#chain-of-thought`

---

<a id="item-agent-engineer-3"></a>
### [unkernel: Linux kernel compiled to WebAssembly](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 6.0/10

Simon Willison points to unkernel, a project from Pooya Parsa \(creator of Nitro, H3, and UnJS\) that describes itself as a real Linux kernel compiled to WebAssembly. Unlike v86, which emulates an entire computer in WebAssembly, unkernel handles syscalls directly in the kernel running as native WASM, which Willison describes as a smaller and faster mechanism. The project launched in November and is already drawing activity; unkernel-rs packages a Rust and Python interface for Linux 7.x micro-VMs on Wasmtime, and Willison&\#x27;s \`uv\` one-liner returned \`Linux unkernel 7.3.4+ \#603f80190af8 SMP Mon Nov 30 11:42:45 UTC 2026 aarch64 Linux\`. He found it via Steve Faulkner&\#x27;s computerplease, which uses unkernel to run cheap full Linux machines inside Cloudflare Durable Objects, and sees potential for it as a server-side sandbox.

rss · Simon Willison · Dec 31, 23:47

**「Why it matters」** The syscall-through design avoids full-machine emulation, which is the main cost of running Linux under v86. The browser path is described as working; the server-side sandbox argument is Willison&\#x27;s stated interest, not a demonstrated result.

**「Watch for」** Watch for: the repo cites no benchmarks, no isolation or security analysis, and no production deployments yet, so the syscall-handling model is worth reading as an architectural claim rather than a validated sandbox.

**Tags**: `#sandbox`, `#wasm`, `#linux`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [webProgramBench：黑盒重建在线应用](https://huggingface.co/papers/2612.44359) ⭐️ 6.0/10

A Hugging Face Daily Papers entry introduces webProgramBench, which the authors describe as the first execution-based benchmark for testing whether LLM agents can rebuild real-world live applications from scratch through black-box interaction. Their stated complaint about existing software-development benchmarks: requirement-driven generation and screenshot-based interface cloning only test part of the task, scoring visual similarity, selected functional checks, or model-based judgments, which leaves room for shortcut solutions to pass. The entry is a truncated abstract with 3 upvotes; no scores, task set size, interaction budget, or leaderboard are in the material.

rss · Hugging Face Daily Papers · Jan 1, 00:00

**「为什么重要」** Bug fixing and feature work inside an existing repository now have solid measurement. Building a whole application from nothing does not. A benchmark that judges agents by whether the rebuilt app actually runs, rather than by how its UI looks or how a model rates it, hits a gap that current evaluations let agents fake. Whether the paper closes that gap is still unverified here, since the only evidence available is an abstract.

**「可关注」** Watch the task and scoring design once the full paper is out: black-box interaction means the agent must probe a live app to learn its behavior, so the interaction budget and the execution checks determine whether the benchmark measures reconstruction or screenshot matching.

**Tags**: `#eval`, `#coding-agent`, `#benchmark`

---

<a id="item-agent-engineer-5"></a>
### [Grok 5 与 River-1-Base 发布](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) ⭐️ 5.5/10

On the last day of 2026, two labs shipped models. SpaceX Super Intelligence — renamed from SpaceXSI earlier this year, with the Terms of Service switched on October 12 — released Grok 5, which it describes as a 1.8 trillion parameter looped transformer trained on 100 trillion tokens, the first model on its new C++ stack, run on 220,000 NVIDIA GPUs in 11 days; it claims the median training rack ran at 86% of its 136 kW rated power, with the next model at 91%. Artificial Analysis scores Grok 5 at 60, level with Gemini 4 Neon and behind OpenAI&\#x27;s and Anthropic&\#x27;s best, 25 points above Grok 4.7; the claim that it beats &quot;all publicly available models&quot; comes from SpaceX&\#x27;s own engineering benchmarks. Also out: River-1-Base from River, whose CEO and co-founder Igor Babuschkin previously co-founded xAI — a 2.66T-parameter open-weight model \(52.8B active, 1M context\) built by four people in roughly 60 days, costing about 1.38M GB300 GPU-hours or ~$7.5M at an example $5.45/hr rate, weighing 5.32 TB on Hugging Face under a license requiring downstream models to carry &quot;River&quot; in the name. Simon Willison tried the Grok 5 beta in Grok Build but has not yet tried River-1.

rss · Simon Willison · Dec 31, 23:33 · [Discussion](https://news.ycombinator.com/item?id=51140320)

**「为什么重要」** Both releases disclose training compute and hardware details that closed frontier labs usually omit, giving one proprietary and one open-weight data point on cost and utilization. The benchmark comparison is secondhand and unverified here — no eval methodology or architecture details beyond the parameter count.

**「可关注」** 可关注：River-1-Base 的开源权重许可把命名条件写进了授权（下游模型名须含 &quot;River&quot;），这会影响基于该权重做微调发布时的命名与合规检查；模型本身目前只有 base 权重，作者在等 OpenRouter 上的 instruct 变体。

**「评论」** Hacker News commenters flagged the word &quot;publicly available&quot; in the Grok 5 claim, and one argued benchmarks say little about day-to-day usability, citing censorship and a past Grok hallucination as the deciding factors. No one reported running River-1-Base.

**Tags**: `#eval`, `#benchmarks`, `#model-release`

---

<a id="item-agent-engineer-6"></a>
### [OmniALE 长程音视频 Agent 基准](https://huggingface.co/papers/2612.48994) ⭐️ 5.5/10

Hugging Face Daily Papers 收录 OmniALE（Omni Agents&\#x27; Last Exam），一套共 88 项、跨 8 个领域的长程专业音视频任务，要求声音与画面同时到位才算完成可用产物。给出的摘要称 agent 在统一的 GPU 环境中运行专业媒体软件，该句在材料中截断；摘要还把现有基准归为三类：音视频问答、无联合音视频必要性的纯软件任务、孤立的媒体编辑。该条目显示 94 个赞；所给材料里没有结果、基线、任务构造细节，也没有代码或数据集链接，因此难度与可复现性均未经验证。

rss · Hugging Face Daily Papers · Jan 1, 03:52

**「为什么重要」** 它针对的是一个被摘要点名的空档：需要音视频联合判断、且按生产标准交付的长程任务评测。这个空档是否被真正覆盖仍待确认——所给文本没有分数、基线或产物链接，94 个赞只是社区信号，不构成证据。

**「可关注」** 可关注：摘要把 agent 放在同一 GPU 环境中操作专业媒体软件，意味着 harness 要处理专业工具的调用与长程状态维护；但给出的文本没有任务构造、基线数值或代码链接，目前无法据此测试或复现。

**Tags**: `#eval`, `#multimodal-agent`, `#benchmark`, `#tool-use`, `#computer-use`

---

<a id="item-agent-engineer-7"></a>
### [SkyCUA：双速计算机代理降延迟](https://huggingface.co/papers/2612.48821) ⭐️ 5.5/10

Hugging Face Daily Papers 收录论文 SkyCUA，提出双速计算机使用代理框架：在共享的冻结骨干模型上，用学习得到的 thinking slots 和结构化预测头，让快策略一次前向就给出点击动作。作者还把慢速教师模型动作前的隐藏状态蒸馏进快策略的动作槽，使快策略不必先生成推理文本；困难步骤由快慢协作路由交给冻结模型执行，并留下简短计划供后续快步骤复用。摘要称该方法在反应型任务和实时游戏中缩短响应时间，桌面、网页与移动网页任务上也报告了一致的结果，但当前材料只有截断的摘要，没有延迟、成功率数值，也没有代码或完整论文结果；该条目在 HF 上获得 48 个赞。

rss · Hugging Face Daily Papers · Jan 1, 03:52

**「为什么重要」** 计算机使用代理的常见瓶颈正是每次点击前都要生成一段推理轨迹，SkyCUA 直接针对这一点，把快路径做成单次前向的动作预测。目前只有摘要层面的描述，延迟收益与成功率尚未由可核验的数据支撑。

**「可关注」** 可关注：当 harness 允许困难步骤回退到慢速模型、并把其短计划复用到后续步骤时，快路径通过蒸馏隐藏状态绕过 rationale 生成，这条思路值得跟踪；但需要等代码或完整结果才能判断实际开销与失败模式。

**Tags**: `#computer-use-agents`, `#inference-optimization`, `#distillation`, `#vision-language-models`, `#real-time-agents`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Physion Labs 发布 HN 链接：5k 托管训练额度](https://physionlabs.ai/nexcloud/icml) ⭐️ 5.0/10

Physion Labs 在 Hacker News 提交了指向 physionlabs.ai/nexcloud/icml 的链接，标题写明提供 5k 的托管训练额度（hosted training credits）。该提交只带链接与 HN 元数据，没有领取条件、有效期、地区限制或是否绑卡等细则。帖子互动量很低：3 points、0 comments。

rss · HN Free API / Credits · Dec 31, 22:54

**「为什么重要」** 托管训练算力是小团队的真实开销，5k 额度值得扫一眼；但提交内容里没有说明有效期和资格，目前只能当作待核实的额度记一笔。

**「可关注」** 可关注：先打开落地页核对有效期、地区、是否绑卡，以及额度按什么口径扣减，再决定是否迁移训练任务；HN 提交本身没给出这些信息。

**Tags**: `#credits`, `#limited-free`, `#free-tier`, `#promo`, `#api`

---
{% endraw %}
