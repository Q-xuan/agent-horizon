---
layout: default
title: "Horizon Summary: 2026-12-09 (ZH)"
date: 2026-12-09
lang: zh
---

{% raw %}
> 从 206 条内容中筛选出 16 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">10条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [OpenAI Agents SDK v1.0.0-alpha.6 发布](#item-harness-arch-1) ⭐️ 8.3/10
2. [Agent Framework Python 1.27.0 发布](#item-harness-arch-2) ⭐️ 8.3/10
3. [Codex rust-v0.175.0 发布](#item-harness-arch-3) ⭐️ 7.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [AllenAI 发布 SPECTER3 与检索基准](#item-agent-engineer-1) ⭐️ 7.8/10
2. [RSI-Exam 1.0：测自改进泛化](#item-agent-engineer-2) ⭐️ 7.0/10
3. [Google Anneal：Rust 降到 Lean 4 做形式验证](#item-agent-engineer-3) ⭐️ 6.0/10
4. [Cloudflare CLI 1.0 正式可用](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Parallel 等上线历史网页检索 API](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Nano Banana 3 图像模型发布](#item-agent-engineer-6) ⭐️ 5.5/10
7. [dbshare.town 借 PDS 共享 SQLite](#item-agent-engineer-7) ⭐️ 5.5/10
8. [Earshot 让语音识别模型本地跑进浏览器](#item-agent-engineer-8) ⭐️ 5.5/10
9. [27B 全双工语音模型：锚点与承诺策略](#item-agent-engineer-9) ⭐️ 5.5/10
10. [ZGCM-1.5-27B 全开放后训练研究](#item-agent-engineer-10) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [OpenAI 用 Codex 协调漏洞响应](#item-ai-daily-1) ⭐️ 6.8/10
2. [GitHub 推出 gh secure CLI 扩展](#item-ai-daily-2) ⭐️ 5.8/10

**[AI 羊毛](#sec-ai-deals)**
1. [Themby 上架国区 送 5 个永久 Pro 码](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [OpenAI Agents SDK v1.0.0-alpha.6 发布](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6) ⭐️ 8.3/10

openai/openai-agents-python 发布 v1.0.0-alpha.6。破坏性变更：alpha.5 里每次 run 默认最多 10 次模型调用的上限被取消，\`max\_turns\` 默认改为 \`None\`，工具或 handoff 循环可以一直跑下去并持续推高成本；Classic 仍默认 10 次。同版本新增按 Agent 指定模型提供方的 \`Agent.provider\`、用 Codex CLI 本地登录 ChatGPT 的 \`ChatGPTProvider\`、Responses API 服务端保存会话历史，以及 handoff 只传对话可见消息和可信运行时指令。要保住 alpha.5 的限额，调用 \`run\(\)\` / \`stream\(\)\` 时显式传 \`max\_turns=10\`，第 11 次调用前 SDK 抛 \`MaxTurnsExceeded\`（code 为 \`max\_turns\_exceeded\`）。

github · markstuart-oai · 12月9日 05:58

**「设计要点」** 模型提供方下沉到 Agent 粒度：\`Agent.provider\` 覆盖传给 \`run\(\)\` / \`stream\(\)\` / \`session\(\)\` 的默认值，handoff 后接收方用自己的 provider 或 session 默认，光有模型名不选 provider。历史有两种落法，Responses API 服务端保存（\`store\_response=False\` 默认关闭，靠 \`previous\_response\_id\` 续接），或 \`ChatCompletionsProvider\` 在客户端自己维护。权限侧，\`Agent\(guardian=True\)\` 会对 \`mcp\_tools\(\)\` 发现的每次调用各发一次模型请求做审查，含只读工具，可用 \`mcp\_tools\(..., guardian=\{&quot;lookup&quot;: False\}\)\` 按原工具名豁免。

**「改了什么」** 相对 alpha.5：默认 \`max\_turns\` 由 10 改为 \`None\`（breaking）；新增 \`Agent.provider\` 与 \`ResponsesProvider\`、\`ChatCompletionsProvider\`、\`CallbackProvider\`、\`ChatGPTProvider\` 四种 provider；固定 API key 下遇到 401 直接结束运行、不再发 \`RunRetrying\` 事件，需改捕 \`RunError\`（\`err.code == &quot;unauthorized&quot;\`，\`err.retryable == False\`）；\`ModelRequest\` 现在包含工具 schema 和可能敏感的 settings，如 cache key，严格序列化器和日志要相应调整。回滚要谨慎：alpha.5 打不开 settings version 11–13 的快照，即便能打开，重新保存会丢掉 \`prompt\_cache\_key\`、\`prompt\_cache\_ttl\`、\`handoff\_history\`、\`tool\_output\_token\_limit\` 等字段。

**标签**: `#runtime`, `#memory`, `#subagents`, `#permissions`

---

<a id="item-harness-arch-2"></a>
### [Agent Framework Python 1.27.0 发布](https://github.com/microsoft/agent-framework/releases/tag/python-1.27.0) ⭐️ 8.3/10

Microsoft Agent Framework 发布 Python 版 1.27.0。核心包、hyperlight、monty 在生成工具结果时保留 MCP 服务器的信息流标签，并让标签带来的限制跨重试、持久化和重放继续生效（\#9879）。多处破坏性变更收紧运行时边界：\`FileCheckpointStorage\` 在路径解析前拒绝绝对、根路径和盘符前缀的检查点 ID，只接受 \`./Round-A\` 这类相对 ID；配置的 shell 与 Docker 运行时必须给全路径，相对 \`PATH\` 条目被拒，\`confine\_workdir\` 更名为 \`disable\_workdir\_reset\_on\_each\_call\`。Monty 把客代码放进 worker 进程执行，默认 30 秒上限，可用 \`resource\_limits=\{&quot;max\_feed\_duration\_secs&quot;: ...\}\` 调整。declarative 的外部循环续跑改为按请求存储，旧版本在等待外部输入时写入的检查点无法恢复，需重启工作流。

github · eavanvalkenburg · 12月8日 15:16

**「设计要点」** 工具层把权限语义挂在 MCP 信息流标签上，标签随工具结果生成并被持久化，重试与重放不会把它冲掉。沙箱侧，shell 与 Docker 运行时改用全路径而非相对 \`PATH\` 查找可执行文件，Monty 客代码移入 worker 进程，共享可写挂载的并发调用串行执行。托管与记忆连接器统一改为调用方持有注入客户端，provider 只校验拓扑，不初始化也不关闭。

**「改了什么」** 新增 MCP 信息流标签在重试、持久化、重放中的保留，以及工具重载后刷新保留工具的 description 与 schema。路径处理由宽松转严格：绝对检查点 ID、相对 \`PATH\` 条目、相对 shell 与 Docker 路径一律拒绝；\`confine\_workdir\` 语义拆成默认关闭 workdir 重置。Monty 由阻塞事件循环改为 worker 进程执行并加 30 秒默认上限，Hyperlight 要求 SDK 0.10.x。

**标签**: `#mcp`, `#tools`, `#permissions`, `#sandbox`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [Codex rust-v0.175.0 发布](https://github.com/openai/codex/releases/tag/rust-v0.175.0) ⭐️ 7.8/10

Codex CLI 发布 rust-v0.175.0。新增 \`codex exec --cloud\`，脚本可发起 Cloud 任务、续接已有 Cloud 线程，结果按 JSON 流式输出。\`/diff\` 扩到整个 worktree，覆盖已暂存、未暂存与未跟踪改动，在子目录下同样生效。Agent Plugins 可在 \`plugin.json\` 中声明 hooks，沿用既有 hook 审批流程。同一版删掉 \`codex cloud\` 与 \`codex apply\`，\`-c\` / \`--config\` 弃用并限制为旧配置键。

github · github-actions\[bot\] · 12月9日 01:53

**「设计要点」** 插件 hooks 不另开权限通道，直接复用已有审批流；审批者按目标线程设置解析，符合条件的 OpenAI 会话默认进入自动审批复核。exec server 增加多路复用 stdio 传输。

**「改了什么」** 相对 v0.174.0：非交互 Cloud 运行收敛到 \`codex exec --cloud\`，\`codex cloud\`、\`codex apply\` 两个旧命令移除；\`-c\` / \`--config\` 降级为只接受旧配置键，其余设置走专用 flag 或 \`config.toml\`。\`/diff\` 从局部视图改为 worktree 全量，并补上暂存区。

**标签**: `#runtime`, `#tools`, `#permissions`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [AllenAI 发布 SPECTER3 与检索基准](https://huggingface.co/blog/allenai/specter3) ⭐️ 7.8/10

2026 年 12 月 8 日，AllenAI 发布 SPECTER3，一组面向科学论文与专利检索的嵌入模型，同时发布 SPECTER-Bench 数据集与任务、训练数据和评测代码。模型共四款，参数从 270M 到 4B：small/base 基于 Microsoft Harrier，large 基于 Octen-Embedding-4B，late 基于 Perplexity pplx-embed-v2-late-0.6b 并采用 late interaction。相比 SPECTER2 的 512 token 输入，SPECTER3 支持最长 32,000 token 全文，并用任务指令替代适配器；训练加入 Asta 的 opt-in 真实查询及引用、点击、摘引信号，以及 Semantic Scholar 新增的专利语料。SPECTER2 自 2023 年发布，Hugging Face 下载超过 1200 万次，OpenReview 用它按发表记录匹配审稿人；本篇博客未列具体检索指标，结果只指向外链实验页。

rss · Hugging Face Blog · 12月8日 20:06

**「为什么重要」** 做 research agent 的检索工具或评测 harness，可直接复用这套模型、训练数据和 SPECTER-Bench；基准覆盖专利、长上下文和 RAG 查询，补上了 SciRepEval 之外的场景。SPECTER3 相对通用 LLM 嵌入模型的检索收益，本篇博客没有给出数字，需等外链实验结果验证。

**「可关注」** 可关注：SPECTER3 用 BM25 扩负例、再用交叉编码器过滤假阴性，评测集也用 GPT-6.1 复核；复用这套基准时，负例构造与过滤步骤要随分数一起记录。

**标签**: `#eval`, `#retrieval`, `#embeddings`, `#rag`, `#benchmark`

---

<a id="item-agent-engineer-2"></a>
### [RSI-Exam 1.0：测自改进泛化](https://huggingface.co/papers/2612.12838) ⭐️ 7.0/10

Hugging Face Daily Papers 收录基准 RSI-Exam 1.0，用 80 个可执行研究任务测 agent 的自改进能否泛化到未见输入。任务覆盖六个领域，35 个公开、45 个私有，单任务最多给 agent 12 小时；agent 在可见输入上自检并改进一个已能运行的方法，再由独立的留出验证器执行评估。提供的摘要在此处截断，未见基线分数、通过率、轨迹数据或代码与数据发布链接；该条目当前有 30 个赞。

rss · Hugging Face Daily Papers · 12月9日 00:00

**「为什么重要」** 它把「循环跑起来」和「循环带来可泛化提升」拆开评估，指向长时程 agent 评测里一个容易混同的缺口。方法学上的区分已经明确，但基准能否有效区分强弱方法，尚缺公开结果支撑。

**「可关注」** 可关注：给自改进 harness 做评测时，把可见输入自检与留出验证器分开；只盯 agent 自己能看到的指标，可能把过拟合当成进步。

**标签**: `#eval`, `#coding-agent`, `#orchestration`, `#harness`

---

<a id="item-agent-engineer-3"></a>
### [Google Anneal：Rust 降到 Lean 4 做形式验证](https://github.com/google/anneal) ⭐️ 6.0/10

Google 开源 Anneal，alpha 阶段，把 Rust 程序降级（lower）到 Lean 4，走形式验证。当前规格不写在 Rust 源码里，而是外挂在 Lean 模块中；配套一个放在 \`tools/anneal-spec/\` 的 Rust 语法降级工具，作者明确标注它不可信。一等公民的内联 Rust 规格语法还停留在 roadmap。仓库未给出 benchmark、证明轨迹或评测数据，能验证到哪一步暂无法量化。

hackernews · droidjj · 12月9日 03:30 · [社区讨论](https://news.ycombinator.com/item?id=50818064)

**「为什么重要」** 规格写在哪、信任边界划在哪，决定 LLM 驱动的「改代码—证等价」循环能否接上去。Anneal 现在把规格和证明都推到 Lean 侧，Rust 侧只留一个不可信的降级工具，这个切分方式值得对照自己 harness 的产物边界。

**「可关注」** 可关注：Anneal 把 Rust 语法降级工具划出信任边界，只信 Lean 侧；这条设计一旦随内联规格语法改动，规格文本与证明产物的落盘位置都会变。

**「评论」** Animats 找不到内联规格语言的定义，追问程序员到底要写什么：进入/退出条件、循环不变式、struct 不变式，这些是核心设计问题。neprotivo 在 Lean 4 里做 SQL 形式验证（sqlite 概念验证），设想与 Anneal 组合出全验证的有状态 Rust 应用；gr\_norm 问 Anneal 与同类 Rust 验证框架 Aeneas 的差别，暂无人回答。

**标签**: `#coding-agent`, `#formal-verification`, `#lean4`, `#rust`, `#toolchain`

---

<a id="item-agent-engineer-4"></a>
### [Cloudflare CLI 1.0 正式可用](https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability/) ⭐️ 6.0/10

Cloudflare 在官方 changelog 发文，宣布 Cloudflare CLI（cf）1.0 进入一般可用（GA）状态，文章日期为 2026-12-08。提供的材料里没有架构说明、基准数据或可复现的操作流程，公告正文也未列出具体命令与覆盖范围。HN 讨论中 simonw 引用产品经理的说法，称该 CLI 可完成原本需要登录 dashboard 的所有操作；这属于社区转述，公告文本本身未证实。实际影响面偏窄，主要落在用 agent 或脚本操作 Cloudflare 资源、排查故障的团队。

hackernews · qainsights · 12月8日 20:39 · [社区讨论](https://news.ycombinator.com/item?id=50814250)

**「为什么重要」** 对把 Cloudflare 运维接进 agent 工具链的人，命令行入口比浏览器操作更容易被脚本调用和记录。已发生的变化是 1.0 达到 GA；「覆盖全部 dashboard 功能」目前只有社区转述，尚无公告文本或文档佐证。

**「可关注」** 可关注：luisrudge 提到给 CLI 建只读 token 排障很方便，权限边界由 token 划定，而非由 CLI 自身约束。

**「评论」** 共识是 CLI 对 agent 调试有实际用处。分歧集中在两点：blakeashleyjr 追问它是否只是对公开 API 的封装、能否用 API 自行实现；luisrudge 认为做 IaC 应改用 alchemy.run。ctmlr 补充 Terraform module 目前可用。

**标签**: `#coding-agent`, `#harness`, `#permissions`, `#tooling`

---

<a id="item-agent-engineer-5"></a>
### [Parallel 等上线历史网页检索 API](https://latent.space/p/time-travel/) ⭐️ 6.0/10

Latent Space 12 月 8 日文章梳理 Parallel、Perplexity、Exa、Epochal 四家的历史网页检索能力，指向模型后训练和预测任务。共同做法是让 agent 在指定日期截止前检索归档网页，回答时间受限问题，再由评分器对照后来实际发生的结果打分。Parallel 本月发布 Parallel for Model Labs 和 Lookback API，称可把网页变成可验证 RL 环境；Perplexity 在 Search 与 Context API 上线 Time Machine；Exa 9 月推出 Snapshot；Epochal 发布 Time Portal。文章正文被截断，未给出 API 细节、成本或性能对比，也没有可复核评测；文章配图注明，在留出训练的 Polymarket 问题上，用 Time Machine 训练的模型得分高于用实时搜索训练的模型，来源为 Perplexity 发布文章。

rss · Latent Space · 12月8日 15:00

**「为什么重要」** 这类 API 把训练时的信息边界变成可控参数：agent 仍用搜索，但只能看到截止日期前的网页，可减少实时搜索直接找到答案的 reward hacking 风险。实际收益仍取决于材料未展开的检索覆盖、成本和评测设计。

**「可关注」** 可关注：日期截止检索同时充当生产工具和 post-training 环境时，cutoff 与评分器如何设定；文章没有给出具体实现和可复核结果。

**标签**: `#eval`, `#memory`, `#retrieval`, `#post-training`, `#forecasting`

---

<a id="item-agent-engineer-6"></a>
### [Nano Banana 3 图像模型发布](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) ⭐️ 5.5/10

Google 发布 Nano Banana 3 图像生成模型，Hacker News 在 2026 年 12 月 8 日出现讨论。目前可见材料只有官方公告链接和用户体验对比，没有模型架构、基准分数或生产接入细节。评论多集中在图像质量。拉链式汇流示意图比旧模型更合理，但帆船绳结测试仍失败；有人用投票应用对比 3 与 2.1，称两者仍有相似怪癖。

hackernews · ollin · 12月8日 17:03 · [社区讨论](https://news.ycombinator.com/item?id=50810966)

**「为什么重要」** 对做多模态工具链的人，图像生成模型更新会影响素材生产与验收环节。现有证据只是零散体验，无法判断它对 agent harness 的实质影响。

**「可关注」** 可关注：现有对比多来自投票应用和个例测试，缺少可复现的基准；接入图像生成工具链时，人工验收仍是可见环节。

**「评论」** 评论对进步幅度看法不一：有人称拉链式汇流示意图合理，也有人反馈绳结测试仍失败；3 与 2.1 的正面对比应用显示新模型仍带旧版怪癖。另有开发者更偏好用代码生成可复现的 SVG 或 Blender 资产。

**标签**: `#image-generation`, `#eval`, `#toolchain`, `#multimodal`

---

<a id="item-agent-engineer-7"></a>
### [dbshare.town 借 PDS 共享 SQLite](https://simonwillison.net/2026/Dec/9/dbshare-town/) ⭐️ 5.5/10

Alex Garcia 发布 dbshare.town，把 SQLite 数据库存进用户自己的 AT Protocol PDS：公共库存为仓库记录，私有库用 12 月 1 日进入公测的 Spaces。Simon Willison 上传 NYC 松鼠普查库后，getBlob 链接以 DID 和 CID 定位文件，Bluesky PDS 返回开放 CORS 头，Datasette Lite 可直接读取。他并不确定 URL 中 \`&amp;name=\` 参数的用途，getBlob 文档未列出该参数。应用只做工具与聚合，文件托管和内容审核责任留在用户选择的 PDS 服务商。

rss · Simon Willison · 12月9日 04:01

**「为什么重要」** 这给出一条不自行托管文件的分享路径：应用申请限定 scope，把 SQLite 写进用户 PDS，再靠公开 CORS 让浏览器端工具直读。它对数据分享和纯前端读取存储有参考，但与 agent harness、评测和编排没有直接关系。

**「可关注」** 可关注：SQLite 放进 PDS 后可由 DID 加 CID 稳定寻址，Datasette Lite 这类纯前端工具能直接打开；应用侧要处理 OAuth scope 与私有 Space 权限，而非自建文件托管。

**标签**: `#sqlite`, `#atproto`, `#data-sharing`, `#developer-tools`

---

<a id="item-agent-engineer-8"></a>
### [Earshot 让语音识别模型本地跑进浏览器](https://simonwillison.net/2026/Dec/8/earshot/) ⭐️ 5.5/10

Simon Willison 前一天写过 Cohere Transcript 2 Nano 在 Mac 上做实时转写，但模型仍有 933MB，他认为太大，难以在浏览器 WebAssembly 里跑。Robert Wittams 借助 Opus 5.5 把该模型移植到 ONNX 并做 4 bit 量化，体积压到约 290MB，做成 Hugging Face Spaces 上的 demo。Willison 称他在 iPhone 的 Mobile Safari 上加载该 demo，并成功跑通实时转写。材料没有给出延迟、识别准确率或与原始模型的精度对比，量化带来的质量损失尚不清楚。

rss · Simon Willison · 12月8日 22:38

**「为什么重要」** 语音识别搬到浏览器本地，音频不必上传，推理也不依赖服务端。能在 Mobile Safari 跑通，说明 iOS 上也有了一条可用的本地路径。不过这条路径的延迟和准确率还没有数据支撑，实时性目前只是作者的主观体验。

**「可关注」** 可关注：4 bit 量化把 933MB 压到约 290MB 后，模型能放进浏览器 WebAssembly 并在 Mobile Safari 运行，为语音输入类工具提供了一种不经过服务端的实现方式。

**标签**: `#speech-to-text`, `#on-device`, `#onnx`, `#quantization`, `#browser`

---

<a id="item-agent-engineer-9"></a>
### [27B 全双工语音模型：锚点与承诺策略](https://huggingface.co/papers/2612.12517) ⭐️ 5.5/10

Hugging Face Daily Papers 于 2026-12-09 收录论文《Speak Early, Commit Late》，提出 Sophon-Realtime v2：单个 27B 全双工音频语言模型跑在一张 GPU 上，把「主播（anchor）」和「私人推理（EP）」拆成两条路径。主播按从句逐段开口，边读已经到达的推理结果；EP 只从用户音频里私下推理，不出声。作者用一套承诺策略约束主播：可以自由说话，但不能说出结论或具体数字，因为话一旦被听到就只能撤回。目前仅有摘要节选，没有代码、checkpoint、评测数据，也没有首字延迟或准确率的对比基线；页面显示 46 个赞。

rss · Hugging Face Daily Papers · 12月9日 00:00

**「为什么重要」** 语音助手必须在一秒内开口，难题却要几秒推理，这与流式 agent 输出面对的是同一组矛盾：首字延迟对不可撤回的正确性。论文把「何时允许落定」做成显式策略，而不是只靠调延迟。是否真能同时保住延迟和正确率，现有材料还无法判断。

**「可关注」** 可关注：把「哪些内容可以先输出、哪些必须等推理到齐」写成独立的承诺策略，挂在输出通道上，而不是塞进模型的一次生成里。摘要没有给出策略如何判定、误承诺代价多少，落地前需要自己补评测。

**标签**: `#orchestration`, `#eval`, `#full-duplex-voice`, `#streaming-latency`, `#commitment-policy`

---

<a id="item-agent-engineer-10"></a>
### [ZGCM-1.5-27B 全开放后训练研究](https://huggingface.co/papers/2612.09708) ⭐️ 5.5/10

Hugging Face Daily Papers 收录一项 27B agent 模型研究，提出一种「benchmaxxing」做法：用公开基准诊断能力缺口，再在新建、经污染筛查的可执行任务上做后训练。作者称 ZGCM-1.5-27B 基于 Qwen3.8-27B 构建，通过 Environment-Task RSI 把模型失败案例迭代转换为新任务与环境，并收集验证通过的成功轨迹，任务覆盖软件工程、终端操作、科研与专业工作流。据摘要，分布内评测上它超过 Ornith-1.5-122B 和 Nex-N2.5-397B，并在多数基准上高于公开的 GLM-5.2 分数；在 ALE、OfficeQA-Pro V2 等留出的分布外基准上与 GLM-5.2 相当。这些均为作者自述，条目仅有摘要，未附代码、模型链接、架构细节与具体数字，日榜显示 46 次赞同。

rss · Hugging Face Daily Papers · 12月9日 00:00

**「为什么重要」** 它把评测和训练接成一条链：基准只用来找缺口，真正喂给训练的是新造的可执行任务和验证过的轨迹。这套失败转任务的循环对做 agent harness 的人有参考价值，但结论目前只有摘要级证据支撑。

**「可关注」** 可关注：把失败轨迹转成可执行任务与环境、只保留验证通过轨迹这条流程，能否在自己环境里跑起来，卡点在任务与验证器的构造成本，而不在训练本身。

**标签**: `#eval`, `#post-training`, `#coding-agent`, `#orchestration`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [OpenAI 用 Codex 协调漏洞响应](https://openai.com/index/vulnerability-response-with-ai) ⭐️ 6.8/10

OpenAI 发布博客，介绍用 Codex 协调漏洞响应、评估软件产品风险，并在补丁可用前测试防御。原文只有一段概述，没有模型版本、响应耗时、漏洞数量或流程指标。材料不足以判断覆盖范围和实际效果。

rss · OpenAI Blog · 12月8日 18:00

**「为什么重要」** 漏洞响应要在补丁前判断影响并验证防御。OpenAI 披露 Codex 参与这条流程，但未说明复盖范围和效果。

**「可关注」** 可关注：Codex 在漏洞响应中的协调、风险评估与补丁前防御测试；原文未给出可复现的流程细节。

**标签**: `#product`, `#lab`, `#policy`

---

<a id="item-ai-daily-2"></a>
### [GitHub 推出 gh secure CLI 扩展](https://blog.github.com/security/secure-your-repository-in-two-minutes-gh-secure/) ⭐️ 5.8/10

GitHub Security Lab 发布免费 GitHub CLI 扩展 gh secure，检查仓库已开启哪些安全设置，并帮你补齐缺失项。覆盖五项：分支保护、私有漏洞报告、带推送保护的密钥扫描、Dependabot 告警与安全更新、CodeQL 代码扫描。使用需公开仓库的管理员权限，安装 \`gh extension install GitHubSecurityLab/gh-secure\` 后运行 \`gh secure --yes\`；加 \`--dry-run\` 可先预览全部改动而不应用。工具只改仓库设置，不动源码；仓库已有生效 rulesets 时，它会先警告再启用旧版分支保护，避免静默叠加规则。

rss · GitHub Blog · 12月8日 20:06

**「为什么重要」** 这五项对应的是已有先例的失败模式：2021 年 PHP 源码被推入后门提交、Uber 员工把访问密钥发到公开 GitHub、Equifax 在补丁发布数月后仍未升级 Struts。文章也点明边界：CodeQL 告警默认不阻断合并，Dependabot 开的修复 PR 仍需人工评审、测试、合并和部署。

**「可关注」** 可关注：把 \`gh secure --dry-run\` 加进新仓库或 fork 的初始化流程，先看它打算改哪些设置再决定是否加 \`--yes\`。

**标签**: `#product`, `#industry`, `#security`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Themby 上架国区 送 5 个永久 Pro 码](https://www.v2ex.com/t/1263163#reply20) ⭐️ 5.0/10

Themby 是支持 Emby、Jellyfin、WebDAV 的 iOS / macOS 播放器，已上架国区 App Store，另有 Android 端。免费版每月可播放 15 次，媒体服务器数量不限；永久 Pro 为 ¥38 一次性买断，iOS / macOS 通用。作者在 V2EX 放出 5 个永久 Pro 兑换码，先到先得：RL6FXM8AJNTJ4TJM7T、M3PLAEJ4FM686AY4RR、47HNWKJA4FXAKAHHAW、MNMX673P4AMA7NLNPY、X3LYXPHK7Y8ARP86W7。兑换路径为 App Store 右上角头像 → 兑换充值卡或代码；若未立即生效，在 App 内点「恢复购买」。

rss · V2EX Hot · 12月8日 12:32

**「为什么重要」** 兑换码只放 5 个，换到即为永久 Pro，不走订阅。免费版每月 15 次播放，可以先按自己实际用量试，再决定是否花 ¥38 买断。

**「可关注」** 可关注：仅限国区 App Store，兑换码一次性使用、先到先得；Pro 买断且 iOS / macOS 通用，适合已有自建 Emby / Jellyfin 库、播放频次不高的轻度用户。

**标签**: `#promo`, `#coupon`, `#limited-free`, `#free-tier`

---
{% endraw %}
