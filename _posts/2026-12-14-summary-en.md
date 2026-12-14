---
layout: default
title: "Horizon Summary: 2026-12-14 (EN)"
date: 2026-12-14
lang: en
---

{% raw %}
> From 176 items, 4 important content pieces were selected

---

**AI Agent Engineer**
1. [OpenSauce 分离技能与环境 MCP](#item-agent-engineer-1) ⭐️ 6.0/10
2. [CoWISE 联合训练 LLM Agent 与世界模型](#item-agent-engineer-2) ⭐️ 6.0/10
3. [Robota-RSI: harness self-improvement for robot-use agents](#item-agent-engineer-3) ⭐️ 6.0/10

**AI Deals**
1. [Kaggle 免费 GPU 消耗变化待核实](#item-ai-deals-1) ⭐️ 6.0/10

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [OpenSauce 分离技能与环境 MCP](https://huggingface.co/papers/2612.17072) ⭐️ 6.0/10

Hugging Face Daily Papers 在 2026-12-14 收录 OpenSauce：用 coding agent 把机器人实现与调试经验蒸馏成显式任务技能，供另一个 agent 适配不同机器人。框架把平台无关的任务技能与平台绑定的 environment MCP 分开，目标是在不采集新数据、不重训权重的情况下完成迁移。作者称在 8 个仿真平台和 2 个真实机器人上评估 sim-to-sim、sim-to-real 与 real-to-real 迁移。条目获 51 次 upvote；提供的摘要在此截断，没有量化结果、实现细节或代码链接。

rss · Hugging Face Daily Papers · Dec 14, 00:00

**「为什么重要」** 它给 agent 工具分层一个具体样本：任务技能可复用，平台差异显式收进 MCP 接口，而不是压进模型权重。跨 8 个仿真平台和 2 个真实机器人的迁移是否稳定，摘要未给出量化结果。

**「可关注」** 可关注：environment MCP 承担平台操作说明，任务技能保持平台无关；摘要未交代这些 MCP 的接口粒度、复用边界与维护成本。

**Tags**: `#coding-agent`, `#mcp`, `#orchestration`, `#eval`

---

<a id="item-agent-engineer-2"></a>
### [CoWISE 联合训练 LLM Agent 与世界模型](https://huggingface.co/papers/2612.18226) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 CoWISE（arXiv 2612.18226，2026-12-14）。该方法联合训练 LLM agent 与世界模型，让世界模型预测的内容和形式由 agent 的任务结果决定，而不是精确复现下一个真实观测。流程分两段：冷启动先教世界模型产出多样的文本与代码形式；联合训练时 agent 依据预测保留或修改动作，任务成败筛出真正有用的预测。作者指出，以往联合训练中世界模型仍在复现环境，只是从变强的 agent 那里获得更多数据。提供的材料只有摘要，没有实验数据、代码、基准或实现细节。

rss · Hugging Face Daily Papers · Dec 14, 00:00

**「为什么重要」** 它把「世界模型该预测什么」变成训练目标的一部分，而不是固定为复现观测。摘要只给了动机与设计，是否提升任务成功率尚未证实。

**「可关注」** 可关注：预测形式（文本或代码）一旦由任务结果筛选，它就成了可调的接口；冷启动阶段的形式多样性是这套设计成立的前提，摘要未说明该阶段如何构造数据。

**Tags**: `#world-models`, `#llm-agents`, `#agent-training`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [Robota-RSI: harness self-improvement for robot-use agents](https://huggingface.co/papers/2612.13193) ⭐️ 6.0/10

Hugging Face Daily Papers on 2026-12-14 listed Robota-RSI, an abstract describing a robot-use harness that coding agents recursively rewrite while model weights stay frozen, relevant to teams building coding-agent harnesses for robot control. The abstract says pre-training learns one shared strategy and executable library across source tasks; consolidation then packages tool compositions, checks, and recovery into skills exposed as native tools, forming Robota-Harness; post-training adapts a separate copy per target task and keeps the inherited skills. On 34 RoboDojo configurations, it reports raising Opus 5.5 success from 9.1% to 49.4%, and on jointly successful layouts running 1.49 times faster with 45.5% lower model cost than the pretrained harness. The item is a truncated aggregator abstract with 9 upvotes, no code or paper detail, and text that cuts off mid-sentence, so the numbers and the &quot;Opus 5.5&quot; label remain unverified.

rss · Hugging Face Daily Papers · Dec 14, 00:00

**「Why it matters」** It offers a concrete harness-level pattern: agents edit instructions and executable tools, then consolidate repeated compositions into native skills without weight updates. The reported jump is large, but it is one abstract-level result with no trace or ablation to inspect.

**「Watch for」** Watch for: whether consolidation into native skills is only a packaging layer or actually changes the action space and recovery behavior — the abstract names checks and recovery inside each skill but gives no mechanism.

**Tags**: `#harness`, `#eval`, `#orchestration`, `#memory`, `#coding-agent`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Kaggle 免费 GPU 消耗变化待核实](https://www.kaggle.com/discussions/product-feedback/766456) ⭐️ 6.0/10

ternaus 在 Kaggle 产品反馈区发帖，标题称 Kaggle 过去几个月在免费 GPU 消耗上「doubled down」。帖内没有给出具体额度、适用模型或环境、地区限制与截止时间，无法核实是放宽还是收紧。Hacker News 上该链接仅 2 分、0 条评论。

rss · HN Free API / Credits · Dec 13, 18:31

**「可关注」** 可关注：帖内没有额度与限制，使用前先核对 Kaggle 免费 GPU 的当前配额、可用环境与有效期。

**Tags**: `#free-tier`, `#limited-free`, `#api`, `#gpu`, `#quota`

---
{% endraw %}
