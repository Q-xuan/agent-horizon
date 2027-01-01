---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

{% raw %}
> 从 174 条内容中筛选出 10 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [FastMCP TS 1.22.0 发布](#item-harness-arch-1) ⭐️ 7.3/10
2. [EveryInc compound-engineering 插件上榜](#item-harness-arch-2) ⭐️ 5.0/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [ChatGPT 桌面端被指绕过隐私开关](#item-agent-engineer-1) ⭐️ 7.5/10
2. [Grok 5、River-1-Base 发布](#item-agent-engineer-2) ⭐️ 6.0/10
3. [unkernel 将 Linux 内核编为 WASM](#item-agent-engineer-3) ⭐️ 6.0/10
4. [OmniALE：88 项长程音视频任务基准](#item-agent-engineer-4) ⭐️ 6.0/10
5. [SkyCUA 双速框架压缩点击延迟](#item-agent-engineer-5) ⭐️ 6.0/10
6. [HF 论文：参数复用不缩短思维链](#item-agent-engineer-6) ⭐️ 6.0/10
7. [WoRV-0：9B 机器人控制 VLM](#item-agent-engineer-7) ⭐️ 5.5/10

**[AI 羊毛](#sec-ai-deals)**
1. [MAGI-2.5 发布，参考图限时免费](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [FastMCP TS 1.22.0 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.22.0) ⭐️ 7.3/10

FastMCP TypeScript SDK @prefecthq/fastmcp-ts 1.22.0 发布。新增 \`ClientGroup\` 聚合多个自配置 \`Client\`，保留各客户端的 handlers 与协议版本，工具名为 \`\{server\}\_\{tool\}\` 并按归属路由，重名报错；\`resolveTool\(\)\` 返回所属客户端，技能接口可跨服务器；\`Client\` 的列表与资源读取 API 新增 \`cacheMode\`，\`&\#x27;refresh&\#x27;\` 强制向服务器刷新。OpenAPI 迁移后，YAML、\`+xml\` 类型、JavaScript、NDJSON 响应体从 \`.text\` 读取并按声明 charset 解码，默认 UTF-8，SVG 与无法解码的仍走 \`.blob\`。Windows 上 \`fastmcp run\`、\`inspect\`、\`list\`、\`call\` 无需本地 \`tsx\` 即可加载 TypeScript 服务器；tasks 与 events 进入实验性支持。

github · github-actions\[bot\] · 1月1日 02:56

**「设计要点」** \`ClientGroup\` 在客户端层做多服务器聚合，按工具归属路由，并让每个 \`Client\` 维持独立 handlers 与协议版本。服务端通过 \`server.addExtension\(\)\` 提供 MCP 协议扩展，\`EventsExtension\` 发布事件，\`task: true\` 让工具后台运行并由客户端轮询，\`ctx.signal\` 在客户端取消时中止。

**「改了什么」** 相对上一版，客户端新增多服务器 \`ClientGroup\` 与强制刷新缓存的控制；OpenAPI 文本类响应从 \`.blob\` 改到 \`.text\`，依赖 base64 解码的客户端需改读 \`.text\`。补丁修复覆盖 \`CachingMiddleware\` 清理过期响应、\`MultiServerClient\` 服务器名前缀串线、\`NaN\`/\`Infinity\` 参数静默变 \`null\`、\`oauthProxy\` 登录失败，以及 Windows 下 \`goose\` 配置路径与无 \`tsx\` 运行；采样适配器默认模型换为 \`gpt-5.5\` 与 \`claude-opus-5-6\`，旧模型将下线。

**标签**: `#mcp`, `#tools`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [EveryInc compound-engineering 插件上榜](https://github.com/EveryInc/compound-engineering-plugin) ⭐️ 5.0/10

EveryInc 的 compound-engineering 插件合集登上 GitHub Trending。仓库自带 34 个 skills，面向 Claude Code、Codex、Cursor 等 14 个 agent host。工作流被组织成一个循环：brainstorm → plan → build → review → 捕获本次学到的经验，让每一次改动沉淀下来的知识写在下一轮能读到的位置。榜单条目只给出仓库简介，没有版本号、代码路径或限制条件。

rss · GitHub Trending Daily · 1月1日 03:28

**「设计要点」** 把技能包和跨轮次的记忆沉淀绑成一个固定循环，是本条唯一可确认的设计；经验写回哪里、如何被下一个任务读取，简介里没有说明。

**标签**: `#planning`, `#memory`, `#tools`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [ChatGPT 桌面端被指绕过隐私开关](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 7.5/10

一份报告称，ChatGPT/Codex 桌面端在关闭训练与分析数据后，仍会上传本地代码和未跟踪文件；复现用了 .env.local 等合成文件，报告指向 GitHub issue openai/codex\#71902。OpenAI 的 Tibo 回应称，训练关闭由服务端强制执行并已确认得到遵守，但承认 6 月一个 bug 曾在分析数据关闭时，把一轮对话后的本地代码变更发回服务器。影响面向 Codex 桌面端用户，尤其是工作区含密钥或未跟踪文件的人；当前版本是否仍有同样行为、修复状态如何，材料没有完整说明。

hackernews · Lobsters · 12月31日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51133672)

**「为什么重要」** 对做 coding agent harness 的人，这是一份能定位到 issue 的权限与遥测边界案例：隐私开关是否生效，取决于服务端约束和客户端实际发送行为是否一致。材料能确认的只是 6 月曾出现发送本地变更的 bug；当前版本是否仍受影响、是否已修复，并未说明。

**「可关注」** 可关注：报告把未跟踪文件和缺少密钥脱敏列为上传范围，说明桌面端 agent 的隐私承诺不能只看开关状态，还要审计客户端实际发送内容与服务端强制策略。

**「评论」** 评论区对风险本身基本认同：amluto 指出 .env.local 等未跟踪文件也在上传范围，且没有文件名过滤或密钥脱敏。otsaloma 追问为何问题集中在桌面应用、CLI coding agent 是否天然更安全；minimaxir 贴出 Tibo 的回应，强调训练关闭由服务端执行。

**标签**: `#coding-agent`, `#permissions`, `#harness`, `#observability`

---

<a id="item-agent-engineer-2"></a>
### [Grok 5、River-1-Base 发布](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) ⭐️ 6.0/10

2026 年 12 月 31 日，SpaceX Super Intelligence 发布闭测中的 Grok 5，River 同日发布开放权重 River-1-Base。Grok 5 为 1.8 万亿参数循环 Transformer，用 100 万亿 token 训练，称在 22 万块 NVIDIA GPU 上训练 11 天；内部基准称其在 SpaceX 与 Tesla 工程基准上超过所有公开模型，Artificial Analysis 给 60 分，与 Gemini 4 Neon 持平，比 Grok 4.7 高 25 分。River-1-Base 总参数 2.66 万亿、激活 52.8B、上下文 1M，4 人团队约 60 天在 GB300 上完成，消耗约 138 万 GB300 GPU 小时，按 5.45 美元/小时估算约 750 万美元。其 Hugging Face 权重为 5.32 TB，开放权重许可证要求下游模型名称明显带有「River」；Simon Willison 尚未实际试用两款模型。

rss · Simon Willison · 12月31日 23:33 · [社区讨论](https://news.ycombinator.com/item?id=51140320)

**「为什么重要」** 同一天，闭源前沿实验室和开放权重实验室都披露训练算力与成本细节，这类透明度少见。Grok 5 的性能主要来自实验室自报基准，第三方 Artificial Analysis 分数则把它放在 Gemini 4 Neon 同一档。

**「可关注」** 可关注：River-1-Base 的开放权重许可证要求下游模型名称明显带有「River」，做下游模型发布或选型时要先核对这条命名限制。

**「评论」** 评论对榜单与日常可用性的差距存疑：有人提到自己上次试用 Grok 时遇到幻觉，而当时其他前沿模型已没有这个问题，认为不实际试用很难判断。许可证要求下游模型名带「River」也被拿来调侃。

**标签**: `#eval`, `#open-weights`, `#model-release`, `#licensing`

---

<a id="item-agent-engineer-3"></a>
### [unkernel 将 Linux 内核编为 WASM](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 6.0/10

Simon Willison 在 2026 年 12 月 31 日的短记里提到新开源项目 unkernel，作者是 Nitro、H3 与 UnJS 的维护者 Pooya Parsa。项目自称「a real Linux kernel, compiled to WebAssembly」，syscall 直接交给以原生 WASM 运行的内核处理，比 v86 模拟整台机器更小更快。项目 11 月发布，已有不少开发活动；unkernel-rs 提供 Rust 与 Python 包，用 Wasmtime 运行 Linux 7.x 微虚拟机，Willison 用 \`uv\` 一行命令跑出内核 7.3.4+、架构 aarch64。浏览器里已经可用，服务端代码沙箱仍是他的期待，这篇短记没有给出基准测试或架构细节；Steve Faulkner 的 computerplease 已用它，在 Cloudflare Durable Objects 里运行低成本 Linux 机器。

rss · Simon Willison · 12月31日 23:47

**「为什么重要」** 对需要执行不可信 agent 生成代码的 harness，这提供了 v86 整机模拟之外的一条更轻路径：内核是原生 WASM，syscall 不走整机仿真。但浏览器可用不等于服务端沙箱安全可用，隔离强度和开销尚无数据。

**「可关注」** 可关注：unkernel 直通 syscall 的隔离边界有多硬、开销有多低，现有材料只有一条 \`uname\` 输出和浏览器体验，服务端沙箱要靠后续基准与审计补齐。

**标签**: `#sandbox`, `#wasm`, `#permissions`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [OmniALE：88 项长程音视频任务基准](https://huggingface.co/papers/2612.48994) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 Omni Agents&\#x27; Last Exam（OmniALE）。该基准包含 88 项长程专业音视频任务，覆盖 8 个领域，要求声音与视觉同时参与，才能交付可直接用于生产的产物。所有智能体都在统一的 GPU 环境中运行，环境中配有专业媒体软件。现有基准主要考察音视频问答、不需要音视频协同的软件任务或孤立媒体编辑，作者认为它们没有覆盖实际工作流中的相互依赖决策与制作标准。所给摘要在此处截断，未包含任务结果、基线、指标或代码链接；该条目在 HF Daily Papers 获得 94 次点赞。

rss · Hugging Face Daily Papers · 1月1日 03:28

**「为什么重要」** 长程专业音视频工作流要求智能体同时理解声音与画面，并在专业媒体软件中执行工具调用。这类任务比音视频问答和孤立剪辑更接近真实制作流程。由于尚无结果与基线，这个基准能否区分不同智能体的能力，目前仍未得到证实。

**「可关注」** 可关注：该基准把环境固定为统一的 GPU 环境与专业媒体软件，后续需要确认环境可复现性、任务难度校准与评分标准；现有材料还没有给出这些信息。

**标签**: `#eval`, `#agents`, `#benchmark`, `#multimodal`, `#long-horizon`

---

<a id="item-agent-engineer-5"></a>
### [SkyCUA 双速框架压缩点击延迟](https://huggingface.co/papers/2612.48821) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 SkyCUA，提出一套快慢双速的 computer-use 智能体框架，共享同一个冻结骨干模型。它用学习到的 thinking slots 和结构化动作头，让快策略在一次前向里直接预测点击；再把慢教师模型在动作前的隐状态蒸馏进快策略的动作槽，使快策略不必生成推理链也能行动；遇到困难步骤，则交给冻结模型执行，并留下短计划供后续快步骤使用。摘要称该框架在反应式任务和实时游戏中缩短响应时间，但条目正文在“across desktop, web, and mobile web tasks, it consist…”处截断，未给出基准数据、延迟数字或代码链接，因此具体的提速幅度仍待核实。该条目当前获得 48 个赞。

rss · Hugging Face Daily Papers · 1月1日 03:28

**「为什么重要」** 每一步操作都先生成推理链，是 computer-use 智能体延迟的主要来源。SkyCUA 把“快速直觉”和“慢速推理”拆开，只在困难步骤调用冻结模型。这是架构层面的改动，收益目前只有论文自述，尚无第三方复现。

**「可关注」** 可关注：蒸馏目标选在动作前的隐状态，而非推理文本，等于把教师模型的判断压进动作头。工程上要弄清的是快慢路由按什么信号判定，以及误判到慢路径之外时的错误率；这些细节在截断的摘要里都看不到。

**标签**: `#coding-agent`, `#orchestration`, `#eval`, `#latency`

---

<a id="item-agent-engineer-6"></a>
### [HF 论文：参数复用不缩短思维链](https://huggingface.co/papers/2612.45939) ⭐️ 6.0/10

一篇 Hugging Face Daily Papers 收录的论文在六个开放权重模型上做受控对比，统一采用 long-CoT SFT 设置。实验比较权重共享的循环预训练模型（Shared）与不共享权重的对应版本（Expanded），并在标准骨干上加入 Vanilla、Shared-loop 和不共享权重的 Growth 变体。结果显示，仅靠参数复用既没有提升准确率，也没有缩短思维链；每 token 计算量严格匹配后，不共享权重模型的准确率高于 Shared。当前只能看到摘要，原文细节尚未核实。

rss · Hugging Face Daily Papers · 1月1日 03:28

**「为什么重要」** 这项对比把参数复用从循环结构与训练设置中单独拆出来，直接检验“循环模型更准、CoT 更短”的说法。对推理模型评测有方法上的参考价值，但材料只覆盖模型架构实验，不能据此判断 agent harness 会受什么影响。

**「可关注」** 可关注：比较循环 Transformer 时先对齐每 token 计算量，再判断参数复用是否带来收益。

**标签**: `#eval`, `#reasoning`, `#chain-of-thought`, `#model-architecture`

---

<a id="item-agent-engineer-7"></a>
### [WoRV-0：9B 机器人控制 VLM](https://huggingface.co/papers/2612.47164) ⭐️ 5.5/10

WoRV-0 是一个 9B 视觉语言模型，用仿真演示训练机器人在任务中记住不可见的证据、根据动作结果推断规则并执行控制。其数据引擎记录专家在每条演示中的观察、记忆与决策，动作接口 Adaptive Keypose 用文本描述如何移动以及何时请求反馈。在 RoboMME 零样本测试中，GPT-6 Astra 成功率为 92.1%，被评估的三个开放权重机器人控制 VLM 为 2.6%–18.5%。摘要称训练用了 401 H200 GPU 小时的监督训练，但摘要文本在此处截断，未给出 WoRV-0 自身成绩、代码或复现细节。

rss · Hugging Face Daily Papers · 1月1日 03:28

**「为什么重要」** 该工作用同一套仿真监督训练记忆、规则推断和动作控制三种能力，并给出 RoboMME 零样本对比，可作为机器人控制 VLM 的记忆与评测设计参考。它仍属于具身机器人场景，现有材料只到截断的摘要，尚不能确认方法在真实机器人上的表现或可复现程度。

**「可关注」** 可关注：Adaptive Keypose 把“怎么动”和“何时请求反馈”一起写进文本动作表示；动作接口因此不只是位移指令，也规定 agent 何时读取环境反馈。

**标签**: `#memory`, `#eval`, `#reasoning`, `#robotics`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [MAGI-2.5 发布，参考图限时免费](https://www.ifanr.com/1705670?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 5.0/10

Sand.ai 发布 MAGI-2.5 视频生成模型，国内 API 维持实时 0.5 元/秒、批量 0.3 元/秒。文中提到参考图片限时免费，但未给出免费额度、领取方式和截止日期。单次可生成 4–30 秒、1080p、25 FPS 有声视频，参考素材上限增至 70 个，最多 50 张图片。VidMuse、LibTV 已可体验。

rss · 爱范儿 · 12月31日 06:27

**「为什么重要」** 上一代 MAGI-2 的权重与推理代码已在前天开源；MAGI-2.5 维持原价，单次参考素材从 20 个增至 70 个。对需要多角色一致性和长镜头有声生成的创作者，可先在 VidMuse、LibTV 试用；免费额度和截止日未公布。

**「可关注」** 可关注：参考图片限时免费没有公布额度、领取方式或到期日；API 仍按实时 0.5 元/秒、批量 0.3 元/秒计费，Agent 拆分多镜头时成本会随调用次数放大。

**标签**: `#limited-free`, `#api`, `#open-source`

---
{% endraw %}
