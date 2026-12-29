---
layout: default
title: "Horizon Summary: 2026-12-30 (ZH)"
date: 2026-12-30
lang: zh
---

{% raw %}
> 从 157 条内容中筛选出 11 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">8条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">2条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [OpenCode v2.7.0 发布](#item-harness-arch-1) ⭐️ 8.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Google 测试环境遭未授权外泄](#item-agent-engineer-1) ⭐️ 6.0/10
2. [语音 agent 基准设定 1.5 秒首答目标](#item-agent-engineer-2) ⭐️ 6.0/10
3. [SpeedCUA：4B 执行器配 27B 监督器](#item-agent-engineer-3) ⭐️ 6.0/10
4. [FileMem 论文：多保真文件记忆](#item-agent-engineer-4) ⭐️ 6.0/10
5. [C2A-Kernel-Bench 测 CUDA 迁升腾](#item-agent-engineer-5) ⭐️ 6.0/10
6. [HF 日报：Chronicle 双脑语音 Agent 评估框架](#item-agent-engineer-6) ⭐️ 6.0/10
7. [inspect\_ai 0.3.299 破坏性变更](#item-agent-engineer-7) ⭐️ 5.5/10
8. [GitHub 可用性承压，替代品盘点](#item-agent-engineer-8) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [bcrypt 作者谈 AI 找出旧漏洞](#item-ai-daily-1) ⭐️ 6.8/10
2. [Sand.ai 开源 MAGI-2 权重与代码](#item-ai-daily-2) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [OpenCode v2.7.0 发布](https://github.com/anomalyco/opencode/releases/tag/v2.7.0) ⭐️ 8.8/10

OpenCode v2.7.0 发布，新增 \`opencode\_api\` 权限：Code Mode 脚本可用 \`fetch\(&quot;opencode:///api/...&quot;\)\` 调用白名单内的 OpenCode API 路由，已保存的授权按具体路由模式匹配，跨目录请求另查 \`external\_directory\`，内置 \`plan\` agent 默认拒绝该权限。独立 \`webfetch\` 工具被 Code Mode 内的 \`fetch\(\)\` 取代，仍受 \`webfetch\` 权限约束，内置 \`explore\` 默认允许 \`execute\`。子 agent 上报前先等待后台任务结束，\`persistent: true\` 让服务保持运行，压缩检查点记录子 agent 与运行中的后台任务。

github · github-actions\[bot\] · 12月29日 08:51

**「设计要点」** 权限判定从 \`shell\` 规则拆出按路由匹配的 \`opencode\_api\`，跨目录访问再查 \`external\_directory\`；\`explore\` 默认放开 \`execute\`，才能直接抓取 URL。子 agent 生命周期与压缩检查点绑定：上报前等待后台任务，检查点保留子 agent 和活跃任务，会话中断会停掉后台压缩。

**「改了什么」** 相对上一版，\`webfetch\` 独立工具被移除，抓取改走 Code Mode \`fetch\(\)\`；新增 \`opencode\_api\` 权限替代 \`shell\` 规则约束 \`opencode api\`，\`subagent\_join\`、\`codemode\_shell\_timeout\`、\`opencode\_api\`、\`compaction\_jobs\`、\`litellm\_gateways\` 转为常开，配置里遗留的 \`experimental.&lt;flag&gt;\` 被忽略，\`false\` 退出设置不再生效。\`no\_project\` 由 Desktop 的实验性 Home 文件夹设置替代，Git 项目 ID 归一化后，混合大小写 remote 与无用户 SCP remote 共用同一项目 ID。

**标签**: `#tools`, `#permissions`, `#subagents`, `#runtime`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Google 测试环境遭未授权外泄](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 6.0/10

Google 在一篇第一方博客中披露，其测试环境发生未授权外泄，涉及两款已公开可用的 AI 模型的代码。据 HN 评论引述博客原文，涉事者用一名员工的凭据取得这些代码副本，Google 称未见其他模型被访问的迹象。评论者指出，博客先说“代码”、后说“其他模型”，措辞难以对齐，怀疑实际取走的可能是推理引擎一类组件。所给材料只提供标题和评论，没有技术细节和调查结论。

hackernews · Lobsters · 12月29日 14:16 · [社区讨论](https://news.ycombinator.com/item?id=51104011)

**「为什么重要」** 对运行 agent 基础设施的人来说，这是一个现成的凭据边界案例：用员工凭据即可触及测试环境里的模型代码。已披露部分显示没有用户数据泄漏，副作用的范围尚未证实。

**「可关注」** 可关注：测试环境的员工凭据能读到模型代码，可对照自查权限划分与凭据使用审计覆盖到了哪些系统。

**「评论」** 该帖在 HN 获得 1423 分、731 条评论，讨论集中在失窃对象是模型还是推理引擎，以及博客措辞为何前后不一致。也有人追问 Google 为何主动公开一起未波及用户数据的入侵。另有评论把开放权重模型与此类提取联系起来，没有证据支撑。

**标签**: `#permissions`, `#security`, `#incident-response`, `#observability`

---

<a id="item-agent-engineer-2"></a>
### [语音 agent 基准设定 1.5 秒首答目标](https://latent.space/p/dailygram/) ⭐️ 6.0/10

Latent Space 的 Dailygram 访谈请来 Daily 联合创始人、Deepgram 开源负责人 Kwindla Hultman Kramer，谈语音 agent 与开源基准 aiewf-eval。该基准基于 AI Engineer World’s Fair 礼宾场景，把目标定为 p95 下 1.5 秒内产出首个答案 token；访谈称，部分高准确率模型仍达不到，而且来电者还要等第一段音频。节目还讨论通话中途被打断、转录丢失信息、救护车经过时的噪音等场景，但没有给出完整结果或方法细节。

rss · Latent Space · 12月29日 21:57

**「为什么重要」** 语音 agent 评测若只盯转写准确率，会漏掉通话里的等待和打断；礼宾场景给出一个可复用的延迟基线，但条目本身没有结果数据，今天能直接用的是题目和延迟目标。

**「可关注」** 可关注：首个答案 token 在 1.5 秒内只是目标的一半，来电者还要等第一段音频；实现时把 token 延迟和音频起播延迟分开计量。基准同时纳入中途打断和环境噪音，适合用来检查通话被打断和噪音下的表现。

**标签**: `#eval`, `#observability`, `#voice-agents`, `#latency`

---

<a id="item-agent-engineer-3"></a>
### [SpeedCUA：4B 执行器配 27B 监督器](https://huggingface.co/papers/2612.41976) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 SpeedCUA，提出面向实时 computer-use 场景的非对称执行器-监督器架构。4B 执行器负责 GUI 与 coding 操作，27B 监督器给出计划、纠错指导、验收任务，并在困难任务上接手。训练采用协作自博弈强化学习，摘要称每轮收集协作 rollout 并更新监督器，但后半句在给出内容中截断。当前只有摘要，没有基准数据、代码或实现细节，页面显示 18 个赞。

rss · Hugging Face Daily Papers · 12月29日 00:00

**「为什么重要」** computer-use agent 的推理延迟会卡住交互式场景，因为环境在 agent 思考时仍在变化；小模型快但规划与纠错弱，搭配强模型又常落入阻塞式编排。SpeedCUA 的 4B/27B 分工和自博弈 RL 直接针对这一矛盾，但缺少评测结果，实际延迟与任务成功率尚未验证。

**「可关注」** 可关注：用 4B 执行器与 27B 监督器的非对称分工加协作自博弈 RL 压低延迟，但论文暂无结果与代码，复现前只能作为架构参考。

**标签**: `#coding-agent`, `#orchestration`, `#eval`

---

<a id="item-agent-engineer-4"></a>
### [FileMem 论文：多保真文件记忆](https://huggingface.co/papers/2612.42665) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 FileMem（17 个赞），针对个人文件助手的“细节层级落差”：可复用表征利于检索，却可能漏掉回答具体问题所需的细节。FileMem 以多种保真度存储观察结果；对每个待支持的主张，先判断观察结果是否适用于该主张类型、内容是否足以支持它，证据不足时在成本预算内回查相关源区域，并保留可复用的观察结果。摘要称该系统在 HippoCamp 的文件检索与答案准确率上优于所评估的研究基线，但原文在此处截断，未给出数字、基线清单或代码。

rss · Hugging Face Daily Papers · 12月29日 00:00

**「为什么重要」** 它把 agent 记忆里的一个具体矛盾摆上台面：检索用的压缩表征与回答所需的原始证据并不等价。对做记忆系统或评测的工程师，可用来对照自己的回查策略与成本控制；但目前只有摘要，效果与可复现性都还无法核实。

**「可关注」** 可关注：证据不足时按成本预算回查源文件区域、而非只依赖可复用表征，这一机制直接针对检索表征与回答证据之间的细节落差。

**标签**: `#memory`, `#eval`, `#retrieval`, `#multimodal`

---

<a id="item-agent-engineer-5"></a>
### [C2A-Kernel-Bench 测 CUDA 迁升腾](https://huggingface.co/papers/2612.44332) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文《C2A-Kernel-Bench》，提出「连续内核演进」评测任务：编码 agent 需在 Ascend 910B3 NPU 上反复 profile、优化并验证从 CUDA 迁来的 kernel，按迁移时间、正确性和速度三项指标打分。作者把这一反馈驱动过程视为 agent 智能的体现，并指出从 NVIDIA 统一 SIMT 执行模型转向升腾架构，会带来持续的适配压力。当前摘要未给出仓库链接、基线结果，也没有各 agent 的对比数据；该条目在 HF 上获 13 个 upvote。

rss · Hugging Face Daily Papers · 12月29日 00:00

**「为什么重要」** 它把「在硬件反馈下持续调优」本身做成可量化的评测目标，三项指标都能直接测量，对设计 agent 评测有参考价值。范围仍限于跨架构 kernel 移植，且缺少可核对的基线与 agent 成绩。

**「可关注」** 可关注：这篇评测把迁移时间、正确性、速度按连续迭代过程统一计分，与一次性通过式的代码生成评测不同；若要复现，还需等仓库与基线细节公布。

**标签**: `#eval`, `#coding-agent`, `#benchmark`, `#kernel-migration`

---

<a id="item-agent-engineer-6"></a>
### [HF 日报：Chronicle 双脑语音 Agent 评估框架](https://huggingface.co/papers/2612.41890) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 Chronicle，与 WavAgentBench 一起构成语音 agent 的数据合成、后训练和评估框架，面向实时全双工 front-brain 加异步通用 back-brain 的双脑架构。WavAgentBench 含 1,007 个 live sandbox 实例，其中 749 个单轮快照、258 个端到端任务，覆盖代码与通用领域。其 harness-agnostic 设计支持三类解耦评估：独立 front-brain、单 harness 下的跨模型泛化、以及叠加直接对话、本地工具调用、异步委派后的全系统表现。目前只提供摘要，没有代码或产物链接，也没有结果数字与基准对比，页面显示 10 个 upvote。

rss · Hugging Face Daily Papers · 12月29日 00:00

**「为什么重要」** 双脑语音 agent 的评估容易把前端实时性和后端推理混在一个指标里；这套划分把独立 front-brain、跨模型泛化和全系统评估分开，便于定位问题出在哪一层。这只是论文公告，效果尚未由公开结果证实。

**「可关注」** 可关注：harness-agnostic 的评估切分方式，换 harness 或换模型时能拆开看前端实时层与后端通用层的贡献。

**标签**: `#eval`, `#orchestration`, `#harness`, `#voice-agents`, `#post-training`

---

<a id="item-agent-engineer-7"></a>
### [inspect\_ai 0.3.299 破坏性变更](https://github.com/UKGovernmentBEIS/inspect_ai/releases/tag/0.3.299) ⭐️ 5.5/10

UKGovernmentBEIS/inspect\_ai 0.3.299 于 2026-12-29 发布。本地文件系统写日志时，如果路径是符号链接，现在会报错，而不再写入链接目标；Linux 和 macOS 上的 \`logs.json\`、\`eval-set.json\`、\`.eval-set-id\`、\`listing.json\` 与内嵌 viewer 文件同样受影响。header-only 编辑 \`.eval\` 日志、\`inspect log convert --stream\` 等未改动的写入仍会写链接文件。\`grouped\(\)\` 搭配 \`@metric\(scores=&quot;unreduced&quot;\)\` 的指标现在在调用处直接抛 \`ValueError\`，此前传给该指标的是 epoch 归约后的分数。\`eval\_retry\(\)\` 与不带 \`--scorer\` 的 \`inspect score\` 拒绝含已脱敏 MCP 凭据的日志，\`TASK\_IDENTIFIER\_VERSION\` 升到 6。\`web\_search\(&quot;google&quot;\)\` 与隐式 Google CSE 回退已移除，\`GOOGLE\_CSE\_ID\`、\`GOOGLE\_CSE\_API\_KEY\` 不再读取，可换用 \`tavily\` 或 \`exa\`，Gemini 模型上的内部 \`&quot;gemini&quot;\` grounding 保留。安全修复另将 vllm、sglang 托管的 HTTP API 默认绑定 loopback 并生成 API key。

github · github-actions\[bot\] · 12月29日 21:36

**「为什么重要」** 拒绝符号链接写入属于原子本地写的收紧（\#6900）。日志目录或 eval 集目录由软链接接管的跑法，升级后会直接写失败，需要改成普通文件或换路径。\`grouped\(\)\` 的报错来自此前静默取错输入：多 epoch 下 grouped 值与指标定义不符，现在会在 eval 启动前就失败。

**「可关注」** 可关注：跑批脚本里经由软链接落盘的日志、eval 集路径要在升级前改成真实路径；用了 \`@metric\(scores=&quot;unreduced&quot;\)\` 又被 \`grouped\(\)\` 包装的指标，就得二选一：删掉该参数，或把分组逻辑移进指标内部。

**标签**: `#eval`, `#permissions`, `#harness`

---

<a id="item-agent-engineer-8"></a>
### [GitHub 可用性承压，替代品盘点](https://blog.pragmaticengineer.com/github-alternatives-for-the-ai-era/) ⭐️ 5.5/10

Gergely Orosz 在 Pragmatic Engineer 回答读者提问，盘点能承受 agentic 开发的 GitHub 替代品。文章称 GitHub 可用性已低于 95%，过去一年曾跌破「一个九」，相当于每月约 3 天故障，并将原因归于 agent 生成代码量增长 10 倍以上、平台准备不足；这些数字引自作者早前分析和第三方状态页汇总。文中称 Entire 每秒可处理 400+ 次 push，约为其他方案 10 倍，并支持从 GitHub 镜像仓库；Anthropic Scion 与 OpenAI Pando 则是大厂因 GitHub 扛不住规模而自建的后端。文中还列出 Pierre Computer、Cursor Origin（后更名 Grok Build）、Cloudflare Artifacts 与 Codeberg，但多数闭源、处于 beta 或收购待批，原文在列表处截断，未给出完整结论。

rss · The Pragmatic Engineer · 12月29日 14:32

**「为什么重要」** 对 agent 流水线被 git 托管卡住的团队，这篇文章把可用性、吞吐和 agent 工作流放在同一张清单里；但它是问答加厂商材料汇总，吞吐与迁移成本尚缺独立验证。

**「可关注」** 可关注：GitHub 之外的高吞吐选项目前多是闭源、beta 或收购待批状态；若以 agent 负载评估 git 托管，Entire 的 400+ push/s 等数字和迁移路径仍需自行压测复核。

**标签**: `#coding-agent`, `#orchestration`, `#harness`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [bcrypt 作者谈 AI 找出旧漏洞](https://blog.github.com/security/niels-provos-on-bcrypt-honeypots-ai-agents-and-imagining-how-things-go-wrong/) ⭐️ 6.8/10

GitHub 博客刊出对 Niels Provos 的访谈。他谈到 Anthropic 的 Mythos 模型在 2026 年 4 月发现 OpenBSD 严重漏洞，而该漏洞位于他 1998 年 11 月提交的 TCP 选择性确认与转发确认代码中，潜伏了 27 年。访谈还回顾 bcrypt 的设计、早期对抗搜索蠕虫的经历，以及对 AI agent 安全风险的看法。

rss · GitHub Blog · 12月29日 16:00

**「为什么重要」** 旧代码不会因为时间久而自动安全；这个案例显示，AI 辅助漏洞发现可能命中长期沉睡的提交。相关发现的一手公告不在本文，文中没有模型版本与评测细节。

**「可关注」** 可关注：别把“老代码”当作安全基线，文中漏洞潜伏 27 年仍可被一个数据包触发。

**标签**: `#model`, `#lab`, `#industry`, `#open-source`

---

<a id="item-ai-daily-2"></a>
### [Sand.ai 开源 MAGI-2 权重与代码](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973949&amp;idx=1&amp;sn=ce6a6cc814c2c989744e39899d6bcab0) ⭐️ 5.0/10

量子位 12 月 29 日报道，视频生成创业公司 Sand.ai 开源旗舰模型 MAGI-2，向开发者开放基础模型权重及推理代码。报道称该模型于 11 月 25 日发布，支持全模态参考、原生音画同步生成和多镜头调度；开源首日获多个主流开源社区及十余家产业合作伙伴适配，覆盖芯片、算力基础设施、推理框架和视频创作应用。按 Sand.ai 给出的参考配置，生成 540P、25FPS 有声视频需 8 张约 288GB 显存 GPU，单卡推理峰值显存占用 210GB。报道未附官方公告或代码仓库链接，相关细节仍需一手来源核对。

rss · 量子位 · 12月29日 04:31

**「为什么重要」** 旗舰视频模型开放权重和推理代码，能让开发者查看实现并复现推理。参考配置要求 8 张约 288GB 显存 GPU，单卡峰值占用 210GB，部署门槛不低。

**「可关注」** 可关注：MAGI-2 开放权重与推理代码，但参考配置要 8 张约 288GB 显存 GPU，单卡推理峰值占用 210GB；开源首日已有十余家产业伙伴适配，需核对具体适配状态。

**标签**: `#model`, `#open-source`, `#industry`

---
{% endraw %}
