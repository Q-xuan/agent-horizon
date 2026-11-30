---
layout: default
title: "Horizon Summary: 2026-11-30 (EN)"
date: 2026-11-30
lang: en
---

> From 162 items, 6 important content pieces were selected

---

**Agent Harness Architecture**
1. [fastmcp v4.2.7a2 发布](#item-harness-arch-1) ⭐️ 5.3/10

**AI Agent Engineer**
1. [HF 每日论文：BaseRSI 免训练 harness 内化](#item-agent-engineer-1) ⭐️ 7.0/10
2. [LongWM-Bench 长时程世界模型基准发布](#item-agent-engineer-2) ⭐️ 6.0/10
3. [RoboHarness-RL 改进机械操控](#item-agent-engineer-3) ⭐️ 6.0/10
4. [HF论文: DEAL 单反馈Agent训练](#item-agent-engineer-4) ⭐️ 6.0/10

**AI Deals**
1. [本周Epic限免福利汇总（11.27~12.3）](#item-ai-deals-1) ⭐️ 8.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [fastmcp v4.2.7a2 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.7a2) ⭐️ 5.3/10

fastmcp v4.2.7a2 预发布版本为 fastmcp-events 新增 webhook 投递能力。MCP 服务器可向客户端提供的 HTTPS URL 发送签名 POST 事件，并以 webhook-id 重试直至成功；该功能通过 EventsExtension\(webhooks=WebhookDelivery\(...\)\) 显式启用，接收方需先响应验证挑战，且订阅与挑战次数均设上限防止滥用。同时修复 OAuthProxy 刷新令牌撤销竞态、TaskContextSnapshot repr 中的凭据暴露，以及 lifespan 持有 task group 时的关闭崩溃。

github · github-actions\[bot\] · Nov 29, 23:43

**「设计要点」** 事件投递采用客户端托管端点、服务端签名重试模型，验证挑战与速率限制构成滥用防护边界。OAuthProxy 竞态修复收紧权限边界，TaskContextSnapshot repr 隐藏避免敏感状态泄露至日志或调试输出。

**「改了什么」** 相对 v4.2.6，本次预发布新增可选的 webhook 事件投递通道；修复 OAuthProxy 刷新令牌撤销竞态、TaskContextSnapshot repr 凭据泄露、lifespan 持有 task group 时关闭崩溃；调整 proxied skills 列表过滤与 skill 路径编码，拒绝无 for\_subscription 的事件订阅参数，并修正 generate-cli 的可选与联合参数类型标签。

**Tags**: `#mcp`, `#tools`, `#permissions`, `#runtime`, `#memory`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [HF 每日论文：BaseRSI 免训练 harness 内化](https://huggingface.co/papers/2611.24578) ⭐️ 7.0/10

2026年11月30日Hugging Face每日论文收录BaseRSI相关研究，提出免训练递归Harness内化范式，解决现有递归自改进（RSI）的三项核心痛点：harness增益停留在模型外部、仅能通过模型输出做黑盒监督、编辑位置与强度预定义不精准。该范式下base模型先迭代优化自身harness，再将harness带来的增益通过免训练编辑写入自身权重，多轮基于自身响应完成迭代；配套ReGap监督机制，以harness在Transformer块产生的高维激活差作为逐块监督信号。该研究面向agent harness设计与自改进agent研发方向的工程师，当前条目获得33次社区点赞。

rss · Hugging Face Daily Papers · Nov 30, 00:00

**「为什么重要」** 该研究针对现有递归自改进的核心痛点提出可用的免训练范式，为agent harness设计与自改进agent研发提供新的技术路径，不过当前公开摘要未披露完整性能数据与实现细节。

**「可关注」** 可关注：免训练将harness增益写入模型权重的路径，以及用Transformer块激活差做逐块监督的ReGap机制，可降低自改进agent的迭代成本。

**Tags**: `#harness`, `#eval`, `#observability`

---

<a id="item-agent-engineer-2"></a>
### [LongWM-Bench 长时程世界模型基准发布](https://huggingface.co/papers/2611.36088) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-11-30 发布 LongWM-Bench，一个面向长时程交互式世界模型的基准测试。该基准包含 300 个任务，目标 rollout 时长为 60–180 秒，设置持续控制与重访记忆两个任务套件，通过组合输入、控制指令重复变更及六类轨迹（含延迟与重复重访）评估模型。评估结合自动视觉与运动测量，以及场景定制检查表，覆盖视觉质量、时间一致性、重访保留、物理与因果有效性、相机响应。对 12 个交互式世界模型的初步评估显示，外观一致性相近的模型在重访保留等能力上存在显著差异。当前材料内容截断，未披露完整技术实现与全部评估结论。

rss · Hugging Face Daily Papers · Nov 30, 00:00

**「为什么重要」** 当前世界模型评估多聚焦短期视觉质量与动作跟随，难以验证模型在长期交互中的可靠性。LongWM-Bench 首次系统化引入持续控制与重访记忆评估，对构建需要长期记忆的工作流有直接参考价值。但该领域相对细分，对通用 agent 工程的广泛影响尚未证实。

**「可关注」** 可关注：该基准将自动测量与场景定制检查表混合使用，这种评估设计可能影响后续世界模型评测的指标选择。

**Tags**: `#eval`, `#memory`

---

<a id="item-agent-engineer-3"></a>
### [RoboHarness-RL 改进机械操控](https://huggingface.co/papers/2611.32016) ⭐️ 6.0/10

RoboHarness-RL 是一个面向 VLM 机器人操作的 agentic RL 框架，通过工具调用与任务结果奖励进行多轮训练，无需专用视觉语言动作模型。其配套的 LiteHarness 采用分层记忆压缩交互上下文，提升训练效率。当前实验基于 Qwen3.5-9B，但摘要未披露完整性能基准与可复现实现细节。该工作目前仅验证机器人操作场景，向其他 agent 领域的泛化能力未证实。

rss · Hugging Face Daily Papers · Nov 30, 00:00

**「为什么重要」** 该工作尝试用通用 VLM 替代专用 VLA 模型，若成立可降低机器人 agent 的模型门槛。但当前证据仅来自截断摘要与单一机器人任务域，跨域有效性待验证。

**「可关注」** 可关注：LiteHarness 的分层记忆机制展示了压缩多轮 agent 交互上下文的工程路径，但其通用性开销需待完整论文验证。

**Tags**: `#harness`, `#memory`, `#reinforcement-learning`, `#vlm`

---

<a id="item-agent-engineer-4"></a>
### [HF论文: DEAL 单反馈Agent训练](https://huggingface.co/papers/2611.35765) ⭐️ 6.0/10

2026年11月30日，Hugging Face Daily Papers收录论文介绍DEAL可执行测试床。该测试床面向通用工作区辅助、AI研究两类任务流，支持训练小尺寸LLM agent从单反馈部署经验中学习，无需用户对相同任务重复评估即可提升性能。当前公开内容仅包含论文摘要，无完整技术细节、性能数据或实现说明，完整价值需查阅原论文，相关研究对开发小尺寸LLM agent、设计agent harness的工程师有参考价值。

rss · Hugging Face Daily Papers · Nov 30, 00:00

**「为什么重要」** 该研究针对小尺寸自托管LLM agent部署后难以持续改进的痛点，探索了无需用户重复参与的参数学习路径，区别于当前主流的调整agent harness记忆/技能、固定模型参数的方案，对低干预agent迭代流程的设计有参考意义。

**「可关注」** 可关注：当前主流agent harness多通过调整记忆或技能实现部署后改进，该研究尝试从参数层面利用单反馈部署数据，是不同于现有方案的改进方向。

**Tags**: `#eval`, `#harness`, `#agent-learning`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [本周Epic限免福利汇总（11.27~12.3）](https://www.appinn.com/eggs-261127/) ⭐️ 8.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/eggs-261127/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br /&gt;&lt;br /&gt;本周Epic平台推出11.27~12.3时段限时免费福利，包含2款游戏及1份游戏礼包。《面包和年糕 / Bread &amp; Fred》仅支持电脑端领取，《小贴纸故事 / A Tiny Sticker Tale》仅支持手机端领取，《火之石 – 放置点击英雄RPG / Firestone – Idle Clicker Online RPG》的标注价值100美元礼包支持电脑、Android、iOS三端领取。领取《火之石》礼包需通过Epic安装并登录游戏，新玩家需先通关第15关。

rss · 小众软件 · Nov 29, 09:44

**「为什么重要」** 本周限免福利均为原价付费内容，错过本周领取窗口后将无法免费获取，其中《火之石》礼包标注价值100美元，新玩家仅需完成基础关卡即可领取，性价比突出。

**「可关注」** 可关注：《火之石》礼包需通过Epic安装登录游戏，新玩家需通关第15关，电脑、Android、iOS三端可分别领取对应平台的礼包。

**Tags**: `#free-tier`, `#promo`, `#limited-free`

---