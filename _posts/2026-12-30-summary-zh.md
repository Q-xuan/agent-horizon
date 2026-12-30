---
layout: default
title: "Horizon Summary: 2026-12-30 (ZH)"
date: 2026-12-30
lang: zh
---

{% raw %}
> 从 183 条内容中筛选出 8 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">5条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [OpenCode v2.7.0 发布](#item-harness-arch-1) ⭐️ 8.8/10
2. [OpenAI 开发者 2025 年度回顾](#item-harness-arch-2) ⭐️ 5.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Deepgram 语音礼宾基准](#item-agent-engineer-1) ⭐️ 6.5/10
2. [Qwen3 并行采样成本与投票实测](#item-agent-engineer-2) ⭐️ 6.0/10
3. [Inspect 0.3.299 破坏性变更](#item-agent-engineer-3) ⭐️ 5.5/10
4. [FocalRL 用局部动作修复做信用分配](#item-agent-engineer-4) ⭐️ 5.5/10
5. [CodeWorld-Bench 评测代码转视频流程](#item-agent-engineer-5) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [Mythos 挖出 OpenBSD 旧漏洞](#item-ai-daily-1) ⭐️ 5.8/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [OpenCode v2.7.0 发布](https://github.com/anomalyco/opencode/releases/tag/v2.7.0) ⭐️ 8.8/10

OpenCode v2.7.0 发布，网页抓取从独立 \`webfetch\` 工具迁入 Code Mode 的 \`fetch\(\)\`，仍受 \`webfetch\` 权限约束，内置 \`explore\` 默认允许 \`execute\`。新增 \`opencode\_api\` 权限，脚本可用 \`fetch\(&quot;opencode:///api/...&quot;\)\` 调用白名单内部路由，\`plan\` 默认拒绝该权限，跨目录请求另查 \`external\_directory\`。子代理会先等待后台工作再回报，\`persistent: true\` 保留服务；压缩检查点记录子代理与运行中的后台任务。

github · github-actions\[bot\] · 12月29日 08:51

**「设计要点」** 工具层把网页抓取和内部 API 调用收进 Code Mode 的 \`fetch\(\)\`，权限模型新增 \`opencode\_api\`，对 \`opencode://\` 路由做白名单、\`external\_directory\` 检查与按路由模式匹配的审批记忆。子代理运行时会等待后台任务结束，压缩检查点保留子代理和活跃后台任务。

**「改了什么」** 相对上一版，移除独立 \`webfetch\` 工具，改为 Code Mode 内受 \`webfetch\` 权限约束的 \`fetch\(\)\`；自定义代理若拒绝 \`execute\`，需放开才能直接抓取 URL。新增 \`opencode\_api\` 权限；\`subagent\_join\`、\`codemode\_shell\_timeout\`、\`opencode\_api\`、\`compaction\_jobs\`、\`litellm\_gateways\` 转正，遗留 \`experimental.&lt;flag&gt;\` 被忽略，\`false\` 退出配置不再生效。

**标签**: `#tools`, `#permissions`, `#subagents`, `#runtime`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [OpenAI 开发者 2025 年度回顾](https://developers.openai.com/blog/openai-for-developers-2025) ⭐️ 5.8/10

OpenAI 开发者博客发布 2025 年回顾，主线是 agent 原生 API 与更强的推理模型。核心变化包括：Responses API 支持多模态输入输出、推理强度控制、推理过程中的工具调用；上层有开源 Agents SDK 与 AgentKit；Codex 从编码模型扩成 CLI、Web、IDE 三层工具面，主力模型为 GPT-5.2-Codex。回顾还列出已 GA 的 Realtime API、GPT Image 1.5、Sora 2 / Sora 2 Pro 与 Video API（\`v1/videos\`）、PDF-by-URL 输入，以及 evals 与 graders 的“测量、改进、发布”链路。文末更新写明 Codex MCP server 已移除，需要按迁移指引换接法。全文只有能力清单，未给版本号、破坏性变更或实现细节。

rss · OpenAI Developer · 12月30日 00:00

**「设计要点」** 这套设计的核心是把状态与工具从应用里搬到平台：Responses API 管多模态输入输出与工具调用，Conversations API 提供会话状态与可重放记录，Connectors 与 MCP server 接入外部上下文和动作。Codex 一侧靠沙箱与审批模式保持人机协同，用 AGENTS.md 适配仓库，并可把 CLI 作为 MCP server，由 Agents SDK 调度；CI 里由 Codex Autofix 接管部分修复流程。

**标签**: `#tools`, `#runtime`, `#planning`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Deepgram 语音礼宾基准](https://latent.space/p/dailygram/) ⭐️ 6.5/10

Latent.Space 与 Daily 联合创始人、Deepgram 开源负责人 Kwindla Hultman Kramer 对话，介绍他围绕 AI Engineer World’s Fair 礼宾场景构建的语音代理基准，代码公开在 GitHub（kwindla/aiewf-eval）。目标是让首个回复 token 的延迟在 p95 下低于 1.5 秒；评估还涉及打断和噪声环境。部分高准确率模型仍未达到这个目标，而且用户还要等第一段音频出来，不能只看文本的首个 token。

rss · Latent Space · 12月29日 21:57

**「为什么重要」** 语音代理的等待时间要算到第一段可听音频，文本首 token 会漏掉这段延迟。公开基准把 1.5 秒 p95 目标、打断和噪声放在一起，便于对照端到端表现。

**「可关注」** 可关注：首个回复 token 与首段音频延迟的差值，以及打断、噪声场景是否单独记录。

**标签**: `#eval`, `#observability`, `#voice-agents`, `#latency`, `#benchmark`

---

<a id="item-agent-engineer-2"></a>
### [Qwen3 并行采样成本与投票实测](https://huggingface.co/papers/2612.40754) ⭐️ 6.0/10

Hugging Face Daily Papers 收录的论文在 Apple Silicon 笔记本上测量 Qwen3 与 DeepSeek-R1-Distill（0.6B–14B）共 11 组配置。高难度 MATH 题上，8 路并行采样耗时是单次采样的 2.7–6.1 倍，而非 8 倍，原因是权重读取占主导。作者报告，对 Qwen3，在 MATH-500 与 GPQA-Diamond 上按等墙钟时间比较，更大模型或更长 CoT 优于多数投票，多数投票是用时最低效的策略。实验覆盖小模型与封闭式基准，未发布代码，也没有生产 trace。

rss · Hugging Face Daily Papers · 12月30日 00:00

**「为什么重要」** 本地部署 agent 时，test-time scaling 的成本模型不能直接套用大 batch 服务的假设；权重读取主导会改变并行采样的实际开销。结论只覆盖 0.6B–14B 模型和封闭式基准，尚未验证 agent 工作负载。

**「可关注」** 可关注：在 Apple Silicon 上做并行采样时，按墙钟时间而非采样路数分配预算；多数投票未必是等时预算下的最优策略。

**标签**: `#eval`, `#orchestration`, `#memory`, `#test-time-scaling`

---

<a id="item-agent-engineer-3"></a>
### [Inspect 0.3.299 破坏性变更](https://github.com/UKGovernmentBEIS/inspect_ai/releases/tag/0.3.299) ⭐️ 5.5/10

Inspect AI 0.3.299 于 2026-12-29 发布，包含多项破坏性变更。本地文件系统上，写日志到符号链接路径现在报错，不再写入链接目标；Linux 和 macOS 上还覆盖 \`logs.json\`、\`eval-set.json\`、\`.eval-set-id\`、\`listing.json\` 和嵌入 viewer 文件；仅改 header 的 \`.eval\` 日志、流式 \`inspect log convert\`、分块转换及 fsspec 压缩写入的上述文件仍可写链接目标。\`grouped\(\)\` 遇到 \`@metric\(scores=&quot;unreduced&quot;\)\` 指标时会在调用处抛出 \`ValueError\`，内置 \`frequency\(\)\` 同样如此。\`eval\_retry\(\)\` 与 \`inspect score\` 新增拒绝保存脱敏 MCP 凭据的日志，\`TASK\_IDENTIFIER\_VERSION\` 升至 6；\`web\_search\(&quot;google&quot;\)\` 及 \`GOOGLE\_CSE\_ID\`、\`GOOGLE\_CSE\_API\_KEY\` 的读取被移除。

github · github-actions\[bot\] · 12月29日 21:36

**「为什么重要」** 对把日志或 eval-set 目录挂成符号链接的评测流水线，升级后会直接失败；影响面限于这类路径，但这是 Security 条目下的主动收紧。另一项影响自定义指标：\`grouped\(\)\` 与 \`@metric\(scores=&quot;unreduced&quot;\)\` 的组合此前传给指标的是 epoch 归约分数，而非其声明的逐 epoch 分数。

**「可关注」** 可关注：升级前检查日志目录、eval-set 目录及 viewer 资源路径是否含符号链接；排查自定义指标是否同时使用 \`grouped\(\)\` 与 \`scores=&quot;unreduced&quot;\`；依赖 Google web search 的配置需迁移到 \`tavily\` 或 \`exa\`。

**标签**: `#eval`, `#harness`, `#permissions`, `#observability`

---

<a id="item-agent-engineer-4"></a>
### [FocalRL 用局部动作修复做信用分配](https://huggingface.co/papers/2612.37570) ⭐️ 5.5/10

Hugging Face Daily Papers 于 2026 年 12 月 30 日收录预印本《Focal Credit Assignment for Ultra Long-Horizon Agentic Reinforcement Learning》，提出 FocalRL。该预印本先做策略梯度分析，认为 GRPO 给整条轨迹分配同一 advantage，会与理想的逐动作信用产生两处错配：一是动作会继承前置历史带来的价值偏移，二是后续交互存在随机性。文中称观测到价值突变集中在少数动作上，因此让 LLM 定位器找出这些关键动作，只做局部修复。所提供的摘要在此处被截断，未见基准数字、代码或复现材料，HF 上为 4 个 upvote。

rss · Hugging Face Daily Papers · 12月30日 00:00

**「为什么重要」** 训练长时程 agent 的队伍普遍采用结果导向的强化学习，而轨迹级 advantage 的粒度问题直接影响信用分配是否可靠。该文给出了机制上的解释，但效果尚无公开数字支撑。

**「可关注」** 可关注：FocalRL 的前提是「价值变化集中在少数动作」，这一假设目前只在文中被声称，摘要没有给出验证数据，引用前需要确认。

**标签**: `#orchestration`, `#agentic-rl`, `#credit-assignment`, `#long-horizon`, `#eval`

---

<a id="item-agent-engineer-5"></a>
### [CodeWorld-Bench 评测代码转视频流程](https://huggingface.co/papers/2612.45348) ⭐️ 5.5/10

Hugging Face Daily Papers 收录 CodeWorld-Bench，一个面向代码转视频流程的端到端基准：任务覆盖六个族，每族配对目标镜头录制与可编辑参考程序，同一镜头的程序渲染出统一引导，供不同视频生成器对比。回放检查请求的动作是否发生，以及采样时刻相机拍到了什么；最终视频按任务满足度和对引导的贴合度分别打分。评测覆盖 12 种 coding agent 配置与十款视频生成器，其中六款支持直接生成。论文页面目前仅 2 个赞，来源摘录未给出实际结果、代码或数据链接，标识符也无法确认为标准 arXiv ID，宜按未经评审的预印本看待。

rss · Hugging Face Daily Papers · 12月30日 00:00

**「为什么重要」** 把「写场景程序」和「按程序出片」拆开打分，能看出生成器是在跟随计划，还是碰巧撞对。对做 agent 评测的人，这是一种可复用的思路：用参考程序渲染统一样板，让多家生成器在同一镜头上可比。实际得分与复现条件尚未公开。

**「可关注」** 可关注：基准把任务满足度与引导贴合度分列两个分数，等于把「计划写对」和「执行到位」当成两件事来测，这种双分数结构可以借到其他 agent 评测里。

**标签**: `#eval`, `#coding-agent`, `#benchmark`, `#video-generation`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Mythos 挖出 OpenBSD 旧漏洞](https://blog.github.com/security/niels-provos-on-bcrypt-honeypots-ai-agents-and-imagining-how-things-go-wrong/) ⭐️ 5.8/10

GitHub 博客访谈中，Niels Provos 提到，Anthropic 的 Mythos 模型在 OpenBSD 里找到一个严重漏洞。他翻查旧提交后确认，这处漏洞可追溯到 1998 年 11 月他自己加入 TCP selective/forward acknowledgements 的那次提交。漏洞潜伏 27 年才被发现，他称任何人只要知道细节，发一个包就能让机器宕机。该说法出自访谈转述，未附 Anthropic 的一手披露或模型细节。

rss · GitHub Blog · 12月29日 16:00

**「为什么重要」** 这个案例说明，几十年没人看的老代码不等于安全，模型辅助找漏洞已经能触及这类长期潜伏的缺陷。

**「可关注」** 可关注：长期未改动的旧提交也是风险面，把「这行代码多年没动」当作安全证据并不成立。

**标签**: `#model`, `#lab`, `#industry`, `#security`

---
{% endraw %}
