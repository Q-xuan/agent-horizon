---
layout: default
title: "Horizon Summary: 2026-12-18 (ZH)"
date: 2026-12-18
lang: zh
---

{% raw %}
> 从 194 条内容中筛选出 15 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [MCP TypeScript SDK v2.6.0 发布](#item-harness-arch-1) ⭐️ 8.3/10
2. [ADK Python v1.40.0 加固](#item-harness-arch-2) ⭐️ 7.8/10
3. [OpenCode v2.6.0 发布](#item-harness-arch-3) ⭐️ 7.3/10
4. [openai/plugins 登上 GitHub 趋势榜](#item-harness-arch-4) ⭐️ 6.0/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Nemotron 3.5 微调成交接路由](#item-agent-engineer-1) ⭐️ 8.8/10
2. [Molmo 3 接入 vLLM 的移植记录](#item-agent-engineer-2) ⭐️ 7.8/10
3. [OpenCode v2.6.0 转向 Rune 原生客户端](#item-agent-engineer-3) ⭐️ 7.0/10
4. [公开 AI 基准的评分缺陷](#item-agent-engineer-4) ⭐️ 7.0/10
5. [Mistral 5 Nano 与 Flash 发布](#item-agent-engineer-5) ⭐️ 6.5/10
6. [Granite Switch 4.1.2 更新](#item-agent-engineer-6) ⭐️ 6.3/10
7. [LangChain 谈 agent 验证](#item-agent-engineer-7) ⭐️ 6.0/10

**[AI 日报](#sec-ai-daily)**
1. [OpenAI 发布全球选举后报告](#item-ai-daily-1) ⭐️ 6.3/10
2. [Copilot Fusion 如何挑选模型](#item-ai-daily-2) ⭐️ 6.3/10
3. [ACE Music v1 Flash 开源](#item-ai-daily-3) ⭐️ 5.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [ChatGPT Plus 美区半价 6 个月](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [MCP TypeScript SDK v2.6.0 发布](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.6.0) ⭐️ 8.3/10

MCP TypeScript SDK 发布 v2.6.0，新增三项实验性能力：按 SEP-3415 订阅服务端事件，支持轮询、push、webhook 三种通道（\#3209）；工具可返回 task，由客户端轮询（\#2782）；Skills 以 \`extensions: \[skills\]\` 方式提供服务，\`attach\(\)\` 被标记为 deprecated（\#3066）。发布说明只列出这三项实验性新增，修复与行为变更需查阅 server、client 与 node/middleware 三个包的 CHANGELOG。三项能力均标注实验性，说明中没有给出代码路径或迁移细节。

github · felixweinberger · 12月17日 19:00

**「设计要点」** 事件订阅在传输层留了轮询、push、webhook 三条路；长耗时工具改为返回 task 对象，由客户端轮询取结果。

**「改了什么」** 相对上一版增加事件订阅、可轮询的 task 型工具和 Skills 扩展三块能力；Skills 的接入方式从 \`attach\(\)\` 改为 \`extensions: \[skills\]\` 声明。

**标签**: `#mcp`, `#tools`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [ADK Python v1.40.0 加固](https://github.com/google/adk-python/releases/tag/v1.40.0) ⭐️ 7.8/10

google/adk-python 发布 v1.40.0，以安全加固为主。YAML agent 配置封禁 yaml/ruamel 反序列化入口、内部 ADK 开关、核心依赖执行 gadget 和私有内置工具名，CLI 校验 app\_name 与 Dockerfile ENV/literal 值中的换行并把 RUN/CMD 改成 exec 形式，旧版 v0 events.actions 的 unpickle 收紧到 ADK、Pydantic 与标准库白名单。依赖改为 authlib&gt;=1.9.1,&lt;2、opentelemetry-api/sdk &lt;=1.45.2，LiteLLM 代理文件上传限制在已配置 proxy endpoint 且未知时 fail closed，RestApiTool、OpenAPIToolset、load\_web\_page 等工具默认阻断 SSRF，内网访问需 allow\_private\_network\_access 显式开启。

github · gao-yuhan · 12月18日 01:52

**「设计要点」** 权限模型默认拒绝：工具层对 SSRF 默认阻断内网，需显式 opt-in；LiteLLM 代理上传在 proxy endpoint 未知时 fail closed；旧会话 unpickle 走显式类型白名单，数据库会话在 StaticPool 下关闭 pool\_reset\_on\_return。

**「改了什么」** 相对 v1.39.1，新增将 ADK session ID 以 x-litellm-session-id 转发到 LiteLLM Proxy，同时保留调用方的 correlation header 和 body 字段；Gemini 侧移除过时的 1.x/2+ 模型 ID 检查，Gemini 4+ 与未编号当前模型改发 ThinkingLevel.HIGH/MEDIUM，并开启服务端内置工具与函数工具组合调用。此外补上 BigQuery SQL 注入防护与 WriteMode.PROTECTED 会话匿名数据集约束、Spanner database\_id 语法校验和 ExecuteBashTool 整 token 白名单，并修复 context-cache 对拒绝模型的重试及 StaticPool 并发内存 SQLite 回滚。

**标签**: `#permissions`, `#sandbox`, `#tools`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [OpenCode v2.6.0 发布](https://github.com/anomalyco/opencode/releases/tag/v2.6.0) ⭐️ 7.3/10

anomalyco/opencode 发布 v2.6.0，桌面端与内置 Web UI 从 Electron/SolidJS 迁到 Rust/Rune，启动时不再加载 Chromium。新版本提供实验性 Psychoscript GUI 插件：纯 JavaScript \`.js\` 加 \`plugin.toml\` 清单，沿用内置 browser、terminal、review 插件契约，安装后需批准权限，可用 \`--plugin-hot\` 热重载。子代理默认嵌套层级从 1 提到 2，本地会话可直接创建并给其他会话发消息；1M 上下文 Claude 模型约 367k token 自动压缩，直连 OpenAI API 的 GPT-6.1+ Sol/Terra 上限为 500k。升级要注意 GUI 插件导入路径改为 \`@opencode/plugin/gui-experimental/\*\`，\`GET /api/plugin/gui\` 只返回本地路径。

github · github-actions\[bot\] · 12月17日 08:44

**「设计要点」** 桌面端与内置 Web UI 统一运行在 Rust/Rune 上，GUI 插件沿用内置 browser、terminal、review 插件的契约。插件以 \`.js\` 文件和 \`plugin.toml\` 清单分发，权限需显式批准，\`--plugin-hot\` 负责热重载。

**「改了什么」** 桌面端移除 Electron/SolidJS，改为 Rust/Rune，桌面更新改为应用已校验的二进制增量；GUI 插件迁移到 Psychoscript，导入路径从 \`@opencode/plugin/gui\*\` 改为 \`@opencode/plugin/gui-experimental/\*\`，\`GET /api/plugin/gui\` 只返回本地路径。子代理默认嵌套层级由 1 提到 2，本地会话可直接创建并给其他会话发消息；自动压缩阈值对齐官方：1M 上下文 Claude 模型约 367k token，直连 OpenAI API 的 GPT-6.1+ Sol/Terra 为 500k。

**标签**: `#tools`, `#permissions`, `#runtime`

---

<a id="item-harness-arch-4"></a>
### [openai/plugins 登上 GitHub 趋势榜](https://github.com/openai/plugins) ⭐️ 6.0/10

GitHub 趋势榜收录 openai/plugins，它是 Codex 插件的示例集合。每个插件放在 plugins/ 下的独立目录，必须有 .codex-plugin/plugin.json 清单，并可附带 skills/、.app.json、.mcp.json，以及插件级的 agents/、commands/、hooks.json、assets/ 等。默认 marketplace 位于 .agents/plugins/marketplace.json，指向标准 plugins/ 目录；原文提到，使用 API key 登录的用户另有独立的 marketplace，但内容已被截断。仓库没有版本号、Release 或变更说明，目前只能视为一条目录结构信号。

rss · GitHub Trending Daily · 12月18日 01:54

**「设计要点」** 扩展面按文件类型拆分声明：清单固定为 .codex-plugin/plugin.json，skills、MCP、子代理、命令、hooks 各自独立成文件或目录，因此 harness 可以按需加载。marketplace 索引与插件目录解耦，并且按登录方式区分。

**标签**: `#tools`, `#mcp`, `#subagents`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Nemotron 3.5 微调成交接路由](https://huggingface.co/blog/nvidia/nemotron-decide-handoff) ⭐️ 8.8/10

NVIDIA 与 Hugging Face 在 Switchyard 中微调 Nemotron 3.5 Decision，让它判断编码 Agent 何时把执行交给更高效的模型。教师模型回看完整轨迹，标出首个可交接轮次，团队据此构建 52,260 条训练样本，READY 与 NOT\_READY 各半；微调后验证集准确率从 76.00% 升到 86.95%。在阈值 0.5 下，Terminal-Bench 2.1 上两轮平均解出 89 题中的 70 题，强模型单独运行解出 69 题；由于轮次较少，这一题差距被当作持平，actor API 花费下降 44.2%。DeepSWE 1.1 上花费下降 39.0%，解出率 66.08%，比强模型单独运行低 2.95 个百分点；阈值为 0.9 时，高效模型处理 72.9% 请求，只占 15.4% 花费。报告中的 LoRA 适配器基于内部版权重，与公开版不同。

rss · Hugging Face Blog · 12月17日 22:51

**「为什么重要」** 交接由小模型逐轮打分决定，不靠静态分工，因此可以在保留大部分解出率的同时削减大部分 API 花费。这给多模型 Agent 编排提供了一条可操作的训练与调参路径，但收益会随阈值和工作负载变化。

**「可关注」** 可关注：把交接判定拆成逐轮 READY、NOT\_READY 二选一，再用教师轨迹生成标签，就能单独训练和评估这个决策模型。文中也提醒，READY 分数只是阈值，不是校准后的正确概率。

**标签**: `#orchestration`, `#eval`, `#coding-agent`, `#model-routing`

---

<a id="item-agent-engineer-2"></a>
### [Molmo 3 接入 vLLM 的移植记录](https://huggingface.co/blog/allenai/molmo3-vllm) ⭐️ 7.8/10

AllenAI 作者在 Hugging Face Blog 记录了把 Molmo 3 的注意力式 pointing 头与 segmentation 头移植进 vLLM 的过程。Molmo 3 在词表里加入 &lt;\|PATCH\|&gt;、&lt;\|SUBPATCH\|&gt;、&lt;\|LOCATION\|&gt;、&lt;\|MASK\|&gt; 四个 grounding token，并让这些 token 在三种粒度上（28×28 patch、14×14 subpatch、3.5×3.5 location）对图像的键（key）打分并选取 location ID，输出粗到细的 token 序列，再由后处理换回像素坐标；&lt;\|MASK\|&gt; 触发 mask 头，生成分割掩码。vLLM 的 pre\_process、embed\_multimodal、embed\_input\_ids、forward、compute\_logits、post\_process 各阶段只传递文本 token，作者用副作用通道（side channel）把位置映射、location ID 和 grounding 状态送进各阶段，具体做法包括：在 tokenizer 里加入模型不会输出的假 token（如 &lt;\|PATCH\_591\|&gt;），用它携带 location ID；正文在这里被截断，后续实现细节和性能数据尚未给出。

rss · Hugging Face Blog · 12月17日 19:24

**「为什么重要」** 这是一份较清晰的第一手记录：当模型头需要跨阶段传递状态、推理框架的流水线又按阶段切分固定职责时，适配工作会落到哪些具体环节。目前已经发生的是加入旁路（side channel）和临时 hack；它对吞吐、延迟的影响，原文截断部分还没有给出数据。

**「可关注」** 可关注：Molmo 3 的 grounding 头依赖前一步选中的 location ID 和图像位置映射，这说明在 vLLM 这类分阶段流水线里，凡是要跨阶段传递状态的模型头，可能都得改动多次接口；在纯 PyTorch 的 forward 里，这只是一件事。作者也直接指出，代码基础设施会反过来影响模型设计。

**标签**: `#vllm`, `#multimodal`, `#inference`, `#tooling`, `#grounding`

---

<a id="item-agent-engineer-3"></a>
### [OpenCode v2.6.0 转向 Rune 原生客户端](https://opencode.ai/changelog/v2.6.0) ⭐️ 7.0/10

OpenCode v2.6.0 宣布桌面端和 Web 客户端从 Electron 改为 Rust/Rune 原生实现。HN 评论者给出的 Windows 热启动数据显示，first paint 从 556 ms 降到 38.1 ms（14.6x），可输入状态从 597 ms 降到 40.0 ms（14.9x），并附上 Electron 与 Rust 两侧的 PR 链接。上述数字来自评论转引，未独立验证，也不是官方 changelog 中的完整基准。

hackernews · wondersky · 12月17日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=50936753)

**「为什么重要」** 客户端启动和首屏输入延迟，直接影响 coding agent 桌面端首次可用的等待时间。从 Electron 换到原生实现属于客户端栈变化；目前可核对的主要是评论者转引的分项指标。

**「可关注」** 可关注：将首帧和可输入状态分开测量，并核对两侧 PR 与测量条件；评论中的 14.6x/14.9x 尚无独立验证。

**「评论」** 评论普遍欢迎去掉 Electron 带来的内存与启动开销，但有人追问“100x 加速”的证据，只找到约 14.6x/14.9x 的分项数据。也有 Rust 开发者提醒，编译慢和占磁盘仍是实际代价。

**标签**: `#coding-agent`, `#harness`, `#performance`, `#architecture`

---

<a id="item-agent-engineer-4"></a>
### [公开 AI 基准的评分缺陷](https://hamel.dev/blog/posts/benchmarks/) ⭐️ 7.0/10

Hamel.dev 于 2026 年 12 月 17 日发文，梳理公开 AI 基准在 grader、环境、任务与聚合方式上的问题。文章引用 Eugene Yan 的发现：为 Terminal-Bench 4 补充未明说的要求后，同一模型从 63% 升到 89%；同一 agent 和 judge 跑 LiveMCPBench 23 次，分数在 58% 到 77% 之间波动。Florian Brand 指出 AutomationBench 与 OfficeQA Pro v2 存在 grader 拒绝正确答案等问题，修正后基准立即饱和；Sankalp Shubham 发现移除 SWE-bench Multimodal v2 中的图片后分数几乎不变。文章认为公开基准适合粗筛模型，但产品决策应依赖自有 evals，并建议先读少量 trace 核查评分是否公平。

rss · Hamel Husain · 12月17日 08:00

**「为什么重要」** 基准分数直接影响模型采购与 AI 预算分配，而文章称许多已知缺陷仍留在被引用的结果里；对做 eval 与 harness 的团队，这关系到能否把公开榜单当作选型依据。

**「可关注」** 可关注：采用公开基准前抽查少量 trace，优先看饱和基准的失败样本、跨运行方差大的任务，以及 prompt 未写明却被 grader 检查的规则。

**标签**: `#eval`, `#benchmarks`, `#model-evaluation`, `#data-quality`

---

<a id="item-agent-engineer-5"></a>
### [Mistral 5 Nano 与 Flash 发布](https://mistral.ai/news/mistral-5/) ⭐️ 6.5/10

12 月 17 日 Mistral 发布 Mistral 5 Nano 与 Flash，未附技术报告或可复现评测。HN 评论中有人称 Nano 在 AA cyber 指数得 64 分，与 Kimi K3.1 持平；5-bit、6-bit 量化可在 DGX Spark 或 Strix Halo 上运行并保留大上下文。另一位评论者自建的数据分析测试给出 Flash 41/43 正确率，在所处价格档位中略优于 Haiku 5.5、DeepSeek V4.1 Flash。也有评论认为这次参数效率提升明显，但整体仍离 Pareto 前沿有距离。

hackernews · terramex · 12月17日 18:33 · [社区讨论](https://news.ycombinator.com/item?id=50940325)

**「为什么重要」** 选型时多了一个低成本、可本地推理的候选，适合高频、门槛低的调用。但目前支撑结论主要来自评论者自测和第三方榜单，缺少 harness 集成细节与可复现评测。

**「可关注」** 可关注：把 Nano 量化后用于每次提交都跑的安全扫描类任务，先自行验证基准提升能否落到真实 agent 流程里。

**「评论」** 共识是这一代相对 Mistral 前代进步大，参数效率提升明显。分歧在于够不够用：有人称 Flash 进入自家 Pareto 前沿；也有人引用 Artificial Analysis 数据，称同套基准下 gpt-6.2-sol 的输出 token 少约 65%，即使单价高 16.7 倍，最高推理力度时每个基准成本仍只高 22%。

**标签**: `#eval`, `#coding-agent`, `#local-inference`

---

<a id="item-agent-engineer-6"></a>
### [Granite Switch 4.1.2 更新](https://huggingface.co/blog/ibm-granite/granite-switch-4-1-2) ⭐️ 6.3/10

IBM 在 Hugging Face 博客发布 Granite Switch 4.1.2。新版为 Granite 4.1 8B 与 30B 重新训练 Decision 适配器，采用新训练目标，奖励正确选项排在首位，并要求概率匹配模型实际置信度；Jev Decision Index 上 30B LoRA 从 53.8 升至 67.6，8B LoRA 从 48.2 升至 64.4，aLoRA 版本增幅相近。该版本还接入 vLLM 新增的 /v1/systemone 端点，并把查询澄清、可回答性检查、幻觉检测与引用生成封装成 MCP server，供具备工具调用能力的任意模型或 agent 使用。AskIBM 的实验室测试中，快速动作、路由与护栏三个适配器组合在单 GPU 上运行，模型占用增加约 3.5%，完整一轮中位耗时 3.65 秒；对比 Claude Sonnet 5 生产路由调用中位 8.5 秒，在 1,000 条未见过的真实对话轮次上，路由适配器的“直接回答或转交”判断与 Claude 一致率为 85%。

rss · Hugging Face Blog · 12月17日 17:52

**「为什么重要」** Granite Switch 把路由、澄清与事实检查封装成可被前沿模型调用的独立工具，Decision 适配器同时输出校准概率。AskIBM 的实验室数据给出了可比对的延迟基线，但文中尚未给出生产环境效果。

**「可关注」** 可关注：MCP 封装让路由、澄清、幻觉检测以工具调用形式接入现有 agent，但文中证据主要是实验室测试与一致率，缺少生产 A/B 结果。

**标签**: `#mcp`, `#orchestration`, `#eval`

---

<a id="item-agent-engineer-7"></a>
### [LangChain 谈 agent 验证](https://latent.space/p/langchain-agents/) ⭐️ 6.0/10

Latent.Space 12 月 17 日发布对 LangChain 的 Harrison Chase 与 Julia Schottenstein 的访谈，主题是 LangChain 内部运行 agent 的经验与验证难点。节目提到 Open SWE 之后被团队称为 Robin，并引述 Harrison 的工作假设：人在键盘旁时可以给 agent 通用上下文、随时纠错，离开时需要每个任务各自拥有指令与权限。访谈还用思想实验说明验证难：让 agent 删掉仓库即可实现零 bug；写作 agent 交出好草稿，能看到它读过的文档和调用的工具，却看不出是否有人发布。公开摘录以节目提纲为主，具体实现和数据需看正片或配套博客。

rss · Latent Space · 12月17日 14:07

**「为什么重要」** 对做 coding agent、eval 和可观测性的团队，访谈把重点放在能否判断 agent 的产出被人采用，而不只是记录工具调用。节目公开了 LangChain 从 Open SWE 到 Robin 的内部使用经验；这些经验能否推广，当前摘录还看不出。

**「可关注」** 可关注：Harrison 的工作假设是，人在键盘旁时保留一个通用 agent，离开时把工作拆成各有指令与权限的专用 agent；节目未给出可复现的对比数据。

**标签**: `#coding-agent`, `#eval`, `#observability`, `#harness`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [OpenAI 发布全球选举后报告](https://openai.com/index/global-post-election-report) ⭐️ 6.3/10

OpenAI 发布全球选举后报告，回顾 2026 年 ChatGPT 帮助选民获取可靠信息的做法。报告还涉及遏制 AI 滥用、保护选举系统的举措。当前给出的内容只有一句概述，没有报告的具体发现、数据或措施细节。

rss · OpenAI Blog · 12月17日 17:00

**「为什么重要」** 选举期间的 AI 信息治理属于信任与安全议题。该报告由 OpenAI 官方发布，但现有材料只覆盖报告主题，具体结论仍需查看正文。

**「可关注」** 可关注：报告是否给出遏制选举相关 AI 滥用的具体措施与数据；现有概述未包含这些内容。

**标签**: `#policy`, `#lab`, `#product`

---

<a id="item-ai-daily-2"></a>
### [Copilot Fusion 如何挑选模型](https://blog.github.com/ai-and-ml/how-github-copilot-fusion-picks-a-model-and-other-questions-from-github-copilot-day/) ⭐️ 6.3/10

GitHub 在 Copilot Day 结束后的问答中解释，Copilot Fusion 会针对每个请求判断任务需求，包括推理、代码生成、调试和工具调用，再按用户选择的 effort level 选出满足质量门槛的高效方案，并在路由前检查模型的实时健康与可用性。GitHub Copilot Fusion 提供三种执行方式：单模型、级联和评审；可用模型池受订阅计划与组织策略限制。GitHub 还重申，Copilot Fusion 的成本比 Opus 5.5 Max 搭配 Claude Code 低 58%，能耗低 41%；这是 GitHub 自己的说法，材料未提供独立验证。

rss · GitHub Blog · 12月17日 23:34

**「为什么重要」** 模型路由正从固定选型转向按任务和 effort level 动态选择；对做 coding agent 与 harness 的团队来说，执行方式、质量门槛和可用模型池都会直接影响成本与行为边界。

**「可关注」** 可关注：Fusion 按用户选择的 effort level 设定质量门槛，再从订阅计划与组织允许的模型池中路由，界面可悬停查看实际处理该次响应的模型。

**标签**: `#product`, `#model`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [ACE Music v1 Flash 开源](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651081201&amp;idx=1&amp;sn=5105fb13ee35c9da886f21a3283462da) ⭐️ 5.0/10

机器之心发布的一篇推文称，ACE Studio 开源了 ACE Music v1 Flash，代码和权重已上线 GitHub 与 Hugging Face。文中给出的数字是：8GB 显存可运行；在 RTX 5090 上按下生成键 4.4 秒后出声，24 秒生成一整首歌。背景信息是，ACE Music v1 于 11 月 12 日以 1160 Elo 登顶 Artificial Analysis 的 AA-Music-Vocal v1.1 榜单，该榜单此前由 Suno 旗舰版本占据首位。需要保留的限制：开源的是为消费级显卡改造的 Flash 版本，不是 v1 原版；文中性能与听感描述均为团队口径，未见独立复核；正文在技术设计一节被截断，四项设计中只露出 Looped Transformer（存 24 层、想 32 层）这一项标题。

rss · 机器之心 · 12月17日 04:09

**「为什么重要」** 文中的榜单成绩和性能数字目前只能按团队说法看待，但仓库和权重地址已公开，模型规模、许可证和实际显存需求都可以自行核对。

**「可关注」** 可关注：打开 \`ACE-Music/ACE-Music-V1-Flash\` 仓库，核对许可证、参数量与 Looped Transformer 的循环层设置（原文称存 24 层、想 32 层），再判断 8GB 显存与 4.4 秒出声这两个数字是否成立。

**标签**: `#model`, `#open-source`, `#product`, `#industry`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [ChatGPT Plus 美区半价 6 个月](https://www.v2ex.com/t/1265530#reply19) ⭐️ 5.0/10

V2EX 帖称，美国 PayPal 用户订阅 ChatGPT Plus 可享前 6 个月半价，约 10 美元/月。帖中只附了一张活动截图，带疑问语气，未给出 OpenAI 公告或官方活动页链接，优惠是否仍在生效也无从核对。若消息属实，该价约为 20 美元/月原价的一半，但仅限美国 PayPal 用户。

rss · V2EX Hot · 12月17日 10:35

**「为什么重要」** 对持有美国 PayPal 账户的人，这可能是把 Plus 成本压到一半的可选项；对没有该账户的读者，这个优惠基本无法执行。

**「可关注」** 可关注：帖子的来源只有一张截图；如果确实存在这项优惠，也要满足「美国 PayPal」这一地区限制。下单前先核对 ChatGPT 订阅页的价格和活动期限，再决定是否付费。

**标签**: `#promo`, `#coupon`, `#limited-free`

---
{% endraw %}
