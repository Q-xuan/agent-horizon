---
layout: default
title: "Horizon Summary: 2026-12-19 (EN)"
date: 2026-12-19
lang: en
---

{% raw %}
> From 229 items, 20 important content pieces were selected

---

**Agent Harness Architecture**
1. [Mastra Core 1.91.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [Intelligent UI 如何生成界面](#item-harness-arch-2) ⭐️ 7.8/10
3. [google/adk-python v1.40.0 安全加固发布](#item-harness-arch-3) ⭐️ 7.3/10
4. [openai-agents-js agents-realtime 0.24.0 发布](#item-harness-arch-4) ⭐️ 7.3/10
5. [openai/plugins 的 Codex 插件示例仓库](#item-harness-arch-5) ⭐️ 5.5/10

**AI Agent Engineer**
1. [Qwen4-35B 发布单一 LoRA 适配器](#item-agent-engineer-1) ⭐️ 8.3/10
2. [Gemini Helium 发布：官方博客与 HN 讨论](#item-agent-engineer-2) ⭐️ 7.5/10
3. [Anthropic 开源 Rattle 语言与编译器](#item-agent-engineer-3) ⭐️ 7.0/10
4. [GPT-Live-1.2 adds full-duplex video](#item-agent-engineer-4) ⭐️ 7.0/10
5. [AutoCV-Bench：46 项 CV 工程评测](#item-agent-engineer-5) ⭐️ 6.5/10
6. [ARC-AGI-3D: 3D abstract-goal benchmark](#item-agent-engineer-6) ⭐️ 6.0/10
7. [HF 论文：SubtleLens 检验 harness 对非言语线索的感知](#item-agent-engineer-7) ⭐️ 6.0/10
8. [Codar-Bio-Bench：生物信息学 agent 评测基准](#item-agent-engineer-8) ⭐️ 6.0/10

**AI Daily**
1. [OpenAI adds full-duplex video to GPT-Live-1.2](#item-ai-daily-1) ⭐️ 8.8/10
2. [Gemini Helium Joins Antigravity Robotics](#item-ai-daily-2) ⭐️ 8.8/10
3. [Gemma 4 RLFT cuts SQL latency 26%](#item-ai-daily-3) ⭐️ 8.3/10
4. [OpenAI tracks human oversight of Codex experiments](#item-ai-daily-4) ⭐️ 7.3/10
5. [ChatGPT 智能 UI 架构拆解](#item-ai-daily-5) ⭐️ 6.8/10
6. [OpenAI claims faster inference on Etched chips](#item-ai-daily-6) ⭐️ 6.8/10
7. [GitHub Copilot Day：Fusion 如何选模型](#item-ai-daily-7) ⭐️ 6.8/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [Mastra Core 1.91.0 发布](https://github.com/mastra-ai/mastra/releases/tag/%40mastra/core%401.91.0) ⭐️ 7.8/10

Mastra released @mastra/core 1.91.0, adding an optional accessibility-tree interface to SandboxComputer for reading and operating Linux desktops by ref, alongside an experimental PlatformSandbox desktop template with screenshots, input control, and a noVNC viewer. Knowledge importers gain read-only ctx.items.lookup\(sourceIds\) and ctx.knowledge, backed by new body-hash columns in @mastra/pg and @mastra/libsql, so they can detect edits made by people. The release also adds vault.recoverBindingToken\(\) for multi-replica brokers, fixes Valkey/Redis Streams behavior for high-volume workflows, and removes the appearance prop and related exports from @mastra/playground-ui.

github · PaulieScanlon · Dec 18, 11:00

**「设计要点」** SandboxComputer exposes accessibility control only when the workspace sandbox supports it; agents read a control tree and act by ref instead of pixels. Importer read hooks are optional: without readItems and readKnowledge, lookups and ctx.knowledge stay undefined. Token recovery returns the current session token without rotating it and returns null after lease expiry.

**「改了什么」** Relative to the previous release, agents can control desktop GUIs through an accessibility tree and a new experimental desktop template; knowledge importers can read their own stored items and pages and see human edits, with pre-upgrade items lacking a body baseline until their next upsert. Multi-replica brokers can reuse binding tokens, and @mastra/playground-ui has a breaking removal of appearance props plus ActivityAppearanceProvider, ActivityAppearance, activityAppearance in AgentChatFeatures, and ActivitySpacer.

**Tags**: `#sandbox`, `#tools`, `#memory`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [Intelligent UI 如何生成界面](https://openai.com/index/how-we-built-intelligent-ui) ⭐️ 7.8/10

OpenAI Engineering 发文介绍 Intelligent UI：ChatGPT 可以用一个为当次回答定制的界面代替纯文本作答。响应格式接近 MDX，模型用 JSX 拼装界面，界面组件由 box、text 等自研低级原语提供，交互靠 JavaScript 实现，文中代码示例出现 \`useState\(\)\` 与 \`&lt;Heading state=\{ui\} /&gt;\`。支撑该格式需要新的服务端编译器、客户端运行时和各平台原生渲染器，OpenAI 称这是 ChatGPT 响应系统自上线以来最大的改动之一。文章只写到动机与格式取舍，沙箱、流式渲染、状态校验部分未在节选中出现。

rss · OpenAI Engineering · Dec 18, 08:00

**「设计要点」** 原语粒度被刻意卡在中间：足够低层，能拼出预想之外的界面；又足够抽象，模型不必每次重搭一套 UI 系统。JavaScript 保持完整能力，但状态原语限定在所有平台都安全可用的子集，对 Markdown、JSX、JavaScript 的语法偏离只限安全或时延所需。此前路线被否掉的原因也写明：内联 HTML 生成慢、token 消耗大，移动端要放进 WebView，多个 WebView 同时开会崩溃；预制卡片快且原生，但用户需求稍变就失效，比如双城天气无法并排对比。

**Tags**: `#runtime`, `#tools`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [google/adk-python v1.40.0 安全加固发布](https://github.com/google/adk-python/releases/tag/v1.40.0) ⭐️ 7.3/10

google/adk-python v1.40.0（2026-12-18）以安全加固为主，附带一批 Gemini 兼容性修复。YAML agent 配置禁用 \`yaml\` / \`ruamel\` 反序列化入口、内部 ADK 开关和私有内置工具名；遗留 v0 \`events.actions\` 的 unpickling 收紧到 ADK、Pydantic 与标准库数据类型的显式白名单。\`RestApiTool\`、\`OpenAPIToolset\`、\`APIHubToolset\`、\`ApplicationIntegrationToolset\`、\`load\_web\_page\`、\`ComputerUseToolset\` 增加 SSRF 防护：主机 / IP 校验、IP pinning、禁止重定向，\`allow\_private\_network\_access\` 需显式开启。CLI 校验 \`app\_name\` 与 Dockerfile ENV / 字面量中的换行，\`RUN\` / \`CMD\` 改为 exec 形式渲染；依赖要求 \`authlib&gt;=1.9.1,&lt;2\`，\`opentelemetry-api\` / \`opentelemetry-sdk\` 上限提到 \`&lt;=1.45.2\`。LiteLLM 代理文件上传被限制在已配置的代理端点内，端点未知时 fail closed。发布说明被截断，完整范围只部分可见。

github · gao-yuhan · Dec 18, 01:52

**「设计要点」** 安全边界压在工具层与反序列化层：SSRF 校验与 IP pinning 下沉到各个内置 toolset，网络访问默认拒绝、私有网段显式 opt-in；\`ExecuteBashTool\` 白名单按完整 shell token 匹配。BigQuery 侧加 SQL 注入防护（含 \`detect\_anomalies\` 的 \`target\_data\` 子查询校验），\`WriteMode.PROTECTED\` 限定在会话匿名数据集内；Spanner 在 \`CREATE DATABASE\` 前按语法校验 \`database\_id\`。

**「改了什么」** LiteLLM Proxy 请求现在把 ADK session ID 作为 \`x-litellm-session-id\` 转发，同时尊重调用方自带的关联 header 与 body 字段。\`UrlContextTool\`、\`BuiltInCodeExecutor\`、\`VertexAiRagRetrieval\`、\`output\_schema\_utils\` 与内置搜索 / grounding 工具移除过时的 Gemini 1.x / 2+ model-id 判断，无编号模型名（如 \`gemini-flash-latest\`）按当前模型处理。Gemini 4+ 改为发送 \`ThinkingLevel.HIGH\` / \`ThinkingLevel.MEDIUM\`，不再用默认 \`thinking\_budget=10240\`；Gemini 3+ 在 Gemini Developer API 上开启 \`include\_server\_side\_tool\_invocations=True\` 以组合服务端内置工具与函数工具；\`DatabaseSessionService\` 对 \`StaticPool\` 关闭 \`pool\_reset\_on\_return\`，避免内存 SQLite 并发回滚。

**Tags**: `#runtime`, `#tools`, `#permissions`, `#sandbox`

---

<a id="item-harness-arch-4"></a>
### [openai-agents-js agents-realtime 0.24.0 发布](https://github.com/openai/openai-agents-js/releases/tag/%40openai/agents-realtime%400.24.0) ⭐️ 7.3/10

openai/openai-agents-js 发布 @openai/agents-realtime@0.24.0 补丁版。新增可选策略：在 agent 上设 \`mcpConfig.toolNeedsApproval\` 为 \`true\`，本地 MCP 工具的每次调用都要单独批准；也可传回调挑选哪些调用需要批准（\#2903）。Realtime 侧把输入字幕的默认转写模型换成 \`gpt-live-transcribe\`，可改 \`audio.input.transcription\` 换模型、传 \`null\` 关闭；并修掉手动打断后迟到的 WebSocket 音频重新拉起播放的问题。依赖 \`ws\` 从 8.23.1 升到 8.23.2，\`@openai/agents-core\` 同步到 0.24.0。

github · openai-sdks\[bot\] · Dec 18, 04:13

**「设计要点」** 审批卡在本地 MCP 工具调用这一层，粒度是单次调用，不是一次授权长期有效。启用前要先升级所有 worker；若工具列表本身变了，得开新 run；批准前要先恢复 pending run。已保存的审批记录不能授权这类调用。也就是说，审批状态绑在该次 run 的上下文里，不落成可复用的凭证。

**「改了什么」** 相对上一版：多了本地 MCP 工具逐次审批策略；Realtime 输入转写默认模型改为 \`gpt-live-transcribe\`；修掉打断后迟到的 WebSocket 音频会自动恢复播放；\`ws\` 依赖升到 8.23.2，核心包跟到 \`@openai/agents-core@0.24.0\`。

**Tags**: `#mcp`, `#permissions`, `#tools`, `#runtime`

---

<a id="item-harness-arch-5"></a>
### [openai/plugins 的 Codex 插件示例仓库](https://github.com/openai/plugins) ⭐️ 5.5/10

The openai/plugins repository trended on GitHub as a curated collection of Codex plugin examples. Each plugin sits under \`plugins/&lt;name&gt;/\` with a required \`.codex-plugin/plugin.json\` manifest plus optional companion surfaces: \`skills/\`, \`.app.json\`, \`.mcp.json\`, plugin-level \`agents/\`, \`commands/\`, \`hooks.json\`, and \`assets/\`. A default marketplace file at \`.agents/plugins/marketplace.json\` indexes the standard \`plugins/\` directory, and the README notes that API key login users get a separate marketplace \(the snippet is truncated\). There is no release note, implementation code, or protocol change in the item, only the repository layout and README excerpt.

rss · GitHub Trending Daily · Dec 18, 23:00

**「设计要点」** The layout separates a per-plugin manifest from optional surfaces, so skills, MCP servers, subagents, commands, and hooks are declared as files under the plugin directory rather than hard-coded in the harness. The \`.agents/plugins/marketplace.json\` index acts as a directory pointer, with a distinct marketplace path for API key login users.

**Tags**: `#tools`, `#mcp`, `#subagents`, `#runtime`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Qwen4-35B 发布单一 LoRA 适配器](https://huggingface.co/blog/qwen4-harness-adapters) ⭐️ 8.3/10

Hugging Face released Qwen4-35B-A3B-pi-adapted, a single LoRA adapter for the Pi coding agent trained with RL to cover the low, high and xhigh reasoning levels. It was trained with TRL&\#x27;s AsyncGRPOTrainer on 447 tasks from the hard subset of UltraTerminal, using GRPO that runs each task at all three efforts and averages the losses. Hugging Face reports a 69.3% solve rate \(avg@3\) on SWE-bench Pro Hard at high effort for both the adapter and the base model, and says the adapter at high uses 21% fewer output tokens per solved attempt than the base model at low. The adapter and a merged GGUF for llama.cpp are available; the token-count comparison uses a different filtered task subset than the solve-rate numbers, and the results are self-reported.

rss · Hugging Face Blog · Dec 18, 00:00

**「为什么重要」** The release targets a common coding-agent cost problem: getting high-effort accuracy without paying high-effort token cost. Because the adapter, merged GGUF and training recipe are public, the multi-effort training setup can be inspected, though the headline numbers have not been independently reproduced.

**「可关注」** 可关注：the released recipe makes the multi-effort GRPO baseline and its length-penalty schedule reproducible, but compare token savings only within the same task subset, since the post&\#x27;s token counts use a filtered set.

**Tags**: `#harness`, `#coding-agent`, `#eval`, `#lora`, `#open-weights`

---

<a id="item-agent-engineer-2"></a>
### [Gemini Helium 发布：官方博客与 HN 讨论](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) ⭐️ 7.5/10

Google 于 2026-12-18 在官方博客发布 Gemini Helium，定位为新的 Gemini 模型。给出的材料只有标题、链接和 HN 讨论，官方博客正文未提供：目前没有基准分数、定价、上下文长度、API 或工具调用细节。HN 帖子 544 分、447 条评论，讨论集中在音频感知、不同 thinking level 下的行为差异，以及第三方基准上的表现。

hackernews · \_hmj · Dec 18, 16:33 · [Discussion](https://news.ycombinator.com/item?id=50953587)

**「为什么重要」** 新模型发布是 agent 工程师重新跑评测、刷新基线的时点，尤其是音频输入与多轮长任务这两类。但现有能力说法都来自第三方评论，官方指标仍待补充，暂不能当成已证实的结论。

**「可关注」** 可关注：有评论者称 Helium 与 neon 在工具增强下可做细粒度的 IPA 标注、切分和副语言特征标注；这类用法值得对比测试，但需先拿到官方规格与价格。

**「评论」** 评论里较一致的看法有两条：Gemini 命名难记，跨厂商对比费劲；音频感知方面，顶配 Gemini 是评论者目前能找到的最优选择，Anthropic 在该方向缺席。分歧在于实测体验：有人称 Helium 在 Minecraft 多智能体长时程基准上是最强的 Google 模型，速度与成本的平衡适合延迟敏感任务；也有人用 SVG 渲染测试观察到各 thinking level 输出差异比近期任何模型都大。另有评论者认为 Google 的品牌认知拖累了模型口碑。

**Tags**: `#eval`, `#coding-agent`, `#orchestration`, `#model-release`

---

<a id="item-agent-engineer-3"></a>
### [Anthropic 开源 Rattle 语言与编译器](https://github.com/anthropics/rattle) ⭐️ 7.0/10

Anthropic 将 anthropics/rattle 放到 GitHub：一门早期研究阶段的语言和编译器，主打形式化 refinement 与验证，切入点是 AI 生成的代码。仓库带有一份成文的 refinement 定理，但既没有基准测试，也没有评测数据，也没有生产使用的说法。创建者 Ben Driscoll、Rohan Yadav，以及用 sujayakar 账号发言的第三人，在 Hacker News 上答问，并说明这次发布只是研究原型，目的是分享思路、征集反馈。

hackernews · guybedo · Dec 18, 16:15 · [Discussion](https://news.ycombinator.com/item?id=50953345)

**「为什么重要」** 做 coding agent 工具链的人第一次看到一个面向生成代码的验证型语言，且来自模型厂商自己。眼下能确认的只有设计主张：没有基准测试，没有评测数据，形式化保证尚未被量化。

**「可关注」** Watch: 读 refinement 定理的假设清单，而不是读结论。没有基准测试与评测数据之前，外部读者无法拿它和现有的生成代码检查手段做对比。

**「评论」** 有读者（johnbender）顺着 README 翻到编译器说明，想找到所假设的 fairness 概念（强还是弱），却只看到一堆零散的不支持案例，因此难以判断这套验证适用范围。另一位（nyc\_pizzadev）提出，AI 时代的新语言还需要第四根支柱「human understanding」，降低人类接受代码的阻力。

**Tags**: `#coding-agent`, `#programming-language`, `#formal-verification`, `#research-artifact`, `#toolchain`

---

<a id="item-agent-engineer-4"></a>
### [GPT-Live-1.2 adds full-duplex video](https://openai.com/index/introducing-gpt-live-1-2/) ⭐️ 7.0/10

OpenAI published a first-party announcement for GPT-Live-1.2, which adds full-duplex video to its real-time model. The supplied material carries only the title and the Hacker News thread: no benchmarks, latency figures, pricing, or architecture notes are available to verify the capability. In the thread, one commenter \(mpeg\) reports wiring GPT-Live-1.2 into an MCP-based PS5 gaming companion that now takes a full h264 video stream and can take control of the device through a Raspberry Pi Zero, summing the setup up as a &quot;proper gaming companion.&quot; Another commenter \(Lucasoato\) reports perceived quality downgrades across OpenAI&\#x27;s recent audio and live models, compared with an earlier live mode that had no internet search but higher latency and more natural conversation.

hackernews · ilkkao · Dec 18, 16:04 · [Discussion](https://news.ycombinator.com/item?id=50953208)

**「Why it matters」** Full-duplex video plus the MCP integration described in the thread point at a loop where a real-time model watches a live stream and acts on a device, which is close to what real-time agents need. What is actually verified today is only the release and one anecdotal setup; the reported audio-model regressions are an unverified user impression.

**「Watch for」** Worth checking: with no published latency or quality numbers, and one tester reporting regressions in recent OpenAI audio models, run your own evals before moving a live pipeline onto GPT-Live-1.2.

**「Discussion」** Reaction splits between interest in the multimodal pipeline and doubt about the target user: several commenters ask who the product is for, and two misread or question what the model can know — one assumed &quot;full-duplex video&quot; meant a human-looking avatar stream, another asked how an LLM could judge things like cake-batter thickness.

**Tags**: `#mcp`, `#multimodal`, `#realtime`, `#tooling`

---

<a id="item-agent-engineer-5"></a>
### [AutoCV-Bench：46 项 CV 工程评测](https://huggingface.co/papers/2612.29408) ⭐️ 6.5/10

AutoCV-Bench 在 Hugging Face Daily Papers 上线（2026-12-18，38 次点赞），把前沿模型从预测器改作自主计算机视觉工程师：46 个应用级 CV 问题覆盖六个领域，每题给出人类专家参考解与算力预算。四个前沿模型跑两种 agent 配置——独立端到端开发的 Independent CV Agent，以及指导固定编码 agent 的 CV Expert。摘要称模型整体超过固定编码 agent 基线、平均达到人类参考水平，但排名随配置变化：Claude Fable 5.2 在 Independent 设置下领先。给出的正文是截断摘要，没有逐任务结果、通过率或分数，也没有代码与数据链接；模型名「Claude Fable 5.2」与已知发布对不上，可复现性从这条条目本身无法核验。

rss · Hugging Face Daily Papers · Dec 18, 00:00

**「为什么重要」** 做 agent 评测的人可以直接借用这套设计：人类专家参考解加算力预算作为基线，再对比「独立 agent」与「专家指导固定编码 agent」两种编排。已给出的结论是平均分持平人类参考、且排名随配置翻转；影响有多大仍取决于该基准本身的可信度，而目前只有摘要级证据。

**「可关注」** 同一组模型在两种 agent 设置下排名互换，说明 harness 配置本身就是评测结果的一部分；报分数时把编排方式一起写下来，否则数字不可比。

**Tags**: `#eval`, `#coding-agent`, `#orchestration`, `#benchmark`

---

<a id="item-agent-engineer-6"></a>
### [ARC-AGI-3D: 3D abstract-goal benchmark](https://huggingface.co/papers/2612.28817) ⭐️ 6.0/10

ARC-AGI-3D is a physics-based benchmark for measuring how well agents execute tasks from abstract goals through visual interaction in 3D environments, listed on Hugging Face Daily Papers on 2026-12-18 with 69 upvotes. It spans 12 scenes, five domains, and 48 tasks across levels L1–L4, varying two axes: two levels of instruction abstraction and two levels of robot control. Each task pairs a standard prompt with an abstract prompt under matched starts and predicates \(96 variants\), probing rule discovery, planning, memory, and emergencies. The High-Level track combines dual views, discrete navigation, and pose-conditioned interaction under an energy budget; the Native track exposes a standardized open interface for base, joint, gripper, and sensor control across five simulated robots. The listing carries only the abstract, with no reported results, code link, or full protocol details.

rss · Hugging Face Daily Papers · Dec 18, 00:00

**「Why it matters」** The benchmark separates instruction abstraction from control interface as independent variables, which makes it a reference design for embodied-agent evals. No scores or artifacts have been published yet, so its discriminating power is still unverified.

**「What to watch」** Worth watching: the matched-start, matched-predicate prompt pairs isolate abstraction level from environment variance—the reusable piece, if task definitions and results follow.

**Tags**: `#eval`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-7"></a>
### [HF 论文：SubtleLens 检验 harness 对非言语线索的感知](https://huggingface.co/papers/2612.29005) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-18 收录了一篇论文，提出“Agentic Behavioral Perception”，把行为观察定义为对完整双人互动视频流的主动、依赖上下文的调查；论文同时给出 DyadKit（面向双人视频的多模态抽取与查询引擎）和 SubtleLens（受控的 harness 演化测试平台）。论文在留出的对话上运行了一批高性价比的前沿 LLM，发现无引导的 agent 与同类的判断一致度远高于与人类的判断一致度，漏掉了大多数人类会注意到的行为变化。摘要在此处截断：关于“暴露全部多模态信号但不提供引导”这一条件的结论没有给出，摘录中也没有代码或仓库链接；收录时该条目有 38 个赞。

rss · Hugging Face Daily Papers · Dec 18, 00:00

**「为什么重要」** 该结果指向一种评估风险：如果不引导，agent 之间会相互趋同，并在行为判断上偏离人类基线，因此仅用 agent 之间的对比来验证 harness 可能掩盖这种偏离。论文所属领域较窄，围绕双人互动中的非言语线索；摘录也未提供具体数值，因此这一结论目前只具有方向性。

**「可关注」** 可关注：摘要明确提出了“全部多模态信号但不提供引导”这一条件，但相关结论在摘录中被截断；因此无法仅凭该条目判断，增加信号通道本身是否就能弥补无引导时的偏差。

**Tags**: `#harness`, `#eval`, `#multimodal`, `#agentic-perception`

---

<a id="item-agent-engineer-8"></a>
### [Codar-Bio-Bench：生物信息学 agent 评测基准](https://huggingface.co/papers/2612.25928) ⭐️ 6.0/10

Hugging Face Daily Papers featured Codar-Bio-Bench, a benchmark of 20 open-ended bioinformatics studies on public datasets ranging from 0.39 MB to 16.4 GB \(17 upvotes\). Agents choose and run an analysis in a sandbox, then submit a report, figures, and source tables. A multimodal judge evaluates the research and checks plots against their sources, while code aggregates grades across 347 research criteria and 62 figure units, applies error caps, and verifies quotations against execution logs. Process scores and resource use are reported separately. Across 15 configurations \(300 runs\), the authors report a 34.61-point spread in mean scores among eight agents; the configuration name is truncated in the supplied abstract.

rss · Hugging Face Daily Papers · Dec 18, 00:00

**「为什么重要」** Open-ended research admits several defensible conclusions, so no single reference answer exists for grading. This benchmark pairs a multimodal judge with code-based criteria and quotation checks against execution logs, a concrete pattern for scoring evidence rather than only final outputs. The abstract does not establish whether the approach generalizes beyond bioinformatics, whether code is released, or whether runs are reproducible.

**「可关注」** 可关注：将 judge 的每个论断回溯到 execution-log 引文和图像来源表，是一种可以移植到其他开放式 agent 评测的校验手段；这套评分在 300 次运行之外是否可靠，材料尚未证实。

**Tags**: `#eval`, `#benchmark`, `#multimodal-scoring`, `#agent-evaluation`, `#bioinformatics`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [OpenAI adds full-duplex video to GPT-Live-1.2](https://openai.com/index/introducing-gpt-live-1-2) ⭐️ 8.8/10

OpenAI announced GPT-Live-1.2, which adds full-duplex video to ChatGPT and the OpenAI API. According to the announcement, the model can see what a user shares while listening and responding in real time. The release note is a single sentence: it gives no availability date, pricing, limits, or evaluation results.

rss · OpenAI Blog · Dec 18, 08:00

**「Why it matters」** Full-duplex video places visual input inside a continuous hear-and-respond loop, rather than adding screenshots to a turn-based exchange. For teams building coding agents or harnesses, that reopens questions about how live streams are captured, sent, and handled in real time.

**「Watch for」** Watch for: how the API exposes video input - stream format, latency, session limits, and pricing. The announcement stops at the capability claim, so those details still need to be checked before you plan an integration.

**Tags**: `#model`, `#lab`, `#product`

---

<a id="item-ai-daily-2"></a>
### [Gemini Helium Joins Antigravity Robotics](https://developers.googleblog.com/go-agentic-across-robotics-domains-with-gemini-helium-and-google-antigravity/) ⭐️ 8.8/10

Google announced Gemini Helium, a new agentic and multimodal model it says improves robotics task accuracy over Hydrogen while cutting wall time and token use. The release adds Antigravity robotics plugins, including Planning &amp; Control with interactive manipulation and a command that saves a calibrated workflow as a standalone Python script. On one live control task, Google reports up to 55% faster runs and 58% fewer total tokens versus Hydrogen with the previous plugin; end-to-end simulation and CAD tests claim pass rates rising from 71% to 100%, with 71% less wall time and 76% fewer output tokens. These figures come from Google and include no independent evaluation.

rss · Google Developers AI · Dec 18, 00:00

**「Why It Matters」** Robotics teams get a concrete example of an agentic coding loop spanning live perception, calibration, simulation, CAD, and generated offline scripts. The release still depends on whether those vendor-reported gains hold on other arms, tasks, and hardware.

**「What to Watch」** Watch: the prompt-to-offline-script path, where Antigravity bundles camera transforms, grasp heights, and a computer vision plus IK pipeline into reusable Python. Google claims more reliable scripts, but offers no independent benchmark.

**Tags**: `#model`, `#lab`, `#product`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [Gemma 4 RLFT cuts SQL latency 26%](https://developers.googleblog.com/thinking-less-answering-faster-rl-fine-tuning-gemma-4-for-bigquery-conversational-analytics-with-tunix-on-tpus/) ⭐️ 8.3/10

Google&\#x27;s BigQuery and Tunix teams released an open proxy workload and RL fine-tuning recipe that trains google/gemma-4-31B-it with Tunix on Cloud TPU v6e \(Trillium\) for text-to-SQL conversational analytics, with select optimizations reserved for Google&\#x27;s proprietary stack. Evaluated against the untuned baseline on two multi-turn SQL benchmarks, Gemma-RLFT cut mean thinking tokens by 44.4% \(46.9% on BIRD-dev, 42.0% on BigQuery Analytics\) and wasted non-tool LLM turns by 75.4%. On BIRD-dev, multi-turn latency fell 26.4% \(21.2 to 15.6 minutes at 48-way concurrency\) while Exact Execution Accuracy rose 2.48 points \(55.53% to 58.01%\). The recipe uses two-pool GRPO reward shaping because naive length penalties pushed the model to trade accuracy for brevity.

rss · Google Developers AI · Dec 18, 00:00

**「Why it matters」** The transferable part is the reward design: correctness-gated efficiency scoring keeps the lowest-scoring correct rollout above the highest-scoring incorrect one, so the model cannot win by answering quickly and wrongly. That addresses a common failure mode for multi-turn tool agents, where verbose reasoning and extra tool calls inflate latency and serving cost.

**「What to watch」** What to watch: the two-pool GRPO setup—separate score pools for valid and invalid trajectories, z-scored token overhead with a standard-deviation floor, and capped thinking penalties for wrong answers—is the reusable mechanism for tuning latency in tool-using agents.

**Tags**: `#model`, `#open-source`, `#eval`, `#product`

---

<a id="item-ai-daily-4"></a>
### [OpenAI tracks human oversight of Codex experiments](https://openai.com/index/human-oversight-of-ai-research) ⭐️ 7.3/10

OpenAI published an article on measuring human oversight of AI research, tracking the decisions Codex makes when designing experiments and how often researchers can identify those decisions. The post describes an evaluation of agent-mediated research design rather than reporting findings. It gives no results, sample size, or comparison with earlier approaches, so the scope and outcome remain unknown.

rss · OpenAI Blog · Dec 18, 11:30

**「Why it matters」** As coding agents take part in experiment design, whether a researcher can trace and catch the agent&\#x27;s decisions becomes a checkable signal of oversight. This article names that measure for the first time in OpenAI&\#x27;s own framing, but publishes no value for it.

**「Watch」** Watch for: an evaluation that tracks how often researchers identify decisions Codex makes during experiment design — the article introduces the metric without reporting data.

**Tags**: `#eval`, `#lab`, `#product`

---

<a id="item-ai-daily-5"></a>
### [ChatGPT 智能 UI 架构拆解](https://openai.com/index/how-we-built-intelligent-ui) ⭐️ 6.8/10

OpenAI 发布工程博客，说明 ChatGPT 中 Intelligent UI 的实现方式。文章给出的组成是四部分：新的响应格式、服务端编译器、客户端运行时、平台原生渲染器。所给正文只有这一句，没有给出性能数据，也没有与旧方案的对比。

rss · OpenAI Blog · Dec 18, 08:00

**「为什么重要」** 生成式 UI 的职责如何切分，公开材料一直很少。这篇来自 OpenAI 第一方，四层划分可以直接对照。

**「可关注」** 可关注：OpenAI 把界面生成拆到响应格式、服务端编译、客户端运行时和原生渲染四层，可作为划清界面生成各层职责边界的参照。

**Tags**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-6"></a>
### [OpenAI claims faster inference on Etched chips](https://openai.com/index/faster-inference-with-etched) ⭐️ 6.8/10

OpenAI says its models ran faster inference on Etched chips. According to the post, its team built and optimized a Kimi-K3 kernel in 28 hours, reaching 97% of the kernel&\#x27;s estimated performance ceiling. The post does not name the OpenAI models involved, give a speedup figure, or describe benchmarks or availability.

rss · OpenAI Blog · Dec 18, 00:00

**「为什么重要」** It is a public datapoint on kernel work for Etched hardware, with a concrete time and efficiency number. The missing model names, baselines and speedup figures keep the scope to a single kernel claim, not an end-to-end inference result.

**「可关注」** Watch: the Kimi-K3 kernel result on Etched — 97% of an estimated ceiling, not a measured baseline — while treating the broader inference speedup claim as unquantified.

**Tags**: `#industry`, `#model`, `#product`, `#lab`

---

<a id="item-ai-daily-7"></a>
### [GitHub Copilot Day：Fusion 如何选模型](https://blog.github.com/ai-and-ml/how-github-copilot-fusion-picks-a-model-and-other-questions-from-github-copilot-day/) ⭐️ 6.8/10

GitHub published a Q&amp;A recap of its December 15, 2026 Copilot Day stream, answering the 12 most frequently asked questions. The post explains how Copilot Fusion picks models per request: it looks at what the task needs \(reasoning, code generation, debugging, tool use\), checks each model&\#x27;s real-time health and availability, then routes through one of three patterns — single-model, cascade \(an efficient model drafts, a judge accepts or escalates\), or critique \(other models review in parallel and never edit the draft\). The candidate pool spans providers but is limited to models the user&\#x27;s plan includes and the organization allows, and GitHub says that pool shifts as it evaluates new models. The recap also repeats GitHub&\#x27;s separately announced claim of 58% lower cost than Opus 5.5 Max with Claude Code and 41% lower energy, with measurement details on a linked post rather than in this text.

rss · GitHub Blog · Dec 17, 23:34

**「Why it matters」** The three named patterns are concrete tradeoffs for anyone building agent harnesses: most requests stay single-model, cascade pays for a stronger model only when a judge rejects the draft, and critique keeps reviewers read-only. Routing that depends on plan tier and org allowlists means the reachable model set is not fixed, and the post lets users see which models handled a response by hovering over the effort level.

**「What to watch」** Worth watching: the routing trace GitHub exposes — hover the effort level under a response to see which models ran — and the post&\#x27;s note that the eligible model pool changes as validation proceeds.

**Tags**: `#product`, `#model`, `#industry`

---
{% endraw %}
