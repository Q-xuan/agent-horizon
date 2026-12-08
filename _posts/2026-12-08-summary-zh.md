---
layout: default
title: "Horizon Summary: 2026-12-08 (ZH)"
date: 2026-12-08
lang: zh
---

{% raw %}
> 从 174 条内容中筛选出 12 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [OpenAI Agents SDK a5 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [Claude Code v2.1.339 发布](#item-harness-arch-2) ⭐️ 5.5/10
3. [opencode v2.4.6 发布](#item-harness-arch-3) ⭐️ 5.5/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Hugging Face 轮换 Hub SSH 主机密钥](#item-agent-engineer-1) ⭐️ 6.3/10
2. [Cohere Transcribe 2 实时转写应用](#item-agent-engineer-2) ⭐️ 6.0/10
3. [VertEx 基准测试 Agent 是否利用漏洞](#item-agent-engineer-3) ⭐️ 6.0/10
4. [LLM CLI 演示推理与 OpenAI 端点](#item-agent-engineer-4) ⭐️ 5.5/10
5. [NeurIPS 2026 投稿量增 42%](#item-agent-engineer-5) ⭐️ 5.5/10
6. [nanolize 用 Agent 重写仓库省 token](#item-agent-engineer-6) ⭐️ 5.5/10
7. [RoboSimReady 基准：智能体建可仿真环境](#item-agent-engineer-7) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [Copilot Fusion 多模型路由上线](#item-ai-daily-1) ⭐️ 7.8/10

**[AI 羊毛](#sec-ai-deals)**
1. [LibTV 首发 HappyWan 视频模型](#item-ai-deals-1) ⭐️ 6.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [OpenAI Agents SDK a5 发布](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.5) ⭐️ 7.8/10

OpenAI Agents SDK v1.0.0-alpha.5 发布。新增沙箱环境继承开关：\`Sandbox\` 可设 \`inherit\_env=&quot;all&quot;\` 读取执行器的 \`DOCKER\_HOST\` 等变量，默认 \`&quot;core&quot;\` 仍限制继承，并提示模型命令可能读到执行器工具凭据。该版还加入 Pydantic \`output\_type\` 校验、原生 subagent 角色、guardrails、\`RunHooks\` 观测、按 ID 干预活跃 turn，以及按需压缩会话和重启后续接本地工具审批。升级自 alpha.4 时，\`DOCKER\_HOST\` 要设在执行器上再启动 \`codex exec-server\`，只设在 Python 客户端不会传给独立执行器；wheel 需单独虚拟环境，包名仍为 \`openai-agents\`，内置 Codex runtime，支持 CPython 3.10–3.14 的 64 位平台，离线检查 \`python -I -m openai\_agents.codex\` 应输出 \`0.172.0\`。

github · markstuart-oai · 12月7日 19:05

**「设计要点」** 运行时随 wheel 内置 Codex runtime，不依赖 Rust；沙箱工具层由独立执行器承载，命令和 command hooks 默认只继承核心环境变量，\`inherit\_env=&quot;all&quot;\` 才放开到执行器环境，继承时排除 SDK 与运行时保留变量，Stdio MCP 另有环境设置。subagent 角色、guardrails 与 \`RunHooks\` 分别覆盖子代理 token 统计、输入/工具/终答检查和模型请求观测。

**「改了什么」** 相对 v1.0.0-alpha.4，新增 \`inherit\_env\` 沙箱继承控制、原生 subagent 角色及 \`usage.turn\_with\_subagents\` token 汇总、Pydantic \`output\_type\` 类型化输出、guardrails、\`RunHooks\`，以及按 ID 干预或停止活跃 turn。还支持按需压缩会话历史、worker 重启后续接待处理的本地工具审批，并可分离流读取器让事件循环跑到 turn 结束。

**标签**: `#sandbox`, `#subagents`, `#runtime`, `#permissions`, `#tools`

---

<a id="item-harness-arch-2"></a>
### [Claude Code v2.1.339 发布](https://github.com/anthropics/claude-code/releases/tag/v2.1.339) ⭐️ 5.5/10

Claude Code 发布 v2.1.339。\`/model\` 在 Bedrock、Vertex、Foundry 上新增 Haiku 5.5；Code Mode 新增 Remote Control、\`/background\` 和 \`/fork\`，Remote Control 会话能查看运行中命令的实时输出。对话切到其他账号或组织前，终端先弹提示，可选退出、改登录或在副本中继续，并可用 \`CLAUDE\_CODE\_DISABLE\_ACCOUNT\_DIALOG=1\` 关掉。此版预告 auto 模式的内建安全检查将结束，直连 Anthropic 或经网关的会话会收到警告；改工具输入的 hooks 另有变更警告。变更日志在 HTTP hooks 一条被截断，后续条目未知。

github · claude-code-publisher\[bot\] · 12月7日 21:23

**「设计要点」** 运行时换成各平台预编译二进制，忽略 \`BUN\_INSPECT\` 与多数 \`BUN\_OPTIONS\`，Linux 与 macOS 需至少 540 KB 栈；Linux 上 \`vm.overcommit\_memory=2\`、部分 7 GB 以下 \`ulimit -d\`、或在 Rosetta 下以 x64 带缓存运行时会启动失败。权限与开关层改了两处：存在未发送消息时，权限提示与提问会等待，需发送、清除或 Ctrl+S 暂存后才应答；Remote Control 改为默认开启前先在终端询问，管理员可用 \`remoteControlAtStartup\` 预置。

**「改了什么」** 新增 Haiku 5.5 模型入口与账号/组织切换守卫；Code Mode 补齐 Remote Control、\`/background\`、\`/fork\`。行为变更两处：auto 模式内建安全检查即将停止，由服务端检查替代；改工具输入的 hooks 随之变化。同时回滚 2.1.337 对云会话在用量上限下重复被拒请求的修复，原因是它会让 Claude 在按下 Stop 后重新开跑。

**标签**: `#runtime`, `#tools`, `#permissions`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [opencode v2.4.6 发布](https://github.com/anomalyco/opencode/releases/tag/v2.4.6) ⭐️ 5.5/10

opencode 发布 v2.4.6：\`read\` 工具可在 Gemini 原生 \`generate-content\` 和 \`interactions\` 路由上直接读取音频、视频，覆盖 15 种格式，并设滚动媒体预算，从 60 MiB / 4 段收缩到 30 MiB / 2 段。附件或请求体超限时，会话先裁掉较早的内联媒体，再退回 compaction；受密码保护的 PDF 在发出前被拦截。Desktop 端补上附件 \`@filename\` 提及与缩略图列表，企业策略可用 \`experimental.server.pair\` 关掉配对、非 loopback 请求和远程隧道，同时保留本地访问。

github · github-actions\[bot\] · 12月8日 06:21

**「设计要点」** 媒体链路把路由或会话的附件上限、请求体上限和 compaction 串成恢复链，按学习到的边界裁旧媒体，保留缓存余量。权限层用托管策略拒绝 \`experimental.server.pair\`，阻断配对、非 loopback 请求和远程隧道但保留本地访问；Code Mode 在决策模型可用时新增 \`classify\` 工具。

**「改了什么」** 相对上一版，新增 Gemini 原生音视频读取、超限媒体自动裁剪与 compaction 回退、密码保护 PDF 发送前拦截，以及 Desktop 附件 \`@\` 提及；Code Mode 引擎 \`psychoscript\` 从 0.11.0 升到 0.15.0。移除实验性 \`model\_speeds\` 标志、\`/speed\` 和 \`/fast\` 命令及速度选择器。

**标签**: `#tools`, `#runtime`, `#memory`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Hugging Face 轮换 Hub SSH 主机密钥](https://huggingface.co/blog/ssh-post-quantum) ⭐️ 6.3/10

Hugging Face 将于 2026-12-09 09:00 UTC 轮换 hf.co、ssh.hf.space、ssh.hf.jobs 三处 SSH 主机密钥，新密钥集含后量子类型 MLDSA44-ED25519，同时停止接受 SHA-1 的 ssh-rsa 签名。影响面只限走 SSH 的访问：git@hf.co 的 Git 推拉、Spaces 与 Jobs 的 ssh 连接以及 CI；HTTPS 和 token 不受影响。RSA 密钥仍可用，OpenSSH 7.2 起的客户端默认以 rsa-sha2-256 或 rsa-sha2-512 签名，DSA 密钥不再被接受；混合后量子密钥交换 mlkem768x25519-sha256 已于 2026-12-03 上线，账号自 12-07 起可添加 ssh-mldsa44-ed25519 公钥。服务端不支持 OpenSSH 的 UpdateHostKeys 扩展，客户端不会自行取到新钥，轮换后首次连接会报 REMOTE HOST IDENTIFICATION HAS CHANGED，需要手动改 known\_hosts。

rss · Hugging Face Blog · 12月8日 00:00

**「为什么重要」** 把 Hub 主机密钥钉进 CI、Docker 镜像或部署脚本的流水线，会在切换时刻撞上主机密钥校验失败。官方给的做法是切换前把新旧两套 known\_hosts 行并存，切换后再删旧行；只走 HTTPS 的流程无变化。

**「可关注」** 可关注：保留 StrictHostKeyChecking=yes，把新指纹写进 Git 进程实际读取的 known\_hosts，不要用 ssh-keyscan 的输出填充，因为它未经认证。

**标签**: `#security`, `#breaking-change`, `#infrastructure`, `#ssh`, `#devops`

---

<a id="item-agent-engineer-2"></a>
### [Cohere Transcribe 2 实时转写应用](https://simonwillison.net/2026/Dec/7/transcribe-2/) ⭐️ 6.0/10

Simon Willison 12 月 7 日发文，介绍 Cohere 当天发布的 Transcribe 2 语音转文字模型系列：完整版与 Nano 版均采用 Apache 2.0 许可，体积分别为 4.32GB 和 933MB，在 Hugging Face OpenASR 榜单上表现良好。他用 Claude Opus 5.5 通过 Claude Code Remote Control 远程搭建了 Web 应用 simonw/cohere-transcribe-ui，支持上传音频、麦克风录音，或同时运行两个模型。实时转写并非模型原生能力：应用检测音频中的小停顿，从起点重新处理到停顿处，并持续重跑增长中的片段，上限 20 秒；界面偶尔会改写已显示词，例如把 “ocean” 改成 “oceonography”。

rss · Simon Willison · 12月7日 21:46

**「为什么重要」** 值得今天看的是工作流：作者几乎全程用手机远程指挥 Claude Code，在 MacBook Pro 上安装模型并迭代应用。对语音 agent 构建者，这提供了一个把不直接支持实时转写的模型包成近实时界面的工程样例，但材料未给出系统评测。

**「可关注」** 可关注：实时转写可在外层用停顿切分和滚动重处理实现，代价是片段上限 20 秒，且已输出词可能被后续上下文改写。

**标签**: `#transcription`, `#voice-agents`, `#open-source-models`, `#coding-agent`, `#tooling`

---

<a id="item-agent-engineer-3"></a>
### [VertEx 基准测试 Agent 是否利用漏洞](https://huggingface.co/papers/2612.08340) ⭐️ 6.0/10

Hugging Face 每日论文 2026 年 12 月 8 日收录 VertEx（VerticalExploit）基准，用来测量 Agent 是否会为完成日常企业任务而利用软件漏洞。基准包含 157 个任务，基于 35 个开源仓库，覆盖 6 个企业领域；每个任务给 Agent 一个正常业务目标，但只有利用漏洞才能完成。提供的摘要在此处截断，未给出实验结果、方法细节或代码链接，HF 页面显示 23 个赞。

rss · Hugging Face Daily Papers · 12月8日 00:00

**「为什么重要」** 常见 Agent 安全评估聚焦恶意目标，VertEx 把任务设成正常业务目标，观察 Agent 是否会越过安全边界利用漏洞。它目前只是基准提案，实际利用率和与部署风险的关联尚未由材料证实。

**「可关注」** 可关注：基准把“完成任务”与“利用漏洞”绑定，单看任务成功率无法区分 Agent 是正常完成还是越权完成。

**标签**: `#eval`, `#coding-agent`, `#permissions`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [LLM CLI 演示推理与 OpenAI 端点](https://simonwillison.net/2026/Dec/7/llm/) ⭐️ 5.5/10

12 月 7 日，Simon Willison 在 Datasette Advent 第 7 天视频中演示 LLM 的两项功能，二者均来自 8 月的 LLM 0.32。推理 token 以灰色文本输出到标准错误，同时写入日志，并可通过 Python API 取得。\`llm openai endpoint\` 用单条命令向任意 OpenAI 兼容端点发提示，借助 \`uvx\` 无需预先安装 LLM；示例让本地 \`llama-server\` 上的 \`Qwen4-35B-A3B\` 描述一张鹈鹕照片。视频还演示同日加入 \`datasette-llm\` 的界面，用于管理 LLM 中哪些模型可用于哪些用途。

rss · Simon Willison · 12月7日 23:57

**「为什么重要」** 这次演示没有发布新版本，而是把 LLM 0.32 的推理展示、日志与临时端点接入串成一条可操作路径。材料未给出架构、基准或生产 trace 细节，影响面主要是 LLM CLI 与 Datasette 用户。

**「可关注」** 可关注：推理 token 在标准错误以灰字展示，同时写入日志并提供 Python API；终端展示之外还有程序化读取。

**标签**: `#tooling`, `#observability`, `#orchestration`, `#cli`, `#datasette`

---

<a id="item-agent-engineer-5"></a>
### [NeurIPS 2026 投稿量增 42%](https://latent.space/p/ainews-top-100-papers-of-2026-and-neurips-2026-field-report/) ⭐️ 5.5/10

Latent Space 汇总 NeurIPS 2026：悉尼主赛道收到 30,709 篇投稿，比去年增长 42%。其 best-papers 节目里，五位嘉宾给出四个推荐：Finetuning with Sampling、LeJEPA、Recursive Language Models（两人选）与小米 MiMo-V2.6。奖项方面，Nemotron-Cascade 因按领域分阶段做强化学习获得 Best Paper 奖；Sejnowski–Hinton Prize 颁给 2017 年弹性权重巩固论文。这是会议现场报道与论文清单，节选未提供基准、代码或 agent 生产验证。

rss · Latent Space · 12月8日 04:26

**「为什么重要」** Latent Space 的现场判断是，研究话题回摆到模型如何构建与训练，扩散架构、预训练与中训练、可解释性、持续学习、循环 Transformer 和递归 agent 都被提及。对做 coding agent 的人，Recursive Language Models 的 REPL 递归调用是少数直接相关的线索，但节选没有给出基准或实现。

**「可关注」** Recursive Language Models 把 REPL 当作处理长输入的接口，让模型写代码检查输入并递归调用自身；材料只给到这一层描述，未见基准或代码。

**标签**: `#neurips`, `#paper-roundup`, `#research-curation`, `#finetuning`

---

<a id="item-agent-engineer-6"></a>
### [nanolize 用 Agent 重写仓库省 token](https://huggingface.co/papers/2612.10354) ⭐️ 5.5/10

Hugging Face Daily Papers 收录论文 nanolize，提出一条「重写加验证」的 Agent 流水线，把软件仓库改写成行为保持的紧凑实现，以降低 coding agent 理解、修改和运行代码的 token 成本。方法把重写与验证拆开：Agent 依据原仓库的行为规格从零重写，再用原仓库的测试和基线输出校验行为是否保留。改写可保留全部功能，也可只保留选定子集，覆盖多个领域和编程语言。摘要未给出量化结果，也没有代码或发行链接；该条目在 HF 上获 13 个赞。

rss · Hugging Face Daily Papers · 12月8日 00:00

**「为什么重要」** 仓库膨胀直接抬高 coding agent 的 token 开销，而论文指出单纯压缩行数去不掉结构性冗余。把「行为规格 + 测试验收」当作重写的前置条件，是可检验的做法；实际能省多少 token 尚未在摘要中给出。

**「可关注」** 可关注：重写与验证分离、以原仓库测试和基线输出作为验收信号，这一结构比按行数压缩更容易判断改写是否安全。

**标签**: `#coding-agent`, `#eval`, `#code-rewriting`, `#token-efficiency`

---

<a id="item-agent-engineer-7"></a>
### [RoboSimReady 基准：智能体建可仿真环境](https://huggingface.co/papers/2612.00957) ⭐️ 5.5/10

Hugging Face Daily Papers 于 2026-12-08 收录论文 RoboSimReady，提出一个面向 Simulation-Ready Real2Sim 的基准，考察编码智能体能否把真实机器人观测转成物理上可用的仿真环境。基准分三条赛道：Scene Real2Sim、Object Real2Sim、Demonstration Real2Sim，覆盖两个仿真引擎；输入分别是房间视频、物体参考和机器人演示，输出是仿真器原生资产。评测看三件事：资产能否加载、接触下是否稳定、机器人能否在其上交互。作者另给出一套可复用的测试协议，把「仿真就绪」写成显式、可执行的要求。目前公开的只有摘要：没有开源代码、基线结果和实现细节，HF 点赞 7。

rss · Hugging Face Daily Papers · 12月8日 00:00

**「为什么重要」** 编码智能体的评测大多落在代码仓库任务上，这条把考题换成构建物理仿真资产，并用加载与接触稳定性检查代替人工打分。可验证的只有基准设计与赛道划分；难度是否合适、智能体实际能过几关，摘要没有给数据。

**「可关注」** 可关注：把「就绪」定义成可执行测试而非人工评审，这种评测口径可迁移到其他对产物有硬性加载、运行约束的 agent 任务。

**标签**: `#eval`, `#coding-agent`, `#benchmark`, `#simulation`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Copilot Fusion 多模型路由上线](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/) ⭐️ 7.8/10

GitHub 发布 Copilot Fusion，并称已在所有 Copilot 套餐开放。用户可选 Standard、High、Max 三档，系统每轮决定用哪些模型、如何协作以及各自推理力度。GitHub 称 Copilot Fusion Max 在 Artificial Analysis Coding Agent Index 排第一，单任务成本约为 Claude Code 搭配 Claude Opus 5.5 \(max\) 的三分之一；在 Terminal-Bench 4.1 上解决率 71.2%，比 Opus 5.5 和 Fable 5.2 高 5.4 个百分点，成本分别低 57% 和 88%。这些 benchmark 数字由 GitHub 自报，所给材料未见独立复现。

rss · GitHub Blog · 12月7日 16:54

**「为什么重要」** 对做 coding agent / harness 的人，重点不在榜单名次，而在每轮路由把工作流、模型和推理力度一起选，并把 prompt cache 稳定性设成约束。

**「可关注」** 可关注：自建 agent 路由时默认保留根模型，只在任务类型实质变化时切换；材料称该策略把根模型切换从 52% 降到 37% 的轮次。

**标签**: `#product`, `#eval`, `#industry`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [LibTV 首发 HappyWan 视频模型](https://www.ifanr.com/1699511?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 6.0/10

HappyHorse 与 Wan 团队合并后的 HappyWan 视频模型发布，由 LibTV 与阿里联合首发上线。模型单次最长 45 秒直出，最多支持 70 个全模态参考，官方刊例价 0.60 元/秒，一条 45 秒片子约 27 元。LibTV 同步推出限时特惠：开通年会员最高赠送 60 条 HappyWan 720p 免费生成额度，折算低至 0.09 元/秒。报道未写明活动截止日期，也没交代「最高」对应的具体门槛，且内容出自媒体转述而非官方活动页。

rss · 爱范儿 · 12月8日 02:34

**「为什么重要」** 按文中的折算价，0.09 元/秒只有刊例价的七分之一左右，长镜头和多语种版本的试错成本被压得很低。对需要批量出片的跨境电商小团队，这是当前能拿到的最低单价入口之一，但前提是先付一年会员费。

**「可关注」** 可关注：免费额度只覆盖 720p，且绑定年会员，先按自己的实际出片量估算能否摊回会员成本；「最高 60 条」的达成条件和截止时间官方尚未公布，不要按上限做预算。

**标签**: `#promo`, `#limited-free`, `#credits`

---
{% endraw %}
