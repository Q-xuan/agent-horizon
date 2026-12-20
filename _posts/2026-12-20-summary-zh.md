---
layout: default
title: "Horizon Summary: 2026-12-20 (ZH)"
date: 2026-12-20
lang: zh
---

{% raw %}
> 从 155 条内容中筛选出 4 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [pydantic-ai v2.83.0 发布](#item-harness-arch-1) ⭐️ 6.8/10
2. [google-gemini/gemini-skills 仓库上线](#item-harness-arch-2) ⭐️ 5.5/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [GPT-Live-1.2 等三款实时模型发布](#item-agent-engineer-1) ⭐️ 5.5/10

**[AI 羊毛](#sec-ai-deals)**
1. [AIask 上线 Gemini Helium 可试吃](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [pydantic-ai v2.83.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.83.0) ⭐️ 6.8/10

pydantic-ai 发布 v2.83.0，改动集中在 harness 权限、可观测性与 durable 运行。Pax 的 \`auto\` 权限可把规则未覆盖的工具调用交给本次 run 的模型裁定，并通过 \`Permissions\(review=...\)\` 配置；guardrail、工具预算、循环检测、\`Permissions\` 与 \`PlanMode\` 等决策改由 \`ctx.instrumentation\` 记录 span。新增 \`ClaudeAgentModel\`，用 Claude Code 运行 Pydantic AI agent；\`AskUser\` 和 \`HandleDeferredToolCalls\` 可在 Hatchet durable task 中持久等待。Gemini 4 的中途 system prompt 在 \`GoogleInteractionsModel\` 上作为 \`system\_input\` 步骤发送，\`CodeMode.max\_duration\_seconds\` 在会重放编排代码的 durable engine 下发出警告。

github · dsfaccini · 12月19日 13:25

**「设计要点」** 决策类 capability 经 \`ctx.instrumentation\` 写 span，新增 \`on\_activate\`/\`on\_deactivate\` 钩子、\`RunContext.attributed\_capability\_id\` 与 \`CapabilityState\`，后者承载每次 run 的类型化状态。中途加载的 Pax 插件按 deferred capability group 处理，instructions 以 append 语义追加，避免重写 prompt 前缀。

**「改了什么」** 相对上一版，新增 \`ClaudeAgentModel\`、\`Transcriber\` 等接口，\`Workspace.read\_file\` 可把文件读成 \`BinaryContent\`；\`auto\` 权限在规则未决时引入模型复核。行为变化上，\`CodeMode.max\_duration\_seconds\` 在重放编排代码的 durable engine 下改为显式告警，\`AskUser\` 与 \`HandleDeferredToolCalls\` 支持持久等待。

**标签**: `#tools`, `#permissions`, `#runtime`, `#eval`

---

<a id="item-harness-arch-2"></a>
### [google-gemini/gemini-skills 仓库上线](https://github.com/google-gemini/gemini-skills) ⭐️ 5.5/10

Google 在 \`google-gemini/gemini-skills\` 仓库放出一批可复用的 skill，面向 Gemini API、SDK 以及模型与 agent 的交互，配套文档指向 \`ai.google.dev/gemini-api/docs\`。README 给出的动机是：模型知识固定在训练截止点，新库与最佳实践更新快，存在自身补不上的知识缺口，因此用技能包把这块知识喂给模型。该条来自 GitHub Trending 日报，仓库没有版本号，feed 只带 README 摘要，技能格式、目录结构、与 harness 的接入方式均未出现。

rss · GitHub Trending Daily · 12月20日 02:02

**标签**: `#tools`, `#memory`, `#mcp`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [GPT-Live-1.2 等三款实时模型发布](https://latent.space/p/ainews-gpt-live-1-2/) ⭐️ 5.5/10

OpenAI 的 GPT-Live-1.2 把全双工音频架构扩展到视频：前端模型能看、能听、能说，并把请求交给后端推理模型，前端自身没有工具权限；开发者用 speech\_eagerness 控制模型插话的积极程度。Google 同期上线 Gemini Live Duplex 1 与 Live 1：前者在 Artificial Analysis 语音到语音指数上拿到 90.9 居首，后者支持 70+ 语言和 2000+ 音色；更早的 Gemini 4 Live 报 0.39 秒首音时延，称比 3.8 Live 快 3 倍以上。Thinking Machines 发布 Inkling Interaction，410B 总参、11.6B 激活，可边对话边调度工具调用与后端任务，API 仅限设计伙伴，免费 playground 每天 15 次 6 分钟会话。以上来自 Latent Space 的 AINews 汇总：部分链接指向第一方公告，但数字缺少评测方法与复现细节。

rss · Latent Space · 12月19日 06:17

**「为什么重要」** 全双工实时模型的战场已从时延转到每小时成本和「交接给后端 agent」的接口设计。按 Artificial Analysis 的估算，GPT-Live-1.2 每小时输入音频约 $7.50，Gemini Live Duplex 1 约 $8.12，Gemini 4 Live 约 $4.15，Meta Muse Realtime Voice 约 $1.41；Inkling 的 API 价格未披露。对搭实时语音或视频 agent 的团队，这些是可替换的前端候选，但目前只有厂商自报数字。

**「可关注」** 可关注：GPT-Live 的会话压缩在 128K 窗口用到 90% 时触发，同会话内换一个语音引擎，只带最多 8,192 token 历史，先前视频帧在摘要中丢弃；后端在用户打断期间继续跑，是否取消任务由应用自己决定。长会话 harness 需要自备视频侧上下文和取消策略。

**标签**: `#multimodal`, `#realtime-voice`, `#eval`, `#benchmarks`, `#coding-agent`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [AIask 上线 Gemini Helium 可试吃](https://www.v2ex.com/t/1265868#reply14) ⭐️ 5.0/10

AIask 平台称上线新模型 Gemini Helium，并开放新老用户试吃，试吃地址为 aiask.me。领取方式是在 V2EX 帖回帖附上用户 ID，ID 位于网页左上角 LOGO 旁。平台公布价格：按次 $0.00874/次；按量输入 $0.1725/M、输出 $0.8625/M、缓存命中 $0.008625/M。材料未说明试吃额度大小、有效期或是否需绑卡。

rss · V2EX Hot · 12月19日 03:09

**「为什么重要」** 平台写明新老用户均可回帖领额度，并列出按次与按量价格，可作为低成本试用入口。

**「可关注」** 材料只给出价格与领取方式，未说明试吃额度大小、有效期、是否限新用户或需绑卡，也未交代 Gemini Helium 的模型来源。

**标签**: `#credits`, `#promo`, `#free-tier`, `#api`

---
{% endraw %}
