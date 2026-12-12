---
layout: default
title: "Horizon Summary: 2026-12-13 (ZH)"
date: 2026-12-13
lang: zh
---

{% raw %}
> 从 156 条内容中筛选出 8 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [OpenHands v1.54.0 发布：GitLab 自建与对话预算](#item-harness-arch-1) ⭐️ 6.3/10
2. [FastMCP v4.2.9 默认校验 Host/Origin](#item-harness-arch-2) ⭐️ 5.5/10
3. [LangGraph 1.3.3 发布](#item-harness-arch-3) ⭐️ 5.3/10
4. [EveryInc 39 技能代理插件登热榜](#item-harness-arch-4) ⭐️ 5.0/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Search-Engine Bench 评估 coding agent](#item-agent-engineer-1) ⭐️ 7.0/10
2. [datasette-graphql 3.2a0 发布](#item-agent-engineer-2) ⭐️ 5.5/10
3. [SearchEvo：七层 harness 分解](#item-agent-engineer-3) ⭐️ 5.5/10

**[AI 羊毛](#sec-ai-deals)**
1. [GPT-6.3 Astra 发布，付费额度升至 3 倍](#item-ai-deals-1) ⭐️ 6.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [OpenHands v1.54.0 发布：GitLab 自建与对话预算](https://github.com/OpenHands/OpenHands/releases/tag/v1.54.0) ⭐️ 6.3/10

OpenHands 发布 v1.54.0，属于常规迭代，没有运行时或状态机改动，也没有破坏性变更与迁移说明。四项功能：Project 自带的 profile 不再出现在普通对话的选择器里；git 面板与 composer 的 git 标签改用自建 GitLab 主机拼接 MR、issue 和链接；ACP 侧暴露全部 SDK ACP provider，并把模型发现逻辑做成通用实现；设置里新增 Conversation limits 页面，可设默认对话预算。另有 Canvas 保留自定义 OpenAI 订阅模型 ID、桌面端校验 config/defaults.json 等修复。同批把 agent-server 升到 1.69.0、automation 到 1.40.0、extensions 到 0.46.0。

github · openhands-release-bot\[bot\] · 12月12日 19:42

**「设计要点」** 权限与配置边界上，Project 的 profile 被隔离在普通对话的 picker 之外，profile 选择按上下文分域。模型接入层把 ACP provider 的模型发现从单点实现推广成通用路径。预算控制下沉到设置层的 Conversation limits 页面，会话启动时读取默认值。

**「改了什么」** 相对 v1.53.0：新增自建 GitLab 主机接线、ACP provider 全量暴露与通用模型发现、默认对话预算设置、Project profile 从普通 picker 中排除。Canvas 工具链统一到 TypeScript 7。

**标签**: `#tools`, `#permissions`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [FastMCP v4.2.9 默认校验 Host/Origin](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.9) ⭐️ 5.5/10

FastMCP v4.2.9 把 Host/Origin 校验设为 \`run\(\)\` 绑定 \`127.0.0.1\` 或 \`localhost\` 时的默认行为：请求头里的 Host 或 Origin 指向别的主机就返回 \`421\`。ngrok 之类的隧道和反向代理转发公网域名会被拒，需把域名写进 \`FASTMCP\_HTTP\_ALLOWED\_HOSTS\`（或传 \`allowed\_hosts\`），也可设 \`host\_origin\_protection=False\` 关掉检查；绑定其他地址和走 \`http\_app\(\)\` 的应用行为不变。同版还带一批安全修复：提交到挂载服务器的任务现在经过该服务器的中间件；多个变量分摊同一路径段的资源模板对不匹配长 URI 快速拒绝，且以自身分隔符结尾的值（\`a.b.\` 对 \`\{name\}.\{ext\}\`）不再匹配；OpenAPI 工具拒绝 schema 不允许对象的参数；webhook 接收方的响应只读到体积上限。ID-JAG principal 与 task scope 改为按断言 issuer 作键，同时带 \`iss\` 和 \`sub\` 的 token 任务键随之变化，升级前启动的任务升级后查不到；无 subject 的 token 按 access token 区分会话。另新增 Authplane 认证提供方和一个反馈提交工具，\`fastmcp-slim\[client\]\` 现在会装 \`pyyaml\`。

github · github-actions\[bot\] · 12月12日 00:04

**「设计要点」** 安全边界前移到入口：loopback 绑定时默认按 Host/Origin 白名单拒绝，隧道场景靠显式允许清单或开关放行。任务侧把挂载服务器的中间件套在提交路径外层，认证侧把 principal 和 task scope 的键从 \`sub\` 换成断言 issuer，无 subject 时退到 access token。

**「改了什么」** 相对上一版，\`run\(\)\` 绑回环地址时 Host/Origin 校验从默认关闭改为默认开启，隧道和反代需显式允许 Host 才能访问，属破坏性行为变更。另修掉挂载服务器中间件未生效、资源模板匹配过松、OpenAPI 对象参数放行、webhook 响应无上限等缺口。

**标签**: `#mcp`, `#permissions`, `#runtime`, `#tools`

---

<a id="item-harness-arch-3"></a>
### [LangGraph 1.3.3 发布](https://github.com/langchain-ai/langgraph/releases/tag/1.3.3) ⭐️ 5.3/10

LangGraph 1.3.3 是补丁版本，自 1.3.2 起共 7 项变更。弃用 v3 事件流（event streaming）。修复同一 TranscriptChannel 线程上两个 run 无法同时完成的问题；异步 run 在某次 save 失败后立即中止。\`run.messages\` 只投影已 finalize 的 AIMessage。CLI 的 inmem extra 要求 \`langgraph-api\` 0.20.1 或更新。发布说明只列条目，未给迁移步骤或实现细节。

github · github-actions\[bot\] · 12月12日 00:30

**「改了什么」** v3 事件流被标记弃用，调用方需转向其他流式接口。同一 TranscriptChannel 线程上的并发 run 现在都能跑完；异步 run 在任意一次 save 失败后停止，不再继续写状态。\`run.messages\` 的投影范围收窄到已 finalize 的 AIMessage。新增覆盖 TranscriptChannel 线程时间回退的测试。

**标签**: `#runtime`, `#memory`, `#planning`

---

<a id="item-harness-arch-4"></a>
### [EveryInc 39 技能代理插件登热榜](https://github.com/EveryInc/compound-engineering-plugin) ⭐️ 5.0/10

EveryInc 开源插件 compound-engineering-plugin 进入 GitHub trending。仓库自述为「39 个技能的插件」，面向 Claude Code、Codex、Cursor 等 14 个 AI 编码代理宿主。工作按固定循环组织：构思、计划、构建、评审，最后把这一轮学到的东西写下来，让下一次变更能读到。官方介绍页在 every.to/compound-engineering。来源为 GitHub Trending 聚合，仓库简介未给出运行时、代码路径或权限模型细节。

rss · GitHub Trending Daily · 12月12日 23:00

**「设计要点」** 同一套技能定义分发到 14 个宿主，靠插件层做跨代理复用；循环的最后一环是沉淀，把单次变更的经验写成文本，留在下一次变更可读的位置，等于用文件系统充当跨会话记忆。

**标签**: `#tools`, `#planning`, `#memory`, `#runtime`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Search-Engine Bench 评估 coding agent](https://huggingface.co/papers/2612.16984) ⭐️ 7.0/10

Hugging Face Daily Papers 收录 Search-Engine Bench，论文称这是首个评估 coding agent 搜索引擎开发与优化能力的基准。它包含 47 项贴近现代搜索栈的任务，覆盖搜索流水线搭建与优化、骨干模型训练、RAG 系统开发。每项任务把公共验证数据上的交互开发，与私有 held-out 查询上的隔离评测分开；作者用多种闭源和开放权重 LLM，搭配常见 coding-agent harness 评测。当前摘要被截断，具体模型表现未见完整结果，代码与复现材料是否公开也尚未确认。

rss · Hugging Face Daily Papers · 12月12日 23:00

**「为什么重要」** 对做 coding agent 与 harness 评测的人，关键在评测设计：公共验证集用于交互开发，最终评分放在私有 held-out 查询，针对的是公开数据上调参导致分数虚高。实际能否区分不同 harness 的能力，仍要看尚未披露的完整结果。

**「可关注」** 可关注：它把交互开发限制在公共验证数据，最终评分放在私有 held-out 查询；评测 coding agent 时可参考这一隔离方式。

**标签**: `#eval`, `#coding-agent`, `#harness`, `#retrieval`, `#benchmark`

---

<a id="item-agent-engineer-2"></a>
### [datasette-graphql 3.2a0 发布](https://simonwillison.net/2026/Dec/11/adding-graphql-support-to-datasette/) ⭐️ 5.5/10

datasette-graphql 插件给 Datasette 加了一个 GraphQL 端点，可以直接对 SQLite 里的数据跑 GraphQL 查询。2026 年 12 月 11 日发布的 3.2a0 新增对 Datasette Agent 的支持，构造 GraphQL 查询时能得到 AI 辅助。作者 Simon Willison 在 Advent Day 11 用一段视频演示两者配合，其中还演示了模型（文中称 GPT-6.3 Astra）为他误写成反规范化的鹈鹕数据想出变通写法。这是 alpha 版本，正文没有给出查询耗时、trace 或评测数据。

rss · Simon Willison · 12月11日 23:52

**「为什么重要」** 插件把「写 GraphQL 查询」这一步交出去，让 agent 依据库结构自己拼语句，数据建模出错时也会绕路。目前只有一段演示视频，实际准确率、失败模式都没有证据，影响范围限于 Datasette 生态的使用者。

**「可关注」** 可关注：把 schema 交给 agent 拼查询时，harness 需要能展示并回放它生成的 GraphQL 语句——本例中模型的取舍来自作者写错的表结构，而材料未给出该过程的 trace。

**标签**: `#coding-agent`, `#tooling`, `#graphql`, `#sqlite`

---

<a id="item-agent-engineer-3"></a>
### [SearchEvo：七层 harness 分解](https://huggingface.co/papers/2612.15230) ⭐️ 5.5/10

Hugging Face Daily Papers 于 2026-12-12 列出一篇预印本，提出 SearchEvo，用于开放网络搜索 agent 的 harness 递归自我改进（Harness RSI）。方案的核心是一项七层分解：三层「锁定评测层」（sandbox、zero-cache gateway、judge）保持固定，四层「可进化执行层」（检索工具、证据记忆、循环控制、研究计划）按因果关系排序，以便定位失败来源。作者给出三条动机：静默的检索失败与噪声化的 judge 分数削弱验证，层间耦合缺少因果顺序使归因困难，长而嘈杂的执行轨迹让编辑效果难以预测。所给材料仅为摘要，且在中途截断，没有基准数字、消融实验、执行轨迹或代码仓库；33 个赞只是社区信号，不代表证据强度。

rss · Hugging Face Daily Papers · 12月12日 23:00

**「为什么重要」** 它把「开放网络能力不只在权重里，也在 harness 里」写成了可操作的分层结构，并把验证、归因、编辑三类失败模式单独拎出来，这对做 coding agent / harness 的人是现成的设计对照面。目前只有摘要，分层是否真的改善可归因性尚无数据支撑。

**「可关注」** 可关注：把评测层（sandbox、gateway、judge）固定、只放开按因果排序的执行层，这一约束思路能否压住自改 harness 时的归因噪声，需等完整论文与代码再判断。

**标签**: `#harness`, `#eval`, `#orchestration`, `#memory`, `#coding-agent`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [GPT-6.3 Astra 发布，付费额度升至 3 倍](https://www.ifanr.com/1700660?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 6.0/10

OpenAI 发布新一代旗舰模型 GPT-6.3 Astra，并开始向 ChatGPT 和 Codex 的 Plus、Pro、Business、Edu、Enterprise 用户逐步开放。据爱范儿报道，Plus、Pro 和 Business 用户无需额外付费，模型使用额度提升至上一代的 3 倍；API 标准模式与快速模式速度均提升 25%，基础定价不变，每百万 Token 输入 8 美元、缓存输入 0.4 美元、输出 40 美元。单次请求输入超过 272K Token 时，输入与输出分别涨至每百万 Token 16 美元和 60 美元，且按整个请求计费。新模型另带原生音视频理解和「持续模式」（Persistent），后者可在 Codex 与 Responses API 中让模型连续工作数小时乃至超过一天。该报道没有给出具体的额度数字、开放截止时间，也没有给出口径统一的地区限制，来源为科技媒体而非 OpenAI 官方公告。

rss · 爱范儿 · 12月11日 23:35

**「为什么重要」** 这次是已订阅用户直接加量，不需要加钱，也不用另外排队申请。API 侧速度提升 25% 而基础价未变，因此按量调用的一方能在同样的预算下拿到更多 Token。

**「可关注」** 可关注：单次请求输入超过 272K Token 后，输入和输出单价翻倍，并按整个请求计费。长文档、大仓库上下文这类场景的实际成本会因此跳上一档，接入前应先核算。另外，持续模式虽然能跑数十小时，但据 Artificial Analysis 测试，综合智能指数 63 分低于 Max 推理强度的 64 分，任务成本约为后者的 3 倍，更适合需要反复试错验证的长期任务。

**标签**: `#promo`, `#credits`, `#api`

---
{% endraw %}
