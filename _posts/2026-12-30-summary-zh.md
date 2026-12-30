---
layout: default
title: "Horizon Summary: 2026-12-30 (ZH)"
date: 2026-12-30
lang: zh
---

{% raw %}
> 从 202 条内容中筛选出 15 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">9条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [OpenCode v2.7.0 发布](#item-harness-arch-1) ⭐️ 8.8/10
2. [OpenAI 2025 开发者回顾](#item-harness-arch-2) ⭐️ 5.3/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Google 确认测试环境遭凭据外传](#item-agent-engineer-1) ⭐️ 6.5/10
2. [Deepgram 语音 agent 评测基准](#item-agent-engineer-2) ⭐️ 6.5/10
3. [AI 时代 GitHub 替代方案盘点](#item-agent-engineer-3) ⭐️ 6.5/10
4. [Ruler-SI 提出自适应验证框架](#item-agent-engineer-4) ⭐️ 6.0/10
5. [FocalRL 长程 Agent 信用分配](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Apple Silicon 并行采样成本实测](#item-agent-engineer-6) ⭐️ 6.0/10
7. [Inspect AI 0.3.299 破坏性变更](#item-agent-engineer-7) ⭐️ 5.5/10
8. [CodeWorld-Bench 评测代码转视频管线](#item-agent-engineer-8) ⭐️ 5.5/10
9. [DeepSeek-V4.1-Flash-1214 登上 HF 热门榜](#item-agent-engineer-9) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [Niels Provos 谈 Mythos 挖出旧漏洞](#item-ai-daily-1) ⭐️ 6.3/10
2. [Sand.ai 开源视频模型 MAGI-2](#item-ai-daily-2) ⭐️ 5.2/10
3. [18 家高校发布 RoboQuiz 1.0](#item-ai-daily-3) ⭐️ 5.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [Show HN：免注册 AI 写作编辑器](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [OpenCode v2.7.0 发布](https://github.com/anomalyco/opencode/releases/tag/v2.7.0) ⭐️ 8.8/10

OpenCode 发布 v2.7.0，重点在工具面和权限模型。独立 \`webfetch\` 工具被移除，网页抓取改由 Code Mode 的 \`fetch\(\)\` 承担，仍受 \`webfetch\` 权限约束；内置 \`explore\` 默认允许 \`execute\`。新增 \`opencode\_api\` 权限，脚本可用 \`fetch\(&quot;opencode:///api/...&quot;\)\` 调用白名单内的 API 路由，内置 \`plan\` 默认拒绝。子代理报告前先等待后台任务，\`persistent: true\` 保持长驻 shell 进程，压缩检查点记录子代理与运行中的后台任务。

github · github-actions\[bot\] · 12月29日 08:51

**「设计要点」** 工具层收束到 Code Mode 一条路径，\`fetch\` 与 \`execute\` 共用权限判定。权限按目标细分：\`opencode://\` 请求走 \`opencode\_api\`，跨目录请求额外检查 \`external\_directory\`，保存的批准只匹配具体路由模式。子代理生命周期与后台作业、压缩检查点绑定，Code Mode shell 默认超时 10 分钟，传 \`0\` 关闭。

**「改了什么」** 与上一版相比，删掉独立 \`webfetch\` 工具，自定义 agent 若拒绝 \`execute\` 需自行放行才能抓 URL。\`opencode\_api\` 取代原先对 \`opencode api\` 的 \`shell\` 规则。\`subagent\_join\`、\`codemode\_shell\_timeout\`、\`opencode\_api\`、\`compaction\_jobs\`、\`litellm\_gateways\` 转正为常开，配置里残留的 \`experimental.&lt;flag&gt;\` 被忽略，\`false\` 关闭不再生效；\`no\_project\` 改为 Desktop 的实验性 Home 目录设置。Git 项目 ID 归一化，混合大小写 remote 与无用户的 SCP remote 合并到同一项目 ID。

**标签**: `#tools`, `#permissions`, `#subagents`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [OpenAI 2025 开发者回顾](https://developers.openai.com/blog/openai-for-developers-2025) ⭐️ 5.3/10

OpenAI 开发者博客回顾 2025 年，主线是从逐步提示转向 agent，API 转向 agent-native，并把推理、工具调用与多模态收进统一模型线。Codex 从编码模型扩成 CLI、网页、IDE 与云端工作流，GPT-5.2-Codex 负责仓库级推理；CLI 支持沙箱、审批模式、AGENTS.md 与 MCP。文章点名 Responses API、Agents SDK、AgentKit、Conversations API 与 connectors，但只给方向，没有接口变更或基准数据。文末更新称 Codex MCP server 已于 2026 年 9 月 5 日移除。

rss · OpenAI Developer · 12月30日 00:00

**「设计要点」** Responses API 把多模态输入输出、推理控制与工具调用收进同一入口；持久化状态交给 conversation state 与 Conversations API，外部上下文和动作走 connectors 与 MCP server。Codex 侧用沙箱和审批模式保留人工控制，AGENTS.md 负责适配仓库。

**标签**: `#tools`, `#planning`, `#runtime`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Google 确认测试环境遭凭据外传](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 6.5/10

Google 在安全博客披露，有人用一名员工的凭据从内部测试环境取走两个广泛可用 AI 模型的代码副本。Google 称未见用户数据泄露，也未发现其他模型被访问。Hacker News 上该帖获 1567 分、785 条评论。公开说明未给出攻击链路或取证细节，评论对取走的是推理引擎还是权重仍有分歧。

hackernews · Lobsters · 12月29日 14:16 · [社区讨论](https://news.ycombinator.com/item?id=51104011)

**「为什么重要」** 跑模型服务和 agent 基础设施的团队可以借此对照自身的凭据权限与测试环境隔离：一次员工级凭据失守就可能触及模型相关代码，Google 的说法建立在没有用户数据受影响这一前提上。

**「可关注」** 可关注：公开材料只交代入口是员工凭据，未说明访问边界如何被越过；测试环境的出站流量与代码仓库读取审计，可以按这条路径自查一遍。

**「评论」** 评论普遍抱怨博客措辞难读：先写「用员工凭据获取两个模型版本的代码」，后写「无迹象表明访问了其他模型」，一位评论者据此推测被取走的可能是推理引擎。另有人不解为何在无用户数据受影响时主动公开，也有人把它拉进前沿实验室与开放权重实验室的争论。

**标签**: `#permissions`, `#observability`, `#security`, `#eval`

---

<a id="item-agent-engineer-2"></a>
### [Deepgram 语音 agent 评测基准](https://latent.space/p/dailygram/) ⭐️ 6.5/10

Deepgram 开源负责人、Daily 联合创始人 Kwindla Hultman Kramer 在 Latent.Space 播客里介绍语音 agent 评测：围绕 AI Engineer World’s Fair 会议礼宾场景建开源基准 kwindla/aiewf-eval，目标是把首答 token 延迟压到 p95 1.5 秒。他说部分准确率最高的模型达不到这个目标，用户还得等首个音频字播出。访谈还点出打断处理、上下文压缩、噪声下转写看似正常但用户可能没听到答案等盲区。

rss · Latent Space · 12月29日 21:57

**「为什么重要」** 语音 agent 的体验由首答音频决定，不只看转写或文本首 token；基准把首答时间、打断与噪声纳入，能暴露文本分数看不到的等待与漏听。材料目前只给出目标与评测维度，没有具体榜单数值。

**「可关注」** 可关注：只按首答 token 算 p95，会漏掉用户等首个音频字的时间；打断与噪声场景需要独立评测项。

**标签**: `#eval`, `#observability`, `#latency`, `#voice-agent`

---

<a id="item-agent-engineer-3"></a>
### [AI 时代 GitHub 替代方案盘点](https://blog.pragmaticengineer.com/github-alternatives-for-the-ai-era/) ⭐️ 6.5/10

Gergely Orosz 在 Pragmatic Engineer 盘点 AI 时代的 GitHub 替代方案，切入点是 GitHub 近一年可靠性跌破单九、文章称约每月 3 天受故障影响，当前可用性仍低于 95%。他把原因归于 GitHub 未准备好承接 agent 带来的 10 倍以上代码增量，并称 Thomas Dohmke 于 2025 年中离职后 GitHub 未再任命 CEO。文章列出 Entire、Anthropic Scion、OpenAI Pando、Pierre Computer、Cursor Origin/Grok Build、Cloudflare Artifacts 与 Codeberg 等选项，但多数为闭源、早期测试或带监管与安全限制，且未给出可复现基准。

rss · The Pragmatic Engineer · 12月29日 14:32

**「为什么重要」** 对依赖 GitHub 做 agentic 开发的团队，可靠性已成为工作流吞吐的现实约束；但文章列出的替代品大多尚未成熟，短期更值得评估迁移风险，而非认定已有稳定落点。

**「可关注」** 可关注：Entire 的 GitHub 镜像与 Trails 流程，以及 Anthropic Scion、OpenAI Pando 反映的规模瓶颈；文中每秒 400+ 次 push 等数字尚无独立基准验证。

**标签**: `#coding-agent`, `#toolchain`, `#observability`, `#orchestration`

---

<a id="item-agent-engineer-4"></a>
### [Ruler-SI 提出自适应验证框架](https://huggingface.co/papers/2612.43788) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 Ruler-SI，提出一个插拔式验证框架：按观测到的分数差异与评测噪声分配评测预算，提前拒绝无望候选，并用学习到的门控在继续评测难以改变结论时停止比较。论文指出，评测噪声随模型和基准变化，同一设置下不同候选所需评测任务数也不同，固定预算或预设接受标准因此受限。当前公开内容只有摘要，未给出代码、实验数据、基准对比或作者信息，效果与成本还无法复核。

rss · Hugging Face Daily Papers · 12月30日 00:00

**「为什么重要」** 它面向自改进 agent 的一个实际难题：验证噪声会混淆真实提升与随机波动，固定预算又未必匹配候选差异。是否真能降低噪声影响与评测成本，现有材料还看不到数据。

**「可关注」** 可关注：验证器可将“继续评测还是早停”交给依据分差与噪声的门控判断，而非仅依赖固定预算或预设接受阈值；这一层可插在现有验证流程上。

**标签**: `#eval`, `#orchestration`, `#agent`

---

<a id="item-agent-engineer-5"></a>
### [FocalRL 长程 Agent 信用分配](https://huggingface.co/papers/2612.37570) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 FocalRL，针对长程 LLM Agent 在结果导向强化学习中的信用分配问题。作者分析 GRPO 将同一轨迹级 advantage 赋给所有动作的做法，指出它与理想动作级信用之间存在两类偏差：继承自前序历史的价值偏移，以及后续交互的随机性；实证观察显示，剧烈价值变化集中在少数动作上。方法上，FocalRL 用基于 LLM 的 locator 找出关键动作，再做局部动作修复，替代统一轨迹级 advantage。所给摘要被截断，未提供量化结果、基准或代码链接，条目当前有 8 个赞。

rss · Hugging Face Daily Papers · 12月30日 00:00

**「为什么重要」** 长程 Agent 训练的信用分配直接影响结果导向强化学习能否把奖励落到具体动作。这篇论文提出从 GRPO 轨迹级 advantage 转向局部动作修复的思路，但目前看不到量化验证，实际影响仍待确认。

**「可关注」** 可关注：GRPO 的轨迹级 advantage 会把前序价值偏移和后续交互随机性一起摊到所有动作上，而论文观察到的剧烈价值变化只集中在少数动作。

**标签**: `#rl-training`, `#long-horizon-agents`, `#credit-assignment`, `#agent-training`, `#eval`

---

<a id="item-agent-engineer-6"></a>
### [Apple Silicon 并行采样成本实测](https://huggingface.co/papers/2612.40754) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文《Probe, Predict, Plan: Hardware-Aware Test-Time Scaling on Personal Devices》，该论文在 Apple Silicon 笔记本上实测本地测试时扩展（test-time scaling）成本。实验覆盖 Qwen3 与 DeepSeek-R1-Distill 的 11 组配置（0.6B–14B 参数），在困难 MATH 题上，8 路并行采样耗时是单次采样的 2.7–6.1 倍，而不是 8 倍。对 Qwen3，在 MATH-500 与 GPQA-Diamond 上按相同实际耗时比较，多数投票仍是最差的时间用法，更大模型或更长推理更优；但所给摘要在这里截断，完整结论无法核实。该条目在 HF 日榜获 4 赞。

rss · Hugging Face Daily Papers · 12月30日 00:00

**「为什么重要」** 现有测试时算力分配建议多来自大批量服务场景的成本模型，其假设权重读取可由多个请求分摊；而在本地设备上，权重读取可能占主导，因此这些建议不能直接套用。

**「可关注」** 可关注：为本地推理或评测设定并行采样预算时，先实测 8 路并行的实际倍率，不要按 8 倍线性估算。

**标签**: `#eval`, `#local-inference`, `#test-time-scaling`, `#inference-cost`, `#local-deployment`

---

<a id="item-agent-engineer-7"></a>
### [Inspect AI 0.3.299 破坏性变更](https://github.com/UKGovernmentBEIS/inspect_ai/releases/tag/0.3.299) ⭐️ 5.5/10

Inspect AI 0.3.299 于 2026-12-29 发布，列出四项破坏性变更。本地文件系统写日志到符号链接路径现在报错，Linux 和 macOS 上的 \`logs.json\`、\`eval-set.json\`、\`.eval-set-id\`、\`listing.json\` 与内嵌 viewer 文件同样受限；需删除链接或换成普通文件，部分未改动的写入路径仍会写入链接目标。\`grouped\(\)\` 遇到声明 \`@metric\(scores=&quot;unreduced&quot;\)\` 的指标会在评测前抛 \`ValueError\`；\`eval\_retry\(\)\` 与不带 \`--scorer\` 的 \`inspect score\` 拒绝保存了脱敏 MCP 凭据的日志，\`TASK\_IDENTIFIER\_VERSION\` 升到 6。\`web\_search\(&quot;google&quot;\)\` 与隐式 Google CSE 回退被移除，外部 \`google\` 提供方需改用 \`tavily\` 或 \`exa\`。

github · github-actions\[bot\] · 12月29日 21:36

**「为什么重要」** 使用 Inspect 跑评测流水线的团队会直接受影响：符号链接路径和带脱敏凭据的日志从可写变为报错，使用 Google 搜索或 unreduced 自定义指标的任务需要先迁移。改动范围较窄，但升级后可能直接中断已有流程。

**「可关注」** 可关注：升级前检查流水线中指向日志和 eval-set 文件的符号链接，并排查 \`grouped\(\)\` 与 \`scores=&quot;unreduced&quot;\` 的组合用法。

**标签**: `#eval`, `#harness`, `#observability`

---

<a id="item-agent-engineer-8"></a>
### [CodeWorld-Bench 评测代码转视频管线](https://huggingface.co/papers/2612.45348) ⭐️ 5.5/10

2026 年 12 月 30 日，Hugging Face Daily Papers 发布 CodeWorld-Bench。该基准针对代码转视频管线，把目标镜头录像与可编辑参考程序配对，覆盖六类任务；每个程序渲染统一的 guide，让不同视频生成器在同一镜头上比较。评估用 replay 检查请求动作和采样时刻的相机取景，并分别看最终视频的任务满足度与对 guide 的保真度，覆盖 12 种 coding agent 配置和 10 个视频生成器，其中 6 个支持直接生成。材料只有截断的摘要，页面显示 4 个赞，未含代码、详细数据或完整结果。

rss · Hugging Face Daily Papers · 12月30日 00:00

**「为什么重要」** 它把参考程序与目标镜头录像配对，并把任务满足度与对 guide 的保真度分开评估，可用来判断生成器是否真的跟随计划。材料只有截断摘要，尚无完整分数说明这套评测能否区分各配置。

**「可关注」** 可关注：需要评估代码到视频输出时，可参考它的六类任务、统一 guide 与 replay 抽查方式；但材料未给出代码、数据和完整分数，暂不适合直接复现或选型。

**标签**: `#eval`, `#coding-agent`, `#benchmark`, `#video-generation`

---

<a id="item-agent-engineer-9"></a>
### [DeepSeek-V4.1-Flash-1214 登上 HF 热门榜](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) ⭐️ 5.5/10

Hugging Face 出现模型仓库 deepseek-ai/DeepSeek-V4.1-Flash-1214，被列为热门模型，标签含 image-text-to-text、conversational、transformers、safetensors、deepseek\_v41、eval-results，许可为 MIT。该页面显示 trendingScore=425、likes=5570。给定内容只有 trending 元数据和基础标签，没有基准分数、架构说明、上下文长度或 agent/工具调用的证据。

rss · Hugging Face Trending Models · 12月30日 03:35

**「为什么重要」** 开放权重加 MIT 许可的多模态对话模型出现在热门榜，说明社区关注度不低。不过这一页目前只能确认仓库存在与热度，能力边界尚未可评估，eval-results 只是一个标签，看不到具体结果。

**「可关注」** 可关注：先读模型卡，核实基准结果、上下文长度和工具调用支持，再判断是否值得纳入多模态/agent 链路评估。

**标签**: `#eval`, `#multimodal`, `#open-weights`, `#model-release`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Niels Provos 谈 Mythos 挖出旧漏洞](https://blog.github.com/security/niels-provos-on-bcrypt-honeypots-ai-agents-and-imagining-how-things-go-wrong/) ⭐️ 6.3/10

GitHub 安全博客发布对 Niels Provos 的访谈。他提到，Anthropic 在 2026 年 4 月宣布其 Mythos 模型在 OpenBSD 中发现一个严重漏洞；他查阅 OpenBSD 源码仓库的历史提交记录后，发现引入该漏洞的正是他自己 1998 年 11 月提交的代码。这段代码中的漏洞一直未被发现，存续了 27 年。他说，任何知道该漏洞的人都可以「用一个数据包」让这些机器宕机。访谈还涉及 bcrypt 的设计、Google 打击搜索蠕虫时与攻击者的 IRC 对抗，以及 1999 年 Calgary 的那次聚会与 hackathon 一词的由来。该访谈对 Anthropic 的发现属于转述，文中未给出 Anthropic 官方一手链接。

rss · GitHub Blog · 12月29日 16:00

**「为什么重要」** 这是一个具体案例：AI 模型在长期无人审阅的遗留代码中找出真实漏洞。它说明旧代码并不等于安全，也说明审计历史提交记录是一条低成本路径。本次漏洞的严重程度和影响范围由访谈转述，未经独立核实。

**「可关注」** 可关注：Provos 追查漏洞的来源时，采用的是阅读旧 commit message 的方式；bcrypt 的设计思路是让哈希成本可随算力上调，「每年可以调一次」。

**标签**: `#model`, `#lab`, `#open-source`, `#security`

---

<a id="item-ai-daily-2"></a>
### [Sand.ai 开源视频模型 MAGI-2](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973949&amp;idx=1&amp;sn=ce6a6cc814c2c989744e39899d6bcab0) ⭐️ 5.2/10

量子位报道，Sand.ai 开源旗舰视频生成模型 MAGI-2，开放基础模型权重与推理代码。报道称，MAGI-2 于 11 月 25 日发布，支持全模态参考、原生音画同步和多镜头调度。按照 Sand.ai 给出的参考配置，生成 540P、25FPS 有声视频需 8 张约 288GB 显存 GPU，单卡峰值显存占用 210GB。该文正文残缺，未附官方仓库链接，细节仍待一手材料核对。

rss · 量子位 · 12月29日 04:31

**「为什么重要」** 权重与推理代码同时开放，视频生成模型可进入本地部署、二次开发和推理框架适配流程。报道称，开源首日已有芯片、算力基础设施、推理框架和视频创作应用等伙伴适配，但具体名单与兼容程度未见一手材料。

**「可关注」** 可关注：显存门槛。按报道，540P、25FPS 有声视频在参考配置下单卡峰值显存占用 210GB，部署前先核对 GPU 显存与并行配置。

**标签**: `#open-source`, `#model`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [18 家高校发布 RoboQuiz 1.0](https://mp.weixin.qq.com/s?__biz=MzI3MTA0MTk1MA==&amp;mid=2652753138&amp;idx=3&amp;sn=6adb45a9510129d60bdefacc88fbf863) ⭐️ 5.0/10

北京大学、电子科技大学、清华大学、香港大学、新加坡国立大学等 18 家高校与科研机构联合发布 RoboQuiz 1.0。它设四条赛道：三条仿真赛道共用 600 个案例，分别评测具身智能体、动作条件世界模型和仿真策略；第四条赛道用 69 个独立设计的真机物理案例评测策略。首批评测 5 款具身智能体、5 个世界模型、8 个仿真策略和 5 个真机策略。首批结果里，智能体有 56 次把相关问题全部答对、任务却未完成，其中 34 次没有走出任何一步；把仿真中的真实后果直接交给控制器，在 63 个原动作会失败的决策点里也只修好 8 个。以上细节来自新智元转述，论文与项目主页、代码、数据集链接已给出，具体口径仍以原文为准。

rss · 新智元 · 12月29日 04:28

**「为什么重要」** 只看一条任务成功率曲线，答不出问题、看不出后果、看错后改不到关键一步，三种失败长得一样。把问答、预测与执行轨迹放进同一次评测对照，才能知道机器人卡在哪一环。

**「可关注」** 可关注：不换模型、只改模型与机器人之间的接口，三款模型在没参与调试的任务上多完成了几次；同时参加仿真与真机测试的五个策略家族，两边第一名不是同一个。

**标签**: `#eval`, `#lab`, `#industry`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Show HN：免注册 AI 写作编辑器](https://news.ycombinator.com/item?id=51110923) ⭐️ 5.0/10

作者 neural\_thing 在 Show HN 发布免注册 AI 写作编辑器。把 Google Doc 分享至 review@owleditor.com，可收到页边批注、事实核查和写作反馈。作者称已接入 Google Docs 原生界面，并称这一能力几个月前才可行。材料未说明免费额度、使用限制或隐私条款。

rss · HN Free API / Credits · 12月29日 22:10

**「可关注」** 可关注：作者只说明把 Google Doc 分享到指定邮箱；材料未给出免费额度、使用限制或隐私条款。

**标签**: `#free-tier`, `#limited-free`, `#promo`

---
{% endraw %}
