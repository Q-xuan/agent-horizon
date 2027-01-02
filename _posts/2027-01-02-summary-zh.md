---
layout: default
title: "Horizon Summary: 2027-01-02 (ZH)"
date: 2027-01-02
lang: zh
---

{% raw %}
> 从 179 条内容中筛选出 7 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">2条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [OpenCode 原生 CLI 预览版 12](#item-harness-arch-1) ⭐️ 6.3/10
2. [MCP servers v2.11.0 发布](#item-harness-arch-2) ⭐️ 6.3/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [webProgramBench 黑盒重建应用](#item-agent-engineer-1) ⭐️ 6.5/10
2. [ABForge 训练 8B 模型补全消融实验](#item-agent-engineer-2) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [蚂蚁开源 LLaDA3.0-Live 全双工语音模型](#item-ai-daily-1) ⭐️ 5.5/10

**[AI 羊毛](#sec-ai-deals)**
1. [t.File 2.0：Rust 重写的同步盘](#item-ai-deals-1) ⭐️ 5.0/10
2. [Eulerpool 开放免费金融数据 API](#item-ai-deals-2) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [OpenCode 原生 CLI 预览版 12](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.12) ⭐️ 6.3/10

anomalyco/opencode 发布 \`cli-rs-v0.1.0-preview.12\`，即 \`opencode-native\` 的第十三个预览版。这是用 Rust 重写的 OpenCode 终端客户端，界面与行为对齐 \`opencode\` TUI，连接同一个服务端，下载包内置 \`opencode 2.7.0\`（与上一版一致）。平台覆盖有限：只在 Linux x64 上做过交互测试，完整测试套件在 Linux 和 Windows 的 CI 跑过；macOS、Windows、Linux arm64/musl 的包虽已在 CI 构建并签名校验，但尚未逐平台交互验证，官方请使用者注明用的是 \`opencode-native\` 再报 issue。

github · github-actions\[bot\] · 1月1日 19:21

**「设计要点」** 客户端与服务端分离：\`opencode-native\` 和同目录下的 \`opencode\` 共用会话、设置与后台服务，可与原 TUI 混用。若本地 \`opencode\` 版本低于 2.7.0，两边启动时会各按自己的版本重启服务端，正在进行的会话能续上，但模型可能重复上一步，导致命令执行两次。

**「改了什么」** 相对 \`0.1.0-preview.11\`：登录流程不再等用量限额刷新，登录后账号标签查询加时限，\`auth login\` 不再挂死；OpenCode Go 无可用模型时给出选型提示。TUI 原生渲染 \`generate\_text\`、\`generate\_image\`、\`generate\_video\`（含 \`generate.\*\`）与 \`classify\` 调用，含 \`execute\` 内嵌调用，脚本预览跳过开头的 \`@input\` heredoc，\`@\` 文件引用按目标类型解析符号链接。实验性的 \`machine\` 子命令换成 \`device\`，\`pair\` 与 TUI 配对对话框支持四词配对码，但需要带 \`/api/experimental/device\` 的更新服务端，标准 URL/QR 配对仍兼容内置的 \`opencode 2.7.0\`。CLI 在 \`SIGUSR2\` 下保持存活、按标准 OTEL 环境变量配置日志（仅未压缩 \`http/json\`），ACP 对大型编辑的 unified diff 权限计算加时限。

**标签**: `#tools`, `#runtime`, `#client`

---

<a id="item-harness-arch-2"></a>
### [MCP servers v2.11.0 发布](https://github.com/modelcontextprotocol/servers/releases/tag/v2.11.0) ⭐️ 6.3/10

MCP servers 发布 v2.11.0：npm 侧新发 server-filesystem 3.0.0 与 server-memory 2.2.5，PyPI 侧将 mcp-server-git、mcp-server-fetch 升至 2027.1.1，各修一个漏洞。Git 不再在失败 fetch 的错误消息中回显 remote-helper 地址里的凭据，补完 GHSA-wmqp-mjqx-wrvr；fetch 在匹配 robots.txt 前归一化 Windows 路径拼写，只作用于模型发起的抓取。server-filesystem 3.0.0 带破坏性变更：工具拒绝未声明参数，未知启动选项直接不启动。

github · cliffhall · 1月1日 21:21

**「改了什么」** server-filesystem 3.0.0 拒绝工具未声明参数（此前 edit\_file 把 dry\_run 当成 dryRun 会真的改文件），未知启动选项不再警告跳过而是拒绝启动；同时给 read\_media\_file 与文件资源设限、每次 edit\_file 调用计算单行 diff、要求 minimatch 11.0.25 以上。server-memory 2.2.5 让 search\_nodes 匹配不同形态的 sigma；mcp-server-git 增加 git\_diff 路径过滤，修 git\_show 的 merge/submodule 与 git\_log 纯日期解析；mcp-server-fetch 直接拒绝非 http/https URL。

**标签**: `#mcp`, `#tools`, `#memory`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [webProgramBench 黑盒重建应用](https://huggingface.co/papers/2612.44359) ⭐️ 6.5/10

Hugging Face Daily Papers 收录 webProgramBench，当前 21 个赞。该基准按执行结果判分，要求 coding agent 只通过黑盒交互获取信息，从零重建真实线上应用；论文称这是首个此类执行式基准。作者指出既有软件开发基准只覆盖能力的一部分：需求驱动的生成、基于截图的界面克隆，评测侧重视觉相似度、抽取的功能检查或模型打分，给捷径解法留下通过空间。给出的摘录被截断，任务数量、基线成绩与判分方法细节都未出现，可复现性暂时无法确认。

rss · Hugging Face Daily Papers · 1月2日 03:34

**「为什么重要」** 判分依据从截图像素和模型评判转到实际运行结果，针对的是重建整应用时容易被捷径绕过的评估漏洞。该基准是否站得住，还要等完整论文的任务规模与基线数据。

**「可关注」** 可关注：在无源码、无完整规格的条件下，用黑盒交互加执行判分来考察 agent 探索能力，这类任务设计可作为自建评测的参照。

**标签**: `#eval`, `#coding-agent`, `#benchmark`

---

<a id="item-agent-engineer-2"></a>
### [ABForge 训练 8B 模型补全消融实验](https://huggingface.co/papers/2612.49973) ⭐️ 5.5/10

Hugging Face Daily Papers 收录 ABForge，论文把消融实验设计拆成两个任务：确定测试目标，以及给出只改变目标因子的对照实验。框架从论文重建完整消融规格，补回常被省略的基线与协议，并用 generator/auditor 审计环合成推理轨迹：生成器只看任务输入，审计器看全文后给出批评。作者用这些轨迹，以 SFT 后接 GRPO、配合任务特定奖励训练 Qwen-3-8B；摘要在此处截断，未给出基线、数据集或评测数字，尚无法判断相对基线的效果。

rss · Hugging Face Daily Papers · 1月2日 03:34

**「为什么重要」** 若该方法成立，消融实验中常被省略的基线选择与协议补全，可由模型先给出候选，再交给审计环节核验；目前只能确认任务形式化与训练流程，效果尚未由摘要中的数字支撑。

**「可关注」** 可关注：generator 只看任务输入、auditor 看全文的审计环，把信息隔离写进训练数据合成流程；这套拆分是否可复用到别的代码或评测任务，摘要没有给出证据。

**标签**: `#eval`, `#orchestration`, `#research-automation`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [蚂蚁开源 LLaDA3.0-Live 全双工语音模型](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247975313&amp;idx=1&amp;sn=dfdfc81ef09c1760e8567c1fbbaec036) ⭐️ 5.5/10

量子位报道称，蚂蚁开源语音模型 LLaDA3.0-Live，支持全双工对话、中英双语加 9 种方言，还能与多模态智能体 Agent-Venus 连接，进行语音操控电脑。报道给出的技术数据是：总参数 7.9B、激活参数 1.3B，采用扩散与自回归双轨结构；AAIndex 全双工对话动态评测 94.3 分，Full-Duplex-Bench v3 任务委派 53.0%；接话、打断、插话三项平均延迟分别为 0.73 秒、0.60 秒、0.99 秒。该文未附蚂蚁官方公告、模型卡或技术报告链接，开源范围与性能数字暂无法独立核对。

rss · 量子位 · 1月1日 05:01

**「为什么重要」** 全双工语音的成本主要落在打断与抢话这两处，“边听边说边改口”的能力直接决定语音 agent 能否接入长链路任务。若报道中的三项延迟和评测成绩属实，开源一侧就多了一个可以承接这类交互的候选。

**「可关注」** 可关注：论文与模型卡发布后，核对扩散与自回归双轨结构如何在同一因果时间线上对齐听、说、做三路输出，以及 1.3B 激活参数下延迟数据的测试条件。

**标签**: `#model`, `#lab`, `#open-source`, `#product`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [t.File 2.0：Rust 重写的同步盘](https://www.v2ex.com/t/1269231#reply42) ⭐️ 5.0/10

作者把此前集成在钛盘里的同步盘拆出，用 Rust 重写同步核心，发布独立产品 t.File 2.0。Windows、macOS、Linux、iOS、Android 均有原生客户端，NAS 可运行约 40M 的单容器 Docker；文件只保存在本机硬盘，不上传云端。个人日常使用免费，自带 1 个同步盘；终身 Pro 30 元买断，可建最多 100 个同步盘或共享盘，每月送 10G 高速中继流量。作者还在回复中抽 10 位用户送终身 Pro 兑换码。

rss · V2EX Hot · 1月1日 04:32

**「为什么重要」** 今天就能下载试用：个人档免费，客户端覆盖桌面、移动端和 NAS，文件留在本地硬盘。作者明确对比 Syncthing，主打登录即连、网页临时取文件。

**「可关注」** 可关注：共享协作按盘主付费，盘主是 Pro 时，免费账号也能通过邀请加入；跨网直连不通会走基础中继兜底，免费中继不够快时才需高速流量。

**标签**: `#free-tier`, `#promo`, `#self-hosted`, `#sync`

---

<a id="item-ai-deals-2"></a>
### [Eulerpool 开放免费金融数据 API](https://eulerpool.com/financial-data-api) ⭐️ 5.0/10

Show HN 帖子中，作者 statsstats 自荐 Eulerpool Financial Data API，宣称免费提供全球 10 万+ 股票与加密资产的实时数据，并称覆盖范围对标 Bloomberg 的全部能力。帖文没有给出免费额度、速率限制、是否需要 API key 或绑定付费方式，也未说明免费期多长。该帖当前 1 分、0 条评论。

rss · HN Free API / Credits · 1月1日 06:25

**「为什么重要」** 若免费档真能覆盖全球股票与加密资产行情，这类 API 可以低成本接入行情类 agent 或监控脚本。但帖中只给了宣称，没有给出额度与条款，现在判断是否值得上手还为时过早。

**「可关注」** 可关注：免费额度和限流规则尚未公开，接入前需到产品页确认是否需要 API key、是否绑卡、免费期多长。对标 Bloomberg 全部能力的说法出自作者自述，未见第三方验证，建议先用小流量试跑。

**标签**: `#free-tier`, `#api`, `#limited-free`

---
{% endraw %}
