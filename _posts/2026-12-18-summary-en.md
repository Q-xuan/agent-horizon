---
layout: default
title: "Horizon Summary: 2026-12-18 (EN)"
date: 2026-12-18
lang: en
---

{% raw %}
> From 202 items, 17 important content pieces were selected

---

**Agent Harness Architecture**
1. [ADK Python v1.40.0 安全加固发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [opencode v2.6.0 moves desktop off Electron](#item-harness-arch-2) ⭐️ 7.8/10
3. [MCP TypeScript SDK v2.6.0 adds experimental events, Tasks, Skills](#item-harness-arch-3) ⭐️ 7.8/10
4. [OpenAI Codex plugins](#item-harness-arch-4) ⭐️ 6.5/10

**AI Agent Engineer**
1. [Nemotron 3.5 Decision 充当 Agent 模型交接门控](#item-agent-engineer-1) ⭐️ 8.3/10
2. [Molmo 3 指向与分割头接入 vLLM](#item-agent-engineer-2) ⭐️ 7.8/10
3. [Granite Switch 4.1.2 improves routing adapter, adds MCP agent tools](#item-agent-engineer-3) ⭐️ 7.3/10
4. [opencode v2.6.0 桌面端换用 Rust/Rune](#item-agent-engineer-4) ⭐️ 7.0/10
5. [BOXBOX：任务进行中改写自己的 harness](#item-agent-engineer-5) ⭐️ 7.0/10
6. [公开 AI 基准分数不能直接信](#item-agent-engineer-6) ⭐️ 7.0/10
7. [Mistral 5 Nano 与 Flash 发布：评论区热议低价档基准](#item-agent-engineer-7) ⭐️ 6.5/10
8. [HF paper: attention misalignment in multi-turn chat](#item-agent-engineer-8) ⭐️ 6.5/10
9. [Apriel Agent 企业 agent 后训练配方](#item-agent-engineer-9) ⭐️ 6.5/10
10. [Toy Challenge: 107-task visual agent benchmark](#item-agent-engineer-10) ⭐️ 6.0/10

**AI Daily**
1. [OpenAI posts 2026 global post-election report](#item-ai-daily-1) ⭐️ 6.3/10
2. [Copilot Fusion picks a model per task via three patterns](#item-ai-daily-2) ⭐️ 5.8/10

**AI Deals**
1. [V2EX flags half-price ChatGPT Plus offer](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [ADK Python v1.40.0 安全加固发布](https://github.com/google/adk-python/releases/tag/v1.40.0) ⭐️ 7.8/10

google/adk-python v1.40.0（2026-12-18 发布，对比 v1.39.1）是一次安全加固版本，改动集中在 harness 的各条入口路径。YAML agent 配置的 \`yaml\`/\`ruamel\` 反序列化入口、内部 ADK 开关、核心依赖里的执行 gadget 和私有内置工具名都会被屏蔽；CLI 检查 \`app\_name\` 与 Dockerfile 的 ENV 和字面量是否含换行，并把 Dockerfile 的 \`RUN\`/\`CMD\` 改成 exec 形式。代理下的 LiteLLM 文件上传被限制在配置的代理端点内，端点未知时 fail closed。会话层把旧版 v0 \`events.actions\` 的 unpickling 限制到 ADK、Pydantic 和标准库数据类型的显式 allowlist。依赖下限改为 \`authlib&gt;=1.9.1,&lt;2\`，\`opentelemetry-api\`/\`opentelemetry-sdk\` 上限抬到 \`&lt;=1.45.2\`，并更新 \`telemetry/setup.py\` 与 \`CloudLoggingExporter\` 的 1.45 兼容。

github · gao-yuhan · Dec 18, 01:52

**「设计要点」** 工具层新增 SSRF 防护：校验主机与 IP、固定解析出的 IP、阻止重定向，并留一个 \`allow\_private\_network\_access\` opt-in 开关；覆盖 \`RestApiTool\`、\`OpenAPIToolset\`、\`APIHubToolset\`、\`ApplicationIntegrationToolset\`、\`load\_web\_page\` 和 \`ComputerUseToolset\`。权限边界同时向反序列化收拢：YAML 配置与 v0 session 事件都改为显式 allowlist 准入。

**「改了什么」** 相对 v1.39.1，v1.40.0 把安全校验加到配置解析、CLI/Dockerfile 渲染、会话 unpickling 和工具调用上：BigQuery 增加 SQL 注入防护（含 \`detect\_anomalies\` 的 \`target\_data\` 子查询校验）并把 \`WriteMode.PROTECTED\` 限制在会话匿名数据集内，Spanner 在 \`CREATE DATABASE\` 前按语法校验 \`database\_id\`，\`ExecuteBashTool\` 的 allowlist 按完整 shell token 匹配。功能侧新增向 LiteLLM Proxy 透传 \`x-litellm-session-id\`，并去掉过时的 Gemini 1.x / 2+ 模型 ID 检查。

**Tags**: `#permissions`, `#sandbox`, `#tools`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [opencode v2.6.0 moves desktop off Electron](https://github.com/anomalyco/opencode/releases/tag/v2.6.0) ⭐️ 7.8/10

anomalyco/opencode v2.6.0 replaces Electron and SolidJS with a Rust runtime on Rune for OpenCode Desktop and the embedded Web UI \(PR \#70567, \#70593\). The release also ships experimental Psychoscript GUI plugins: zero-build plain \`.js\` plugins that use a \`plugin.toml\` manifest, installed via \`opencode plugin add\`, gated by permission approval, and hot-reloaded with \`--plugin-hot\` \(\#70596, \#70624\). Agent-side changes: default subagent nesting raised from 1 to 2 with \`general\` allowed to spawn children \(\#70264\), auto-compaction thresholds matched to providers — 1M-context Claude models compact near 367k tokens instead of 850k, and direct OpenAI API keys cap GPT-6.1+ Sol and Terra at 500k \(\#69198, \#70839\). Vendor claims up to 100× faster and 40 MB CPU / 90 MB GPU memory in Windows Task Manager are unverified; release notes are truncated before the Automations Workbench details.

github · github-actions\[bot\] · Dec 17, 08:44

**「设计要点」** GUI plugins run on the same Psychoscript contract as built-in browser, terminal, and review plugins, with permissions approved at install time. \`GET /api/plugin/gui\` now returns local paths rather than \`code\`, so GUI plugins load only from the local sidecar; \`server\` and \`tui\` entrypoints still work. The built-in browser runs in an isolated sandbox and imports Electron cookies on first start.

**「改了什么」** Electron/SolidJS desktop is gone; the \`beta\` desktop channel is retired, leaving \`latest\` and \`dev\`. Existing GUI plugins need updates: imports move from \`@opencode/plugin/gui\*\` to \`@opencode/plugin/gui-experimental/\*\`. Default subagent depth goes 1 → 2, and local sessions can create and message other sessions without a flag \(\#71503\). Auto-compaction now fires earlier \(367k for 1M Claude, 500k for GPT-6.1+ on direct OpenAI keys\), opt-out in config. Legacy sidebar, Inbox layout, tab groups, and the \`Settings → Browser → Open links in\` control are removed; web links open in the OS browser unless \`Shift\`-clicked \(\#71939\). Minimum platforms: macOS 13.0+, Windows 10 1803+, Linux glibc 2.31+; enabling \`browser\` downloads a 134–186 MB engine, skipped by disabling \`browser\`.

**Tags**: `#runtime`, `#tools`, `#permissions`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [MCP TypeScript SDK v2.6.0 adds experimental events, Tasks, Skills](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.6.0) ⭐️ 7.8/10

The official MCP TypeScript SDK released v2.6.0 on 2026-12-17 with three experimental protocol additions. \*\*Events \(SEP-3415\):\*\* servers can be subscribed to through polling, push, or webhook \(\#3209\). \*\*Tasks:\*\* tools can return a task that the client polls \(\#2782\). \*\*Skills:\*\* served via \`extensions: \[skills\]\`, with \`attach\(\)\` deprecated \(\#3066\). The release note carries no implementation paths or breaking-change detail and defers fixes and behavior changes to the per-package server, client, and node changelogs.

github · felixweinberger · Dec 17, 19:00

**「Design points」** Event delivery is caller-selected among polling, push, and webhook, and returned Tasks are polled by the client. The Skills extension replaces the deprecated \`attach\(\)\` registration path. All three are marked experimental, so surface stability is unstated.

**「What changed」** Relative to the prior release, the SDK gains event subscription \(\#3209\), tool-returned client-polled Tasks \(\#2782\), and a Skills extension \(\#3066\); \`attach\(\)\` moves to deprecated status. Bug fixes and behavior changes for the server, client, and node packages are not enumerated in the release note.

**Tags**: `#mcp`, `#tools`, `#runtime`, `#planning`

---

<a id="item-harness-arch-4"></a>
### [OpenAI Codex plugins](https://github.com/openai/plugins) ⭐️ 6.5/10

OpenAI&\#x27;s \`openai/plugins\` repository trended on GitHub as a curated collection of Codex plugin examples. Each plugin sits under \`plugins/&lt;name&gt;/\` with a required \`.codex-plugin/plugin.json\` manifest and optional surfaces including \`skills/\`, \`.app.json\`, \`.mcp.json\`, plugin-level \`agents/\`, \`commands/\`, \`hooks.json\`, and \`assets/\`. The default marketplace is defined at \`.agents/plugins/marketplace.json\` and points to \`plugins/\`; the source excerpt cuts off before completing its note on a separate marketplace for API-key login users. The item is a README/trending snapshot, with no release notes or implementation details.

rss · GitHub Trending Daily · Dec 18, 02:32

**Tags**: `#tools`, `#mcp`, `#subagents`, `#planning`, `#permissions`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Nemotron 3.5 Decision 充当 Agent 模型交接门控](https://huggingface.co/blog/nvidia/nemotron-decide-handoff) ⭐️ 8.3/10

NVIDIA 与 Hugging Face 发布博文，介绍如何微调 Nemotron 3.5 Decision 作为 READY/NOT\_READY 判定器，在 Switchyard 路由中把 coding agent 的后续请求从强模型切到更便宜的模型。做法是让更大的教师模型在已完成轨迹里标出最早可行的交接点，覆盖 1,338 个 SWE-rebench 任务的 1,727 条轨迹；用 52,260 条均衡样本做 LoRA 训练（rank 16、alpha 32、lr 1e-5、batch 32）后，13,367 条验证决策上的准确率从 76.00% 升到 86.95%，Macro F1 从 0.748 升到 0.859。厂商自报结果：Terminal-Bench 2.1 在阈值 0.5 下单次通过的平均 actor API 花费从 $51.58 降至 $28.79（-44.2%），两轮平均解出 70/89，对比强模型单独的 69/89，因运行次数少，作者按持平处理；DeepSWE 1.1 在阈值 0.9 下花费降 39.0%，但解出率 66.08% 低于强模型单独的 69.03%，差 2.95 个百分点。这些数字未经第三方复现，且所用 LoRA adapter 训练于内部版 Nemotron 3.5 Decision，基座权重与公开版不同。

rss · Hugging Face Blog · Dec 17, 22:51

**「为什么重要」** 它把「何时切模型」从静态规则变成由小模型逐轮打分的一次性单向交接，直接对应 harness 里成本与解出率的取舍。DeepSWE 1.1 阈值 0.9 一侧，成本较低的模型处理了 72.9% 的 coding 请求，却只占 15.4% 的 actor API 花费。

**「可关注」** 可关注：READY 分数是需按自有负载调的可调阈值，不是校准过的正确率概率。证据是 DeepSWE 1.1 阈值 0.6 那一档，成本较低的模型处理 83.7% 的 coding 请求，解出率只等于该模型单独运行，花费却超过两倍；复制效果前需自建教师标注流程，因为公开基座权重与内部版不同。

**Tags**: `#orchestration`, `#eval`, `#coding-agent`, `#harness`, `#fine-tuning`

---

<a id="item-agent-engineer-2"></a>
### [Molmo 3 指向与分割头接入 vLLM](https://huggingface.co/blog/allenai/molmo3-vllm) ⭐️ 7.8/10

一位 AllenAI/Hugging Face 工程师在博文中复盘把 Molmo 3 的指向与分割头移植进 vLLM 的过程。这两个头只多出少量参数，却拉长了流水线依赖：\`pre\_process\` 要保存每个图像的位置映射（ViT patch 到视觉 token 的池化关系、patch 对应的像素坐标）与原始尺寸，\`embed\_multimodal\` 要交出池化前的 ViT 特征，\`forward\` 与 \`compute\_logits\` 要共享上一生成步的指向状态，以约束 \`&lt;\|PATCH\|&gt;\`、\`&lt;\|SUBPATCH\|&gt;\`、\`&lt;\|LOCATION\|&gt;\` 的粗细顺序，\`post\_process\` 再用位置映射把 location ID 换回坐标、并把掩码缩放回原图。作者说自己用“侧信道”把这些信息送过去，包括在 tokenizer 里加入从不真正使用的假 token（例如 \`&lt;\|PATCH\_591\|&gt;\`），让位置 ID 混在 token 序列里穿过 vLLM 各阶段。博文附有 tech report、模型与数据、以及一个 vLLM 插件链接；文中未给出移植后的吞吐或精度数据。

rss · Hugging Face Blog · Dec 17, 19:24

**「为什么重要」** Molmo 3 用注意力头打分 patch、subpatch、location 三级键来产生坐标与掩码，而非在文本里生成坐标数字，代价是多出跨阶段的隐藏状态。vLLM 目前没有给这类附加状态留接口，插件式 hack 是作者给出的可行做法，其额外开销与稳定性在摘录中尚未量化。作者据此提出一个更一般的判断：推理代码的结构会反过来影响模型设计。

**「可关注」** 可关注：把额外状态藏进 token 序列的假 token 做法能绕开 vLLM 各阶段不共享状态的问题，代价是污染 tokenizer 与词表，接入前需要单独校验这些不会由模型生成的 token 是否会影响解码与批处理。

**Tags**: `#inference`, `#vllm`, `#multimodal`, `#grounding`, `#toolchain`

---

<a id="item-agent-engineer-3"></a>
### [Granite Switch 4.1.2 improves routing adapter, adds MCP agent tools](https://huggingface.co/blog/ibm-granite/granite-switch-4-1-2) ⭐️ 7.3/10

IBM and Hugging Face released Granite Switch 4.1.2, which retrains the Decision adapter for Granite 4.1 8B and 30B with a new objective that rewards ranking the correct option first and producing calibrated probabilities. On the Jev Decision Index, the 30B LoRA rises from 53.8 to 67.6 and the 8B LoRA from 48.2 to 64.4. The release also ships four agent adapter functions—query clarification, answerability check, hallucination detection, and citation generation—as an MCP server any tool-calling model can call. In an AskIBM lab test, a composed 8B Switch router handled a full turn in a median 3.65 seconds versus 8.5 seconds for Claude Sonnet 5&\#x27;s routing call alone, and matched Claude&\#x27;s answer-or-route decision on 85% of 1,000 unseen turns; these are lab results, not production measurements.

rss · Hugging Face Blog · Dec 17, 17:52

**「Why it matters」** Agent builders can offload routing and verification steps to a small model through a standard MCP tool interface while keeping a frontier model for the main task. The AskIBM numbers suggest possible latency savings, but the comparison sets a lab turn with three adapters against a single routing call.

**「What to watch」** Worth watching: the 3.65-second result includes three adapters on one GPU but is compared with Claude Sonnet 5&\#x27;s routing call alone, so the 85% agreement and the speedup leave end-to-end production latency untested.

**Tags**: `#mcp`, `#orchestration`, `#eval`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [opencode v2.6.0 桌面端换用 Rust/Rune](https://opencode.ai/changelog/v2.6.0) ⭐️ 7.0/10

opencode v2.6.0（2026-12-17）将 Electron 桌面客户端替换为原生 Rust/Rune 实现，变更记录指向两个可追溯 PR：Electron 侧 opencode\#50327 与 Rust 侧 opencode-rune\#905。可核对的启动数据是 Windows 热启动：首次绘制 556 ms → 38.1 ms（14.6x），输入可编辑 597 ms → 40.0 ms（14.9x）。HN 标题中的“100x”没有对应证据，评论者据上述数字判断实际约 15x。改动范围限于客户端外壳，不涉及 agent loop、协议或评测 harness。

hackernews · wondersky · Dec 17, 15:01 · [Discussion](https://news.ycombinator.com/item?id=50936753)

**「为什么重要」** 这提供了一个把宣传倍数与可验证数据分开看的样本：同一份变更记录里既有 PR 链接，也有平台限定的具体毫秒数。对做 coding agent 的人来说，它改变的是桌面外壳的启动开销，对代理行为本身尚无已证实的影响。

**「可关注」** 可关注：引用这类加速数字前，先看基线平台与指标定义——这里的 14.6x–14.9x 只来自 Windows 热启动的首次绘制和输入就绪两项。

**「评论」** 共识是“100x”说法不成立：评论者翻出 PR 后找到的最优数据约为 15x，并认为这个量级本身合理。分歧在于动机与代价，一位写过多款 Electron 应用的人说自己转向自研 Rust GUI 组件库（基于 NuxtUI），原因是缺少成熟的跨平台原生 GUI 库；另一人认为内存价格上涨让开发者重新在意内存占用。也有人指出 Rust 编译慢、占磁盘，自己因此转向 Go。

**Tags**: `#coding-agent`, `#harness`, `#observability`

---

<a id="item-agent-engineer-5"></a>
### [BOXBOX：任务进行中改写自己的 harness](https://huggingface.co/papers/2611.09218) ⭐️ 7.0/10

Hugging Face 每日论文介绍 PerfRace 与 BOXBOX。PerfRace 面向长时间运行的软件性能优化；BOXBOX 让 agent 在同一任务进行中触发 harness 改写，由 kernel 管理热重载并保留执行上下文。摘要提到会在 PerfRace 上做匹配条件下的评估，但所给文本在此截断，没有结果、数字或代码链接。论文页当前有 28 个赞。

rss · Hugging Face Daily Papers · Dec 18, 02:32

**「Why it matters」** 现有离线 harness 优化依赖参考答案，并把优化结果复用到留出任务上。论文指出，长任务会暴露离线优化后的 harness 未必能应对的新困难，因此把问题换成：agent 能否借助任务内经验递归改写自己的 harness。

**「What to watch」** 可关注：kernel 管理的热重载如何在改写后保住执行上下文。这是 BOXBOX 在机制层面最具体的一点。目前只看得到摘要层面的描述，评估细节尚未公布。

**Tags**: `#harness`, `#eval`, `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-6"></a>
### [公开 AI 基准分数不能直接信](https://hamel.dev/blog/posts/benchmarks/) ⭐️ 7.0/10

hamel.dev 于 2026 年 12 月 17 日发布文章，批评广泛引用的公开 AI 基准影响模型选型和 AI 预算。文章援引 Eugene Yan 对约 20 个评测的审计：其中存在不可能完成的任务、grader 错误、模型谨慎行为被扣分或忽略等问题；在 Terminal-Bench 4 中补上未说明的要求后，同一模型从 63% 升至 89%；LiveMCPBench 同一 agent 与 judge 重复运行 23 次，分数在 58% 到 77% 之间波动。作者还引用 Florian Brand 对 AutomationBench、OfficeQA Pro v2 的审计，以及 SWE-bench Multimodal v2 去掉图像后分数几乎不变等案例，认为公开基准只适合粗略缩小候选模型范围，产品决策应依赖自建 evals。文章给出阅读 trace 的审计方法，并以 DeepSWE 的 etree-xml-diff-patch 任务为例，指出实际 prompt 与其“简短、行为导向”的宣称不符；这些案例来自已发布 trace 或作者自行运行，尚非独立复现。

rss · Hamel Husain · Dec 17, 08:00

**「为什么重要」** 团队若用公开榜单做采购或模型选型，分数可能把 grader、harness 或 prompt 的问题当成模型能力差异。文章提供的 trace 检查清单，可以低成本验证一个基准是否在测它宣称的东西。

**「可关注」** 可关注：先用公开 benchmark 缩小候选范围，再用自建 evals 做产品决策；审一个陌生榜单时，优先读接近饱和基准的失败 trace、重复运行波动大的任务，以及 grader 检查 prompt 未声明规则的任务。

**Tags**: `#eval`, `#benchmarks`

---

<a id="item-agent-engineer-7"></a>
### [Mistral 5 Nano 与 Flash 发布：评论区热议低价档基准](https://mistral.ai/news/mistral-5/) ⭐️ 6.5/10

Mistral 官方发布 Mistral 5 Nano 与 Flash 两款模型；Hacker News 于 2026-12-17 出现指向该发布页的讨论（作者 terramex）。可核对的信息只有评论者自述：Nano 在 AA cyber index 得 64 分，与称为 Kimi K3.1 的模型同分；Flash 在一位评论者自己设计的“数据分析考题”中答对 41/43（其称为 A 级，与 Haiku 5.5、DeepSeek V4.1 Flash、Muse Ember 1.1 同场比较）。评论提到 Nano 为 5-bit 或 6-bit 量化后可在 DGX Spark 或 Strix Halo 这类硬件上运行，但关于大上下文的说法被截断。所给材料中没有官方基准表、价格、时延、上下文长度或工具调用数据，因此这些数字仅来自评论区。

hackernews · terramex · Dec 17, 18:33 · [Discussion](https://news.ycombinator.com/item?id=50940325)

**「为什么重要」** 做 coding agent 的人常需要便宜、可连续运行的模型来完成逐次提交的安全扫描或低成本的子任务，评论者正是按这一场景评价 Nano。不过官方是否给出对应价位与上下文规格尚无法从材料中确认，这些判断仍停留在评论者的一手试用层面。

**「可关注」** 可关注：评论区把 Nano 的性价比与本地可运行性当作主要卖点，但一位评论者同时认为即便到 Mistral 5，距离帕累托前沿仍有距离，这说明同一批基准声称在不同自建考题上会得出相反结论，因此选型前需要查看原始发布页的官方数据。

**「评论」** 共识是这代相比 Mistral 前代进步明显：一位评论者称 Mistral Large 4 在其考题中只拿到 C，Nemotron 3.5 Super VL 为 D+。分歧在于测得的基准能否代表真实使用，有人直言“希望基准反映实际”，也有人指出自家考题里 Flash 上了帕累托前沿，而同一讨论中另一位评论者认为它仍未进入帕累托前沿。

**Tags**: `#eval`, `#coding-agent`, `#model-release`, `#local-inference`

---

<a id="item-agent-engineer-8"></a>
### [HF paper: attention misalignment in multi-turn chat](https://huggingface.co/papers/2612.11568) ⭐️ 6.5/10

A Hugging Face Daily Papers listing \(98 upvotes, published 2026-12-18\) introduces a User Attention Prediction task and a 40,375-turn real-world benchmark that tests whether models can anticipate what users focus on in a follow-up reply. The authors report that this focus falls before the end of the reply in nearly half of all turns, and that new content arriving after the focus point sees under 1% proactive uptake. Controlled multi-turn experiments further show that limiting per-turn reception degrades task success and can collapse collaboration. The abstract is truncated mid-sentence \(&quot;front-loading precisely pr&quot;\), and the listing carries no code or repository link.

rss · Hugging Face Daily Papers · Dec 18, 02:32

**「Why it matters」** It pins multi-turn communication friction to a measurable location: where in a reply the user&\#x27;s attention actually sits. That bears on eval design and how context is packed across turns. The posting is a preprint listing with no agent-harness-specific results, so the numbers are stated by the authors, not independently confirmed.

**「What to watch」** What to watch: the abstract&\#x27;s final intervention — front-loading content — is cut off, so the suggested fix is unverified; the benchmark itself, not the remedy, is the concrete artifact here.

**Tags**: `#eval`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-9"></a>
### [Apriel Agent 企业 agent 后训练配方](https://huggingface.co/papers/2612.25636) ⭐️ 6.5/10

Apriel Agent Preview 是一个开放权重的企业 agent，从 google/gemma4-26B-A4B-it 后训练而来；该论文条目在 Hugging Face Daily Papers 上获得 16 upvotes。配方使用 AutoSynthData 生成可验证任务，让这些任务针对特定能力缺口，并控制任务难度；随后按难度分阶段训练，让更难、更专门的任务建立在共同基础之上，最后用蒸馏和合并把各专项改进汇入一个模型。作者称约 12,500 GPU-hours 的预算下保住了基座的通用能力，但给出的内容里没有基准数字或评测结果，条目本身也只是 preview。

rss · Hugging Face Daily Papers · Dec 18, 02:32

**「Why it matters」** 公开材料里少见把企业 agent 后训练的任务合成、难度分级和算力预算一起写出来，而不只是给模型卡；收益是否可复现尚未证实。

**「Watch for」** 可关注：AutoSynthData 的难度控制与分阶段训练怎么配合，这是可复用的部分；12,500 GPU-hours 与“保住基座能力”目前都只是作者陈述，等评测数字。

**Tags**: `#eval`, `#orchestration`, `#coding-agent`, `#post-training`

---

<a id="item-agent-engineer-10"></a>
### [Toy Challenge: 107-task visual agent benchmark](https://huggingface.co/papers/2612.26079) ⭐️ 6.0/10

Hugging Face Daily Papers listed Toy Challenge, a benchmark of 107 interactive tasks that tests visual agents on basic action abilities. The authors split abilities into two groups: Information Use, which covers L1 Perception \(recognizing visible properties\) and L2 Control \(executing precise movements\), and Information Acquisition, which covers L3 Exploration \(uncovering hidden states\) and L4 Induction \(inferring reusable rules from feedback\). The paper argues that existing benchmarks either measure passive perception without manipulation or mix basic actions with domain knowledge, long-horizon planning, and robot embodiments. Only a truncated abstract is available: no results tables, baselines, code link, or leaderboard appear in the entry. The listing had 17 upvotes as of 2026-12-18.

rss · Hugging Face Daily Papers · Dec 18, 02:32

**「Why it matters」** The taxonomy is the useful part: it separates perception and control from exploration and induction, so a failure can be attributed to one layer instead of a whole task. Claimed gaps in agent ability are the authors&\#x27; argument, not yet verified by published numbers in this entry.

**「Watch for」** Watch: whether the 107 tasks come with per-level scoring, since aggregate accuracy would hide the L1/L2 versus L3/L4 split the benchmark is built on.

**Tags**: `#eval`, `#multimodal-agents`, `#benchmark`, `#agent-evaluation`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [OpenAI posts 2026 global post-election report](https://openai.com/index/global-post-election-report) ⭐️ 6.3/10

OpenAI published a global post-election report on December 17, 2026, reviewing how ChatGPT helped voters find reliable information in 2026. The report also covers OpenAI&\#x27;s efforts to curb AI misuse and protect election systems. The posted text is a high-level description only: no country-level findings, measured usage figures, or policy changes are included in it.

rss · OpenAI Blog · Dec 17, 17:00

**「为什么重要」** This is a first-party account from a model provider about election-related use of its own product, so the claims are self-reported. The title indicates the report covers the 2026 election cycle globally, but the excerpt provides no independent verification of the outcomes it claims.

**「可关注」** 可关注：这是 OpenAI 自身的选举使用情况说明；摘要未给出滥用拦截量、国别分布或政策调整，需要查原文才能判断变化。

**Tags**: `#policy`, `#product`, `#lab`

---

<a id="item-ai-daily-2"></a>
### [Copilot Fusion picks a model per task via three patterns](https://blog.github.com/ai-and-ml/how-github-copilot-fusion-picks-a-model-and-other-questions-from-github-copilot-day/) ⭐️ 5.8/10

GitHub&\#x27;s post-event Q&amp;A from Copilot Day, streamed December 15, 2026, explains how Copilot Fusion routes each request: it reads what the task needs, checks real-time model health and availability, then chooses the most efficient approach that clears the quality bar for the user&\#x27;s effort level. Most requests run on a single model; others use a cascade, where an efficient model drafts and a judge accepts or escalates to a stronger one, or a critique pattern, where one model drafts, other models review in parallel without editing the draft, and the drafter revises. GitHub restates its claim of 58% lower cost than Opus 5.5 Max with Claude Code and 41% lower energy from its Microsoft AI for Good Lab partnership; the post carries the figure with no independent detail.

rss · GitHub Blog · Dec 17, 23:34

**「Why it matters」** Routing is becoming a product surface: cost and latency depend on which execution pattern a harness picks and at what effort level, not on one fixed model.

**「What to watch」** Watch the critique pattern&\#x27;s read-only reviewer constraint: reviewers flag problems and never edit the draft, which bounds escalation cost and keeps authorship in one place.

**Tags**: `#product`, `#model`, `#industry`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [V2EX flags half-price ChatGPT Plus offer](https://www.v2ex.com/t/1265530#reply21) ⭐️ 5.0/10

A V2EX post claims ChatGPT Plus is half-price for the first 6 months, or roughly $10 per month, for US PayPal users. The post provides a screenshot but no official offer link, terms, or expiry date. The claim is a second-hand forum report, not an OpenAI announcement.

rss · V2EX Hot · Dec 17, 10:35

**「Why It Matters」** If the offer is live, it would cut the cost of a ChatGPT Plus subscription by about half for eligible US PayPal users. Verify the price and eligibility in ChatGPT or PayPal billing before counting on it.

**「What to Watch」** Watch for: this is a V2EX report with no official offer page or deadline, so confirm the discount and US PayPal requirement before subscribing or renewing.

**Tags**: `#promo`, `#coupon`, `#region-limited`, `#chatgpt-plus`

---
{% endraw %}
