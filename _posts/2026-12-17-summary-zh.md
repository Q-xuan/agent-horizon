---
layout: default
title: "Horizon Summary: 2026-12-17 (ZH)"
date: 2026-12-17
lang: zh
---

{% raw %}
> 从 230 条内容中筛选出 14 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">7条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [ADK Python v2.17.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [Graphiti v1.0.0 发布稳定 API](#item-harness-arch-2) ⭐️ 7.8/10
3. [pydantic-ai v2.82.0 发布](#item-harness-arch-3) ⭐️ 7.3/10
4. [openai/plugins：Codex 插件示例仓库](#item-harness-arch-4) ⭐️ 6.0/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Gemini Live 1 系列发布](#item-agent-engineer-1) ⭐️ 6.5/10
2. [DeepMind 发布 Gemini Titanium 网安模型博客](#item-agent-engineer-2) ⭐️ 6.3/10
3. [怀疑型 persona 连真实断言也驳斥](#item-agent-engineer-3) ⭐️ 6.0/10
4. [Sage Evolve 提出双循环评测框架](#item-agent-engineer-4) ⭐️ 6.0/10
5. [datasette-enrichments-re2 0.2a0 发布](#item-agent-engineer-5) ⭐️ 5.8/10
6. [datasette-enrichments 0.7a0 发布](#item-agent-engineer-6) ⭐️ 5.8/10
7. [循环次数不等于推理步数](#item-agent-engineer-7) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [Copilot Evals 评测指南](#item-ai-daily-1) ⭐️ 5.8/10
2. [Anthropic 内部曝光 4.3 万个 Agent](#item-ai-daily-2) ⭐️ 5.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [V2EX 抽日本家宽 M4 Mac mini](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [ADK Python v2.17.0 发布](https://github.com/google/adk-python/releases/tag/v2.17.0) ⭐️ 7.8/10

google/adk-python 发布 v2.17.0（2026-12-15）。\`ClassifierNode\` 支持把多个分类问题（含动态问题与自定义路由）批到单次调用，\`GeminiDecisionsClassifier\` 可用 IAM/ADC（\`vertexai=True\`）对接 Vertex AI Decisions API，两个后端默认模型改为 \`gemini-decision-2\`。\`to\_mcp\_server\` 可将完整 ADK \`App\` 导出为 MCP 服务，\`RunConfig.enable\_live\_context\_updates\` 默认在会话状态变化或回合结束时重建并推送系统指令与工具，无需重连。安全侧收紧 A2A 文件 URI 默认拒绝、OAuth2 resume 的 state 校验、沙箱绑定改为进程内存，并把多 Agent 后段回合开销降低 9-16%。

github · gao-yuhan · 12月17日 00:11

**「设计要点」** 运行时把分类路由合并为单次 \`ClassifierNode\` 调用，并让 \`GeminiDecisionsClassifier\` 走 Vertex AI Decisions API 的 IAM/ADC 鉴权；工具层支持把完整 \`App\` 直接导出为 MCP 服务，并用 \`include\_output\_schema\` 控制过大的输出 schema。权限上 A2A 文件 URI 默认替换为文本占位、\`FunctionResponse.parts\` 内嵌 URI 被剥离，OAuth2 恢复需回传 \`oauth2.state\`，\`AgentEngineSandboxCodeExecutor\` 的沙箱绑定留在实例内存而非 \`session.state\`。

**「改了什么」** 相对 v2.16.1：新增多问题 \`ClassifierNode\` 与 \`GeminiDecisionsClassifier\` 的 Vertex AI Decisions API 支持，默认模型切到 \`gemini-decision-2\`；\`App\` 可经 \`to\_mcp\_server\` 导出为 MCP server，Live 会话可在不重连下刷新上下文（默认开启，可用 \`enable\_live\_context\_updates=False\` 关闭）；\`FsspecArtifactService\` 增加签名 URL，\`BaseEnvironment.release\(\)\` 显式释放环境资源，\`GridSearchAgentOptimizer\` 可选用 successive-halving 扫描，OpenAI SDK 允许 3.x。行为与限制：A2A 文件 URI 默认拒绝，需用 \`FileUriPolicy.allow\_prefixes\(...\)\`/\`allow\_all\(\)\` 显式放行；\`AgentEngineSandboxCodeExecutor\` 忽略预置 \`session.state\[&\#x27;sandbox\_name&\#x27;\]\`，跨副本共享需配置 \`sandbox\_resource\_name\`；\`ModelArmorPlugin\` 在输出筛查前缓存 SSE chunk；\`gs://\` 保存要求 \`gcsfs &gt;= 2026.12.0\`，\`GkeCodeExecutor\(executor\_type=&quot;sandbox&quot;\)\` 要求 \`k8s-agent-sandbox &gt;= 0.5,&lt;2\`。

**标签**: `#runtime`, `#mcp`, `#planning`, `#tools`, `#a2a`

---

<a id="item-harness-arch-2"></a>
### [Graphiti v1.0.0 发布稳定 API](https://github.com/getzep/graphiti/releases/tag/v1.0.0) ⭐️ 7.8/10

Graphiti 发布 v1.0.0，为构建和查询时序知识图谱确定稳定公共 API，并启用语义化版本：破坏性变更只进新主版本。0.32.x 仅接收 CVE 安全补丁，更早 0.x 不再维护。v1.0.0 统一为一个 \`search\` 方法，节点与边操作移入独立命名空间。升级要求 Python 3.11+，破坏性变更与迁移说明写入 \`MIGRATION.md\`，另提供迁移 prompt 交给 coding agent 改代码并跑检查。

github · prasmussen15 · 12月16日 21:49

**「设计要点」** Graphiti 把摄取与维护工作收进 driver operations，自定义 driver 必须实现 \`search\_ops\`、\`graph\_ops\` 等属性。摄取、按 UUID 读取/更新/删除强制使用非空 \`group\_id\`，列表与搜索使用非空 \`group\_ids\`；参考 MCP 与 REST 服务的每个数据工具和路由也要显式指定 group。

**「改了什么」** 相对 0.x，v1.0.0 统一调用 \`search\(query, group\_ids=\[...\], scope=...\)\` 并返回 \`SearchResults\`；\`Graphiti\` 改为接收 driver 实例，移除 \`llm\_client=\`、\`prompt\_library=\` 与 Groq client/extra，\`add\_episode\(update\_communities=True\)\` 改为摄取后调用 \`build\_communities\`。新增实体/边类型继承与按 UUID 更新记录、批量保存社区边、按类型删除边；默认模型改为 \`gpt-6-luna\`、\`gemini-3.6-flash\` 和 \`gemini-embedding-001\`。

**标签**: `#memory`, `#api`, `#release`, `#breaking-change`

---

<a id="item-harness-arch-3"></a>
### [pydantic-ai v2.82.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.82.0) ⭐️ 7.3/10

pydantic-ai 发布 v2.82.0。\`InstructionDeltaPart\` 的 authority 改为由 \`source\` 推导，新增 \`ModelProfile.announcement\_omits\_quoted\_content\` 开关。决策模型的 rubric 改为显式 \`Rubric\(\)\` 与 \`UseAsRubric\`，从整数推断 rubric 的写法被弃用。新增公开的 \`DurableEngineSuite\`，按各引擎声明支持的能力用例与场景逐一校验；\`BackgroundTools\` 的真实执行会归入 run span 下追踪。

github · dsfaccini · 12月16日 21:33

**「设计要点」** \`BaseDurabilityCapability\` 增加 \`external\_event\_waiter\(\)\`，\`RunDurability\` 增加 \`waits\_for\_external\_events\` 与 \`keeps\_tasks\_across\_waits\` 属性。conformance 用例公开到 \`pydantic\_ai.capabilities.conformance\` 与 \`pydantic\_ai\_harness.conformance\`，第三方 durable engine 可直接运行 \`DurableEngineSuite\`。

**标签**: `#runtime`, `#tools`, `#eval`, `#planning`, `#subagents`

---

<a id="item-harness-arch-4"></a>
### [openai/plugins：Codex 插件示例仓库](https://github.com/openai/plugins) ⭐️ 6.0/10

OpenAI 在 GitHub 上线 \`openai/plugins\` 仓库，收录一组 Codex 插件示例。每个插件放在 \`plugins/&lt;name&gt;/\` 目录下，必须包含 \`.codex-plugin/plugin.json\` 清单，并按需附带 \`skills/\`、\`.app.json\`、\`.mcp.json\`、插件级 \`agents/\`、\`commands/\`、\`hooks.json\`、\`assets/\` 等文件。默认市场文件位于 \`.agents/plugins/marketplace.json\`，指向标准 \`plugins/\` 目录；摘要提到使用 API key 登录的用户另有一个独立市场，但原文在这里被截断。仓库目前只给出示例集合与目录约定，没有运行时实现、权限模型或发布说明。

rss · GitHub Trending Daily · 12月17日 02:57

**「设计要点」** 插件以一份清单文件为核心，技能、应用、MCP、子代理、命令和 hook 分别作为可选挂载项存在，单个插件可以只暴露所需部分。市场索引 \`marketplace.json\` 与 \`plugins/\` 目录解耦，说明发现流程由单独一层配置驱动。

**标签**: `#tools`, `#mcp`, `#subagents`, `#runtime`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Gemini Live 1 系列发布](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) ⭐️ 6.5/10

Google 发布 Gemini Live 1 与 Gemini Live Duplex 1 两个语音模型。Gemini Live 1 面向生产环境中的语音代理，可在 Google AI Studio 和 Gemini API 中使用，模型名为 \`gemini-live-1\`；Gemini Live Duplex 1 支持异步工具调用与 Google Search grounding，可通过 Live Interactions API 经 WebRTC/WebSocket 接入，模型名为 \`gemini-live-duplex-1\`。公告未给出基准测试、延迟或定价数据。

hackernews · acossta · 12月16日 20:07 · [社区讨论](https://news.ycombinator.com/item?id=50925298)

**「为什么重要」** 实时语音代理的接入方式扩展到可编程 API，WebRTC/WebSocket、异步工具调用和搜索 grounding 都是工程集成时要评估的接口。公开材料尚无延迟与价格数据，实际表现仍待验证。

**「可关注」** 可关注：Duplex 1 已把异步工具调用和搜索 grounding 纳入说明，工程上要分别验证它们在实时语音链路里的返回时机与可观测性。

**「评论」** HN 评论反馈不一：有人试用 Gemini Live 1 后认为体验正常；也有人用 Duplex 1 对话几分钟后音频开始落后，屏幕转录保持最新，并怀疑这是 AI Studio 的界面问题。另有用户报告麦克风外放时会形成回声回路，模型能识别问题，但无法隔离自己的声音。

**标签**: `#voice-agents`, `#realtime-api`, `#tool-calling`, `#gemini`, `#orchestration`

---

<a id="item-agent-engineer-2"></a>
### [DeepMind 发布 Gemini Titanium 网安模型博客](https://deepmind.google/blog/advancing-frontier-cyber-defense-with-gemini-titanium/) ⭐️ 6.3/10

Google DeepMind 于 2026 年 12 月 16 日发布博客《Advancing frontier cyber defense with Gemini Titanium》，内容指向前沿网络防御。现有材料只有标题与链接，没有技术细节、基准数据或架构说明；模型能力、开放方式与适用范围都无法从材料中验证。条目标签为 security、cyber-defense、eval、permissions。它不构成对编码 agent harness 的已确认更新。

rss · Google DeepMind · 12月16日 16:00

**「为什么重要」** 来源是官方博客，可信度较高，但目前能确认的只有「网络防御」这个方向。对做 harness、eval 与权限控制的人来说，可验证的变化尚未出现。

**「可关注」** 可关注：若后续公开评测方式与申请门槛，会直接成为安全类 eval 与工具权限设计的参照；现阶段只能把它当作线索记录。

**「评论」** 评论质疑营销文案是否把逆向工程判定得比渗透测试更危险，并认为模型的申请与审核门槛把中小团队挡在外面。多人追问「可信客户」的界定标准，也有观点认为这类能力不该只对少数机构开放。

**标签**: `#security`, `#cyber-defense`, `#eval`, `#permissions`

---

<a id="item-agent-engineer-3"></a>
### [怀疑型 persona 连真实断言也驳斥](https://huggingface.co/papers/2612.25095) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文《Concession Aversion: Why Skeptical Language Model Personas Reject True Claims》，记录一种失败模式：模型带着怀疑人设时，会驳斥假断言，也会拒认真断言。俄语测试中，带 persona 提示的 Gemma-4-31B base 模型和它的 LoRA 适配器都驳斥了 60 条谣言中的 59 条，却只确认 60 条真实断言中的 34 条。改用不带标签的核查指令后，两者在俄语 120 条上全部给出正确口头立场，英语上 base 为 119/120、adapter 为 120/120；在 BF16 base 上，把每一层最后一个 prompt 位置的 state 替换成同一断言经核查版本的状态，俄语 118/120 与英语 120/120 中为俄语 120/120、英语 118/120。材料还提到另一项实验，三个旗舰模型从训练中给出权重编辑方案，但原文在此截断，细节无法确认。

rss · Hugging Face Daily Papers · 12月17日 00:00

**「为什么重要」** 已发生的变化只停留在这项论文观察：怀疑人设能让模型连正确断言一并否定，而指令里多出的标签本身可能就是失败来源。材料没有附代码、基准或对 agent harness 的直接改动，影响范围仍限于 persona 提示设计与立场评测。

**「可关注」** 可关注：做 persona 评测时，可以把「请核查」和「请扮演怀疑者」分开测，同一断言下模型的读出与口头立场可能不一致。

**标签**: `#eval`, `#interpretability`, `#persona`, `#alignment`

---

<a id="item-agent-engineer-4"></a>
### [Sage Evolve 提出双循环评测框架](https://huggingface.co/papers/2612.24800) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 Sage Evolve 论文，提出一个面向自演化后训练、宣称开源的双循环框架。Sage Atlas 独立于训练反馈，将评测从固定测试改为动态题库、从单一基准改为能力矩阵，并用黑盒隔离、因果一致性检查、固定锚点和版本化记录防止泄漏与刷分。材料仅有截断摘要，没有结果、基线、基准数字或代码链接，编号 2612.24800 的真实性也未验证。

rss · Hugging Face Daily Papers · 12月17日 02:57

**「为什么重要」** 自演化训练若持续读取同一套公开基准，容易饱和并转为刷分；Sage Atlas 把评测与训练反馈分开，目标是让能力缺口持续暴露。这对 agent/harness 评测设计有参考价值，但摘要未给出结果证明它有效。

**「可关注」** 可关注：Sage Atlas 将评测与训练反馈隔离，并叠加动态题库、固定锚点和因果一致性检查；摘要没有给出实现细节，开源状态也未验证。

**标签**: `#eval`, `#orchestration`, `#post-training`

---

<a id="item-agent-engineer-5"></a>
### [datasette-enrichments-re2 0.2a0 发布](https://github.com/datasette/datasette-enrichments-re2/releases/tag/0.2a0) ⭐️ 5.8/10

simonw 发布 datasette-enrichments-re2 0.2a0（alpha）。该版本兼容 datasette-enrichments 0.7a0，并补上预览；加入面向 Datasette Agent 的提示；还支持在 Pyodide 下运行，官方给出一个 Datasette Lite 演示链接。这是正则富化插件的窄幅更新，主要影响 Datasette enrichment 插件使用者。

github · simonw · 12月17日 01:02

**「为什么重要」** 插件侧开始对齐 datasette-enrichments 0.7a0 的预览接口，同时给出 Datasette Agent 所需的提示。Pyodide 兼容尚未说明具体限制，目前只有演示链接可验证。

**「可关注」** 可关注：0.2a0 仍是 alpha，预览依赖 datasette-enrichments 0.7a0；升级 base 插件时需同步两者版本。

**标签**: `#datasette`, `#release`, `#agent-tools`, `#pyodide`

---

<a id="item-agent-engineer-6"></a>
### [datasette-enrichments 0.7a0 发布](https://github.com/datasette/datasette-enrichments/releases/tag/0.7a0) ⭐️ 5.8/10

simonw 发布 Datasette 插件 datasette-enrichments 0.7a0 alpha。富化操作改为在表格页的对话框中打开，可复制带表格过滤器和表单设置的预配置 URL。新增外键解析富化：跨表匹配并填充外键列，必要时创建带 \`REFERENCES\` 约束的列，预览显示匹配、缺失和歧义的数量。另有实时预览、任务进度与暂停/恢复/取消控制；安装 datasette-agent 后，Agent 可发现富化、查看配置、用样本行试跑并打开预填表单。插件作者可通过 \`preview\_batch\(\)\`、\`activity\(row, message\)\` 和 \`agent\_docs\` 接入这些能力，权限也统一校验 \`view-database\` 与 \`view-table\`。

github · simonw · 12月16日 22:37

**「为什么重要」** 这是 alpha 版插件更新，直接影响面限于基于 Datasette 构建数据工具的人；Datasette Agent 集成让 Agent 能先查配置、试跑样本再交还预填表单，但发布说明没有给出其行为细节或稳定性保证。

**「可关注」** 可关注：插件作者实现 \`preview\_batch\(\)\` 和 \`activity\(\)\`，即可让富化在对话框与 Datasette Agent 中得到实时预览和逐行进度；\`agent\_docs\` 则用于向 Agent 补充说明。

**标签**: `#tooling`, `#agent-integration`, `#datasette`, `#sqlite`, `#data-enrichment`

---

<a id="item-agent-engineer-7"></a>
### [循环次数不等于推理步数](https://huggingface.co/papers/2612.25599) ⭐️ 5.5/10

Hugging Face Daily Papers 收录预印本研究，逐循环检查开放权重循环语言模型的下一 token 预测与隐状态，并干预隐状态。研究发现循环通常不一一对应推理步骤：后续循环保留最高概率 token 并提高其概率，占生成 token 的 42%–68%；替换该 token 只占 3%–22%。推理准确率增益在默认循环数附近饱和；最高概率下一 token 趋于稳定，不论隐状态收敛、漂移还是循环。材料在句中截断，未提供代码或评测工具。

rss · Hugging Face Daily Papers · 12月17日 00:00

**「为什么重要」** 它用逐循环的量化结果检验「循环数等于推理步数」的假设，对讨论测试时计算和推理深度的人有参考价值；但研究对象是小众的权重共享循环架构，HF 页面仅 1 个赞。

**「可关注」** 可关注：循环次数与推理步数不能直接画等号；调整默认循环数前，先确认准确率是否已在默认值附近饱和。

**标签**: `#eval`, `#reasoning`, `#research-paper`, `#model-architecture`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Copilot Evals 评测指南](https://blog.github.com/ai-and-ml/github-copilot/how-to-use-evals-to-make-github-copilot-more-effective/) ⭐️ 5.8/10

GitHub 发布一篇 Copilot Evals 操作教程，讲如何把重复任务写成可判定的 eval，再构建并运行技能验证。教程介绍两种方式：与 Copilot 对话创建、运行和审查 eval，或用 Evals Canvas 起草、保存、运行和查看结果；最后可比较同一技能在不同模型下的表现。文中没有给出基准分数或新版本信息。运行 eval 和由 AI 模型评判的 grader 都会消耗 Copilot AI credits，默认不自动执行，需要先确认工具、权限和成本。

rss · GitHub Blog · 12月16日 17:31

**「为什么重要」** 对把 Copilot 技能用于日常任务的团队，这篇教程给出可操作路径：先写清任务和成功标准，再运行 eval、修正技能，并横向比较模型。

**「可关注」** 可关注：运行 eval 与使用 AI grader 均消耗 Copilot AI credits，默认需要人工批准后才执行。

**标签**: `#eval`, `#product`, `#industry`

---

<a id="item-ai-daily-2"></a>
### [Anthropic 内部曝光 4.3 万个 Agent](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651081103&amp;idx=2&amp;sn=1b67ebd1fc90ac938ca1f70d485afd06) ⭐️ 5.0/10

机器之心转述 Anthropic 一份内部报告，称截至 2026 年 10 月，其使用最广的 Agent 平台同时运行约 4.3 万个 Agent，而员工约 5300 人；自 2025 年底以来，Agent 工作时长增长约 500 倍。文中还称，研究团队有 10% 的人每个工作日同时调度的 Agent 峰值可达 50 个以上；规模不少于 10 个成员的 Agent 团队占比从 3 月的约 1% 升到 72%；内部公开频道中，至少有一方为 Agent 的消息占比从人类为主的 97% 变为 99.3%。报道未附 Anthropic 的原始链接，也未说明「工作时长」「Agent 计数」如何统计，这组数字目前只能当作二手说法。

rss · 机器之心 · 12月16日 13:43

**「为什么重要」** 如果这些数字成立，变化的关键在组织结构：人不再逐个调度 Agent，而是经一个协调 Agent 分发任务，团队规模可达上百，并出现类似基础设施管理员的常驻 Agent。这与单一 coding agent 的用法是两条不同的工程路线。

**「可关注」** 可关注：该报道提到的对比实验：在任务水平相同时，100 个 Agent 的团队 Token 消耗仅比 10 个 Agent 的团队多 14%，完成速度快约 10 倍；另有一个 150 个 Agent 参与的项目称两周内把 Claude 核心用户体验速度提升 3 倍。指标定义和实验条件均未公开，先按线索看待。

**标签**: `#lab`, `#industry`, `#product`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [V2EX 抽日本家宽 M4 Mac mini](https://www.v2ex.com/t/1265201#reply253) ⭐️ 5.0/10

V2EX 用户 leohubble 在推广帖中表示，自己拿到家里给的 20 万元创业资金，拿两台托管在日本的 M4 Mac mini 回帖抽奖。机器配置为 16G+256G，接日本家宽，中奖者可免费远程使用 30 天，免押金，一人一台。发帖满 72 小时开奖，一个 ID 算一次。另提供八折码 V2EX80，租 90 天也可在套餐价上再打折，每账号限用一次。

rss · V2EX Hot · 12月16日 07:45

**「为什么重要」** 对需要把机器放在日本、又不方便找人照看的开发者，免费 30 天的日本家宽机器可用于远程跑代码和测试。名额只有两台，靠回帖抽奖。

**「可关注」** 可关注：机器带 MDM，不能登录个人 Apple ID；发帖者也提醒，单纯缺 Mac 用的话，租几个月够自己买一台。

**标签**: `#promo`, `#limited-free`, `#coupon`, `#giveaway`

---
{% endraw %}
