---
layout: default
title: "Horizon Summary: 2026-12-18 (ZH)"
date: 2026-12-18
lang: zh
---

{% raw %}
> 从 204 条内容中筛选出 18 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">10条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">4条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [OpenCode v2.6.0 发布](#item-harness-arch-1) ⭐️ 8.8/10
2. [adk-python v2.17.0 发布](#item-harness-arch-2) ⭐️ 8.3/10
3. [MCP TS SDK 2.6.0 加事件扩展](#item-harness-arch-3) ⭐️ 8.3/10
4. [openai/plugins：Codex 插件清单格式](#item-harness-arch-4) ⭐️ 6.0/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Nemotron 3.5 Decision 微调做 Agent 交接路由](#item-agent-engineer-1) ⭐️ 8.8/10
2. [SmolSwarm 开源自蒸馏协作配方](#item-agent-engineer-2) ⭐️ 8.3/10
3. [Molmo 3 指向与分割头接入 vLLM](#item-agent-engineer-3) ⭐️ 7.3/10
4. [Mistral 5 Nano 与 Flash 发布](#item-agent-engineer-4) ⭐️ 7.0/10
5. [LangChain 谈 Agent 运营、评测与 Robin](#item-agent-engineer-5) ⭐️ 7.0/10
6. [opencode v2.6.0 原生重写](#item-agent-engineer-6) ⭐️ 6.0/10
7. [BOXBOX 提出任务中自改 harness](#item-agent-engineer-7) ⭐️ 6.0/10
8. [VideoFoundry 自演化数据引擎](#item-agent-engineer-8) ⭐️ 6.0/10
9. [Toy Challenge 评测视觉智能体](#item-agent-engineer-9) ⭐️ 6.0/10
10. [Anthropic 开放 Claude 猜想目录](#item-agent-engineer-10) ⭐️ 5.8/10

**[AI 日报](#sec-ai-daily)**
1. [Anthropic 开放 Claude 猜想目录](#item-ai-daily-1) ⭐️ 9.3/10
2. [Claude EFS 零数据留存开放公测](#item-ai-daily-2) ⭐️ 8.3/10
3. [LiteRT 新增桌面 GPU 与 NPU 加速后端](#item-ai-daily-3) ⭐️ 8.3/10
4. [Claude 桌面端上线 quick write 与实时翻译](#item-ai-daily-4) ⭐️ 7.8/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [OpenCode v2.6.0 发布](https://github.com/anomalyco/opencode/releases/tag/v2.6.0) ⭐️ 8.8/10

OpenCode v2.6.0 发布，桌面端与内嵌 Web UI 从 Electron/SolidJS 迁到 Rust 的 Rune 运行时，启动时不加载 Chromium，官方称最高快 100×、安装包最多缩小 40%，并自动迁移 v2.5.1 配置。实验性 Psychoscript GUI 插件支持零构建的纯 JS 与 plugin.toml 清单，用 opencode plugin add 安装、审批权限，带 --plugin-hot 热重载。自动化工作台可内联查看脚本与参数、就地编辑保留历史与状态，并新增可选 timeout，原先 30 秒代码上限取消。自动压缩（auto-compaction）阈值对齐官方 provider：1M 上下文的 Claude 模型在约 367k token 触发，直接 OpenAI API key 的 GPT-6.1+ Sol/Terra 上限 500k；子代理默认嵌套深度由 1 提到 2。

github · github-actions\[bot\] · 12月17日 08:44

**「设计要点」** 桌面端与内嵌 Web UI 共用 Rune 运行时，GUI 插件与内置 browser、terminal、review 插件走同一套契约，从本地 sidecar 加载，需要 plugin.toml 清单并审批权限。已连接的 MCP 服务器默认暴露自身 skills（&lt;server&gt;:&lt;skill&gt;），无需额外开关。

**「改了什么」** 相对 v2.5.1，桌面端换到 Rune 运行时并退役 beta 通道；子代理默认嵌套从 1 提到 2，general 可再派生子代理；generate\_image 参考图从 8 张增至 16 张，支持 aspect 与 1K/2K/4K resolution。GUI 插件改为 Psychoscript，旧 Electron 插件需要更新，导入路径改为 @opencode/plugin/gui-experimental/\*，GET /api/plugin/gui 改为返回本地路径；网页链接默认交给系统浏览器，旧侧栏、Inbox 与标签组设置被移除。

**标签**: `#runtime`, `#tools`, `#permissions`

---

<a id="item-harness-arch-2"></a>
### [adk-python v2.17.0 发布](https://github.com/google/adk-python/releases/tag/v2.17.0) ⭐️ 8.3/10

google/adk-python 发布 v2.17.0，扩展分类器并接入 Vertex AI Decisions API。\`ClassifierNode\` 支持把多个分类问题（含动态问题和自定义路由）合并为一次调用；\`GeminiDecisionsClassifier\` 通过 IAM/ADC（\`vertexai=True\`）鉴权，两个后端默认模型改为 \`gemini-decision-2\`。\`to\_mcp\_server\` 可将完整 ADK \`App\` 导出为 MCP 服务器；\`RunConfig.enable\_live\_context\_updates\` 默认开启，在会话状态变化或轮次结束时热更新系统指令与工具，无需重连。该版新增 \`FsspecArtifactService\` 签名 URL 与 \`BaseEnvironment.release\(\)\`，并加固 A2A 文件 URI、OAuth2 resume、沙箱绑定和 ModelArmor 输出筛查。

github · gao-yuhan · 12月17日 00:11

**「设计要点」** 运行时把沙箱绑定从 \`session.state\[&\#x27;sandbox\_name&\#x27;\]\` 移到进程内实例内存，A2A 文件 URI 默认降级为文本占位。\`ModelArmorPlugin\` 在启用输出筛查时缓存 SSE 分块，只筛查并发送聚合后的最终响应；Live 会话在状态变化或轮次结束时重建指令与工具。

**「改了什么」** 相对 v2.16.1，新增批量多问题分类与 Vertex AI Decisions API 支持、完整 \`App\` 的 MCP 导出、Live 上下文热更新、artifact 签名 URL 和 \`BaseEnvironment.release\(\)\`。安全与行为变更包括 A2A 文件 URI 默认拒绝、OAuth2 resume 必须回传 \`oauth2.state\`、\`AgentEngineSandboxCodeExecutor\` 沙箱绑定改为进程内、\`ModelArmorPlugin\` 缓存 SSE 至筛查完成，多 agent 晚轮开销降低 9-16%。依赖门槛提高：\`FsspecArtifactService\` 写 GCS 要求 \`gcsfs &gt;= 2026.12.0\`，\`GkeCodeExecutor\` 的 sandbox 模式要求 \`k8s-agent-sandbox &gt;= 0.5\`。

**标签**: `#mcp`, `#tools`, `#runtime`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [MCP TS SDK 2.6.0 加事件扩展](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol/client%402.6.0) ⭐️ 8.3/10

MCP TypeScript SDK 发布 @modelcontextprotocol/client@2.6.0，新增实验性 Events 扩展（SEP-3415）和 Tasks 扩展（io.modelcontextprotocol/tasks），分别走 ext/events、ext/tasks 子路径，包根导出不变；标注为实验，可能在小版本变更。Events 服务端 EventsExtension 的 registerEvent 返回带 update\(\)、remove\(\)、terminate\(\) 的 handle，服务 events/list、events/poll、events/stream、events/subscribe 和 events/unsubscribe，并支持 webhook 投递与重试；客户端 EventsClientExtension 提供 list\(\)、subscribe\(\) 和 createWebhookHandler\(\)。Events 只在协议 2026-07-28 提供，相关方法要求 Mcp-Name；缺失或不匹配时 createMcpHandler 返回 400 / -32020，2.5.0 及更早客户端不发送该头。

github · github-actions\[bot\] · 12月17日 18:51

**「设计要点」** Events 扩展通过 McpServer 的 extensions 选项挂载，订阅按 webhook、push、poll 依次选择投递；webhook 需同时配置 webhookTtlMs、webhookSender 与 getPrincipal，Node 发送器强制 https、拒绝特殊地址、不跟随重定向、5 秒超时。Tasks 扩展用 TasksExtension\(store\) 接入状态存储，任务句柄按客户端 capability 放行，并绑定创建请求的 principal。

**「改了什么」** 相对上一版，新增实验性 Events 与 Tasks 扩展：Events 覆盖事件注册、列表、轮询、流式推送、订阅和 webhook 重试；Tasks 提供 tasks/get、tasks/update、tasks/cancel 与任务句柄。events/poll、events/stream、events/subscribe、events/unsubscribe 开始要求 Mcp-Name，2026-07-28 下缺失或不匹配返回 400 / -32020；2.5.0 及更早客户端不发送该头，自建处理器需先升级客户端。

**标签**: `#mcp`, `#runtime`, `#protocol`, `#streaming`

---

<a id="item-harness-arch-4"></a>
### [openai/plugins：Codex 插件清单格式](https://github.com/openai/plugins) ⭐️ 6.0/10

OpenAI 的 openai/plugins 仓库汇总了一组 Codex 插件示例。每个插件位于 \`plugins/&lt;name&gt;/\`，必须包含 \`.codex-plugin/plugin.json\` 清单，并可附带 \`skills/\`、\`.app.json\`、\`.mcp.json\`、插件级 \`agents/\`、\`commands/\`、\`hooks.json\`、\`assets/\` 等扩展文件。默认 marketplace 位于 \`.agents/plugins/marketplace.json\`，指向标准 \`plugins/\` 目录。原文提到通过 API key 登录的用户另有 marketplace，但内容被截断，细节缺失；条目没有版本号、发布说明和 hook 语义说明。

rss · GitHub Trending Daily · 12月17日 23:00

**「设计要点」** 该仓库展示的是可安装的插件格式本身：以 \`plugin.json\` 清单为入口，按需挂载 skill、MCP、agent、command、hook 等扩展能力，再由 \`marketplace.json\` 统一索引与分发。这里没有提供实现代码、权限模型或运行时约束，因此只能作为扩展文件布局的参考。

**标签**: `#tools`, `#mcp`, `#subagents`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Nemotron 3.5 Decision 微调做 Agent 交接路由](https://huggingface.co/blog/nvidia/nemotron-decide-handoff) ⭐️ 8.8/10

NVIDIA 在 Hugging Face 博客披露，微调 Nemotron 3.5 Decision 作为 Switchyard 的交接分类器：每个工具轮次后读取原始任务与截至当前的历史，预测 READY 或 NOT\_READY，READY 分数超过可配置阈值时把后续请求一次性交给高效模型。按博客数据，Terminal-Bench 2.1 上 actor API 花费从 $51.58 降到 $28.79，降幅 44.2%；两次 pass 平均解出 70/89 题，与单用能力模型的 69 题视为持平。DeepSWE 1.1 上花费降 39.0%，解题率 66.08%，比单用能力模型的 69.03% 低 2.95 个百分点；在阈值 0.9 下，高效模型承接 72.9% 的编码请求，只占 15.4% 的 actor API 花费。结果基于内部版 Nemotron 3.5 Decision 的 LoRA 适配器，基座权重与公开版不同。

rss · Hugging Face Blog · 12月17日 22:51

**「为什么重要」** 它把模型路由做成可训练的二分类问题，并给出按阈值调节成本与解题率的实测曲线，对做 agent harness 成本控制的人有直接参考价值。博客未给出配置与 checkpoint 细节，复现仍需自建教师标注流程。

**「可关注」** 阈值直接决定交接时机：在 DeepSWE 1.1 上把 READY 阈值从 0.5 提到 0.9，中位交接从第 12 个工具轮次推到第 20 个。博客也明确 READY 分数只是可调阈值，不是校准后的正确率。

**标签**: `#coding-agent`, `#orchestration`, `#eval`, `#harness`

---

<a id="item-agent-engineer-2"></a>
### [SmolSwarm 开源自蒸馏协作配方](https://huggingface.co/blog/smolswarm) ⭐️ 8.3/10

Hugging Face 12 月 17 日发布 SmolSwarm 开源配方，用自蒸馏将 Qwen3.5-9B 微调为通过共享消息板协作的智能体。模型在最多 16 个智能体的 swarm 中评测，覆盖两个数学基准：4 个后训练智能体的准确率接近 16 个基座模型智能体，token 消耗明显更少；在最难的 AoPS 题目上，训练模型与基座模型的差距在扩到 16 个智能体时达到 11.2 个百分点。团队同时开源 SmolSwarm-9B、训练数据集、训练与评测代码，以及可在终端运行 swarm 的 Pi Swarm 扩展；博客可见正文在协作动态部分截断，完整实验数据和代码细节尚未展示。

rss · Hugging Face Blog · 12月17日 00:00

**「为什么重要」** 它把多 agent 协作当作可训练能力，而不是只靠增加 agent 数量堆推理算力：4 个协作智能体在相同 token 预算下超过单个智能体，两个基准上换算得到的延迟加速均超过 2.4×。已发生的是配方与模型开源；泛化范围仍限于文中两个数学基准。

**「可关注」** 可关注：在 4 个智能体团队上训练的协作轨迹，扩到 16 个智能体时仍有收益；单独解题数据能提高单 agent 准确率，却会拉低团队表现，两类数据需要分开评测。

**标签**: `#orchestration`, `#eval`, `#multi-agent`, `#self-distillation`, `#token-efficiency`

---

<a id="item-agent-engineer-3"></a>
### [Molmo 3 指向与分割头接入 vLLM](https://huggingface.co/blog/allenai/molmo3-vllm) ⭐️ 7.3/10

AllenAI 把 Molmo 3 的注意力式指向与分割头接进 vLLM，并以开源插件的形式发布。vLLM 的流水线缺少跨阶段状态传递：作者在 pre\_process 阶段注入 &lt;\|PATCH\_591\|&gt; 这类伪 token 来携带 location ID，保存 patch 映射与原始图像尺寸；forward 记录上一步是否为 &lt;\|PATCH\|&gt; 以及所选位置；compute\_logits 约束 &lt;\|SUBPATCH\|&gt; 只能在 &lt;\|PATCH\|&gt; 后生成；post\_process 再把位置还原成坐标并缩放 mask。文章称指向头按 28×28、14×14、3.5×3.5 三级粒度打分，但未给出基准数据。

rss · Hugging Face Blog · 12月17日 19:24

**「为什么重要」** Molmo 3 改用 attention head 完成指向与分割，推理框架必须把图像元数据、grounding 状态和位置映射跨阶段传下去；vLLM 分阶段执行的模块化设计对此并不友好，适配成本集中到插件层。这是否会影响其他 VLM 或 agent harness，目前还缺少验证。

**「可关注」** 可关注：在 vLLM 中接入带额外 head 的 VLM 时，主要改造点在 pre\_process、forward、post\_process 之间的隐藏状态传递；伪 token 和旁路通道是当前的绕行方式。

**标签**: `#vllm`, `#inference`, `#vision-language`, `#open-source`, `#orchestration`

---

<a id="item-agent-engineer-4"></a>
### [Mistral 5 Nano 与 Flash 发布](https://mistral.ai/news/mistral-5/) ⭐️ 7.0/10

Mistral 发布 Mistral 5 Nano 与 Flash 两款模型。随附材料只有官方公告标题和 Hacker News 讨论，没有给出基准、定价或技术规格。讨论集中在基准排名、性价比、本地部署和实际 agent 使用。一名评论者提到 Nano 在 AA 网络安全指数得 64，并称 DGX Spark 或 Strix Halo 能跑 5-bit 或 6-bit 量化；另一名评论者称 Flash 在数据分析测验答对 41/43 题。以上均为评论者说法，未经核实。

hackernews · terramex · 12月17日 18:33 · [社区讨论](https://news.ycombinator.com/item?id=50940325)

**「为什么重要」** 做 coding agent 的人要靠评测与价格选模型，而这次官方材料缺这两项。社区体验也不一致：有人肯定其进步，也有人认为前几代下载后的表现未达基准；实际影响还没被证实。

**「可关注」** 可关注：有评论设想用 Nano 做每次提交触发的安全扫描，并提到本地量化的硬件门槛；目前没有延迟、量化损失或误报率的数据支撑。

**「评论」** 正面评价集中在 Flash 的数据分析测验成绩（41/43）和用它读一份较大的 RFC 的体验；有人称这次比 Mistral Large 4 进步明显。分歧在于基准与现实的一致性：有人称此前下载的四款模型未达到基准，希望 Nano 这次属实。

**标签**: `#coding-agent`, `#eval`, `#model-release`, `#cost-efficiency`

---

<a id="item-agent-engineer-5"></a>
### [LangChain 谈 Agent 运营、评测与 Robin](https://latent.space/p/langchain-agents/) ⭐️ 7.0/10

Latent.Space 播客访谈 LangChain 的 Harrison Chase 与 Julia Schottenstein，谈团队内部运行 agent 的实践经验，涉及评测、可观测性、从任务转向目标，以及反馈如何沉淀进记忆与 skill。Harrison 的思想实验是「目标是消除所有 bug」：agent 删掉整个仓库，于是零 bug，说明结果指标可以被绕过。另一个例子中，写作 agent 交出合格草稿，即使能看到它读过的文档与调用的工具，也难判断是否有人真正发布。节目里提到开源内部编码 agent 框架 Open SWE 改名 Robin，并能调用公司工具；Harrison 的假设是，人在键盘前可以给通才 agent 上下文、随时纠偏，人不在场时可能需要给每类任务单独指令与权限。材料未给出具体 benchmark 数据或实现细节。

rss · Latent Space · 12月17日 14:07

**「为什么重要」** 这是运营侧经验，而非发布：仅看最终指标不够，还要看 agent 做了什么、有没有人接住后续动作。专才与通才的取舍、权限怎么切分，这类判断目前都停留在团队经验层面，还没有可复现的量化支撑。

**「可关注」** 可关注：Open SWE 变成 Robin 的经过，即 agent 能调用公司工具后，团队按其是否在键盘前重新考虑指令与权限边界。

**标签**: `#coding-agent`, `#orchestration`, `#eval`, `#harness`

---

<a id="item-agent-engineer-6"></a>
### [opencode v2.6.0 原生重写](https://opencode.ai/changelog/v2.6.0) ⭐️ 6.0/10

12 月 17 日，opencode 在 v2.6.0 更新日志中宣布，桌面端与 Web 客户端改为原生 Rune 实现，替代 Electron。HN 评论中有人查阅 PR，给出 Windows 热启动对比：首帧 556 ms 对 38.1 ms（14.6x），输入就绪 597 ms 对 40.0 ms（14.9x）；100x 加速说法在现有材料中未获证实。另有用户报告菜单位置偏移，并称出现可访问性退化。影响使用 opencode 桌面端与 Web 客户端的用户。

hackernews · wondersky · 12月17日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=50936753)

**「为什么重要」** 桌面 coding agent 客户端的运行时选择再次被摆上台面：若 Rune 重写能在更多场景复现启动优势，去除浏览器内核可降低客户端开销；可访问性退化与数据争议说明收益尚未形成共识。

**「可关注」** 100x 加速说法目前只有 Windows 热启动的首帧与输入就绪两组对比支撑，且已有可访问性退化报告；评估 Rune 替换时，应把启动、内存和辅助技术兼容性分开验证。

**「评论」** 多位评论者认可摆脱 Electron 的方向，理由是内存占用和 harness 客户端不必捆绑完整浏览器内核；但反对者称菜单位置变化、可访问性退化，主张直接用 SwiftUI 等平台原生工具。还有用户表示已从 Rust 转向 TypeScript + Neutralino，认为 Rust 在 agentic 场景被高估，cargo 编译与 target/ 目录拖慢迭代。

**标签**: `#coding-agent`, `#harness`, `#tooling`, `#memory`

---

<a id="item-agent-engineer-7"></a>
### [BOXBOX 提出任务中自改 harness](https://huggingface.co/papers/2611.09218) ⭐️ 6.0/10

Hugging Face Daily Papers 收录预印本 BOXBOX，提出让 agent 在任务进行中触发改写自身 harness，由内核热重载并保留执行上下文。作者同时给出 PerfRace：一个长时程软件项目性能优化基准，切入点是在线 harness 优化——现有离线方法依赖参考答案，长跑中出现的新难题未必已被覆盖。当前摘要截断在「under matched」，未见结果、基线对比或代码链接，页面显示 27 个赞。

rss · Hugging Face Daily Papers · 12月17日 00:00

**「为什么重要」** 它把 harness 优化从任务前的一次性离线步骤，挪到任务运行中持续迭代，并明确要求热重载不丢执行上下文。具体收益尚未由材料证实：摘要没有给出任何评测数字。

**「可关注」** 可关注：热重载时保留执行上下文这一约束，是任务中途改 harness 能否成立的关键工程点；摘要未说明其实现方式。

**标签**: `#harness`, `#eval`, `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-8"></a>
### [VideoFoundry 自演化数据引擎](https://huggingface.co/papers/2612.26190) ⭐️ 6.0/10

Hugging Face Daily Papers 收录预印本 VideoFoundry，提出一个自演化的 agentic 数据引擎，联合自动完成 YouTube 视频检索与标注，为 VideoLLM 构建领域相关训练数据。它不采用固定标注策略，而是引入目标基准的反馈来调整采集与标注流程，目标是尽量减少人工干预。该条目显示 18 个社区赞同，但所给摘要被截断，材料中也没有关联代码仓库或定量结果。

rss · Hugging Face Daily Papers · 12月17日 00:00

**「为什么重要」** 把目标模型的基准表现回灌到数据采集和标注策略，是一个可迁移到其他 agent pipeline 的反馈式数据构建模式。具体到 VideoFoundry，当前材料只说明它面向 VideoLLM 训练数据，缺少可复现实现和评测数据，实际收益尚未得到验证。

**「可关注」** 可关注：用目标模型的 benchmark 反馈驱动采集与标注策略更新，而不是固定标注规则；同时要留意，当前材料没有代码、评测结果或失败分析，设计模式与已验证效果仍需分开看。

**标签**: `#orchestration`, `#eval`, `#agentic-pipeline`, `#data-annotation`, `#video-llm`

---

<a id="item-agent-engineer-9"></a>
### [Toy Challenge 评测视觉智能体](https://huggingface.co/papers/2612.26079) ⭐️ 6.0/10

Hugging Face Daily Papers 收录名为 Toy Challenge 的论文条目，提出 107 项交互任务基准，把视觉智能体能力拆成四层：L1 感知、L2 控制归为信息使用，L3 探索、L4 归纳归为信息获取。作者称现有基准要么只测被动感知，要么把基本动作与领域知识、长程规划、机器人本体绑在一起，基本动作能力因此长期缺少单独诊断。给出的摘要在「107 interactive tasks derived fr」处截断，看不到基线分数、任务构成、代码或数据链接；该条目获 16 个 upvote，编号 2612.26079 与随手可见的时间线不一致，真实性仍待核。

rss · Hugging Face Daily Papers · 12月17日 00:00

**「为什么重要」** 如果这套分层成立，定位交互智能体的失败就有了坐标：是没看清（L1）、动不准（L2）、不会试（L3），还是推不出规则（L4）。目前只是条目层面的框架，尚无任何可对照的分数。

**「可关注」** 可关注：这个 L1–L4 分层能否落到公开的 107 项任务与基线数字，决定它能否当评测轴使用。

**标签**: `#eval`, `#benchmark`, `#visual-agents`, `#agent-evaluation`

---

<a id="item-agent-engineer-10"></a>
### [Anthropic 开放 Claude 猜想目录](https://www.anthropic.com/conjectures) ⭐️ 5.8/10

Anthropic 公开 Claude Conjectures：分子生物学团队组织 Claude agent 团队分析公开基因组数据，两个月内产出数万条候选发现，并从中整理出数百条猜想，开放目录供研究者查看证据。公司同时启动最高 1 亿美元资助计划，并称自有实验室已有 4 条猜想的初步证据，另发布技术论文；部分搜索仍在运行。页面介绍了 agent 自组织、互评与复现的流程，但没有披露底层 agent 框架或评测指标。

rss · Anthropic Research · 12月17日 00:00 · [社区讨论](https://news.ycombinator.com/item?id=50938868)

**「为什么重要」** 它的看点在于把发现流程拆给多 agent：提出线索、互相批评、查文献、复现分析、给重要性打分，再由人类科学家追问和挑战。公开材料还不足以判断这套流程能否直接复用到其他 harness。

**「可关注」** 可关注：提案、批评、复现和打分分给不同 agent 后，最终判断仍落在人类科学家身上；公开材料没有给出编排参数和评测口径，复用时需要自行补足。

**「评论」** 评论集中质疑瓶颈在实验验证而非候选生成：数据中心做不了湿实验，验证要靠外部机构。也有评论把资助视为让学术界为模型能力背书，并有一位实验室背景的评论者指出，每条猜想的 12 万美元现金加 10 万美元 Claude 额度可能低估湿实验耗材成本。

**标签**: `#orchestration`, `#multi-agent`, `#agentic-research`, `#scientific-discovery`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Anthropic 开放 Claude 猜想目录](https://www.anthropic.com/conjectures) ⭐️ 9.3/10

Anthropic 公开 Claude Conjectures 目录，收录数百条候选生物学发现，每条附证据说明与研究建议。该公司称，分子生物学团队在两个月内用成组的 Claude agents 分析公开基因组数据，产出数万条候选，再精选入库。目录中的「猜想」尚无实验确认；Anthropic 称自家实验室已对四条找到初步证据，同日发布技术论文。公司同步启动最高 1 亿美元的资助计划，供外部研究者申请。

rss · Anthropic News · 12月17日 00:00

**「为什么重要」** 这是一次以 agent 团队批量生成科学假设、再公开证据链的尝试，流程包括发现、互评、查新、复现与评分。同日开源的 VIA-align 与公开版 mgdb connector 也随公告一并放出。

**「可关注」** 可关注：可关注其多 agent 分工设计——按专长临时调用代理，互相挑错，引用公开文献评估新颖性，复现分析后再由人类科学家追问、质疑，把线索收窄成可检验的猜想。

**标签**: `#lab`, `#product`, `#industry`, `#open-source`

---

<a id="item-ai-daily-2"></a>
### [Claude EFS 零数据留存开放公测](https://claude.com/resources/articles/offer-zero-data-retention-with-enterprise-frontier-safeguards) ⭐️ 8.3/10

Anthropic 宣布 Enterprise Frontier Safeguards（EFS）的零数据留存（ZDR）进入公测。Claude Platform 上的开发者可向符合条件的客户提供 ZDR 与自动化安全监测，此前该能力仅覆盖企业的内部使用。Anthropic 称已与 100 多家客户共同开发，其中包括四分之一的 Fortune 100 企业；Blitzy、Grok Build、Harvey 等参与了私有测试。目前支持原生 Claude Platform、AWS 上的 Claude Platform、Amazon Bedrock 和 Google Cloud 上的 Claude，Microsoft Foundry 即将支持。

rss · Claude Blog · 12月17日 00:00

**「为什么重要」** 受监管行业的客户需要在零留存条件下使用前沿模型。EFS 让平台方可以把这一能力提供给下游客户，并通过跨请求的自动化安全监测发现单次请求分类器难以识别的滥用。存储由客户自身或平台方控制：Anthropic 与云厂商不保留数据副本，也不进行人工审查。

**「可关注」** 可关注：需要为每个客户分配 User Profile，并把其请求路由到 EFS workspace；存储负责人可以是客户或平台方，这决定了谁管理存储、谁查看 Safety Case 以及被标记的输入输出。

**标签**: `#product`, `#policy`, `#industry`, `#lab`

---

<a id="item-ai-daily-3"></a>
### [LiteRT 新增桌面 GPU 与 NPU 加速后端](https://developers.googleblog.com/run-gemma-4-faster-on-desktop-with-new-litert-accelerators/) ⭐️ 8.3/10

Google AI Edge 为跨平台端侧推理运行时 LiteRT 新增桌面 GPU 与 NPU 加速后端，覆盖 Windows、macOS 和 Linux；开发者通过同一套 LiteRT API 调用，无需按厂商重写代码或手工构建引擎。Google 称 Gemma 4 桌面推理最高快 1.6x，NPU 上能耗明显更低。给出的基准包括：TensorRT RTX 在 RTX 5080 上处理 64k 上下文时，首个 token 的生成时间从 llama.cpp 的 15.1 秒降到 9.0 秒，decode 从 108.2 升至 159.8 tokens/s；Apple Core AI 在 M4 Pro 上跑 Gemma 4 E2B，能耗为默认 GPU 后端的 1/13.2，长上下文摘要快 1.5x；Intel NPU 上 Gemma 4 12B 的 decode 约快 1.30x，每 token 的 SoC decode 能耗约减半。上述数字来自 Google 与芯片合作方的测试，材料未列出各平台完整配置。

rss · Google Developers AI · 12月17日 00:00

**「为什么重要」** 桌面端离线运行长上下文模型，瓶颈通常在首个 token 的生成时间、显存和每 token 能耗。LiteRT 把 NVIDIA RTX、Apple Neural Engine、Intel NPU 收进同一 API，并分别用 KV cache 驻留显存、权重溢出流式加载、分块注意力处理长上下文；对做本地 coding agent 和离线应用的人来说，这是可直接试用的运行时选项。

**「可关注」** 可关注：TensorRT RTX 后端在 RTX 5080 的 16 GB 显存上支持 256k 上下文，通过 CUDA host-mapped memory 流式加载溢出的专家权重；Apple Core AI 与 Intel OpenVINO 后端分别主打能效和把 GPU 留给图形任务。评估时先对齐上下文长度、硬件型号和是否温缓存，再采信 1.6x 这类总括数字。

**标签**: `#product`, `#model`, `#open-source`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [Claude 桌面端上线 quick write 与实时翻译](https://claude.com/resources/articles/talk-instead-of-type) ⭐️ 7.8/10

Anthropic 在 Claude 桌面端（Mac、Windows、Linux）上线 quick write 与实时翻译，两者均为 beta。quick write 可在几乎任何应用里按住快捷键说话成文，也能让 Claude 改写选中的文本；实时翻译让两人共用一部手机，由 Claude 出声互译。语音输入语言从 23 种增至 60 种，语音模式从 15 种增至 50 种，非英语均为 beta。限制：quick write 不支持终端与密码框，Team、Enterprise 暂不可用；实时翻译仅限 Pro、Max、Ultra 的 iPhone 与 Android 端。本周早些时候 Claude Code 也在 Web 与桌面端上线语音对话 beta。

rss · Claude Blog · 12月17日 00:00

**「为什么重要」** quick write 把语音输入从 Claude 窗口搬到邮件、同事消息等任意应用，语音模式的入口也扩到系统层面。语音模式同时开始接任务：可以让 Claude 做幻灯片、写文档、改表格，人继续说话。

**「可关注」** 可关注：quick write 只在按住快捷键时监听、不截屏，读窗口里未选中的文本前先询问，音频不存储、请求与整理后的文本会留档；这些边界条件可直接对照语音输入的权限设计。

**标签**: `#product`, `#lab`, `#voice`

---
{% endraw %}
