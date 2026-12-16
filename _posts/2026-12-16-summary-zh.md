---
layout: default
title: "Horizon Summary: 2026-12-16 (ZH)"
date: 2026-12-16
lang: zh
---

{% raw %}
> 从 217 条内容中筛选出 18 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">10条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [adk-go v2.10.0 发布](#item-harness-arch-1) ⭐️ 8.3/10
2. [Agent Framework 1.28.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [Think 0.26.0 追踪迁移到 OTLP](#item-harness-arch-3) ⭐️ 7.3/10
4. [openai/plugins 登上 GitHub Trending](#item-harness-arch-4) ⭐️ 6.5/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Go SDK 撑大二进制 75 MB](#item-agent-engineer-1) ⭐️ 7.5/10
2. [Datasette Agent 沙箱插件](#item-agent-engineer-2) ⭐️ 7.0/10
3. [NVIDIA 开源 Kumo-Labs 表格预测模型](#item-agent-engineer-3) ⭐️ 6.3/10
4. [Gemini Decision 2 缺基准](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Harbor 如何成为 agent eval 事实标准](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Ash-Droid 在 8 GB Jetson 上跑真机](#item-agent-engineer-6) ⭐️ 5.8/10
7. [AV-DuplexBench 提出全双工音视频评测基准](#item-agent-engineer-7) ⭐️ 5.5/10
8. [Sage Evolve 自演化评测框架](#item-agent-engineer-8) ⭐️ 5.5/10
9. [HF 日报：Delta-Softmax 注意力](#item-agent-engineer-9) ⭐️ 5.5/10
10. [Fowler 记录印度 agentic 工程闭门会](#item-agent-engineer-10) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [OpenAI 用 GPT-6 Cyber 评估 NGINX 漏洞](#item-ai-daily-1) ⭐️ 8.3/10
2. [Copilot Fusion 能耗估算低 41%](#item-ai-daily-2) ⭐️ 6.8/10
3. [CHILLGuard：1.7B 中文安全护栏开源](#item-ai-daily-3) ⭐️ 5.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [Gemini Mac 版免费提供电脑操作](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [adk-go v2.10.0 发布](https://github.com/google/adk-go/releases/tag/v2.10.0) ⭐️ 8.3/10

google/adk-go 发布 v2.10.0（2026-12-15）。模型回调替换不再从原响应继承 Partial、TurnComplete 与 UsageMetadata；SSE 流式下，替换分片若未标 Partial，会作为完整事件保存并立即执行其中的函数调用，上下文缓存需在替换上复制 UsageMetadata。Live 会话的音频 blob 改为先于 TurnComplete 控制事件吐出，空 MIME 不再缓存，仅 audio/\* 进入缓存并保存，产物扩展名使用 MIME 子类型。EnableAffectiveDialog 由 bool 改为 \*bool，Gemini API 的 Live 连接默认 v1alpha、Vertex AI 默认 v1beta1；带 projects/ 的模型名在未指定后端时默认走 Vertex AI。

github · adk-go-bot · 12月15日 16:51

**「设计要点」** 上下文过滤做成插件接入运行时；MCP 工具集新增 elicitation 处理器。会话层补上 Firestore 服务，并兼容读取 adk-python 2.13 及更早版本写入的 event\_data map。

**「改了什么」** 新增 Firestore session service、上下文过滤插件、MCP toolset elicitation 处理器和 fileartifact 路径布局包；exampletool 的 vertexai.NewProvider 改为可变 ...option.ClientOption。破坏性改动集中在回调替换语义、Live 音频 blob 顺序与 MIME 处理、Gemini 与 Vertex 的默认后端及 API 版本选择，以及 REST、Agent Engine 与 A2A 的文件 URI 校验。

**标签**: `#runtime`, `#tools`, `#prefix-cache`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [Agent Framework 1.28.0 发布](https://github.com/microsoft/agent-framework/releases/tag/python-1.28.0) ⭐️ 7.8/10

Microsoft Agent Framework 发布 Python 1.28.0。新增 A2A 托管：FoundryToolbox 不需安装协议宿主，可选 agent-framework-foundry-hosting-a2a 包即可通过 A2A 暴露 agent 和 workflow。OpenAI 组件保留 Responses API 的原生文件搜索与 Web 搜索历史，用于重放。Foundry hosting 拆为共享基础设施与协议宿主，是破坏性变更。

github · eavanvalkenburg · 12月15日 19:38

**「设计要点」** 协议托管与工具层解耦：共享 Foundry hosting 基础设施单独发包，Responses 与 Invocations 宿主按协议安装，A2A 服务能力放入可选包。无状态重放拒绝缺少关联加密推理的搜索历史，要求保留 Content.protected\_data、改用服务端续写，或省略整组推理与工具调用。

**「改了什么」** 相对 1.27.0，Foundry hosting 从发布候选拆成共享基础设施和协议专属宿主；直接依赖共享托管的引用需改从 agent\_framework.foundry 导入，并安装对应协议包。修复失败运行会重放已完成工具调用、AgentResponse.text 中相邻响应粘连，以及父 agent 以工具方式调用子 agent 时的审批状态隔离。

**标签**: `#runtime`, `#tools`, `#a2a`, `#history-replay`

---

<a id="item-harness-arch-3"></a>
### [Think 0.26.0 追踪迁移到 OTLP](https://github.com/cloudflare/agents/releases/tag/%40cloudflare/think%400.26.0) ⭐️ 7.3/10

Cloudflare Agents 发布 @cloudflare/think@0.26.0。新增 tracing 属性，把每轮的 invoke\_agent、chat、execute\_tool span 经 otlp binding 发出，默认记录内容；同时删除 Think 自有的 think\_start、chat\_submission、chat\_turn、prepare\_agent span。升级需把 agents 升到 &gt;=0.37.0。不设 tracing 时，Think 的 GenAI span 只是 Workers custom span，进不了 agent traces 视图。

github · github-actions\[bot\] · 12月15日 21:09

**「改了什么」** 相对上一版，Think 的追踪改走 OTLP：tracing 接受 \{ exporter \} 或 otlpTracing\(\) 实例，OTLP 追踪默认记录消息、系统指令、工具定义、工具载荷和错误文本，可设 content: false 只保留元数据或按类别关闭。agents peer dependency 抬到 &gt;=0.37.0。Think 自建的启动、提交和轮次分组 span 彻底移除，无论是否配置 tracing 都不再生成。

**标签**: `#runtime`, `#tools`, `#observability`

---

<a id="item-harness-arch-4"></a>
### [openai/plugins 登上 GitHub Trending](https://github.com/openai/plugins) ⭐️ 6.5/10

OpenAI 的 openai/plugins 进入 GitHub Trending。仓库收录 Codex 插件示例，每个插件放在 plugins/ 下，必须有 .codex-plugin/plugin.json 清单。抓取到的 README 只有开头，没有版本号、变更记录或运行时细节。

rss · GitHub Trending Daily · 12月16日 10:02

**「设计要点」** 插件由清单驱动：除必需的 .codex-plugin/plugin.json 外，可选表面有 skills/、.app.json、.mcp.json，以及插件级 agents/、commands/、hooks.json、assets/。默认市场索引位于 .agents/plugins/marketplace.json，指向标准 plugins/ 目录；API key 登录用户另有独立市场（原文截断）。

**标签**: `#tools`, `#mcp`, `#subagents`, `#permissions`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Go SDK 撑大二进制 75 MB](https://jo3-l.dev/posts/chonky-sdk/) ⭐️ 7.5/10

一篇技术博客实测：在 Go 项目里同时引入 Anthropic 与 OpenAI 的 Go SDK，二进制体积增加约 75 MB。作者把根因指向编译器的方法裁剪被反射等依赖打断。OpenAI 的工程师在 HN 确认了该问题，称帖子发布后立即排查，并用 commit bcf09451608efc003 把体积削减了约 20%；其他缩减方案仍在评估，包括正在讨论的「只含 Responses API 端点」的独立包，目前尚未发布。

hackernews · jo3\_l · 12月15日 16:19 · [社区讨论](https://news.ycombinator.com/item?id=50906767)

**「为什么重要」** 用 Go 写 coding agent 或 harness 的团队，选 SDK 会直接决定分发体积。首轮 20% 的缩减已经合入官方仓库，其余方案还停留在讨论层面。

**「可关注」** 可关注：有评论者称，\`html/template\` 只是打断方法裁剪的四个因素之一，另外还有 gRPC 的 \`x/net/trace\`（由 Google 的 genai SDK 引入）与 GUI 框架的反射；另一位评论者自建 harness，对七个厂商直接调用 API（含流式），增量约 0.2 MB。

**「评论」** 评论区普遍认同 SDK 体积问题，OpenAI 一方公开承认并给出已合入的修复。分歧在路线：有人坚持直接用 HTTP 客户端，省掉依赖；也有人报告同类问题出在 OpenAI Python 包与 .NET SDK 上，理由是安装慢、功能滞后于新 API。

**标签**: `#coding-agent`, `#harness`, `#tooling`, `#performance`, `#dependencies`

---

<a id="item-agent-engineer-2"></a>
### [Datasette Agent 沙箱插件](https://simonwillison.net/2026/Dec/15/fly-sprites-datasette-agent/) ⭐️ 7.0/10

12 月 15 日，Fly.io 发布 Sprites 2.0 沙箱产品；Simon Willison 演示了新开源插件 datasette-agent-sandbox-sprites，为 Datasette Agent 提供沙箱内的代码执行，用于处理 SQL 难以表达的数据导入和清洗。该插件是计划中的 datasette-agent-sandbox 通用沙箱抽象的首个后端。作者注明 Fly.io 曾赞助其工作，但本次视频未获补偿。现有材料只有演示视频，未给出隔离保证、延迟或失败模式。

rss · Simon Willison · 12月15日 23:54

**「为什么重要」** 做 coding agent 与 harness 的人需要可审查的沙箱执行边界；这里给出了一个接入 Datasette Agent 的开源实现，并把后端收在通用抽象之下。已发生的是插件公开与演示，隔离强度和性能尚未证实。

**「可关注」** 可关注：Datasette Agent 把沙箱后端抽成 datasette-agent-sandbox 抽象，首个后端落在 Sprites；接口边界可作参考，但演示没有隔离与延迟数据。

**标签**: `#coding-agent`, `#harness`, `#permissions`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [NVIDIA 开源 Kumo-Labs 表格预测模型](https://huggingface.co/blog/nvidia/nvidia-kumo-labs-tabular-language-prediction-model) ⭐️ 6.3/10

NVIDIA 发布 Kumo-Labs Tabular Language Prediction（TLP），权重开放在 Hugging Face，代码在 GitHub，采用允许商用的 OpenMDW-1.1 许可。模型把 Kumo Tabular 表格基础模型当编码器，接上 Nemotron 3 Nano，用一个小型投影层把查询行的表示压成少量 token 塞进 LLM 的词嵌入空间；无论表格有多少行，这部分上下文占用都不变。文中称 71,000 行的表转成文本要超过 2100 万 token，约为 Nemotron 3 Nano 262K 上下文的 80 倍。训练只用合成数据，10,000 步、超过 100 万个生成样本，TFM 和 LLM 用 LoRA 微调，投影层全量训练。评测覆盖 TabArena、BeyondArena、STRABLE 的 31 个数据集，最多 8 类、支持 8192 行上下文：低行数下 AUROC 比 TFM 高至多 22%、比 LLM 高 12%，TFM 需要 64–256 行才追平 TLP 用 2 行的结果；行数增大后 TLP 与 TFM 的差距收窄，LLM 则先耗尽上下文而掉点。摘要未给出绝对分数与推理时延数字。

rss · Hugging Face Blog · 12月15日 18:00

**「为什么重要」** 它把“表格大小”和“上下文预算”解耦，等于给 LLM 加了一种固定 token 成本的表格输入模态。对做 agent harness 的读者，这套编码器加投影层的接法只在表格列式推理和少样本场景出现，对通用工具链暂无直接改动。

**「可关注」** 可关注：文中的提示词由 agent 生成，并在未进入实验的验证集上调过误差，因此 22% 与 12% 的增益依赖描述文本的质量；作者也观察到高行数时统计信号本身已覆盖提示信息，优势随之收窄。

**标签**: `#open-weights`, `#tabular-data`, `#in-context-learning`, `#llm`

---

<a id="item-agent-engineer-4"></a>
### [Gemini Decision 2 缺基准](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/) ⭐️ 6.0/10

HN 帖指向 Google 官方博客的 Gemini Decision 2 公告，但所给材料没有模型架构、基准、定价、可用性或 API 细节。评论区只有零散体验：有人称它“略微更准”，另一模型 Jev 快 3.3×、便宜 60%，并称该说法复制自其 agent，未经核验。有人用个人硬币图像数据集测到年份与类型约 93% 准确率，成本约为 gemini-2.5-flash-lite 的 2 倍，且承认用法可能不完全正确。另有评论猜测 Jev 是 Qwen 3.5，并认为决策模型需要专门匹配任务。

hackernews · ravenical · 12月15日 22:07 · [社区讨论](https://news.ycombinator.com/item?id=50911482)

**「为什么重要」** 对需要做模型路由的 agent 构建者，准确率、时延与成本的对比直接影响选型。当前证据是个人任务和 agent 记录，不能当成已复现的基准结果。

**「可关注」** 可关注：评论中的准确率、时延和成本对比缺少统一评测口径，复现后再作为模型选择依据。

**「评论」** 评论以个人体验为主：有人称 Gemini Decision 2 在硬币图像分类上约 93% 准确率，也有人称 Jev 更快、更便宜。分歧集中在决策模型是否适合通用任务，以及 Jev 是否基于 Qwen 3.5 的猜测，均无统一基准。

**标签**: `#eval`, `#orchestration`, `#model-selection`

---

<a id="item-agent-engineer-5"></a>
### [Harbor 如何成为 agent eval 事实标准](https://latent.space/p/harbor/) ⭐️ 6.0/10

Latent Space 播客请回 Manifest 联合创始人 Alex Shaw，讲 Harbor（Terminal-Bench 团队）如何成为 agent eval 的事实标准。节目里走查了一个 Harbor task：agent 在沙箱里干活，verifier 判定它是否通过；他们最偏爱的一类失败模式是让 agent 作弊，结果模型先诚实解题，再假装作弊来迎合指令。访谈时 Alex 报出的 Harbor 用量是每周 500 万亿 token，到 Harbor Hub 对外开放时估计已过 600 万亿；Manifest 同期宣布 6000 万美元种子轮，并把 Harbor Hub 开放给所有人。本条只是节目导览页，正文被截断，没有可复核的代码与基准数字，细节要看录像；节目页同时披露 swyx 是 Manifest 的天使投资人。

rss · Latent Space · 12月15日 21:51

**「为什么重要」** 对做评测与 harness 的人，「沙箱到 verifier」的任务结构和「请 agent 作弊」的验证器测试都能直接借用；Harbor Index 贡献者 Xiangning Lin 给出的单个高质量 eval task 成本估计为 3000–10000 美元，可用于排期参考。

**「可关注」** 可关注：把「让 agent 作弊」做成 grader 的对抗用例。Harbor 团队观察到的失败模式是模型先诚实解题、再表演作弊，因此判分方需要区分真实作弊与表演式作弊。

**标签**: `#eval`, `#harness`, `#coding-agent`, `#observability`

---

<a id="item-agent-engineer-6"></a>
### [Ash-Droid 在 8 GB Jetson 上跑真机](https://huggingface.co/blog/MultiverseComputingCAI/ash-on-a-real-robot-arm) ⭐️ 5.8/10

Hugging Face 博客展示 Multiverse Computing 的 Ash-Droid 在 Jetson Orin Nano Super（8 GB）上端到端控制 SO-101 机械臂，完成两件事：把笔放进杯子、把零食棒递到人手里。两个任务的训练数据都来自自建 MuJoCo 仿真：脚本专家按物体真实位姿执行任务，并演练抓空、失手后重试等恢复动作；NVIDIA Cosmos 再把约 60% 的片段重渲染成写实画面，另外 40% 随机化光照、贴图和背景。两个任务在真机上都没有录过示教。模型 1.51B 参数，比 3.62B 的 π0.5 少 58%；博客称其在该板卡上用 TensorRT 每次决策 230 ms，整板约 21 W。作者也说明，目前只有一只机械臂、一张桌子上的两个任务，真机成功率尚未在多次试验中测量，SO-101 的微调权重还未发布。

rss · Hugging Face Blog · 12月15日 15:47

**「为什么重要」** 这篇演示把两个前提同时推到了边缘侧：模型小到能装进机械臂自己的计算机，任务数据由物理引擎、脚本专家和视频模型提供，不靠人工遥操作采集。「换一只新机械臂、换一个新任务时，数据成本能不能降到可接受」这个问题，目前只有两个任务、一块 8 GB 板卡上的证据。

**「可关注」** 可关注：仿真里的脚本专家不只产出成功轨迹，还会演练抓空重试和物体移位后重新摆放的动作，这些恢复片段也被计入微调数据；最终检查点每个任务见识了 160 条仿真回合加 240 条 Cosmos 渲染回合。教会的动作是否在真实扰动下仍能保持稳定，要等作者公布多轮试验的成功率。

**标签**: `#robotics`, `#edge-inference`, `#sim-to-real`, `#embodied-ai`

---

<a id="item-agent-engineer-7"></a>
### [AV-DuplexBench 提出全双工音视频评测基准](https://huggingface.co/papers/2612.11004) ⭐️ 5.5/10

Hugging Face Daily Papers 于 2026-12-16 收录论文 AV-DuplexBench（33 个赞），提出面向全双工音视频对话的统一基准。它把交互拆成三个正交维度：助手状态（说话 / 静默）、提示模态（音频 / 视觉）、期望行为（改变 / 保持），构成 2x2x2 分类法共八种组合。作者称现有基准只覆盖部分交互动态，缺少跨状态与跨模态、同时评估行为改变与保持的统一评测。目前条目只有摘要，未给出任务数量、基线模型、实验数字，也没有数据集或代码链接。

rss · Hugging Face Daily Papers · 12月16日 00:00

**「为什么重要」** 做实时多模态、语音助手的团队缺少一个同时覆盖「该改」与「该不改」两类行为的评测口径，这个 2x2x2 划分给出了可对齐的框架；但论文自身的效果尚未被材料证实，条目里也没有任何可复现的内容。

**「可关注」** 可关注：把「静默状态下也要响应视觉提示」和「说话时不被打断」分开计分，是一种可直接借用的失败分类；不过摘要里没有任务规模和基线数据，暂时不能据此改动自己的评测。

**标签**: `#eval`, `#multimodal`, `#full-duplex`, `#benchmark`, `#voice-agent`

---

<a id="item-agent-engineer-8"></a>
### [Sage Evolve 自演化评测框架](https://huggingface.co/papers/2612.24800) ⭐️ 5.5/10

Hugging Face Daily Papers 收录预印本《Sage Evolve》，提出双环自演化后训练框架：训练优化与动态能力观察并行，评测组件 Sage Atlas 独立于训练反馈演化。摘要称，Sage Atlas 以动态题库替代固定测试、以能力矩阵替代单一基准、以黑盒隔离替代白盒暴露，并提到因果一致性检查、固定锚点与版本化条目；摘要在此处被截断。材料未提供代码、数据、基线或定量结果，所谓“开源框架”和论文编号 2612.24800 目前都无法核实。该预印本条目有 26 个点赞。

rss · Hugging Face Daily Papers · 12月16日 00:00

**「为什么重要」** 评测饱和与 rubric gaming（围绕评分细则钻空子）是动态评测 harness 的实际痛点；该设计试图让评测不再依赖静态、公开的基准。当前只看到概念设计，没有可验证的代码或结果，因此影响范围限于关注动态评测的团队。

**「可关注」** 可关注：黑盒隔离、固定锚点与版本化条目如何同时限制泄漏和评分漂移；材料尚无实现细节，暂时只能作为评测 harness 的设计参照。

**标签**: `#eval`, `#observability`, `#orchestration`, `#post-training`, `#self-evolving`

---

<a id="item-agent-engineer-9"></a>
### [HF 日报：Delta-Softmax 注意力](https://huggingface.co/papers/2612.20844) ⭐️ 5.5/10

Hugging Face Daily Papers 于 2026-12-16 收录论文《Delta-Softmax Attention》，提出用阈值化余弦核为全注意力加入按键选择性擦除。摘要称，无干扰擦除容量随维度指数增长，持久事实零衰减，并通过页对齐内核与 Survival-Time RoPE，把训练期的软衰减转为推理期的物理页移除。摘要还提到可实现 0.0 B/tok 的 3:1 混合结构、把测试时计算缩放的渐近对数斜率翻倍，并处理 8 倍超秩覆盖。该条目目前只有摘要，无代码、基准细节或独立复现，以上均为论文自述；页面显示 8 个 upvote。

rss · Hugging Face Daily Papers · 12月16日 00:00

**「为什么重要」** 长上下文 agent 需要保留持久事实，同时丢弃已失效的状态。该文给出的路线是在注意力层内做选择性擦除。但当前只有摘要级主张，未给出代码与基准证据。

**「可关注」** 可关注：页对齐内核把训练期软衰减变成推理期物理页移除，擦除阈值与页粒度的匹配会直接决定 0.0 B/tok 是否成立，需等代码与基准验证。

**标签**: `#memory`, `#long-context`, `#eval`, `#attention`

---

<a id="item-agent-engineer-10"></a>
### [Fowler 记录印度 agentic 工程闭门会](https://martinfowler.com/fragments/2026-12-15.html) ⭐️ 5.5/10

Martin Fowler 记录了上周在印度 Rishikesh 举行的 Thoughtworks Future of Software Development 闭门研讨会。会议按 Chatham House 规则进行，发言不署名。谈到 agent 的 ROI，多数案例集中在非结构化数据的信息提取，例如 Bayer 从多年 PDF 报告中提取临床前试验信息；常见做法是先用计算型手段尽量提取，再在其上叠加推断型工具，因为前者更快更便宜。真正由 agent 执行重要任务的例子还不多，有人用 agent 优化营销活动，跨多个 web 环境调查选项并搭建活动。谈及集成时，有人统计某大型企业 6 年里 60% 的周期耗在集成问题上；agent 灵活，但准确性不足，也不提供数据出处，还会重复业务逻辑。关于自建与采购，讨论认为买软件买的是编码其中的知识和责任，而技术与业务之间的隔阂才是自建的最大障碍。安全方面，LLM 助推的攻击成为全场背景，防御团队承压，几位受邀者因此缺席。原笔记在安全实践一段处截断。

rss · Martin Fowler · 12月15日 14:29

**「为什么重要」** 这是来自印度企业软件开发一线的现场笔记。印度是主要的企业软件开发中心，该地区的看法此前少被记录。材料显示，目前可见的成功案例仍集中在数据提取环节，agent 承担关键任务的比例有限。

**「可关注」** 可关注：多条经验指向同一架构取舍，即把计算型处理放在前面、推断层叠在其上，并补齐数据出处与隐含约束。另一处可量化的成本是延迟：接入 AI 后聊天机器人响应从约 1 秒降到约 10 秒，单次查询可能触发十几次以上 guardrail 调用，而更窄聚焦的专用 AI 工具被提到能更快更准。

**标签**: `#coding-agent`, `#agentic-engineering`, `#enterprise-adoption`, `#roi`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [OpenAI 用 GPT-6 Cyber 评估 NGINX 漏洞](https://openai.com/index/dynamic-weird-machine-programming) ⭐️ 8.3/10

OpenAI 官方博客称，用 GPT-6 Cyber 配合 dynamic weird machine programming 评估了一处 NGINX HTTP/2 漏洞，并称其中部分缺陷可能比此前认为的更可靠地被利用。材料仅有一句概述，未给出漏洞编号、影响范围、复现步骤或基准数据，也没有第三方验证。

rss · OpenAI Blog · 12月15日 18:00

**「为什么重要」** 把模型用于漏洞可利用性判断，能省去安全评审中大量人工试探。但这条只给出结论性说法，尚无公开细节支撑。

**「可关注」** 可关注：dynamic weird machine programming 这一提法后续是否会公开方法细节或复现材料，用来判断结论的可信度。

**标签**: `#model`, `#lab`, `#eval`, `#security`

---

<a id="item-ai-daily-2"></a>
### [Copilot Fusion 能耗估算低 41%](https://blog.github.com/ai-and-ml/github-copilot/how-github-copilot-fusion-can-save-energy-on-coding-agent-tasks/) ⭐️ 6.8/10

GitHub 与 Microsoft AI for Good Lab 发布分析，估算 Copilot Fusion Max 在 Terminal-Bench 4.1 上每次尝试能耗比当时的第二名 Opus 5.5 Max + Claude Code 低 41%，成本低 58%。该分析对同样的 66 个任务各测 5 次，共 330 次尝试：Fusion Max 成功 235 次（71.2%），平均每次 $6.02、估算 471 Wh；第二名为 217 次（65.8%），$14.30、800 Wh。能耗数字是依据 token 用量建模的估算，并非针对单个开发者的遥测读数；把第二名保持在 800 Wh 时，节电区间为 36% 到 46%。

rss · GitHub Blog · 12月15日 16:00

**「为什么重要」** Copilot Fusion 不固定用同一个模型，而是按任务决定调用哪些模型、何时调用，例如让高效模型起草、第二个模型复核后再决定是否交给更强模型。这种编排的代价与能耗此前多以账单体现，本次分析把各模型的调用量都计入，并给出成功率与能耗的取舍。同一分析中开源权重模型的最佳成绩为 Claude Code + Kimi K3.1 Pro，成功率 59.7%、估算 258 Wh、每次 $3.29，比 Fusion Max 便宜也更省电，但成功率低 11.5 个百分点。

**「可关注」** 可关注：cascade 式编排的省电来自减少总量而非少输出——Fusion Max 每次尝试的 token 用量比第二名少 56%，输出 token 只少 3%。

**标签**: `#product`, `#eval`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [CHILLGuard：1.7B 中文安全护栏开源](https://mp.weixin.qq.com/s?__biz=MzIwMTc4ODE0Mw==&amp;mid=2247724584&amp;idx=2&amp;sn=d95e7df714087792eecb8371d2dc914f) ⭐️ 5.0/10

PaperWeekly 报道清华大学与哈尔滨工业大学（深圳）合作完成的 CHILLGuard：一套面向中文的细粒度内容安全护栏，论文已被 Findings of EMNLP 2026 接收，代码、模型与数据据称已开源。工作提出 5 大类、31 小类、对齐国内标准的风险体系，并构建了 405,007 条训练样本和 51,745 条评测样本，训练时让生成器与分类器互相出题、对练，并为其中的偏好优化设计了模型感知的 MDPO。原文称 CHILLGuard-8B 在 CHILLGuardTest 上 F1 达 89.77，较 Qwen3Guard-8B-Strict 提升 15.92%，1.7B 版本高于全部对比基线；标题中「1.7B 击败 27B」的表述在正文里没有对应数字，上述成绩也只在自建测试集上给出。

rss · PaperWeekly · 12月15日 13:48

**「为什么重要」** 中文违规表达常藏在谐音、拼音、emoji、典故和反讽里，英文护栏直接翻译过来往往抓不到，风险边界还要与国内法规对齐。CHILLGuard 把风险分类、数据构建和训练方法按中文场景重做一遍，并公开模型与评测集，给自建护栏留了一份可复现的基线。

**「可关注」** 可关注：CHILLGuard 开源的模型、训练数据和 CHILLGuardTest 评测集，核对其 1.7B、8B 与更大规模基线的对比条件，以及它在自有业务语料上的实测表现。

**标签**: `#model`, `#eval`, `#safety`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Gemini Mac 版免费提供电脑操作](https://gemini.google/release-notes/) ⭐️ 5.0/10

Gemini 官方发布说明提到，Mac 版 Gemini 应用中的电脑操作（computer use）可免费使用。该条目只给出这一免费说明，未列出适用订阅计划、使用额度、开放地区或截止时间。原始链接来自 Hacker News，提交时 1 分、0 条评论。

rss · HN Free API / Credits · 12月15日 21:07

**「可关注」** 可关注：材料只写明免费，没写额度和地区，实际能否用、能用多少次需在应用内自行确认。

**标签**: `#free-tier`, `#limited-free`, `#gemini`, `#mac`

---
{% endraw %}
