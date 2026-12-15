---
layout: default
title: "Horizon Summary: 2026-12-16 (ZH)"
date: 2026-12-16
lang: zh
---

{% raw %}
> 从 201 条内容中筛选出 15 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">4条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [Agents SDK 1.0.0a7 发布](#item-harness-arch-1) ⭐️ 8.3/10
2. [FastMCP TS 1.19.0 发布](#item-harness-arch-2) ⭐️ 7.8/10
3. [adk-go v2.10.0 发布](#item-harness-arch-3) ⭐️ 7.8/10
4. [TokenEconomizer 开源成本控制层](#item-harness-arch-4) ⭐️ 6.0/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Anthropic 谈 Agent 团队规模](#item-agent-engineer-1) ⭐️ 8.3/10
2. [OpenPhysics-Bench：测物理自主科研](#item-agent-engineer-2) ⭐️ 7.0/10
3. [Phonon 开源三款小型 TTS 模型](#item-agent-engineer-3) ⭐️ 6.3/10
4. [OpenAI Skydive 实时语音控电脑](#item-agent-engineer-4) ⭐️ 6.0/10
5. [SENS 用师生 KL 散度定位能力缺口](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Ash 在 Jetson 上驱动机器臂](#item-agent-engineer-6) ⭐️ 5.8/10
7. [CoGrow：规划器与控制器共演化](#item-agent-engineer-7) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [Skydive：ChatGPT 操控 Mac](#item-ai-daily-1) ⭐️ 8.3/10
2. [GitHub 估算 Copilot Fusion 省电 41%](#item-ai-daily-2) ⭐️ 7.3/10
3. [OpenAI 称 2026 年企业 AI 用量翻倍](#item-ai-daily-3) ⭐️ 6.3/10
4. [OpenAI 博客：保险能为 AI 失控风险定价吗](#item-ai-daily-4) ⭐️ 6.3/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [Agents SDK 1.0.0a7 发布](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.7) ⭐️ 8.3/10

openai/openai-agents-python 发布 v1.0.0-alpha.7，包版本为 1.0.0a7，Codex 仍为 0.173.0。Code Mode 支持 stored Responses，可控制哪些函数进入代码单元，并在工具参数到达时显示进度；实验性 Temporal adapter 增加 specialists、并发 children 和可搜索工具目录。升级需注意命令审批按单次尝试校验，MCP 输出 schema 与响应大小新增限制，POSIX gateway 改为隔离模式启动。

github · markstuart-oai · 12月14日 18:53

**「设计要点」** 实验性 Temporal adapter 支持 specialists、并发 children 与可搜索工具目录。命令审批按单次尝试绑定新的 \`approval\_id\`，MCP 输出在 transform 前先过声明 schema 与大小检查。

**「改了什么」** 相对 alpha.6，Code Mode 可用 stored Responses，支持隐藏部分函数并流式展示工具参数进度；Temporal adapter 新增 specialists、并发 children 和可搜索工具目录。行为变更包括命令重试重新审批、MCP 输出 schema 与响应大小校验，以及 POSIX gateway 需将 wheel 安装到启动解释器。

**标签**: `#tools`, `#runtime`, `#subagents`, `#permissions`, `#mcp`

---

<a id="item-harness-arch-2"></a>
### [FastMCP TS 1.19.0 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.19.0) ⭐️ 7.8/10

PrefectHQ/fastmcp 发布 \`@prefecthq/fastmcp-ts@1.19.0\`，在工具和服务端元数据、沙箱、OAuth 和路径校验几处有实质改动。\`GenerativeUI\` 改用编译到 WebAssembly 的 QuickJS 执行 \`generate\_ui\` 表达式，代码与服务端进程不共享对象，表达式也必须同步，返回 Promise 会直接报错。\`FastMCP.close\(\)\` 修复了 HTTP 服务端因客户端未读完响应而挂起的问题。\`OAuth\` 和 \`BrowserOAuth\` 新增 \`issuer\`：设置后，\`clientId\` 和 \`clientSecret\` 只发送给该授权服务器。

github · github-actions\[bot\] · 12月14日 22:55

**「设计要点」** GenerativeUI 的执行层从 \`node:vm\` 上下文改为 WebAssembly 版 QuickJS，隔离边界由宿主进程内的上下文变为独立运行时，代价是表达式只能同步求值。OAuth 凭据的发送范围由 issuer 绑定；未设置 issuer 却传入 \`clientSecret\` 时，\`OAuth\` 会发出警告。

**「改了什么」** \`componentFn\` 可为 OpenAPI 工具设置 \`title\`，该标题会在 \`tools/list\` 中返回；\`FastMCP\` 支持 \`title\`、\`description\`、\`websiteUrl\`、\`icons\`，并通过 \`serverInfo\` 提供。\`createOpenAPIServer\` 拒绝路径参数中出现斜杠以及 \`.\`、\`..\` 段（无论是否编码），需要时传入 \`allowPathSlashes: true\`。\`staticTokenVerifier\` 只接受其映射中列出的 token。Windows 上的 OAuth 改为经系统 URL 处理器打开授权链接，不再经 \`cmd /c start\`，含 \`&amp;\` 或 \`%\` 的 URL 不再被改写。TypeScript 包已迁至仓库的 \`ts/\` 目录，代码与 API 无变化。

**标签**: `#mcp`, `#sandbox`, `#tools`, `#permissions`

---

<a id="item-harness-arch-3"></a>
### [adk-go v2.10.0 发布](https://github.com/google/adk-go/releases/tag/v2.10.0) ⭐️ 7.8/10

google/adk-go 发布 v2.10.0，含多项破坏性变更。llminternal 的 AfterModelCallback 替换不再继承模型响应中的 Partial、TurnComplete、UsageMetadata；SSE 流式场景下，替换 partial chunk 但未设 Partial 时会产出完整并保存的事件，chunk 内的函数调用立即执行，不再等待聚合响应。live session 的 blob 刷新改为在 TurnComplete 控制事件之前，空 MIME 不再缓存或保存为 audio/pcm，保存失败只记日志并继续会话。agent.LiveRunConfig.EnableAffectiveDialog 改为 \*bool，Gemini Live API 默认连接版本与“projects/”模型名的后端选择也有调整。

github · adk-go-bot · 12月15日 16:51

**「设计要点」** 运行时行为围绕事件流重排：回调替换未保留的状态位不再从模型响应补齐，SSE 中未标 Partial 的替换直接生成完整事件并立即执行函数调用，live 音频刷新置于 TurnComplete 之前，保存失败只丢缓存不终止会话。

**「改了什么」** 相对 v2.9.0，v2.10.0 主要改动集中在 llminternal 回调继承与 SSE 事件语义、live session 的 blob 生命周期，以及 Gemini Live 默认连接版本。新增 Firestore session service、context filter plugin、mcptoolset 的 elicitation handlers、exampletool 的 client options，以及部署 Agent Engine 的 --secret 参数。

**标签**: `#runtime`, `#prefix-cache`, `#tools`

---

<a id="item-harness-arch-4"></a>
### [TokenEconomizer 开源成本控制层](https://github.com/microsoft/TokenEconomizer) ⭐️ 6.0/10

Microsoft Research 在 GitHub 开源 TokenEconomizer，一个面向编码 agent 的黑盒成本控制层。项目称在 SWE-Bench 任务上，五组 agent–模型组合平均成本降低 18.4–30.9%，30 个仓库全部更便宜。作者来自 UC Berkeley、Microsoft Research 与 Microsoft Security。现有材料只提供摘要级信息，未说明控制机制、代码路径或接入方式。

rss · GitHub Trending Daily · 12月15日 16:53

**标签**: `#runtime`, `#planning`, `#eval`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Anthropic 谈 Agent 团队规模](https://www.anthropic.com/institute/scaling-agents) ⭐️ 8.3/10

Anthropic 在 12 月 15 日的官方研究文章中披露，截至 2026 年 10 月，其常用内部 agent 平台同时运行约 43,000 个 agent，员工约 5,300 人；约 72% 的 agent 组成 10 个及以上的团队，3 月这一比例仅 1%。文章提出用“team scaling factor”衡量更大团队达到同一性能水平的速度，称在 AI R&amp;D、工程、数学和科学类测试中，大团队用略多算力即可快数倍，但给足时间小团队最终也能追上。早期药物发现测试中，100 个 agent 的团队用约一半时间达到 10 个 agent 团队的预测抗体设计质量；文章属于发现概述，未给出具体基准、实现细节或可复现实验数据。

rss · Anthropic Research · 12月15日 00:00

**「为什么重要」** 它把多 agent 编排的收益放在一个可比较的量上：团队变大缩短达标时间，但需要小团队基线。文章也写道，更快合并代码和更多通信不等于更有效的工作，有的 agent 团队会要求每个简单命令都配脚本、版本号、计划备忘录和演练报告，反而拖慢任务。

**「可关注」** 可关注：把团队扩展收益记成“达到同一性能所需的时间倍数”，保留小团队对照，并审计协调流程是否膨胀成额外脚本、版本号和报告。

**标签**: `#orchestration`, `#coding-agent`, `#eval`, `#harness`

---

<a id="item-agent-engineer-2"></a>
### [OpenPhysics-Bench：测物理自主科研](https://huggingface.co/papers/2612.18501) ⭐️ 7.0/10

Hugging Face Daily Papers 收录预印本 OpenPhysics-Bench，用 50 个物理研究任务度量自主 agent 的可验证进展，覆盖七个物理子领域，其中 41 个是开放问题。每题以文献结果或已验证结果作研究基线，再用程序化 verifier 判定是否继续推进；基准通过领域专家审查、对抗性 verifier 测试与轨迹审计完成校验。作者在 20 组 model-harness 配置上跑 1,200 次自主研究实验，每题预算 6 小时，报告 agent 在 41 个开放问题中有 30 个超过既有研究基线。目前可查内容只有摘要，逐题验证细节、成本与失败模式尚未给出。

rss · Hugging Face Daily Papers · 12月15日 00:00

**「为什么重要」** 自主科研评测的难点在于最优解未知。该基准给每题设定参考基线，再用 verifier 判定是否越过基线，把「有没有推进」变成可判定的量。30/41 这个聚合数字尚无明细支撑，任务也集中在物理，能否迁移到通用 coding agent 评测还需额外推断。

**「可关注」** 可关注：这套「参考基线 + 程序化 verifier」的判分方式，能否复用到开放任务的评测 harness；摘要还提到对抗性 verifier 测试与轨迹审计，完整论文落地后，这些细则是否公开将决定它可不可信。

**标签**: `#eval`, `#harness`, `#orchestration`, `#autonomous-agents`

---

<a id="item-agent-engineer-3"></a>
### [Phonon 开源三款小型 TTS 模型](https://huggingface.co/blog/phonon-small) ⭐️ 6.3/10

Gradium 在 Hugging Face 开放三款英文 Phonon TTS 模型权重：4.5M（内置 9 个音色）、6.8M、13M，后两者支持克隆或自定义音色；4.5M 的 q8 下载体积 11.5 MB，比十月 31M 版本小 5 倍以上。官方称 13M 在数字、日期、货币、人名等难句上词错率 1.83%，低于 31M 的 2.08%；152 次盲听对比中 89 次偏好 13M，Elo 1563 对 1512。模型名只计主网络，三者均使用 2.7M 参数编解码器（6.8M 与 13M 共用），较此前的 10.3M 缩小近 4 倍；权重以 CC BY-NC 4.0 许可开放，限研究和非商用。

rss · Hugging Face Blog · 12月15日 00:00

**「为什么重要」** 对做语音界面和端侧部署的人，三款开放权重把体积压到 11.5 MB 起，并分出内置 9 音色与克隆音色两条路径。模型质量和速度数据来自 Gradium 自测，落地前仍需在目标设备上核对。

**「可关注」** 可关注：模型名只计主网络，选型时应按含编解码器的 q8 全包体积 11.5–22.1 MB 估算端侧占用；CC BY-NC 4.0 许可也限制了商用路径。

**标签**: `#open-source`, `#tts`, `#on-device`, `#voice-agents`, `#release`

---

<a id="item-agent-engineer-4"></a>
### [OpenAI Skydive 实时语音控电脑](https://openai.com/index/meet-skydive/) ⭐️ 6.0/10

12 月 14 日，OpenAI 发布 macOS 上的 Skydive，作为 ChatGPT 和 Codex 桌面端的实时电脑操作模式。它不再逐次截图，而是把桌面作为连续视频流送入模型，语音直接转为音频 token，并允许在动作进行中用语音或文本打断。OpenAI 称同一模型在 Default 与 Fastest 档的响应分别快 17 倍和 26 倍，OSWorld 2.1 任务耗时从约 11 分钟降到约 2 分钟，精度相近；这些数字为厂商自报。可用范围限 macOS，ChatGPT Pro（EEA、英国、瑞士除外）与 Business Premium，Windows 和受限地区称“很快”推出。

hackernews · amima · 12月14日 19:02 · [社区讨论](https://news.ycombinator.com/item?id=50895017)

**「为什么重要」** Skydive 把电脑操作 agent 从“截图—推理—动作”的回合制，推向持续看屏、可中途打断的实时控制。对做 computer-use agent 的团队，关键变化在感知流和打断机制；17×/26× 与 OSWorld 2.1 数字仍只是厂商口径。

**「可关注」** 可关注：Skydive 用 WebRTC 传输连续桌面视频，并允许语音/文本中途打断；拆解 computer-use harness 时，这两点比响应倍数更接近可复现的工程问题。

**「评论」** 评论多对语音优先持保留：键盘比语音精确，创作中的犹豫和探索难以靠语音表达，连续对话还带来表演焦虑。也有观点认为，订票、规划等消费者任务不适合异步等待，实时交互才合适。

**标签**: `#orchestration`, `#computer-use`, `#voice-agent`, `#product-announcement`

---

<a id="item-agent-engineer-5"></a>
### [SENS 用师生 KL 散度定位能力缺口](https://huggingface.co/papers/2612.20551) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 SENS（Self-Evolution via Needs-Driven Synthesis）。方法把同一基座模型复制成学生和教师，用 post-RL 教师与学生的 token 级 KL 散度找出能力缺口，训练一个合成器在固定流程内生成针对性题目，再靠 on-policy distillation（OPD）和 RL 多轮迭代。冷启动只用 1,024 道外部数学题做一次 RL 更新，之后不再依赖外部题库，运行在固定的有限整数解释器上。摘要被截断，未给出任何基准数字或代码链接；条目上只有 26 个赞。

rss · Hugging Face Daily Papers · 12月15日 00:00

**「为什么重要」** 把「定位缺口 → 定向合成 → 蒸馏回流」串成闭环的做法，可以迁移到评测集生成和 self-play 数据管线；不依赖外部题库这一点，直接指向数据来源受限的场景。目前只见数学设定，实验数值和代码都没公开，对 coding agent 和 harness 的影响尚无证据。

**「可关注」** 可关注：用教师与学生的 token 级 KL 散度当缺口探测器，替代人工设计的难度阶梯；先读完被截断的全文，再判断是否值得引入合成数据流程。

**标签**: `#eval`, `#orchestration`, `#synthetic-data`, `#rl-training`, `#distillation`

---

<a id="item-agent-engineer-6"></a>
### [Ash 在 Jetson 上驱动机器臂](https://huggingface.co/blog/MultiverseComputingCAI/ash-on-a-real-robot-arm) ⭐️ 5.8/10

Ash-Droid 经微调后驱动低成本开源 SO-101 机械臂，完成把笔放进杯子和把零食递给伸手的人两项任务。训练数据来自自建 MuJoCo 仿真：脚本专家生成动作及抓取失败后的重试片段，再用 NVIDIA Cosmos 重渲染；团队称未在真机上采集演示，也没有遥操作。模型在机械臂旁的 Jetson Orin Nano Super（8 GB）上运行，只接收前置摄像头、腕部摄像头和文本指令，不连云端。团队此前报告其参数量为 1.51B，比 3.62B 的 π0.5 少 58%，TensorRT 下每次决策 230 ms、整板约 21 W；真机成功率尚未测量，SO-101 微调检查点也未发布。

rss · Hugging Face Blog · 12月15日 15:47

**「为什么重要」** 它展示了一条绕开真机演示的数据路径：仿真、脚本专家和视频重渲染被用来覆盖新机械臂、新任务的训练。当前证据只有一台机械臂、一张桌子和两项任务；团队下一步才测量真机成功率。

**「可关注」** 可关注：仿真管线加入失败恢复片段和 Cosmos 重渲染，可能减少新机械臂与新任务的真机数据采集；SO-101 检查点尚未发布，成功率也待测量。

**标签**: `#robotics`, `#sim-to-real`, `#edge-inference`, `#vision-language-action`

---

<a id="item-agent-engineer-7"></a>
### [CoGrow：规划器与控制器共演化](https://huggingface.co/papers/2612.18192) ⭐️ 5.5/10

Hugging Face Daily Papers 于 2026 年 12 月 15 日收录论文 CoGrow，提出让高层规划器与低层控制器在闭环任务执行中协同演化的自演化框架。规划器被表述为可执行 harness，用大模型组织技能；控制器作为动作策略执行技能，原文在此处截断。材料只有截断摘要，没有基准结果、实现细节、代码或复现证据，页面显示 23 次赞同。它面向做 harness 与长程任务编排的读者，目前不足以证明效果。

rss · Hugging Face Daily Papers · 12月15日 00:00

**「为什么重要」** 如果规划器充当可执行 harness，技能粒度与控制器能力的匹配就成了编排问题，这是材料明确点出的张力。尚无实验数据表明该框架优于现有方法。

**「可关注」** 可关注：规划器被设计成可执行 harness，技能粒度与控制器能力不匹配会同时抬高学习难度和规划难度；当前材料未给出验证，先当作设计思路看。

**标签**: `#harness`, `#orchestration`, `#coding-agent`, `#long-horizon`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Skydive：ChatGPT 操控 Mac](https://openai.com/index/meet-skydive) ⭐️ 8.3/10

OpenAI 发布 Skydive，让 Mac 版 ChatGPT 通过桌面实时视频流和音频流看到并操作电脑。用户可打字或语音下指令，随时打断、补充要求，按 Command + D 切换输入方式。该文称操作速度提升 17 倍，未展开测试条件。

rss · OpenAI Blog · 12月14日 18:00

**「为什么重要」** 此前 Computer Use 靠逐步截图判断状态，Skydive 改为持续传输桌面视频与音频，动作未完成时模型也能看到屏幕变化。对做 computer-use agent 的团队，这套可中断、可改口令的实时交互提供了可对照的设计。

**「可关注」** Skydive 用桌面实时视频流和音频流替代逐步截图，并允许工作中随时打断、改口令；Command + D 负责语音与文字切换。

**标签**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-2"></a>
### [GitHub 估算 Copilot Fusion 省电 41%](https://blog.github.com/ai-and-ml/github-copilot/how-github-copilot-fusion-can-save-energy-on-coding-agent-tasks/) ⭐️ 7.3/10

GitHub 与 Microsoft 的 AI for Good Lab 联合发布分析：在 Terminal-Bench 4.1 的 66 道任务上各跑 5 次、共 330 次尝试，Copilot Fusion Max 每次尝试估计耗电 471 Wh，比当时的第二名 Claude Code + Opus 5.5 Max 的 800 Wh 低约 41%，成本 $6.02 对 $14.30（低 58%）。成功率 235/330（71.2%）对 217/330（65.8%）。这些能耗数字是按 token 用量建模估算，不是遥测实测；第二名的 800 Wh 由性能相当的开源模型匹配而来，官方给出的省电区间为 36%–46%。

rss · GitHub Blog · 12月15日 16:00

**「为什么重要」** 选 coding agent 的评分表上，除成功率和账单外多了能耗一栏，而且要把编排过程中所有被调用模型的开销都算进去。

**「可关注」** 可关注：Fusion 每次尝试比第二名少用 56% 的 token，输出 token 只少 3%，差额主要在输入侧。复现这类对比时，需要核对 token 到 Wh 的换算系数，以及第二名 800 Wh 的模型匹配方式。

**标签**: `#industry`, `#product`, `#eval`

---

<a id="item-ai-daily-3"></a>
### [OpenAI 称 2026 年企业 AI 用量翻倍](https://openai.com/index/enterprise-ai-in-2027) ⭐️ 6.3/10

OpenAI 博客称，2026 年企业 AI 使用量翻倍以上，agent 正跨行业扩散。文章还介绍前沿企业如何用 AI，并给出面向 2027 年 agentic enterprise 的准备建议。原文只有一段概述：既未给出统计口径，也未说明样本或具体数值；后半部分属于 2027 年趋势展望，不是可核对的新发布。

rss · OpenAI Blog · 12月15日 06:00

**「为什么重要」** 这是 OpenAI 官方口径对企业侧用量的表态，但缺少可核对的统计细节，只能当作方向性信号。

**「可关注」** 可关注：文中提到 agent 跨行业扩散，以及 2027 年 agentic enterprise 的概念；但原文没有给出落地细节或可验证数据，因此不宜把它当作基准引用。

**标签**: `#industry`, `#lab`, `#product`

---

<a id="item-ai-daily-4"></a>
### [OpenAI 博客：保险能为 AI 失控风险定价吗](https://openai.com/index/is-insurance-the-answer) ⭐️ 6.3/10

12 月 14 日，OpenAI 博客刊出 Dean Ball 的客座文章，讨论保险公司能否借助独立评估，为研究实验室内前沿 AI 智能体失控的风险定价。文章属于观点性论述，给出的是政策思路，不是产品发布或具体公告。文中未提到任何保险公司名称、评估标准、时间表或数量化数据。

rss · OpenAI Blog · 12月14日 18:00

**「为什么重要」** 这条思路把外部评估与保险定价引入实验室风险治理，绕开监管立法这一路径。目前它只停留在机制设想层面，还没有可核对的实施细节。

**「可关注」** 可关注：若保险定价真以独立评估为依据，承保方会成为第三方评测的付费需求方；但材料中没有出现任何承保方、评估机构或标准的实例。

**标签**: `#policy`, `#lab`, `#industry`

---
{% endraw %}
