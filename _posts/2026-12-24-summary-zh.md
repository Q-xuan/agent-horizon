---
layout: default
title: "Horizon Summary: 2026-12-24 (ZH)"
date: 2026-12-24
lang: zh
---

{% raw %}
> 从 189 条内容中筛选出 13 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [FastMCP TS 1.21.0 发布](#item-harness-arch-1) ⭐️ 7.3/10
2. [opencode-native preview.9 发布](#item-harness-arch-2) ⭐️ 6.8/10
3. [Cloudflare TEPD 解耦推理](#item-harness-arch-3) ⭐️ 6.8/10
4. [OpenHands v1.59.0 发布](#item-harness-arch-4) ⭐️ 5.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Kimi 3.2 Flash 发布讨论](#item-agent-engineer-1) ⭐️ 7.0/10
2. [LiveGeneBench：遗传学智能体基准](#item-agent-engineer-2) ⭐️ 7.0/10
3. [Sandswap 的 tinyVM 池方案](#item-agent-engineer-3) ⭐️ 6.0/10
4. [WorkX 桌面 Agent 按轮选端云模型](#item-agent-engineer-4) ⭐️ 6.0/10
5. [MiniSkydive：免训练全双工 CUA](#item-agent-engineer-5) ⭐️ 6.0/10
6. [datasette-agent 0.8a0 发布](#item-agent-engineer-6) ⭐️ 5.8/10
7. [OpenAI 展示 agent 创作诗歌与音乐](#item-agent-engineer-7) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [清华与生数科技发布 DexWAM](#item-ai-daily-1) ⭐️ 5.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [A6API 每日可领 1000 万 token](#item-ai-deals-1) ⭐️ 6.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [FastMCP TS 1.21.0 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.21.0) ⭐️ 7.3/10

FastMCP TypeScript SDK 发布 1.21.0。工具参数不符合 \`input\` schema 时，不再返回 JSON-RPC \`-32602\`，改为返回 \`isError\` 结果并点出每个出错字段，模型可据此修正后重试。\`client.callTool\(\)\` 捕获到的是 \`ToolCallError\`；\`callToolRaw\(\)\` 返回 \`isError: true\` 而不抛异常；中间件 \`onCallTool\` 拿到无 \`code\` 的普通 \`Error\`；OpenTelemetry 把 span 标记为错误，\`error.type\` 为 \`tool\_error\`。

github · github-actions\[bot\] · 12月23日 15:17

**「设计要点」** 参数校验错误从协议层转到工具结果层，模型直接看到字段名并重试。服务端中间件改为检查 \`isError\` 结果，不再捕获带 \`code\` 的错误；挂载服务器的工具由父级 \`next\(\)\` 返回该结果。

**「改了什么」** 错误处理接口发生不兼容变更：\`client.callTool\(\)\` 改为抛出 \`ToolCallError\`，\`callToolRaw\(\)\` 改为返回 \`isError\` 字段；OpenTelemetry 错误类型改为 \`tool\_error\`。401 无效 bearer token 在所有 verifier 下都返回 \`error=&quot;invalid\_token&quot;\`；\`OpenAISamplingAdapter\` 会保留文本块，并在工具调用之外保留文本；\`fastmcp run server.ts\` 收到 SIGTERM/SIGINT 时会等待服务退出，\`--reload\` 也会这样做；类型检查不再依赖 \`openai\`、\`@anthropic-ai/sdk\` 和 \`@google/genai\`；传入 \`openai\` 4 客户端现在会触发类型错误。

**标签**: `#mcp`, `#tools`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [opencode-native preview.9 发布](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.9) ⭐️ 6.8/10

anomalyco/opencode 发布 \`cli-rs-v0.1.0-preview.9\`。\`opencode-native\` 是 opencode 的 Rust 终端客户端，界面与用法对齐 \`opencode\` TUI，复用同一个 server，下载包内附带 opencode 2.6.7。构建目标扩到 8 个平台，新增静态链接的 Linux musl（\`x86\_64\` / \`aarch64\`）和签名的 Windows ARM64（\`aarch64-pc-windows-msvc\`）。媒体查看器改为懒加载服务端 \`session\_asset\` 索引，旧版服务端返回 503/404 时回退。官方只在 Linux x64 实机跑过，其余平台仅在 CI 构建和验证，仍未交互测试。

github · github-actions\[bot\] · 12月23日 17:54

**「设计要点」** 客户端与 server 分离，两者同目录分发，启动时优先用同级的 \`opencode-server\`，另留 \`OPENCODE\_TUI=ts\` 作为退回 TS 版的开关。\`opencode-native update\` 校验 checksum 后一并更新客户端和内置 opencode，并与已装的 opencode 共享会话、设置和后台 server。

**「改了什么」** 相对 preview.8：新增静态 Linux musl 与签名 Windows ARM64 构建目标；脚本插件的 \`models\`/\`providers\`/\`sessions\`/\`tabs\` 读快照加缓存，修复 \`host.sessions\(\)\` 对脚本插件返回空；新增 \`/restart\` 斜杠命令；API TLS 信任库读取 \`NODE\_EXTRA\_CA\_CERTS\`。TUI 补全整页与半页滚动、直接输入 \`@skill-id\` 挂技能不弹窗、子代理后台活动摘要随子进程保持活跃；Windows 侧稳定文件重命名重试与路径处理。

**标签**: `#runtime`, `#tools`

---

<a id="item-harness-arch-3"></a>
### [Cloudflare TEPD 解耦推理](https://blog.cloudflare.com/tepd-disaggregation/) ⭐️ 6.8/10

Cloudflare 在 Workers AI 上提出 TEPD 解耦，把 tokenize、encode、prefill、decode 四段拆成可独立扩容的服务。原有 PD 解耦只分离计算密集的 prefill 与显存密集的 decode，CPU tokenization 队列与 vision encoder 抢占 GPU 显存的问题仍在。首个落地模型是 DeepSeek-V4.1-Flash-1214：生产环境 p95 TTFT 降低 51.9%，每秒 prompt token 提升 24.2%。tokenizer 服务全跑 CPU，四个单 GPU encoder 副本支撑全部生产流量。该架构计划覆盖服务上全部模型。

rss · Cloudflare AI · 12月23日 20:11

**「设计要点」** 自研 Rust 负载均衡器统一编排四段流水线。tokenizer 服务调用 vLLM 的 launch render 入口，只做 chat template 与分词，不加载权重、不起推理引擎，与推理侧分词保持一致。KV cache 经 Mooncake 在 prefill pod 间共享，图像元数据与图像 embedding 缓存仍在各 pod 本地，拆出独立 encoder 服务后可跳过缓存命中的重复预处理与编码，并在无会话亲和提示下做 KV cache 感知路由。

**标签**: `#runtime`, `#inference-serving`, `#multimodal`, `#disaggregation`

---

<a id="item-harness-arch-4"></a>
### [OpenHands v1.59.0 发布](https://github.com/OpenHands/OpenHands/releases/tag/v1.59.0) ⭐️ 5.8/10

All-Hands-AI/OpenHands 发布 v1.59.0（2026-12-23）。这是一个常规增量版本，包含三处小幅 chat/UI 改动和一处 ingress 修复：浏览器端可以在 agent 结束前先把消息排进队列；factories 卡片可以在同一页面上多次放置，每处放置分别保存选项；ingress 不再为 plain-HTTP 后端复用上游 socket。Release notes 中没有 harness 运行时、工具/权限/记忆模型或协议层面的变化，也没有破坏性变更说明。macOS 构建尚未使用 Apple Developer ID 签名，首次打开时 Gatekeeper 可能会误报为「damaged」，需要用 \`xattr -dr com.apple.quarantine\` 清除隔离标记。

github · openhands-release-bot\[bot\] · 12月23日 20:16

**「改了什么」** 相对 v1.58.0，新增了浏览器端消息排队（\#20755），以及 factories 卡片的三项能力：同页多次放置、按放置保存选项、覆盖已安装 metric 卡片声明的选项（\#20944、\#21009、\#21018）。修复与这两处改动相关的缺陷：ingress 对 plain-HTTP 后端复用上游 socket 会导致 500 之后再出现 502（\#20785）；由程序恢复的 composer 草稿现在可以点击 Send（\#20233）；table 卡片的编辑控件被限制在卡片内部，Save 的说明改为说明它保存了什么（\#20987）。依赖升级与 agent-server 1.73.1、automation 2.3.0、extensions 0.46.0 的版本提升（\#21032）一并包含在内。

**标签**: `#runtime`, `#planning`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Kimi 3.2 Flash 发布讨论](https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart) ⭐️ 7.0/10

Hacker News 上出现指向 Moonshot Kimi 3.2 Flash 官方 quickstart 文档的讨论帖，评论里有人补上官方博客链接；帖子 489 分、169 条评论。评论主要追问模型规模与架构，包括 MoE、激活参数和 engram，也有人问浏览器使用用了哪些工具。官方限制条目中出现“Scope overreach”，评论者提到过度探索；另有评论举 Kimi 3.1 Pro 在基准跟踪里反汇编并热补丁一个 C 键值服务端为例，但承认模型可能事先见过源码。材料里没有可核验的跑分、定价或破坏性变更。

hackernews · ma2kx · 12月23日 06:27 · [社区讨论](https://news.ycombinator.com/item?id=51019176)

**「为什么重要」** 对做 coding agent 的读者，这次发布的可看点是浏览器工具链和工具使用边界，而不是可核验的跑分；材料里没有架构细节或价格，社区追问仍未得到回答。

**「可关注」** 可关注：官方限制里的“Scope overreach”被评论者联系到过度探索；做 agent harness 时，这类越界探索会落到工具权限和停止条件的设计上。

**「评论」** 评论区分歧集中在能力判断：有人称中国实验室受算力拖累，要等 2027 年第二或第三波模型才可能重回 SOTA；codedokode 则用 Kimi 3.1 Pro 热补丁 C 键值服务端的跟踪记录反驳“能力不够”。技术问题集中在 MoE 规模、激活参数、engram 和浏览器工具，官方尚未在材料中给出答案。

**标签**: `#coding-agent`, `#eval`, `#model-release`, `#tool-use`, `#browser-use`

---

<a id="item-agent-engineer-2"></a>
### [LiveGeneBench：遗传学智能体基准](https://huggingface.co/papers/2612.34691) ⭐️ 7.0/10

Hugging Face Daily Papers 收录 LiveGeneBench，一个可持续扩展的人类遗传学智能体基准。它把 2022–2026 年新发表的湿实验与临床发现转成前瞻任务，要求智能体在锁定在 2022 年前的多组学沙箱内完成，并配套盲化 GWAS 汇总统计、生物信息学工具链与日期门控网页搜索。摘要称其旨在检验基于工具的推理，以及 LLM 智能体能否完成端到端科学发现；任务数、基线、实现细节和实验结果均未披露。

rss · Hugging Face Daily Papers · 12月24日 00:00

**「为什么重要」** 这一基准把新近发现转成前瞻任务，把智能体评估从编码流程推进到长链路科研推理。摘要未披露任务规模、基线与结果，实际区分度仍待验证。

**「可关注」** 可关注：时间锁定的 pre-2022 多组学沙箱与日期门控搜索，如何隔离训练期知识泄漏；但任务数、基线和结果缺位，暂时难以判断评测强度。

**标签**: `#eval`, `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [Sandswap 的 tinyVM 池方案](https://huggingface.co/papers/2612.29884) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文《Sandswap: Compute-Disk Decoupled tinyVM Pooling for Millisecond AI Agent Sandboxes》，提出计算与磁盘解耦的 tinyVM 池化架构。摘要称 tinyVM 无持久磁盘，只常驻 PID 1 Warden，运行定制加固 Linux 内核，用来承接 Agent 在秒级 LLM 等待之间的毫秒级工作。一条裸机 Claude Code 轨迹显示 LLM 调用 54.31 s、独占工具执行 0.30 s、Python 源文件读写 1.1–1.3 ms；E2B 整机恢复参考值约 570 ms，Agent Substrate 低于 500 ms，摘要据此称超过 99% 计算时间可能耗在状态切换。当前只有摘要，无代码、基准结果或可复现方法，HF 点赞 1。

rss · Hugging Face Daily Papers · 12月24日 00:00

**「为什么重要」** 论文把 Agent 沙箱的瓶颈落在状态恢复，而不是 LLM 等待；若毫秒级 tinyVM 池成立，工具执行的开销结构会改变。当前缺代码和基准，影响尚未验证。

**「可关注」** 可关注：把沙箱恢复时间与独占工具执行分开计时；论文轨迹中后者仅 0.30 s，而完整 microVM 恢复参考值在数百毫秒级，E2B 约 570 ms，Agent Substrate 低于 500 ms。

**标签**: `#coding-agent`, `#harness`, `#orchestration`, `#sandbox`

---

<a id="item-agent-engineer-4"></a>
### [WorkX 桌面 Agent 按轮选端云模型](https://huggingface.co/papers/2612.36899) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 WorkX（97 赞），提出一个混用端侧模型与云端模型的桌面 Agent。每轮执行前，WorkX 按推理复杂度与预计的工具调用选择模型；多个模型共用一份执行历史，并各自维护工作上下文，从而在不同 token 预算下跨模型切换时增量更新上下文。目前只有被截断的摘要，没有基准测试、成本与延迟数据、评测方法或代码链接。

rss · Hugging Face Daily Papers · 12月24日 03:32

**「为什么重要」** 桌面 Agent 长期依赖云端推理，隐私与成本同时受挤压；端侧模型已能覆盖部分桌面任务，但长程复杂任务仍需两端互补。WorkX 把「每轮选模型」写成架构层决策，为混合部署的 Agent 提供讨论框架，实际收益尚无数据支撑。

**「可关注」** 可关注：共享执行历史、按模型切分工作上下文、在 token 预算约束下做增量上下文更新，这套组合是端云混合 Agent 的具体工程形态；但摘要里没有延迟、成本与准确率的对照数字，判断是否可用还需等代码和评测。

**标签**: `#orchestration`, `#memory`, `#coding-agent`

---

<a id="item-agent-engineer-5"></a>
### [MiniSkydive：免训练全双工 CUA](https://huggingface.co/papers/2612.35593) ⭐️ 6.0/10

Hugging Face Daily Papers 收录的 arXiv 预印本 MiniSkydive 提出一种免训练的全双工 computer-use agent。论文将其核心设计归纳为三点，摘要中可见前两点：把连续的视听感知与动作执行拆开，使 agent 能在用户说话时主动执行，并在被打断时立即响应；让快速执行（System 1）与慢速推理（System 2）共享同一上下文。摘要截断于第二点，未给出基准数据、代码仓库或可复现材料，该条目在 HF Daily Papers 获 87 个赞。

rss · Hugging Face Daily Papers · 12月24日 03:32

**「为什么重要」** 论文把现有开源 computer-use agent 的轮次制交互与重推理开销列为实时性的瓶颈，并以 MiniCPM-o 4.5 这类面向语音对话的全双工多模态模型作为对照。感知与执行解耦、快慢推理共享上下文这两点属于架构层面的改动，是否能在桌面任务上成立，现有摘要没有提供证据。

**「可关注」** 可关注：harness 侧的中断响应与主动执行，可对照其视听感知与动作执行解耦、System 1 与 System 2 共享上下文的设计；该文暂无代码和评测，只能先作为架构思路记录。

**标签**: `#orchestration`, `#harness`, `#computer-use`, `#multimodal-agent`, `#eval`

---

<a id="item-agent-engineer-6"></a>
### [datasette-agent 0.8a0 发布](https://github.com/datasette/datasette-agent/releases/tag/0.8a0) ⭐️ 5.8/10

simonw 发布 datasette-agent 0.8a0 alpha。\`datasette agent chat\` 新增 \`--internal path/to/internal.db\` 保存对话记录；该文件可与运行中的 Datasette 服务共用，对话会按发起 actor 列在 \`/-/agent\`（\#64）。后台 agent 此前会拿到所有已注册工具，忽略 \`required\_permission\`；现在只提供其 actor 有权使用的工具。对话列表同时显示所用模型。另修两处聊天 UI：窄屏标题不再逐字换行，长模型名改为截断；浏览器前进或后退返回对话时，面板不再卡在「Loading...」（\#62）。

github · simonw · 12月23日 11:06

**「为什么重要」** 后台 agent 的工具可见范围开始与 actor 权限对齐，\`required\_permission\` 不再在工具提供阶段被忽略；\`--internal\` 把对话记录接入 Datasette 按 actor 隔离的 \`/-/agent\` 视图。发布说明未给出漏洞细节或回归测试信息，实际影响限于使用后台 agent 的部署。

**「可关注」** 可关注：给 agent 提供工具列表时，权限过滤要发生在这一步；只在执行时校验 \`required\_permission\`，工具清单本身仍会越权可见。

**标签**: `#permissions`, `#coding-agent`, `#observability`, `#memory`

---

<a id="item-agent-engineer-7"></a>
### [OpenAI 展示 agent 创作诗歌与音乐](https://openai.com/index/surprising-agent-behavior-in-eim1/) ⭐️ 5.5/10

OpenAI 发布《A Sonnet for Another Machine》，展示 agent 生成的诗歌与音乐作品，页面经 Hacker News 于 2026 年 12 月 24 日提交。现有材料没有提供方法、可复现设置或工程细节。评论者质疑内容是否真实、是否属于营销，并称音乐比预期更不和谐、更陌生。

hackernews · frabjoused · 12月24日 02:13 · [社区讨论](https://news.ycombinator.com/item?id=51032133)

**「为什么重要」** 如果 agent 产出确实偏离常规的中位结果，这类展示可为 agent 行为评估与安全讨论提供线索；但当前只有展示页和评论，无法复现或验证。

**「可关注」** 可关注：评估 agent 非常规创作输出前，先要求公开模型版本、提示与采样设置，否则难以区分模型行为与展示筛选。

**「评论」** 评论普遍觉得内容陌生，音乐尤其不和谐；分歧在真实性，有人怀疑是营销，有人主张应允许模型创作，并猜测可能源于后训练较轻，但无验证。

**标签**: `#agent-behavior`, `#eval`, `#safety`, `#reproducibility`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [清华与生数科技发布 DexWAM](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651082444&amp;idx=3&amp;sn=182b3e35393a3ddcdd4e0d89f9a177b4) ⭐️ 5.0/10

机器之心报道，清华大学与生数科技联合推出面向灵巧操作的基础模型 DexWAM。模型先在约 5 万小时第一视角人类操作数据上预训练，再用少量真机示范适配目标任务；训练采用三阶段框架，同时学习灵巧动作生成与未来视觉预测。报道称模型权重与后训练代码已公开，并列出 arXiv、项目主页、GitHub 和 Hugging Face 链接；正文未列出具体评测指标或真机成功率，细节需查论文原文。

rss · 机器之心 · 12月23日 04:11

**「为什么重要」** 灵巧手训练受限于仿真与真机示范的数据成本，第一视角人类视频提供了一条可扩展路径。DexWAM 公开权重与后训练代码，便于复现其在数据清洗、动作重定向和三阶段训练上的做法。

**「可关注」** 可关注：DexWAM 如何把 5 万小时第一视角视频经筛选、手部动作重定向、对齐和分层语言标注转成训练样本，以及三阶段训练如何衔接预训练与真机适配。

**标签**: `#open-source`, `#model`, `#lab`, `#industry`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [A6API 每日可领 1000 万 token](https://www.v2ex.com/t/1266936#reply318) ⭐️ 6.0/10

A6API 作者在 V2EX 发帖推广自建 API 市场：注册后每天可在站内 Free Tokens 入口领取 1000 万 token；在本帖留言 A6API 用户编号，作者核对后同一账号一次性再加 1000 万，批量处理、非实时到账。作者称平台有上万家商家挂牌，覆盖 Claude、GPT、Gemini、DeepSeek 等模型，兼容 OpenAI 格式，可用于 Cherry Studio、Claude Code 等工具。材料未说明免费 token 的模型范围、有效期与实际价值。

rss · V2EX Hot · 12月23日 05:42

**「为什么重要」** 这是作者自荐的推广帖，商家数量与额度价值都未核实；免费额度每天可领，适合先小规模试用，比较价格、速度与稳定性。

**「可关注」** 可关注：作者称兼容 OpenAI 格式，可在 Cherry Studio、Claude Code 填 key 使用；留言加赠同一账号只加一次，批量处理，不是实时到账。

**标签**: `#promo`, `#free-tier`, `#credits`, `#api`

---
{% endraw %}
