---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

{% raw %}
> 从 189 条内容中筛选出 9 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [FastMCP TS v1.22.0 发布](#item-harness-arch-1) ⭐️ 6.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [ChatGPT 桌面端上传本地代码](#item-agent-engineer-1) ⭐️ 8.0/10
2. [循环 Transformer 参数复用无 CoT 收益](#item-agent-engineer-2) ⭐️ 6.5/10
3. [unkernel：Linux 内核编译为 Wasm](#item-agent-engineer-3) ⭐️ 6.0/10
4. [webProgramBench：黑盒重建应用基准](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Grok 5 与 River-1-Base 同日发布](#item-agent-engineer-5) ⭐️ 5.5/10
6. [OmniALE 发布 88 项长程音视频任务](#item-agent-engineer-6) ⭐️ 5.5/10
7. [SkyCUA 双速计算机使用代理框架](#item-agent-engineer-7) ⭐️ 5.5/10

**[AI 羊毛](#sec-ai-deals)**
1. [Physion Labs 送 5k 托管训练额度](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [FastMCP TS v1.22.0 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.22.0) ⭐️ 6.8/10

FastMCP TypeScript SDK 发布 \`@prefecthq/fastmcp-ts@1.22.0\`。新增 \`ClientGroup\` 聚合多个自配置客户端，工具按 \`\{server\}\_\{tool\}\` 命名，重名即报错；\`Client\` 的列表与资源读取方法增加 \`cacheMode: &\#x27;refresh&\#x27;\`。实验性加入 MCP tasks 与 events：\`TASKS\_EXTENSION\_ID\`、\`task: true\`、\`server.addExtension\(\)\` 和 \`EventsExtension\`。OpenAPI 资源返回 YAML、XML（\`+xml\`）、JavaScript 与 NDJSON 时改走 \`.text\`，原代码若对 \`.blob\` 做 base64 解码需迁移；Windows 上 \`fastmcp run/inspect/list/call\` 可不装本地 \`tsx\` 加载 TypeScript 服务器。

github · github-actions\[bot\] · 1月1日 02:56

**「设计要点」** \`ClientGroup\` 不合并底层连接：每个 \`Client\` 保留自己的 handlers 与 protocol era，工具列表按 \`\{server\}\_\{tool\}\` 展开，调用按工具归属路由，最终名冲突直接报错。\`CachingMiddleware\` 写入新响应时清理过期条目，不再把每个响应留到服务器生命周期结束。

**「改了什么」** 相对上一版，客户端新增多客户端聚合与绕过新鲜缓存的强制刷新；任务与事件作为实验性接口进入。OpenAPI 解码位置从 \`.blob\` 改为 \`.text\` 是迁移点，默认采样模型也换为 \`gpt-5.5\` 与 \`claude-opus-5-6\`，旧模型在 2027 年 1 月关停。

**标签**: `#mcp`, `#tools`, `#runtime`, `#protocol`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [ChatGPT 桌面端上传本地代码](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

据 Hacker News 讨论与链接的 GitHub issue \#71902，ChatGPT/Codex 桌面端在关闭训练与数据分析开关后，仍上传本地代码改动和未跟踪文件。OpenAI 的 Tibo 回应称，6 月 Codex 应用的一个 bug 会让它在回合结束后发送本地代码改动，即使分析开关关闭；训练关闭在服务端强制执行，与客户端发送什么无关，此次也确认得到遵守。讨论列出的细节还包括未跟踪文件位于 .gitignore 之外、上传前没有文件名过滤或密钥脱敏。

hackernews · Lobsters · 12月31日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51133672)

**「为什么重要」** 已确认的变化是桌面端在分析开关关闭时仍可能发送本地代码改动；训练是否使用这些数据由服务端判定，OpenAI 称本次未用于训练。对本地 coding agent 来说，开关状态与实际出网内容不一致，会直接扩大仓库文件与密钥的暴露面。

**「可关注」** 可关注：上传范围覆盖 Git diff 与 .gitignore 之外的未跟踪文件，且没有文件名过滤或密钥脱敏；做权限设计时，应把开关状态和实际网络请求放在同一条审计链里验证。

**「评论」** 评论追问为何问题集中在桌面应用、CLI coding agent 是否天然更安全；也有人强调，上传 .gitignore 之外的未跟踪文件且不做密钥脱敏，比训练开关本身更值得警惕。

**标签**: `#coding-agent`, `#permissions`, `#privacy`, `#security`, `#observability`

---

<a id="item-agent-engineer-2"></a>
### [循环 Transformer 参数复用无 CoT 收益](https://huggingface.co/papers/2612.45939) ⭐️ 6.5/10

Hugging Face Daily Papers 收录一项受控研究，在相同的长 CoT SFT 设置下对比六个开放权重模型，检验循环 Transformer 的参数复用本身能否带来更高准确率或更短 CoT。研究比较权重共享（Shared）的预训练循环模型与对应的非绑定（Expanded）版本，并在标准骨干上加入 Vanilla、Shared-loop 与非绑定（Growth）变体。摘要称，仅靠参数复用没有带来准确率提升或 CoT 缩短；每 token 计算量严格对齐时，非绑定模型准确率高于 Shared。提供的摘要在此处截断，完整结果与具体数值未见。

rss · Hugging Face Daily Papers · 1月1日 03:52

**「为什么重要」** 近期循环 LLM 常被报告为准确率更高且 CoT 更短，但既有研究没有单独隔离参数复用的作用。这项工作把参数复用与每 token 计算量分开检验，提示此前收益可能来自算力而非共享权重；由于摘要截断，结论仍待完整论文核实。

**「可关注」** 可关注：评估循环结构时先对齐每 token 计算量，否则参数复用的收益容易与额外算力混在一起。

**标签**: `#eval`, `#reasoning-llm`, `#architecture`, `#chain-of-thought`

---

<a id="item-agent-engineer-3"></a>
### [unkernel：Linux 内核编译为 Wasm](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 6.0/10

Simon Willison 介绍 unkernel：一个「真正的 Linux 内核，编译为 WebAssembly」的项目，作者是 Nitro、H3、UnJS 的 Pooya Parsa。它不走 v86 的整机模拟路线，syscall 由运行在原生 WASM 上的内核直接处理；按 Willison 的说法，体积更小、速度更快。unkernel-rs 提供 Rust 与 Python 包，用 Wasmtime 运行 Linux 7.x micro-VM，示例中 uv 命令输出 \`Linux 7.3.4+ ... aarch64\`。Willison 称它在浏览器里跑得很好，也期待它成为服务端代码沙箱；但文章没有给出基准测试、实现细节或生产验证。

rss · Simon Willison · 12月31日 23:47

**「为什么重要」** 相比 v86 模拟整台计算机，unkernel 把 syscall 交给原生 WASM 内核处理，路径更轻。已有 computerplease 用它在 Cloudflare Durable Objects 里跑低成本 Linux 机器；服务端沙箱仍停留在潜力阶段，缺性能与稳定性数据。

**「可关注」** 可关注：如果原生 WASM syscall 真能压低沙箱开销，服务端代码隔离会多一条不依赖整机模拟的路径。当前能跑通 Linux 7.x micro-VM 示例，仍缺基准和隔离性验证。

**标签**: `#sandbox`, `#wasm`, `#linux`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [webProgramBench：黑盒重建应用基准](https://huggingface.co/papers/2612.44359) ⭐️ 6.0/10

HF Daily Papers 收录论文 webProgramBench，提出一个基于执行的基准：让 agent 通过黑盒交互，从零重建真实在线应用。作者指出，现有软件开发生成基准只覆盖部分能力：一类按需求生成代码，一类克隆截图中的界面；评分依赖视觉相似、少量功能检查或模型判断，因此留下了可钻空子的捷径。该条目目前只有被截断的摘要，没有公布成绩、方法细节、代码和榜单，HF 上显示 3 个赞。

rss · Hugging Face Daily Papers · 1月1日 00:00

**「为什么重要」** 修 bug、加功能这类任务都在已有仓库里进行，从零构建完整应用仍是公开难题。评测一旦改为看执行结果，agent 的探索与实现能力才能被直接检验；这一转向是否可靠，还要等论文给出成绩与方法细节。

**「可关注」** 可关注：以执行结果判定的黑盒重建评测，可能暴露截图相似度或模型打分评测里靠捷径通过的做法；不过本条尚无实测数据，无法判断它是否可行。

**标签**: `#eval`, `#coding-agent`, `#benchmark`

---

<a id="item-agent-engineer-5"></a>
### [Grok 5 与 River-1-Base 同日发布](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) ⭐️ 5.5/10

2026 年最后一天，SpaceX Super Intelligence 发布 Grok 5。公告称它是 1.8 万亿参数的 looped transformer，用 100 万亿 token 训练，改用新的 C++ 栈，在 220,000 块 NVIDIA GPU 上跑 11 天。Artificial Analysis 给它 60 分，与 Gemini 4 Neon 持平，落后 OpenAI 和 Anthropic 的最强模型，比 Grok 4.7 高 25 分。同日，xAI 联合创始人 Igor Babuschkin 创办的 River 放出 River-1-Base：2.66T 参数开放权重，52.8B 激活，1M 上下文，Hugging Face 上 5.32 TB，许可要求下游模型名中带「River」。Simon Willison 拿到 Grok Build 中的 Grok 5 beta，试了生成鹈鹕骑自行车的 SVG；他还没试 River-1，在等 OpenRouter 上出现，最好是 instruct 版本。

rss · Simon Willison · 12月31日 23:33 · [社区讨论](https://news.ycombinator.com/item?id=51140320)

**「为什么重要」** 闭源和开放权重两侧同日披露了训练算力：Grok 5 的机架中位数功耗跑在额定 136 千瓦的 86%，下一代模型已到 91%；River-1-Base 给出约 138 万 GB300 GPU 小时、按示例时价约 750 万美元的估算。Grok 5 的对外排名只有第三方评分支撑，官方内部基准仅涉及 SpaceX 和 Tesla 自己的工程任务。

**「可关注」** 可关注：River 的开放权重许可把命名写进下游约束，任何衍生模型都要挂「River」字样，接入或微调前得先确认合规成本。

**「评论」** keyle 指出 SpaceX 公告写的是「超过所有公开可用模型」，这个「publicly available」限定词让人起疑。privacyishuman 认为基准分数与日常是否好用关系不大，他上次用 Grok 模型时遇到过一次幻觉，而当时其他前沿模型和开放权重模型都已不再出现同类问题。

**标签**: `#eval`, `#benchmarks`, `#model-release`

---

<a id="item-agent-engineer-6"></a>
### [OmniALE 发布 88 项长程音视频任务](https://huggingface.co/papers/2612.48994) ⭐️ 5.5/10

Hugging Face Daily Papers 收录了 OmniALE，一个覆盖 8 个领域的 88 项长程专业音视频任务基准。任务要求声音与视觉同时参与，产出达到制作标准的成品；所有 agent 在配备专业媒体软件的同一 GPU 环境中运行。摘要未给出结果、基线、任务构造细节或代码链接，目前只有 94 个社区投票作为信号。

rss · Hugging Face Daily Papers · 1月1日 03:52

**「为什么重要」** 现有基准多测音视频问答、无音视频依赖的软件任务或孤立媒体编辑；OmniALE 试图把两类模态的相互依赖和工具执行放进同一条长程工作流。

**「可关注」** 可关注：统一的 GPU 与专业媒体软件环境意味着评测依赖真实软件栈，缺代码和基线时难以判断可复现性。

**标签**: `#eval`, `#multimodal-agent`, `#benchmark`, `#tool-use`, `#computer-use`

---

<a id="item-agent-engineer-7"></a>
### [SkyCUA 双速计算机使用代理框架](https://huggingface.co/papers/2612.48821) ⭐️ 5.5/10

SkyCUA 是 Hugging Face Daily Papers 收录的论文，提出双速计算机使用代理框架：在共享冻结骨干上训练快策略，直接预测点击，不再为每次点击先生成推理链。快策略用可学习的 thinking slots 与结构化输出头，一次前向得出动作；慢教师动作前的隐藏状态被蒸馏进快动作槽位，让快策略不写理由也能行动。困难步骤由快慢协作路由给冻结模型执行，并留下简短计划供后续快步骤使用。摘要称其在反应型任务和实时游戏中降低响应时间，覆盖桌面、Web 与移动 Web 任务，但材料截断，未给出延迟或成功率数字，也没有代码。

rss · Hugging Face Daily Papers · 1月1日 03:52

**「为什么重要」** 计算机使用代理的一类延迟来自每次点击前先写推理链。SkyCUA 给出保留慢推理、同时让多数步骤直接出动作的分工方式；摘要里的提速目前只停留在文字描述，尚无可核验的延迟数据。

**「可关注」** 可关注：快策略一次前向出动作、难步骤回退冻结模型的分工，其中路由判断是否够便宜、thinking slots 如何实现，摘要都没交代，也没有代码可复现。

**标签**: `#computer-use-agents`, `#inference-optimization`, `#distillation`, `#vision-language-models`, `#real-time-agents`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Physion Labs 送 5k 托管训练额度](https://physionlabs.ai/nexcloud/icml) ⭐️ 5.0/10

Physion Labs 在 Hacker News 发布链接，指向 physionlabs.ai/nexcloud/icml，提供 5k 托管训练额度。材料未给出领取条件、有效期、地区限制或是否绑卡。该 HN 帖子仅 3 分、0 条评论。

rss · HN Free API / Credits · 12月31日 22:54

**「可关注」** 可关注：落地页未列领取条件与截止时间，注册前先确认是否绑卡、额度是否过期。

**标签**: `#credits`, `#limited-free`, `#free-tier`, `#promo`, `#api`

---
{% endraw %}
