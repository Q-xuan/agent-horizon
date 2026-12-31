---
layout: default
title: "Horizon Summary: 2026-12-31 (ZH)"
date: 2026-12-31
lang: zh
---

{% raw %}
> 从 185 条内容中筛选出 11 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">5条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">2条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [agents 0.39.0 发布](#item-harness-arch-1) ⭐️ 6.8/10
2. [OpenCode 原生客户端 preview.11 发布](#item-harness-arch-2) ⭐️ 6.8/10
3. [gemini-cli v0.76.0 nightly 发布](#item-harness-arch-3) ⭐️ 6.3/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [编码 Agent 无梯度改写模型权重](#item-agent-engineer-1) ⭐️ 6.5/10
2. [DECAF：预算约束下的 Agent 规划](#item-agent-engineer-2) ⭐️ 6.0/10
3. [CodeWorld-Bench：代码到视频评测基准](#item-agent-engineer-3) ⭐️ 5.5/10
4. [PixelWorld：LLM 写代码直出 RGB 帧](#item-agent-engineer-4) ⭐️ 5.5/10
5. [AI 如何改变软件开发：征文汇总](#item-agent-engineer-5) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [Sand.ai 开源视频模型 MAGI-2](#item-ai-daily-1) ⭐️ 5.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [Korgino 送 30 个 Mac 终身 License](#item-ai-deals-1) ⭐️ 6.0/10
2. [appidge 开源 Mac 代理工具，发 10 个全免码](#item-ai-deals-2) ⭐️ 6.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [agents 0.39.0 发布](https://github.com/cloudflare/agents/releases/tag/agents%400.39.0) ⭐️ 6.8/10

cloudflare/agents 发布 agents@0.39.0，支持 Pi 1.12 与 capnweb 0.13，并让 \`ai.decision\(\)\` 识别 Clef 2、Clef Omni，可传超过 4 张图片及音频、视频。Workers AI 回复在未设 \`maxTokens\` 时不再停在 256 token，覆盖 Llama、Mistral、gpt-oss、Granite、Qwen 2.5。此版移除 \`agents/schedule\`、四个旧 AI Chat 导入路径和 \`agents/experimental/webmcp\`，升级前需清理导入；使用 Think 或 AI Chat 时建议同升 \`@cloudflare/think\` 0.26.2 与 \`@cloudflare/ai-chat\` 0.13.1。

github · github-actions\[bot\] · 12月30日 14:50

**「改了什么」** 相对上一版，0.39.0 增加 Pi 1.12 与 capnweb 0.13 兼容、Clef 2 / Clef Omni 与音视频输入，并把未设 \`maxTokens\` 的 Workers AI 回复从 256 token 上限放开，同时加入 AI Gateway dynamic 路由的 \`workersAI\` 开关和多项语音、聊天修复。破坏性变更包括：\`agents/schedule\` 改为 \`agents/schedules/parser\`，四个 AI Chat 旧导入路径迁到 \`@cloudflare/ai-chat\`，并移除 \`agents/experimental/webmcp\`。

**标签**: `#runtime`, `#tools`, `#models`

---

<a id="item-harness-arch-2"></a>
### [OpenCode 原生客户端 preview.11 发布](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.11) ⭐️ 6.8/10

anomalyco/opencode 发布 \`cli-rs-v0.1.0-preview.11\`，即用 Rust 写的 OpenCode 终端客户端 \`opencode-native\`。它沿用 \`opencode\` 的 TUI 交互和同一套服务端，服务端随包分发，本版内置 \`opencode 2.7.0\`。仍是预览版：开发者只在 Linux x64 上实际跑过，Linux 与 Windows 的完整测试套件在 CI，macOS、Windows、arm64/musl 产物只做了构建与签名校验。

github · github-actions\[bot\] · 12月30日 21:05

**「设计要点」** 客户端与服务端同目录分发，二者共享会话、设置与后台服务，可在 \`opencode\` 与 \`opencode-native\` 间来回切换；版本不一致时各自重启服务端，进行中的会话续跑，但当前步骤可能重复执行。内置更新器校验校验和后原地替换这两个二进制，存储目录无法创建时 UI 存储退回内存。

**「改了什么」** 相对 \`0.1.0-preview.10\`，内置服务端从 \`2.6.7\` 升到 \`2.7.0\`。检测可用 provider 时忽略 MCP 与报错的连接，新增 Claude Agent 配置对话框与就绪检查；\`/side\` 作为 \`/btw\` 别名，服务端创建的侧线程不再进入会话列表、\`/open\` 和置顶；\`opencode login\` 重新可见，\`auth\` 增加 \`console\`/\`zen\`/\`go\` 别名与 \`active\`、\`re-auth required\` 标记，密钥类 flag 值不再写入日志。

**标签**: `#runtime`, `#mcp`

---

<a id="item-harness-arch-3"></a>
### [gemini-cli v0.76.0 nightly 发布](https://github.com/google-gemini/gemini-cli/releases/tag/v0.76.0-nightly.20261230.g4b0312ccb) ⭐️ 6.3/10

google-gemini/gemini-cli 发布夜间版 v0.76.0-nightly.20261230.g4b0312ccb，共 9 条 PR。改动集中在权限与信任：先同步 IDE 初始信任，再判断 workspace 信任；把文件夹信任应用到项目 sandbox 文件，并调整启动默认值；不带确认时拦截 shell 读取 workspace 外文件。另有 shell 策略检查、headless 模式下 exit\_plan\_mode 不再升级到 YOLO、本地 subagent 执行加固。发布说明只有 PR 标题，没有代码路径、设计细节或破坏性变更说明。

github · gemini-cli-robot · 12月31日 00:15

**「设计要点」** 信任和权限有两层：IDE 与文件夹信任在 workspace 评估和 sandbox 启动参数之前生效；shell 策略检查补齐 ANSI-C 引号和解析后替换的处理。

**「改了什么」** 相对上一夜间版 v0.76.0-nightly.20261218.gd2cc59adf：workspace 信任判定前先同步初始 IDE 信任；项目 sandbox 文件纳入文件夹信任，启动默认值同步调整。shell 读取 workspace 外文件缺少确认时会被阻止；headless 的 exit\_plan\_mode 不再自动升级为 YOLO。本地 subagent 执行加固，失败反馈更明确。构建与 CI 侧：esbuild 前清空 bundle/，链条式 E2E workflow 增加上下文校验与 fork 门控，npm 发布迁到 OSS Exit Gate。

**标签**: `#permissions`, `#sandbox`, `#subagents`, `#runtime`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [编码 Agent 无梯度改写模型权重](https://huggingface.co/papers/2612.44245) ⭐️ 6.5/10

Hugging Face Daily Papers 摘要报告：编码 Agent 不使用梯度，直接编辑模型权重。提升推理能力较难，控制回复格式、修复训练故障和调整架构更有效。GPT-6.3 在五项输出规则上达到 95.6% 平均合规率；在十二次受损 RL 运行中恢复 78.2% 的丢失分数，固定脚本为 23.5%。摘要还把此前 MATH-500 上的一项增益主要归因于修复重复 bug，并称在 800M 模型中编辑约一千个权重几乎消除了回答后重启。早期前沿模型 GPT-5.6 在无梯度设置下几乎完全失败；材料只有摘要，无代码、超参数和 harness 细节，模型标签无法独立核验。

rss · Hugging Face Daily Papers · 12月31日 03:20

**「为什么重要」** 这条摘要同时给出可量化的能力边界和一处评测纠正：格式合规、训练故障修复已有数字，MATH-500 的旧增益则可能混入 bug 修复效应。结论来自摘要，尚未经全文和复现验证。

**「可关注」** 可关注：无梯度改权重在格式控制与训练故障修复上的量化结果，但摘要未给代码、超参数或 harness 细节，复现与归因仍需全文核验。

**标签**: `#coding-agent`, `#eval`, `#harness`, `#research`

---

<a id="item-agent-engineer-2"></a>
### [DECAF：预算约束下的 Agent 规划](https://huggingface.co/papers/2612.47551) ⭐️ 6.0/10

DECAF 提出一个预算感知的 plan-graph 控制器，把三件事放进同一份预算：展开图之前先预留执行资金，给可行路径定价，进度明显低于预测时请求修复。五个基准上，基线与它同等调优预算下选出；控制器只看到公开任务、观测和自身历史，每次在线调用都计费。DECAF 花费更少，四个基准成功率提升，第五个持平；与固定宽度 TAPE 的不限预算对比中，平均准确率高 4.2 点，token 成本为其 0.65 倍。摘要还提到回放 100 条 AppWorld 决策，展示选择性修复为何有用。限制也很明确：只给出摘要，基准未点名，方法与代码不可得，结果尚无法独立核验。

rss · Hugging Face Daily Papers · 12月31日 00:00

**「为什么重要」** 找便宜方案的过程本身会烧掉执行要用的预算，这个张力在长链路 agent 上很常见。DECAF 的做法是把预留、定价和修复都变成同一预算下的显式决策，而非在规划结束后再砍成本。影响尚未证实：基准匿名，也没有实现可供复核。

**「可关注」** 可关注：评测里控制器只读取公开任务、观测与自身历史，并且每次在线调用都计费，基线也在同等调优预算下选出；若要做同类对比，控制变量应包含这些，否则成本数字不可比。

**标签**: `#orchestration`, `#eval`, `#agent-planning`, `#cost-control`

---

<a id="item-agent-engineer-3"></a>
### [CodeWorld-Bench：代码到视频评测基准](https://huggingface.co/papers/2612.45348) ⭐️ 5.5/10

Hugging Face Daily Papers 收录 CodeWorld-Bench，一项针对代码到视频流水线的基准：它为同一镜头同时给出目标镜头录像和可编辑的参考程序，按六个任务族组织。参考程序会渲染出一条公共引导轨迹，让不同视频生成器在同一镜头上可比；回放用于检查哪些请求动作实际发生、采样时刻镜头拍到了什么。最终视频分两项打分，任务完成度与对引导的保真度各算各的。评测覆盖 12 种 coding agent 配置和 10 个视频生成器；摘要还提到支持直接生成的六个生成器，但原文在句中截断，该部分结论无法确认。页面显示 23 个赞，未见代码或结果发布。

rss · Hugging Face Daily Papers · 12月31日 03:20

**「为什么重要」** 给参考动画容易测“照计划执行”的能力，但计划本身由 agent 写出，属于任务的一部分。CodeWorld-Bench 把写程序这一步和渲染、合成分开评测，这是它和只看成片质量的做法不同。当前公开材料只有截断的摘要，方法细节与分数尚不可见。

**「可关注」** 可关注：同一镜头配一份可编辑参考程序，是让不同 agent 与生成器在同一任务上可比的低成本做法；若要做类似评测，动作事件与镜头采样时刻可作为回放核验的抓手。

**标签**: `#eval`, `#coding-agent`, `#benchmark`, `#multimodal`

---

<a id="item-agent-engineer-4"></a>
### [PixelWorld：LLM 写代码直出 RGB 帧](https://huggingface.co/papers/2612.47147) ⭐️ 5.5/10

Hugging Face Daily Papers 收录论文 PixelWorld，提出与训练无关的「像素编程」框架：LLM 写并执行 Python 代码，计算场景动力学并直接输出原始 RGB 帧，不依赖外部物理引擎、3D 渲染器或扩散模型。摘要称，现有混合方案把 3D 仿真与扩散渲染分开处理，但 3D 场景构建会扭曲几何或材质，下游扩散也可能改写预设运动。该条目为 2026 年 12 月 31 日发布，获 21 赞；正文已截断，只提到覆盖 9 个基准并涉及物理视频，未见具体数值、代码或项目页链接。

rss · Hugging Face Daily Papers · 12月31日 03:20

**「为什么重要」** 视频生成的物理一致性通常依赖 3D 仿真与扩散渲染两段处理，PixelWorld 把它换成一次可检查的代码执行。是否成立仍待观察：条目只有摘要，缺少基准数值、失败案例和耗时数据。

**「可关注」** 可关注：把物理正确性的责任从扩散模型的权重转移到可读的 Python 代码上，这一思路与代码执行型 agent 的可靠性讨论相邻；但目前只能看到摘要，需等论文细节或代码放出后再评估。

**标签**: `#coding-agent`, `#eval`, `#video-generation`, `#simulation`

---

<a id="item-agent-engineer-5"></a>
### [AI 如何改变软件开发：征文汇总](https://blog.pragmaticengineer.com/how-is-ai-changing-the-way-we-build-software-essays-from-software-engineers/) ⭐️ 5.5/10

The Pragmatic Engineer 发文汇总其五周年征文比赛的结果。该比赛于 2026 年 9 月发起，主题是 AI 模型在编码能力提升之后，软件构建方式发生了哪些变化；最终约 80 篇投稿中，Neil Kakkar（Tano 创始工程师）的《How software engineering changed: a tale of two eras》获得 1 万美元大奖，另有六篇分类奖各获 2500 美元。编辑归纳出的共性有七条：多数作者在 2025 年底到 2026 年初才开始认真用 AI agent；非技术公司用一个内部资深工程师加 AI 工具替代外部外包团队；文档写得多，也用 AI 生成 PRD、RFC；PR 数量、代码量、每日构建和解决的 Jira 工单数量都上升，团队开始处理此前排不上优先级的框架迁移与重构；PM 直接做原型，工程师直接出 UI 稿；以及自上而下强制采用 AI 的指令出乎意料地少见。编辑也注明，“自上而下强制采用 AI 的指令少见”可能部分源于自选择，因为愿意写征文的人更可能已在用新工具。这些主题都是投稿人的自述和经验感受，没有给出基准测试或对比数据。

rss · The Pragmatic Engineer · 12月30日 13:10

**「为什么重要」** 这是一份覆盖面较广的一线从业者自述样本，覆盖创业公司、中型公司和 CTO、EM、资深工程师等角色，能看出团队的日常节奏与协作分工在接受 coding agent 后出现的变化。但所有观察都来自个人叙述，没有给出评测方法、具体工具链或可复现的数字，因此只能辅助理解团队节奏与分工的变化；这些变化尚未得到独立确认。

**「可关注」** 可关注：多位作者提到文档量与 agent 使用形成互为依赖的关系：agent 产出文档很快，agent 又依赖这些文档工作，于是 PRD、RFC 这类产出被重新看重；同时有人指出，写代码变便宜之后，其余环节反而更难。这两点反映的是流程与协作层面的变化，并非工具能力的量化提升。

**标签**: `#coding-agent`, `#workflow`, `#orchestration`, `#practitioner-essays`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Sand.ai 开源视频模型 MAGI-2](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651084024&amp;idx=1&amp;sn=5ad4d020dd93269779be1b3c017ad01c) ⭐️ 5.0/10

12 月 29 日，Sand.ai 开放 MAGI-2 基础模型权重与推理代码，机器之心的报道列出了 GitHub（SandAI-org/MAGI-2）与 Hugging Face（sand-ai/MAGI-2）地址。该基础模型 4800 亿参数，单次推理激活约 270 亿参数，BF16 精度下主权重约 965 GB，支持多模态参考与音画同步生成。8 月的 MAGI-2 Preview 约 1140 亿参数，正式版参数规模为预览版的 4 倍多，预训练数据扩至 4 万亿 Token。Elo 得分与榜单排名均由 Sand.ai 自述，报道未附官方发布稿，细节缺少核对，原文也有截断。

rss · 机器之心 · 12月30日 04:00

**「为什么重要」** 参数规模达到数千亿、支持多模态参考与音画同步，并可自行修改和继续训练的开源基础模型仍然有限。文中引用的英伟达案例说明了开放权重的用途：研究人员用 Claude Code 逐层测试，删掉 MiniMax H3 视频解码器中影响最小的 12 层，把 36 层压到 24 层，再经蒸馏与算子优化，720p 解码速度提到原来的 13.7 倍；调试画面周期性变暗时，他们必须进入模型内部，定位到汇总画面信息的特殊 Token，补上片段 时间标记后，亮度偏差从约 20 个灰度级降到 2 以内。

**「可关注」** 可关注：965 GB 主权重与单次激活 270 亿参数同时制约显存占用和并行切分方式，在做推理加速前要先估算通信成本；这条消息只有机器之心转述，具体发布内容和技术细节需要到仓库与模型卡自行核对。

**标签**: `#model`, `#open-source`, `#industry`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Korgino 送 30 个 Mac 终身 License](https://www.v2ex.com/t/1268781#reply67) ⭐️ 6.0/10

开发者 irvinglove 在 V2EX 送出 Korgino 的 30 个终身 License；每个激活码最多绑定 3 台 Mac，先到先得。Korgino 是用纯 Swift 编写的 Mac 跨语言工作台，支持语音输入、实时双语字幕和划词翻译，并可接入 40+ 服务或 Ollama 离线运行。激活码需到购买页兑换；帖子列出了 30 个激活码，未说明失效时间。

rss · V2EX Hot · 12月30日 06:46

**「为什么重要」** 经常用 Mac 做跨语言阅读或会议字幕的人，可以直接兑换这份终身授权；本次只送 30 个激活码，帖中未给出截止时间。

**「可关注」** 可关注：每个激活码最多绑定 3 台 Mac；超出绑定数量时，会踢掉最早绑定的机器，也可以自行解绑。帖子称应用无遥测、无统计，激活仅用于授权验证。

**标签**: `#limited-free`, `#promo`, `#license`, `#ai-tool`

---

<a id="item-ai-deals-2"></a>
### [appidge 开源 Mac 代理工具，发 10 个全免码](https://www.v2ex.com/t/1268737#reply43) ⭐️ 6.0/10

V2EX 作者 jojow 开源 Mac 工具 appidge，定位类似 Proxifier，可按应用转发流量，并把官网、macOS 应用、Creem 接入和 Cloudflare 部署的源码一并开放。帖子给出 10 个 100% 减免优惠码 \`100OFF10\`，未注明截止日期，是否仍有效需自行核对；作者称工具支持无痕模式、应用调用链展示和异常流量通知。

rss · V2EX Hot · 12月30日 04:29

**「为什么重要」** 用 Codex、Claude 等工具时，代理配置繁琐，子进程是否走代理也不透明；按应用转发并展示调用链，能直接定位流量走向。

**「可关注」** 可关注：优惠码仅 10 个、未标注有效期；作者称应用内不做性能或用户行为上报，适合需要区分 AI 工具子进程代理走向的开发者，领取前先确认可用性。

**标签**: `#promo`, `#coupon`, `#limited-free`, `#open-source`

---
{% endraw %}
