---
layout: default
title: "Horizon Summary: 2026-12-14 (ZH)"
date: 2026-12-14
lang: zh
---

{% raw %}
> 从 176 条内容中筛选出 5 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Robota-RSI 自改进机器人 harness](#item-agent-engineer-1) ⭐️ 6.5/10
2. [OpenSauce：机器人技能与环境 MCP 分离](#item-agent-engineer-2) ⭐️ 6.0/10
3. [shot-scraper 用 YAML 描述录屏动作](#item-agent-engineer-3) ⭐️ 5.5/10
4. [Lento 1.0 论最小完备机器人接口](#item-agent-engineer-4) ⭐️ 5.5/10

**[AI 羊毛](#sec-ai-deals)**
1. [韩国明日向 5100 万公民发免费 AI 服务](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Robota-RSI 自改进机器人 harness](https://huggingface.co/papers/2612.13193) ⭐️ 6.5/10

Hugging Face Daily Papers 2026-12-14 收录预印本 Robota-RSI，提出在冻结模型权重的前提下，由 coding agent 依据执行反馈改写机器人 harness 指令和可执行工具。方法分三段：预训练在源任务上学一套共享策略与工具库，consolidation 把工具组合、检查与恢复封装为原生 skill，post-training 再按目标任务适配策略并保留继承 skill。作者称在 34 个 RoboDojo 配置上，Robota-Harness 把 Opus 5.5 成功率从 9.1% 提到 49.4%；在共同成功的布局上，运行速度是预训练 harness 的 1.49 倍，模型成本低 45.5%。目前只有摘要级信息，无代码或仓库链接，数字未经独立复核。

rss · Hugging Face Daily Papers · 12月14日 00:00

**「为什么重要」** 它把改进点放在 harness 指令与工具层，模型权重不动，正好落在 coding agent 与 orchestration 的工程范围。成功率与成本数字如果站得住，会影响评测和工具封装的做法；现在只能算作者声明。

**「可关注」** 可关注：执行反馈能否把工具组合、检查与恢复沉淀成可复用 skill，而不是停留在一次性 prompt 补丁。

**标签**: `#harness`, `#eval`, `#orchestration`, `#coding-agent`, `#memory`

---

<a id="item-agent-engineer-2"></a>
### [OpenSauce：机器人技能与环境 MCP 分离](https://huggingface.co/papers/2612.17072) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-14 收录论文《From My Robot to Yours: Turning Local Experience into Transferable Robot Skills》，当前 50 个赞。论文不走「采新数据、重训权重」的路线，而是考察编码智能体能否把开发者实现和调试任务时积累的经验蒸馏成显式任务技能，再由另一个智能体适配到不同机器人上，无需新数据或再训练。作者提出 OpenSauce，一个框架兼共享平台，把与平台无关的任务技能和与平台绑定的 environment MCP（告诉智能体如何操作各平台的接口）拆开。评估覆盖 sim-to-sim、sim-to-real、real-to-real 迁移，涉及 8 个仿真平台和 2 种真实机器人本体。提供的摘要在此处截断，未给出代码仓库或量化结果。

rss · Hugging Face Daily Papers · 12月14日 00:00

**「为什么重要」** 把「任务怎么做」与「平台怎么操作」分成两层，是编码智能体跨环境复用经验的一种可检验设计。已发生的是论文提出该拆分并给出评估设置；跨平台迁移的实际效果尚缺可查数据。

**「可关注」** 可关注：把调试经验固化成显式、平台无关的技能产物，平台操作细节收进 environment MCP 这类接口，这条分层思路可直接搬到 agent harness 的复用设计上；但当前材料只有抽象与实验规模，没有指标和代码可供复现。

**标签**: `#mcp`, `#coding-agent`, `#eval`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [shot-scraper 用 YAML 描述录屏动作](https://simonwillison.net/2026/Dec/13/shot-scraper-video/) ⭐️ 5.5/10

Simon Willison 在 Datasette Advent Day 13 的条目里介绍了 shot-scraper 的 \`shot-scraper video\` 命令：用一份 YAML 描述针对某个网站的连续操作，同时录制视频。他说这条命令是今年早些时候加进这个 CLI 工具的，格式的设计目标就是方便 agent 编写——agent 先读 \`shot-scraper video --help\` 输出学会语法，再写 YAML。该条目本身很短，正文主要是视频和文档链接，没有给出录制产物格式、性能或可靠性数据。

rss · Simon Willison · 12月13日 23:45

**「为什么重要」** 让 agent 把自己的浏览器操作录成视频，直接对应演示与文档产出的需求。作者把「agent 可读的帮助文本 + YAML 动作序列」当作接口来设计，这个取向本身可验证；它是否比截图序列或直接调用浏览器自动化库更省事，材料没有给出依据。

**「可关注」** 可关注：把可用语法放进 \`--help\` 输出、让 agent 自行读取后再生成 YAML，是这次给出的 agent 接口形态，可作为工具面向 agent 设计时的对照样本。

**标签**: `#coding-agent`, `#browser-automation`, `#tooling`, `#shot-scraper`

---

<a id="item-agent-engineer-4"></a>
### [Lento 1.0 论最小完备机器人接口](https://huggingface.co/papers/2612.18627) ⭐️ 5.5/10

Hugging Face 每日论文收录 Lento 1.0，研究 VLM 与机器人硬件之间的 Agent-Robot Interface（ARI）。作者提出偏差—方差权衡：缺少原语或闭环反馈会带来近似偏差，冗余 API 与无约束写代码会抬高有限数据下的学习方差。两端平衡后，ARI 呈倒 U 形，指向最小完备接口。论文把实时性瓶颈归因于远程 API、冗长 CoT 代码和不断增长的视觉历史；目前只见到摘要片段，没有代码、基准数字和实现细节。

rss · Hugging Face Daily Papers · 12月14日 00:00

**「为什么重要」** 它把「接口给什么原语」变成可权衡的设计变量：少给会逼模型近似，多给会放大选择与学习成本。这与 agent harness 的工具暴露问题同构，但现有证据仅限摘要，结论尚未被基准复现。

**「可关注」** 可关注：设计 agent 工具集时，把缺失原语造成的近似与冗余 API 带来的方差分开度量，再决定接口边界。

**标签**: `#harness`, `#eval`, `#robot-use-agents`, `#vlm`, `#tool-interface`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [韩国明日向 5100 万公民发免费 AI 服务](https://www.reuters.com/business/media-telecom/south-korea-launch-free-homegrown-ai-service-challenge-foreign-rivals-2026-12-14/) ⭐️ 5.0/10

路透社 2026 年 12 月 14 日报道，韩国将推出一款本国开发的免费 AI 服务，覆盖 5100 万公民，以本土产品对标外国厂商。材料只给出报道链接与发布日期，没有申领入口、单用户额度、可用模型和截止时间。服务限韩国居民。Hacker News 上该帖 4 分、1 条评论，同样没提供领取细节。

rss · HN Free API / Credits · 12月14日 08:33

**「可关注」** 可关注：这条目前只能当行业新闻读。非韩国居民没有领取路径，材料也没写额度、模型和截止时间，不要按「免费额度」安排计划。

**标签**: `#free-tier`, `#limited-free`, `#region-restricted`

---
{% endraw %}
