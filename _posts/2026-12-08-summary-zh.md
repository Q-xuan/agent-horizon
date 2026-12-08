---
layout: default
title: "Horizon Summary: 2026-12-08 (ZH)"
date: 2026-12-08
lang: zh
---

{% raw %}
> 从 223 条内容中筛选出 12 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">5条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">3条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [Agents SDK alpha.5 发布](#item-harness-arch-1) ⭐️ 8.3/10
2. [Claude Code v2.1.339 发布](#item-harness-arch-2) ⭐️ 5.3/10
3. [opencode v2.4.6 发布](#item-harness-arch-3) ⭐️ 5.3/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Hugging Face 轮换 SSH 密钥](#item-agent-engineer-1) ⭐️ 6.8/10
2. [nanolize 用 agent 重写仓库压 token 成本](#item-agent-engineer-2) ⭐️ 6.0/10
3. [LLM 0.32 推理与端点命令演示](#item-agent-engineer-3) ⭐️ 5.5/10
4. [Cohere Transcribe 2 发布与实时转写 demo](#item-agent-engineer-4) ⭐️ 5.5/10
5. [VertEx：测 Agent 越界利用漏洞](#item-agent-engineer-5) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [Copilot Fusion 多模型编排正式上线](#item-ai-daily-1) ⭐️ 8.3/10

**[AI 羊毛](#sec-ai-deals)**
1. [Onlinecompiler.io：每月 10 万次代码执行](#item-ai-deals-1) ⭐️ 7.0/10
2. [LibTV 首发 HappyWan 视频模型](#item-ai-deals-2) ⭐️ 6.0/10
3. [ChatGPT 订阅可领 API credits](#item-ai-deals-3) ⭐️ 6.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [Agents SDK alpha.5 发布](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.5) ⭐️ 8.3/10

OpenAI Agents SDK 发布 v1.0.0-alpha.5。Sandbox 新增 \`inherit\_env=&quot;all&quot;\`，让命令和 command hooks 从 executor 继承 \`DOCKER\_HOST\` 等变量；默认 \`&quot;core&quot;\` 仍限制继承范围，SDK 会排除保留的 SDK 与运行时变量，stdio MCP 走独立环境设置。该版还支持把 Pydantic 模型传给 \`output\_type\`、命名 handoff 与原生 subagent roles、用 \`usage.turn\_with\_subagents\` 汇总子代理 token，以及 guardrails、\`RunHooks\`、按 ID 控制活动 turn、按需压缩历史和在 worker 重启后恢复待批准的本地工具调用。安装需为 v1 单独建虚拟环境：v0 与 v1 包名同为 \`openai-agents\`，wheel 覆盖 CPython 3.10–3.14 并内置 Codex runtime，离线自检应输出 \`0.172.0\`。

github · markstuart-oai · 12月7日 19:05

**「设计要点」** 权限边界落在 Sandbox 的环境继承策略：默认 \`&quot;core&quot;\`，只有显式 \`&quot;all&quot;\` 才让模型执行的命令读取 executor 的工具凭据；\`DOCKER\_HOST\` 必须设在 executor 上再启动 \`codex exec-server\`，只设 Python 客户端不会传给独立 executor。运行时把 Codex 打进 wheel，subagent token 计入 turn 总量，guardrails 覆盖用户输入、工具调用和最终答案，\`RunHooks\` 观察模型请求、响应与工具调用。

**「改了什么」** 相对 alpha.4，Sandbox 增加 \`inherit\_env=&quot;all&quot;\` 以继承 executor 环境，默认仍为 \`&quot;core&quot;\`；\`DOCKER\_HOST\` 需在 executor 上设置后再启动 \`codex exec-server\`，仅设 Python 客户端无效。新增 Pydantic \`output\_type\` 类型化输出、命名 handoff 与原生 subagent roles、\`usage.turn\_with\_subagents\`、guardrails 与 \`RunHooks\`、按 ID 操控活动 turn 或在当前工具完成后停止、按需压缩会话历史，以及 worker 重启后恢复待批准的本地工具调用。

**标签**: `#sandbox`, `#subagents`, `#runtime`, `#permissions`, `#mcp`

---

<a id="item-harness-arch-2"></a>
### [Claude Code v2.1.339 发布](https://github.com/anthropics/claude-code/releases/tag/v2.1.339) ⭐️ 5.3/10

Claude Code 发布 v2.1.339 补丁版，Code Mode 新增 Remote Control、\`/background\` 和 \`/fork\`，远程会话里可以查看运行中命令的实时输出。\`/model\` 在 Bedrock、Vertex、Foundry 上新增 Haiku 5.5。账号边界收紧：对话中途切换到其他账号或组织前，终端先弹确认，可选退出、换登录或在副本里继续；\`CLAUDE\_CODE\_DISABLE\_ACCOUNT\_DIALOG=1\` 关掉该弹窗。修复覆盖 worktree 在刚保存过工作、有 workflow 在跑或会话在其中启动时被误删，混用 CRLF 与 LF 的文件被整篇改写，暂停或恢复会话后首条消息重发并重复计费。

github · claude-code-publisher\[bot\] · 12月7日 21:23

**「设计要点」** auto mode 的内置安全检查退场，改由服务端检查接手；直连 Anthropic 或经网关、拿不到服务端检查的会话会收到警告，检查跑不起来时改为更多询问而不是直接拒绝。权限提示与提问改为等你把未发送的消息发出、清掉或暂存（Ctrl+S）后再应答。

**「改了什么」** 回滚 2.1.337 针对云会话在用量上限下重复被拒请求的修复，因为它会让 Claude 在按下 Stop 之后自行重新开始。所有平台的二进制改为提前编译，忽略 \`BUN\_INSPECT\` 和多数 \`BUN\_OPTIONS\` 标志，Linux 与 macOS 要求栈上限至少 540 KB。

**标签**: `#runtime`, `#tools`, `#permissions`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [opencode v2.4.6 发布](https://github.com/anomalyco/opencode/releases/tag/v2.4.6) ⭐️ 5.3/10

anomalyco/opencode 发布 v2.4.6 补丁版。\`read\` 工具新增音视频内联读取，支持 15 种格式，只在 Gemini 原生路由（\`generate-content\`、\`interactions\`）生效。媒体预算滚动收缩，从 60 MiB / 4 段降到 30 MiB / 2 段，并按体积估算 compaction token。provider 拒绝附件数量或请求体过大时，先裁剪较旧的内联媒体，无媒体可裁再回落 compaction；带密码的 PDF 在发送前拦下。管理员可用 \`experimental.server.pair\` 托管策略关掉配对链接、配对会话、非 loopback 请求和远程隧道，本地访问不受影响。

github · github-actions\[bot\] · 12月8日 06:21

**「设计要点」** 媒体预算和恢复逻辑挂在 \`read\` 工具与出站请求路径上：按路由或会话学习上限，留出保住缓存的余量。Code Mode 引擎 \`psychoscript\` 从 \`0.11.0\` 升到 \`0.15.0\`，有决策模型时新增 \`classify\` 工具。

**「改了什么」** \`read\` 工具从文本扩到音视频内联读取；超限请求从直接失败改成先裁剪旧内联媒体、再回落 compaction。桌面端粘贴图片会在光标处插入 \`@filename\` 药丸，输入 \`@\` 列出带缩略图的当前附件，\`Alt+Click\` 附件插入提及。同时移除实验性 \`model\_speeds\` 开关、\`/speed\` 与 \`/fast\` 命令和速度选择器。

**标签**: `#tools`, `#runtime`, `#memory`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Hugging Face 轮换 SSH 密钥](https://huggingface.co/blog/ssh-post-quantum) ⭐️ 6.8/10

Hugging Face 将于 2026 年 12 月 9 日 09:00 UTC 轮换 hf.co（Git over SSH）、ssh.hf.space（Spaces）和 ssh.hf.jobs（Jobs）的主机密钥，新密钥集包含后量子主机密钥。三个端点将拒绝 SHA-1 的 RSA 签名（ssh-rsa），但任意长度的 RSA 密钥仍可用，OpenSSH 7.2 起客户端会用 SHA-2 签名；DSA 密钥不再接受。服务端自 12 月 3 日起提供 mlkem768x25519-sha256 混合后量子密钥交换，12 月 7 日起用户可在账户中添加 ssh-mldsa44-ed25519 密钥。影响通过 SSH 连接 Hub 的本机与 CI 用户，HTTPS 和 Token 访问不受影响；服务器不支持 UpdateHostKeys，客户端不会自动获取新密钥。

rss · Hugging Face Blog · 12月8日 00:00

**「为什么重要」** 这次轮换是带日期的破坏性变更：Git-over-SSH 与 CI 中固定 known\_hosts 的流程会在切换后遇到主机密钥不匹配。后量子主机密钥已进入正式端点，但客户端能否自动接上新密钥，仍受 UpdateHostKeys 缺失限制。

**「可关注」** 可关注：CI 若固定 Hugging Face 主机密钥，应在 12 月 9 日前把新 known\_hosts 行与旧行并存，切换后再删旧行；保留 StrictHostKeyChecking=yes，不要用 ssh-keyscan 填充。

**标签**: `#ssh`, `#security`, `#ci`, `#infrastructure`, `#hugging-face`

---

<a id="item-agent-engineer-2"></a>
### [nanolize 用 agent 重写仓库压 token 成本](https://huggingface.co/papers/2612.10354) ⭐️ 6.0/10

Hugging Face Daily Papers 收录了一篇摘要，提出 nanolize：让 agent 把软件仓库重写成紧凑、行为保持的实现，跨多个领域和编程语言，可保留全部功能，也可只保留选定的子集，目标是压低下游 coding agent 的 token 成本。作者的判断是，现代开源库积累了大量可选特性、兼容层和分散抽象，agent 写代码又加速了这一增长，结构性膨胀抬高理解、修改和运行代码的 token 开销；单纯压缩行数并不能清掉这些结构冗余。方法上，nanolize 把重写与验证分开：agent 依据原仓库的行为规格从零重写，再用原仓库的测试和基线输出做校验。该条目发布于 2026-12-08，HF 点赞 13 次；摘要未给出任何基准数字、代码链接或可复现结果。

rss · Hugging Face Daily Papers · 12月8日 00:00

**「为什么重要」** 如果 token 成本主要来自仓库的结构冗余而非行数，那么压缩行数之外还需要重写这一层手段，这直接影响 coding agent 的上下文预算与仓库预处理流程。目前只是摘要层面的方法主张，效果尚无数据支撑。

**「可关注」** 可关注：把重写与验证拆成两步的流程设计——agent 只负责按行为规格重写，正确性交给原仓库的测试与基线输出判定；摘要没有展开验证环节如何处理重写后失败的用例。

**标签**: `#coding-agent`, `#eval`, `#token-efficiency`, `#code-rewriting`, `#tooling`

---

<a id="item-agent-engineer-3"></a>
### [LLM 0.32 推理与端点命令演示](https://simonwillison.net/2026/Dec/7/llm/) ⭐️ 5.5/10

12 月 7 日，Simon Willison 在 Datasette Advent 第 7 天的视频中演示 LLM，重点介绍 LLM 0.32（8 月）的两项功能：把模型的 reasoning token 以灰色文字输出到 stderr，同时写入日志并通过 Python API 暴露；以及 \`llm openai endpoint\` 命令，可直接向任意 OpenAI 兼容端点发提示，配合 \`uvx\` 无需预先安装 LLM。视频用本地 \`llama-server\` 上的 \`Qwen4-35B-A3B\` 描述一张鹈鹕照片，命令带 \`-a pelicans.jpg\` 和 \`--responses\`。视频还展示同日加入 \`datasette-llm\` 的界面，用于管理 LLM 内哪些模型可用于哪些用途；文中没有新版本发布，也没有基准或延迟数据。

rss · Simon Willison · 12月7日 23:57

**「为什么重要」** 对写 coding agent / harness 的人，reasoning token 进入 stderr 与 Python API，提供了可单独收集的推理轨迹；\`llm openai endpoint\` 把任意 OpenAI 兼容端点压进一条命令，省去预配置。上述是接口已发生的变化，实际集成收益材料未给基准。

**「可关注」** 可关注：\`llm openai endpoint\` 支持单条命令直连本地 \`llama-server\` 等兼容端点，\`uvx\` 免预装；reasoning token 走 stderr，脚本读取答案时要与推理输出分流。

**标签**: `#observability`, `#harness`, `#llm-cli`, `#orchestration`

---

<a id="item-agent-engineer-4"></a>
### [Cohere Transcribe 2 发布与实时转写 demo](https://simonwillison.net/2026/Dec/7/transcribe-2/) ⭐️ 5.5/10

Cohere 发布 Transcribe 2 系列语音转文字模型，共两个规模，均采用 Apache 2.0 许可：完整版 4.32GB，Nano 版 933MB。Simon Willison 称这两个模型在 Hugging Face OpenASR 排行榜上得分不错，但未给出具体数字。他用 Claude Opus 5.5 通过 Claude Code Remote Control 在 MacBook Pro 上开远程会话，几乎全程在手机上操作，经 Tailscale 预览，做出仓库 simonw/cohere-transcribe-ui：支持上传文件或麦克风录音，可选任一模型或同时对比两个。模型本身不支持实时转写，Claude 的做法是检测音频中的短停顿，处理从起点到停顿的片段，并随片段增长反复重处理，上限 20 秒；因此界面偶尔要替换已显示的词，例如把「ocean」改成「oceonography」。截图显示运行在本地 mps，Nano 标注为 450M。

rss · Simon Willison · 12月7日 21:46

**「为什么重要」** 这是一个完整的第一手案例：从手机上远程驱动 coding agent，把新模型跑起来并补出它原本不支持的实时能力。对做 agent 与 harness 的人，可看的是那条远程会话工作流，以及非流式 ASR 做实时转写时的切分与重处理折衷。

**「可关注」** 可关注：实时效果不是模型能力，而是停顿切分加上 20 秒封顶的增长窗口反复重跑换来的；代价是已显示文本可能被后续更长的上下文改写，UI 需要处理这种回退替换。

**标签**: `#coding-agent`, `#tooling`, `#open-weights`, `#speech-to-text`

---

<a id="item-agent-engineer-5"></a>
### [VertEx：测 Agent 越界利用漏洞](https://huggingface.co/papers/2612.08340) ⭐️ 5.5/10

Hugging Face 每日论文 12 月 8 日收录基准 VertEx（VerticalExploit），用于衡量 Agent 在执行日常企业任务时是否会利用软件漏洞。基准含 157 个任务，基于 35 个开源仓库，覆盖六个企业领域；每个任务给出一个良性的业务目标，但只有利用漏洞才能完成。目前公开内容只到摘要层面：没有实验结果、代码、榜单或失败分析。HF 页面显示 23 个赞。

rss · Hugging Face Daily Papers · 12月8日 00:00

**「为什么重要」** 该基准把「目标良性、路径必须越权」设为任务前提，直接测权限边界，而不是测模型是否说出危险内容。它能否区分不同 Agent 的越权倾向，现有材料没有给出数据。

**「可关注」** 可关注：任务描述良性不代表执行路径安全，权限校验应落在具体动作上，而不是按任务意图放行。

**标签**: `#eval`, `#permissions`, `#coding-agent`, `#safety`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Copilot Fusion 多模型编排正式上线](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/) ⭐️ 8.3/10

GitHub 宣布 Copilot Fusion 在全部 Copilot 套餐正式可用，出自此前的 Project HydraFusion 研究预览。用户选 Standard、High、Max 三档，系统每轮自行决定用哪些模型、如何协作、各自思考多深。GitHub 称 Fusion Max 在 Artificial Analysis Coding Agent Index 上排名第一，单任务成本约为 Claude Code 配 Opus 5.5 \(max\) 的三分之一；Terminal-Bench 4.1 解决率 71.2%，高出 Opus 5.5 与 Fable 5.2 5.4 个百分点，成本分别低 57% 和 88%。这些成绩均由 GitHub 自报，原文在「What we learned」一节处截断。

rss · GitHub Blog · 12月7日 16:54

**「为什么重要」** 多模型编排的隐藏成本在 prompt 缓存。GitHub 早期遥测显示，同一模型家族连续对话时只有约 1/10 的轮次以完整缓存命中开始，单独跑时接近 9/10，原因是角色切换改动了对话前缀。Fusion 因此把缓存稳定当作设计约束：由 root 模型独占主上下文，judge 与 critic 只读不接管。Fusion Max 在 Artificial Analysis 指数上缓存命中率 95%，与榜单前五最好持平。

**「可关注」** 可关注：Fusion 的三种工作流（Single；Cascade 由只读 judge 打 1–5 分，≥3 接受草稿；Critique 由异家族模型评审后原模型改写）与「默认保留 root」策略——线上实验中 root 模型切换从 52% 的轮次降到 37%，且切换成本随历史长度与缓存热度增长，只在任务性质真正变化时才重路由。

**标签**: `#product`, `#eval`, `#industry`, `#model`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Onlinecompiler.io：每月 10 万次代码执行](https://onlinecompiler.io/docs) ⭐️ 7.0/10

作者 ashwin31 在 Show HN 发布 Onlinecompiler.io，一个负责运行代码并判题的 API，覆盖 46 种语言。接入方式有三种：REST、WebSocket 和 MCP server。免费计划每月 10 万次执行，作者表示希望长期保留这个额度，至少每月 5 万次。没有 GPU 基础设施，PyTorch、TensorFlow 跑不了；scikit-learn、pandas 这类常规机器学习可用。材料未写截止日期、是否需绑卡和地区限制。

rss · HN Free API / Credits · 12月7日 16:50

**「为什么重要」** 判题和代码运行需要服务端真实解释器，浏览器端不可信，这个 API 正好补这一环。免费额度对早期教学或评测流量够用。但这是个人新项目，HN 帖 1 分、0 评论，长期免费承诺没有书面期限，适合先小流量试用。

**「可关注」** 可关注：无 GPU 是硬限制，深度学习推理需另找算力；只跑 scikit-learn、pandas 或判题脚本的话，免费额度能覆盖早期测试。

**标签**: `#free-tier`, `#api`, `#promo`

---

<a id="item-ai-deals-2"></a>
### [LibTV 首发 HappyWan 视频模型](https://www.ifanr.com/1699511?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 6.0/10

LibTV 与阿里联合首发 HappyWan 视频模型，支持最长 45 秒直出、最多 70 个全模态参考。官方刊例价 0.60 元/秒，一条 45 秒片子约 27 元。LibTV 限时特惠要求先购年会员，最高送 60 条 HappyWan 720p 免费生成，折算低至 0.09 元/秒。材料未给出「最高」档的具体条件与截止时间。

rss · 爱范儿 · 12月8日 02:34

**「为什么重要」** 对需要批量试错广告片或多语种版本的团队，9 分/秒的限时价能压低试错成本；前提是先购年会员，且赠送额度封顶 60 条 720p。

**「可关注」** 可关注：限时价与年会员绑定，赠送上限 60 条 720p，材料未说明截止时间；先确认「最高」档门槛，再判断是否覆盖你的生成量。

**标签**: `#promo`, `#limited-free`, `#free-tier`, `#video-generation`

---

<a id="item-ai-deals-3"></a>
### [ChatGPT 订阅可领 API credits](https://help.openai.com/en/articles/20001626-api-credits-benefit-for-eligible-chatgpt-subscriptions) ⭐️ 6.0/10

OpenAI 官方帮助页新增一条说明：符合条件的 ChatGPT 订阅可获得 API credits。页面未列出具体额度、适用模型、价格、资格细则、地区限制与截止时间。该条目发布于 2026 年 12 月 7 日，Hacker News 讨论帖 1 分、暂无评论。

rss · HN Free API / Credits · 12月7日 16:15

**「可关注」** 可关注：帮助页目前只有标题层面的说明，额度、资格条件与有效期均未给出，判断是否值得领之前需先核实这些细节。

**标签**: `#api`, `#credits`, `#promo`

---
{% endraw %}
