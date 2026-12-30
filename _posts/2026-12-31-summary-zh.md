---
layout: default
title: "Horizon Summary: 2026-12-31 (ZH)"
date: 2026-12-31
lang: zh
---

{% raw %}
> 从 186 条内容中筛选出 9 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [OpenAI 2025 开发者回顾](#item-harness-arch-1) ⭐️ 6.3/10
2. [Cloudflare Agents v0.39.0 发布](#item-harness-arch-2) ⭐️ 5.8/10
3. [opencode-native preview.11 发布](#item-harness-arch-3) ⭐️ 5.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [HF 论文：Agent 无梯度改写模型权重](#item-agent-engineer-1) ⭐️ 7.0/10
2. [Ruler-SI 用噪声校准分配验证预算](#item-agent-engineer-2) ⭐️ 6.0/10
3. [HyperCLOVA X OMNI 发布](#item-agent-engineer-3) ⭐️ 6.0/10
4. [FocalRL 提出局部动作修复做信用分配](#item-agent-engineer-4) ⭐️ 6.0/10

**[AI 日报](#sec-ai-daily)**
1. [Sand.ai 开源 MAGI-2 基础模型](#item-ai-daily-1) ⭐️ 5.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [免费零鉴权 MCP：美国银行与房贷利率](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [OpenAI 2025 开发者回顾](https://developers.openai.com/blog/openai-for-developers-2025) ⭐️ 6.3/10

OpenAI 发布 2025 年开发者年度回顾，主线是从「逐步提示」转向「委派 agent」。平台层面推出面向 agent 的 Responses API、开源 Agents SDK 与 AgentKit；推理深度、工具调用、对话能力并入 GPT-5.x 同一模型线，代码方向落到 GPT-5.2-Codex。Codex 从模型扩展为工具面：开源 CLI、web/cloud 与 IDE 扩展，支持 AGENTS.md 与 MCP，并带沙箱和审批模式，CI 中有 Codex Autofix。多模态进入默认：Realtime API GA、GPT Image 1 / 1 mini / 1.5、Sora 2 与 Sora 2 Pro、v1/videos 视频 API、PDF 输入与 PDF-by-URL。文中标注 2026-09-05 更新：Codex MCP server 已移除，需按迁移指引换集成方式。

rss · OpenAI Developer · 12月30日 00:00

**「设计要点」** Responses API 作为底座，支持多模态输入输出、reasoning 控制与摘要、推理过程中的工具调用；Conversations API 提供可重放的持久会话状态，connectors 与 MCP server 接入外部上下文和动作。Codex 侧用沙箱与审批模式把人工留在环路，早期还可把 CLI 作为 MCP server 交给 Agents SDK 编排，该 MCP server 现已移除。

**标签**: `#tools`, `#planning`, `#runtime`, `#agents`

---

<a id="item-harness-arch-2"></a>
### [Cloudflare Agents v0.39.0 发布](https://github.com/cloudflare/agents/releases/tag/agents%400.39.0) ⭐️ 5.8/10

cloudflare/agents 发布 agents@0.39.0，属小型兼容性版本：支持 Pi 1.12 与 \`capnweb\` 0.13（可与旧版本并存），\`ai.decision\(\)\` 新增 Clef 2 与 Clef Omni 两个模型 id，并允许多于四张图片，Clef Omni 还接受音频与视频。同时移除若干旧导入路径，升级前需读升级说明。配合 \`@cloudflare/think\` 0.26.2 与 \`@cloudflare/ai-chat\` 0.13.1 一起升级可拿到聊天修复。

github · github-actions\[bot\] · 12月30日 14:50

**「设计要点」** 破坏性变更集中在入口层：删除停用已久的 \`agents/schedule\`（改用 \`agents/schedules/parser\`，\`getSchedulePrompt\`、\`scheduleSchema\`、\`ParsedSchedule\` 改名）与四个自 0.3.2 起只抛错的 \`agents/ai-\*\` 路径（改从 \`@cloudflare/ai-chat\` 导入）。实验性 \`agents/experimental/webmcp\` 一并移除：\`registerWebMcp\(\)\` 消失，因 WebMCP 草稿改用 \`document.modelContext\`，工具需在页面用 \`document.modelContext.registerTool\(\)\` 注册。

**「改了什么」** Pi 1.12 与 1.11 并存，\`capnweb\` 0.13 与 0.12 并存，避免重复打包。Workers AI 经 \`agents/models/pi-ai\` 与 Pi harness 回复不再在未设 \`maxTokens\` 时被截到 256 token。AI Gateway 动态路由全部指向 Workers AI 时可用 \`ai\(&quot;dynamic/&lt;route&gt;&quot;, \{ workersAI: true \}\)\` 关闭 thinking。\`WorkersAINova3STT\` 不再丢句或把句子并入下一句。Think 停止一轮时 \`onChatResponse\` 拿到已存的半截回复；每块元数据不同的 provider 不再逐块拷贝消息。\`@modelcontextprotocol/sdk\` 精确 peer 依赖移到 1.32.3；\`Browser.close\(\)\` 现在会终止启动中的 launch；\`sanitizeMessageForPersistence\(\)\` 重新作用于入站用户消息。

**标签**: `#runtime`, `#tools`, `#models`

---

<a id="item-harness-arch-3"></a>
### [opencode-native preview.11 发布](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.11) ⭐️ 5.8/10

anomalyco/opencode 发布 \`opencode-native\` 的 \`cli-rs-v0.1.0-preview.11\`。这是用 Rust 写的 OpenCode 终端客户端，界面与 \`opencode\` TUI 一致，并复用同一个服务端；安装包内置 \`opencode 2.7.0\`，上一版 preview.10 内置的是 \`2.6.7\`。此版更新登录与引导流程，新增 Claude Agent 设置对话框和就绪检查，修复 TUI 侧线程和权限展示问题。它仍是预览版：Linux x64 做过交互测试，Linux 和 Windows 在 CI 跑完整测试套件，macOS、Windows 及 Linux arm64/musl 构建已签名验证，但尚未逐平台手动测试。

github · github-actions\[bot\] · 12月30日 21:05

**「设计要点」** 客户端与服务端放在同一目录，\`opencode-native\` 和它需要的 \`opencode\` 服务端一起分发。两个客户端共享会话、设置和后台服务，可在任意时刻切换。若本地 \`opencode\` 版本低于内置版本，双方启动时会各自用自带版本重启服务端，正在运行的会话会继续，但模型可能重跑当前步骤，命令可能执行两次。

**「改了什么」** 相对 preview.10，登录和引导流程为连接选择器加入搜索关键词、Recommended OAuth 标记、非 SSH/无头 Linux 环境自动打开浏览器，并在检查已连接提供方时忽略 MCP 和出错连接。TUI 在同一阶段工具仍在运行时显示已完成的回复文本，回退消息时保留文件改动，权限模式改为滚动显示而非折叠。CLI 和 ACP 侧将日志中的秘密参数值移除，修复插件加载超时、会话 fork 时 \`--title\` 被忽略等问题，并把生成类型与 \`opencode://\` API fetch、\`tool\_updates\`、\`side\_threads\` 等字段同步。

**标签**: `#tools`, `#mcp`, `#runtime`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [HF 论文：Agent 无梯度改写模型权重](https://huggingface.co/papers/2612.44245) ⭐️ 7.0/10

Hugging Face Daily Papers 收录一篇预印本，测试编码 Agent 不走梯度、直接编辑模型权重能否提升性能。摘要称，GPT-6.3 在五条输出规则上平均合规率 95.6%；十二个受损的 RL 训练运行中，Agent 找回 78.2% 的失分，固定脚本只有 23.5%；在 800M 模型上改动约 1000 个权重，几乎消除了回答后的重启。摘要同时给出反例：此前报告的 MATH-500 提升，大部分来自修掉一个重复生成 bug，而非推理变强。作者称该能力最近几个月才出现，早前的 GPT-5.6 在无梯度设定下几乎完全失败；该条目只含摘要级信息，未经同行评审。

rss · Hugging Face Daily Papers · 12月30日 00:00

**「为什么重要」** 它把一个评测口径问题摆到台面上：报出的分数增益可能来自修复缺陷，而不是能力提升。这个结论目前只有摘要中的自述实验支撑，完整实验与同行评审结果尚未见到。

**「可关注」** 可关注：在跑 benchmark 前先排查重复生成类 bug，避免把缺陷修复记成模型能力进步。

**标签**: `#eval`, `#coding-agent`, `#harness`

---

<a id="item-agent-engineer-2"></a>
### [Ruler-SI 用噪声校准分配验证预算](https://huggingface.co/papers/2612.43788) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 Ruler-SI；该帖子获得 45 个 upvotes。论文将它描述为插件式验证框架：依据观测到的分数差异和评估噪声，自适应分配评估预算，提前淘汰价值不高的候选，并用学到的门控（gate）在继续评估不太可能改变结论时停止比较。摘要还指出，现有验证策略多依赖预设接受标准或固定预算，而评估噪声在不同模型、不同基准间差异很大，同一设置下不同候选所需评估任务量也不同。材料目前只有摘要节选，没有实验数据、代码、基准结果或实现细节。

rss · Hugging Face Daily Papers · 12月30日 00:00

**「为什么重要」** 自改进 agent 的候选筛选依赖可靠评估，噪声会让真实提升与随机波动难以区分。如果该框架能在实际系统中实现，预算分配将随噪声和候选差距变化，不再按固定标准一刀切；但现有材料不足以判断收益。

**「可关注」** 可关注：在噪声变化较大的环境里，固定评估预算与预设接受阈值容易误判；Ruler-SI 把预算决策改由观测分差与噪声驱动，值得等代码与实验数据出来再评估。

**标签**: `#eval`, `#self-improvement`, `#validation`, `#orchestration`, `#agent`

---

<a id="item-agent-engineer-3"></a>
### [HyperCLOVA X OMNI 发布](https://huggingface.co/papers/2612.43893) ⭐️ 6.0/10

Hugging Face 日报收录 HyperCLOVA X OMNI 论文，模型输入文本、图像、视频和音频，输出文本与工具调用。论文称在内部基准 K-OnlineWebArena（692 个任务、24 个韩国线上站点）上，视觉模式完成率 88.3%，比其比较的最佳商业 API 模型低 3.9 个百分点；单任务 GPU 租用成本 0.46 美分，为六款被测模型中最低。同类开源模型中，它在 10/12 个韩语基准和 6/10 个工具调用基准上得分最高。摘录未附代码、产物或架构细节，以上数字均为作者自报。

rss · Hugging Face Daily Papers · 12月30日 00:00

**「为什么重要」** 真实服务场景的多模态 Agent 同时报告完成率与单任务成本，且成本低到 0.46 美分，对做工具调用的团队有参照价值。但基准为内部韩语网页、缺少可复现材料，目前不能当作公开基线。

**「可关注」** 可关注：视觉输入配合 MoE 架构把单任务推理压到 0.46 美分，但内部基准且无公开代码或产物，复现前不宜与自有 harness 直接对比。

**标签**: `#eval`, `#orchestration`, `#tool-use`, `#multimodal-agent`

---

<a id="item-agent-engineer-4"></a>
### [FocalRL 提出局部动作修复做信用分配](https://huggingface.co/papers/2612.37570) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 FocalRL，针对长程 LLM agent 的结果导向强化学习信用分配问题。作者用策略梯度分析指出，GRPO 把同一轨迹级优势赋给所有动作，与理想的动作级信用存在两处偏差：继承自前序历史的价值偏移，以及后续交互的随机性。实证观察显示，剧烈的价值变化集中在少数动作上，于是用 LLM 定位器找出关键动作，再做局部动作修复。目前条目只有截断的摘要，结果、对比基线、代码和实现细节都未给出；页面显示 16 个赞。

rss · Hugging Face Daily Papers · 12月30日 00:00

**「为什么重要」** 长程 agentic 训练的信用分配一直是这套 harness 的核心难题，该文把问题拆成历史价值偏移与后续随机性两类，并给出定位器思路，属于可扫描的方向；影响尚未被实验证实。

**「可关注」** 可关注：摘要未交代定位器的代价、命中率与失败情形，评估这条路线前需等完整方法与基线。

**标签**: `#agentic-rl`, `#credit-assignment`, `#long-horizon`, `#training`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Sand.ai 开源 MAGI-2 基础模型](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651084024&amp;idx=1&amp;sn=5ad4d020dd93269779be1b3c017ad01c) ⭐️ 5.0/10

据机器之心报道，Sand.ai 于 12 月 29 日开放 MAGI-2 基础模型权重及推理代码。基础模型参数 4800 亿，单次推理激活约 270 13 亿参数，BF16 精度下主模型权重约 965 GB，支持多模态参考和音画同步生成。该模型的 Preview 预览版发布于 8 月，参数量约 1140 亿；正式版预训练数据扩至 4 万亿 Token。据 Sand.ai 统计，其 Artificial Analysis 四项盲测平均 Elo 得分从预览版的 998.5 升到正式版的 1150.3。提供的材料未给出开源许可和推理硬件门槛。

rss · 机器之心 · 12月30日 04:00

**「为什么重要」** 放开权重和推理代码的数千亿参数视频基础模型仍不多，做推理加速或蒸馏研究的人因此不必从训练开始。MAGI-2 的规模比 Preview 版扩大 4 倍多，单次推理激活参数约 270 亿，研究者可以按这个量级估算实验成本。

**「可关注」** 可关注：MAGI-2 的主权重约 965 GB，部署门槛较高；做推理加速或蒸馏前，先按 4800 亿总参数、约 270 亿激活参数估算显存与并行开销。

**标签**: `#model`, `#open-source`, `#industry`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [免费零鉴权 MCP：美国银行与房贷利率](https://mcp.ratezip.com/) ⭐️ 5.0/10

开发者 paulknag 在 Hacker News 发布 Show HN 帖，介绍一个免费、零鉴权的 MCP 服务器（mcp.ratezip.com），提供美国银行、房贷与车贷的实时利率数据。帖子只给了站点链接，没有说明调用额度、使用条款、服务可用性或截止时间。该帖发布时只有 1 分、0 条评论。

rss · HN Free API / Credits · 12月30日 22:28

**「为什么重要」** 不需要密钥就能直接接入，接入成本低，想为 agent 增加金融利率数据来源的开发者可以试用。但它的数据范围仅限美国银行、房贷和车贷。

**「可关注」** 可关注：这是免费、零鉴权的服务，发布方没有说明限流、条款和稳定性；先确认这些内容，再考虑把它用作生产依赖。适合美国场景下的快速原型。

**标签**: `#free-tier`, `#api`, `#mcp`, `#region-us`

---
{% endraw %}
