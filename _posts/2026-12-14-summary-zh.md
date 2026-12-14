---
layout: default
title: "Horizon Summary: 2026-12-14 (ZH)"
date: 2026-12-14
lang: zh
---

{% raw %}
> 从 176 条内容中筛选出 4 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Agent 工程师日报](#sec-agent-engineer)**
1. [OpenSauce 拆分技能与环境 MCP](#item-agent-engineer-1) ⭐️ 6.0/10
2. [CoWISE 联合训练 Agent 与世界模型](#item-agent-engineer-2) ⭐️ 6.0/10
3. [Robota-RSI 自改进机器人执行框架](#item-agent-engineer-3) ⭐️ 6.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [Kaggle 免费 GPU 配额变动待核实](#item-ai-deals-1) ⭐️ 6.0/10

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [OpenSauce 拆分技能与环境 MCP](https://huggingface.co/papers/2612.17072) ⭐️ 6.0/10

Hugging Face Daily Papers 收录一篇论文，介绍 OpenSauce 框架：它用 coding agent 把机器人调试经验蒸馏成显式任务技能。该框架把平台无关的任务技能与平台绑定的环境 MCP 分开，让另一个 agent 无需新数据或重训即可适配不同机器人。论文称已在 8 个仿真平台和 2 种真实机器人本体上评估 sim-to-sim、sim-to-real 与 real-to-real 迁移，但所给摘要没有量化结果、实现细节或代码仓库链接。该条目获 51 个赞。

rss · Hugging Face Daily Papers · 12月14日 00:00

**「为什么重要」** 它把可迁移能力放进显式的任务技能，把平台差异收进 MCP 接口；这给跨机器人、相机或场景迁移提供了一种可检查的分层方式。当前只有摘要，效果还缺量化证据，不能把框架声明当成已验证结论。

**「可关注」** 可关注：它把平台无关的任务技能与平台绑定的 MCP 分开，试图不重训权重完成迁移；摘要没给量化结果，接口边界和失败案例需看正文核对。

**标签**: `#coding-agent`, `#mcp`, `#orchestration`, `#eval`

---

<a id="item-agent-engineer-2"></a>
### [CoWISE 联合训练 Agent 与世界模型](https://huggingface.co/papers/2612.18226) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 CoWISE，提出联合训练 LLM Agent 与世界模型。它不让世界模型复现真实的下一观测，而由 agent 的任务结果决定预测的内容与形式：冷启动阶段先教世界模型输出多样的文本与代码形式，随后在联合训练中，agent 依据世界模型的预测保留或修改每个动作。作者称这区别于以往的联合训练——那些方法中世界模型仍在复现环境，只是从变强的 agent 那里获得更多训练数据。当前只有摘要，没有基准结果、代码或实现细节，Hugging Face 页面显示 16 个赞。

rss · Hugging Face Daily Papers · 12月14日 00:00

**「为什么重要」** 世界模型的价值在于帮 agent 预判动作后果，但按逐字复现下一观测来训练，容易把容量花在与决策无关的细节上。CoWISE 把监督信号从观测保真度换成任务成败，思路对 agent 规划架构有参考价值；它是否真能改善决策质量，目前摘要没有给出证据。

**「可关注」** 可关注：若世界模型的训练目标改为由任务结果筛选，评估 harness 就需要能分开度量「预测准确」与「对决策有用」这两件事。

**标签**: `#world-models`, `#llm-agents`, `#agent-training`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [Robota-RSI 自改进机器人执行框架](https://huggingface.co/papers/2612.13193) ⭐️ 6.0/10

Hugging Face Daily Papers 收录的 Robota-RSI 摘要称，编码 agent 用执行反馈改写 harness 指令与可执行工具，模型权重保持冻结。流程分三步：预训练在源任务上学习共享策略和可执行库；整合阶段把工具组合、检查与恢复封装成原生工具，产出 Robota-Harness；后训练让独立副本适配目标任务，并保留继承技能。摘要在 34 个 RoboDojo 配置上报告，Opus 5.5 成功率从 9.1% 升到 49.4%；在共同成功的布局上，相对预训练 harness 运行快 1.49 倍、模型成本降 45.5%。这些数字只出现在单条摘要里，摘要截断在 PEAR 迁移处，没有代码或论文细节，Opus 5.5 的名称也无法核实，页面仅有 9 个赞。

rss · Hugging Face Daily Papers · 12月14日 00:00

**「为什么重要」** 对做 coding agent 与 harness 的人，这条线索把自我改进放在指令、工具库和技能封装层，不改模型权重；若结果可复现，说明 harness 层存在可测的优化空间。当前证据只有摘要级汇总数，迁移结论和成本收益都尚未展开。

**「可关注」** 可关注：把工具组合、检查和恢复封装成原生技能，是否能同时降低模型调用成本与执行时间；摘要只给了 1.49 倍和 45.5% 两个汇总数，没有消融或执行轨迹。

**标签**: `#harness`, `#eval`, `#orchestration`, `#memory`, `#coding-agent`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Kaggle 免费 GPU 配额变动待核实](https://www.kaggle.com/discussions/product-feedback/766456) ⭐️ 6.0/10

Kaggle 官方 Product Feedback 讨论区出现一条关于免费 GPU 消耗的帖子，作者 ternaus，发布时间为 2026 年 12 月 13 日。标题写「Free GPU consumption doubled down at Kaggle in the past few months」，正文没有给出具体额度、可用加速器型号、运行环境、地区限制或截止时间。目前只有标题与链接，「doubled down」指向放宽还是收紧也无法从材料判断。

rss · HN Free API / Credits · 12月13日 18:31

**「可关注」** 可关注：这条线索缺额度与限制细节，依赖 Kaggle Notebooks 免费 GPU 的人应先回原帖核对当前配额与可用加速器，再决定是否调整原有预算。

**标签**: `#free-tier`, `#limited-free`, `#api`, `#gpu`, `#quota`

---
{% endraw %}
