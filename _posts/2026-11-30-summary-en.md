---
layout: default
title: "Horizon Summary: 2026-11-30 (EN)"
date: 2026-11-30
lang: en
---

> From 166 items, 6 important content pieces were selected

---

**Agent Harness Architecture**
1. [fastmcp v4.2.7a2 发布](#item-harness-arch-1) ⭐️ 5.5/10

**AI Agent Engineer**
1. [BaseRSI 免训练 harness 内化](#item-agent-engineer-1) ⭐️ 7.0/10
2. [LongWM-Bench 长时序交互基准](#item-agent-engineer-2) ⭐️ 6.0/10
3. [HF Daily Paper: RoboHarness-RL](#item-agent-engineer-3) ⭐️ 6.0/10
4. [HF 论文：DEAL 单反馈部署测试台](#item-agent-engineer-4) ⭐️ 6.0/10

**AI Deals**
1. [Epic 11.27-12.3 限免游戏汇总](#item-ai-deals-1) ⭐️ 8.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [fastmcp v4.2.7a2 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.7a2) ⭐️ 5.5/10

fastmcp v4.2.7a2 预发布新增 fastmcp-events 的 webhook 投递能力。MCP 服务器可向客户端提供的 HTTPS URL 投递签名事件，通过 webhook-id 重试直至成功，支持无法保持长连接的客户端接收事件。该功能通过 EventsExtension\(webhooks=WebhookDelivery\(...\)\) opt-in，接收方需先通过验证挑战，且订阅和挑战均设上限防止滥用。同时修复 OAuthProxy 刷新令牌撤销竞态、TaskContextSnapshot 凭据暴露、lifespan 持有 task group 时的关闭崩溃等问题。

github · github-actions\[bot\] · Nov 29, 23:43

**「设计要点」** Webhook 投递采用签名载荷与验证挑战机制，客户端需先响应挑战才能接收事件，避免未授权端点被滥用。每个客户端的订阅数和每个主机的挑战数均设上限，从协议层限制泛洪攻击面。

**「改了什么」** 新增 opt-in webhook 事件投递，支持签名载荷、验证挑战与重试。修复 OAuthProxy 刷新令牌撤销竞态、TaskContextSnapshot repr 中的凭据暴露，以及 lifespan 持有 task group 时的关闭崩溃。

**Tags**: `#mcp`, `#runtime`, `#permissions`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [BaseRSI 免训练 harness 内化](https://huggingface.co/papers/2611.24578) ⭐️ 7.0/10

BaseRSI 提出递归 harness 内化范式，使基础视觉-语言模型能通过免训练编辑将 harness（提示/工具）改进写入自身权重，而非仅停留在外部层。该范式针对现有递归自我改进（RSI）的三个痛点：收益被束缚在 harness 外部、黑盒监督仅读取模型输出、编辑位置与强度预先固定。论文同步引入 ReGap 机制，用 harness 在各 transformer 块产生的高维激活差进行逐块监督。Hugging Face Daily Papers 于 2026-11-30 收录该文，获 15 个 upvote；但当前材料未披露完整技术规格、性能基准或实现细节，对 agent harness 设计的实际影响待验证。

rss · Hugging Face Daily Papers · Nov 30, 00:00

**「为什么重要」** 该范式试图将 harness 的增量改进沉淀到模型权重，可能改变现有 agent 迭代中“改 prompt 不改模型”的分离状态。但材料未给出实验规模、效果对比或适用边界，实际影响仍待验证。

**「可关注」** 可关注：BaseRSI 以免训练编辑将 harness 增量写回权重，ReGap 逐块激活差监督是其核心机制，但当前材料缺少可复现的实现细节与基准对比。

**Tags**: `#harness`

---

<a id="item-agent-engineer-2"></a>
### [LongWM-Bench 长时序交互基准](https://huggingface.co/papers/2611.36088) ⭐️ 6.0/10

LongWM-Bench 是一个新发布的 300 任务基准测试，用于评估交互式世界模型在长时序交互中的可靠性。测试目标 rollout 时长为 60–180 秒，通过两个任务套件评估持续控制与重访记忆，结合自动视觉/运动测量与场景 checklist，衡量时间一致性、重访保持、物理与因果有效性等指标。该基准在 12 个现有模型上进行了评估，揭示出外观一致性相近的模型在时序可靠性上存在显著差异。当前可用材料仅为截断摘要，技术细节有限。

rss · Hugging Face Daily Papers · Nov 30, 00:00

**「为什么重要」** 该基准为仿真环境中的交互式世界模型提供了可量化的长时序可靠性评估框架，对相关工程师有直接参考价值。但分析指出其对更广泛的智能体工程社区影响有限，且当前材料未披露具体模型得分或任务难度分布，实际适用范围尚需验证。

**「可关注」** 可关注：LongWM-Bench 通过 300 个 60–180 秒任务、自动视觉/运动测量与场景 checklist，对 12 个交互式世界模型的时间一致性、重访保持和物理有效性进行了多维评估，揭示出外观表现相近的模型在长时序可靠性上存在显著差异。

**Tags**: `#eval`, `#memory`

---

<a id="item-agent-engineer-3"></a>
### [HF Daily Paper: RoboHarness-RL](https://huggingface.co/papers/2611.32016) ⭐️ 6.0/10

On November 30, 2026, Hugging Face Daily Papers featured RoboHarness-RL, an agentic reinforcement learning framework for improving vision-language model \(VLM\)-based robot manipulation through tool calls. The framework starts from supervised fine-tuning on successful teacher demonstrations and further improves the VLM via multi-turn RL with task-outcome rewards, without relying on vision-language-action models or world action models. To support efficient multi-turn training, the authors propose LiteHarness, a hierarchical memory agent skeleton that compresses interaction contexts while preserving task performance, demonstrated with Qwen3.5-9B. The summary is truncated and lacks complete performance metrics or implementation details, leaving the generalizability to other domains unverified.

rss · Hugging Face Daily Papers · Nov 30, 00:00

**「为什么重要」** RoboHarness-RL demonstrates a path to improve compact open-weight VLMs for robot manipulation without requiring specialized VLA or world models, which could lower barriers for agent engineering in embodied AI. However, the truncated summary provides no quantitative performance gains or reproducibility details, so the practical impact remains speculative until the full paper is reviewed.

**「可关注」** 可关注：层次记忆设计（LiteHarness）用于压缩多轮交互上下文，这对构建长对话或复杂工具调用链的agent harnesses有直接参考价值。

**Tags**: `#harness`, `#memory`

---

<a id="item-agent-engineer-4"></a>
### [HF 论文：DEAL 单反馈部署测试台](https://huggingface.co/papers/2611.35765) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-11-30 介绍论文 DEAL，一个可执行测试台，含通用工作区辅助与 AI 研究任务流，用于研究小型 LLM agent 从单反馈部署经验中改进。论文设定任务顺序到达、用户无法反复评估同一任务，指出现有方法多调整 harness 记忆或技能，而参数训练如何利用单反馈仍待探索。当前摘要内容截断，缺关键技术细节、实验与性能数据。该工作面向 agent harness、评估与记忆领域工程师。

rss · Hugging Face Daily Papers · Nov 30, 00:00

**「为什么重要」** 部署后 agent 自主改进是实际需求，参数训练从单反馈中学习是尚未充分探索的方向。DEAL 提供可复现测试环境，支持在顺序任务与单反馈约束下评估策略。目前论文仅发摘要，具体方法与开源状态未证实。

**「可关注」** 可关注：单反馈场景下，agent harness 中参数更新策略与记忆/技能适配的权衡缺乏实证基准，DEAL 或可为此类研究提供可复现环境。

**Tags**: `#eval`, `#harness`, `#memory`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Epic 11.27-12.3 限免游戏汇总](https://www.appinn.com/eggs-261127/) ⭐️ 8.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/eggs-261127/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br /&gt;&lt;br /&gt;Epic平台本周（11.27-12.3）开展限时免费福利活动，发放2款游戏及1份游戏礼包：电脑端可领取双人合作平台跳跃游戏《面包和年糕 / Bread &amp; Fred》，手机端可领取解谜冒险游戏《小贴纸故事 / A Tiny Sticker Tale》，《火之石 – 放置点击英雄RPG / Firestone – Idle Clicker Online RPG》标注价值100美元的礼包（含英雄皮肤、宝箱、200颗宝石）支持电脑、Android、iOS三端领取；领取《火之石》礼包需通过Epic安装并登录游戏，新玩家需先打到第15关。

rss · 小众软件 · Nov 29, 09:44

**「可关注」** 可关注：Epic本周限免内容按终端区分，领取《火之石》礼包需新玩家通关第15关。

**Tags**: `#limited-free`, `#promo`, `#free-game`

---