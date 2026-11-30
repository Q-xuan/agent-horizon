---
layout: default
title: "Horizon Summary: 2026-11-30 (ZH)"
date: 2026-11-30
lang: zh
---

> 从 166 条内容中筛选出 6 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [fastmcp v4.2.7a2 预发布](#item-harness-arch-1) ⭐️ 5.5/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [BaseRSI 提出递归 Harness 内化范式](#item-agent-engineer-1) ⭐️ 7.0/10
2. [LongWM-Bench 长时序世界模型基准](#item-agent-engineer-2) ⭐️ 6.0/10
3. [RoboHarness-RL 框架与 LiteHarness 骨架公开](#item-agent-engineer-3) ⭐️ 6.0/10
4. [DEAL 测试平台提出单反馈 agent 训练](#item-agent-engineer-4) ⭐️ 6.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [Epic 本周免费福利汇总](#item-ai-deals-1) ⭐️ 8.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [fastmcp v4.2.7a2 预发布](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.7a2) ⭐️ 5.5/10

fastmcp v4.2.7a2 预发布新增 \`fastmcp-events\` 的 webhook 事件投递能力，允许 MCP 服务器向客户端提供的 HTTPS 端点 POST 签名事件。该功能通过 \`EventsExtension\(webhooks=WebhookDelivery\(...\)\)\` 启用，要求接收方先完成验证挑战，并对每个客户端的订阅和每个主机的挑战设置上限以防止滥用。同时修复 OAuthProxy 刷新令牌撤销竞态条件、\`TaskContextSnapshot\` repr 中的凭据暴露，以及 lifespan 持有 task group 时的关闭崩溃。

github · github-actions\[bot\] · 11月29日 23:43

**「设计要点」** Webhook 投递采用带外事件通知模式，服务器使用 \`webhook-id\` 保证至少一次投递，通过签名 payload 和验证挑战确保端点所有权。凭据隐藏和竞态修复分别针对序列化表示和令牌生命周期管理。

**「改了什么」** 新增可选 webhook 事件投递，支持无法保持长连接的客户端接收事件。修复 OAuthProxy 刷新令牌撤销竞态、\`TaskContextSnapshot\` 凭据泄露、lifespan 关闭时 task group 持有导致的崩溃。还包含技能路径解析、CLI 类型标签等小修复。

**「评论」** 无社区评论。

**标签**: `#mcp`, `#runtime`, `#permissions`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [BaseRSI 提出递归 Harness 内化范式](https://huggingface.co/papers/2611.24578) ⭐️ 7.0/10

2026 年 11 月 30 日 Hugging Face 每日论文收录 BaseRSI 相关研究，该论文获 15 次 upvote，提出递归 Harness 内化新范式，解决现有递归自改进（RSI）的三个核心痛点：Harness 带来的增益仅停留在基座模型外部、黑盒监督仅能读取模型输出、预定义编辑的位置与强度不精准。该范式下基座模型先优化自身 Harness，再通过免训练编辑将 Harness 新增的能力写入自身权重，基于自身响应迭代多轮。研究配套提出 ReGap 机制，用 Harness 引发的高维激活差异监督每个 Transformer 块。当前公开内容仅为论文摘要，未披露完整技术规格、性能基准与实现细节，标签为 harness。

rss · Hugging Face Daily Papers · 11月30日 00:00

**「为什么重要」** 该研究针对现有递归自改进的 Harness 绑定痛点提出新路径，与 AI Agent Harness 设计方向直接相关，但当前公开信息不完整，尚未证实实际效果与落地可行性。

**「可关注」** 可关注：免训练将 Harness 能力写入基座权重的实现路径，以及 ReGap 机制对 Transformer 块的高维激活监督设计。

**标签**: `#harness`

---

<a id="item-agent-engineer-2"></a>
### [LongWM-Bench 长时序世界模型基准](https://huggingface.co/papers/2611.36088) ⭐️ 6.0/10

LongWM-Bench 于 2026-11-30 发布，是一个包含 300 个任务的基准测试，目标 rollout 时长为 60-180 秒。该基准通过两个任务套件评估交互式世界模型在持续控制和重访记忆方面的长时序可靠性，结合自动视觉与运动测量及场景定制检查表，评估视觉质量、时序一致性、重访保持、物理与因果有效性及相机响应。当前评估覆盖 12 个现有模型，揭示外观一致性相似的模型在重访保持能力上存在显著差异。该基准主要面向从事模拟环境的 agent 工程师，但来源内容为截断摘要，技术细节有限。

rss · Hugging Face Daily Papers · 11月30日 00:00

**「为什么重要」** 该基准首次系统评估交互式世界模型在长时间交互中的重访记忆与物理有效性，填补了现有评估仅关注短期视觉质量的空白。对模拟环境方向的 agent 工程师有直接参考价值，但对更广泛的 agent 工程社区影响有限。

**「可关注」** 可关注：外观一致性相似的模型在重访保持能力上可能存在显著差异，说明视觉质量指标不足以全面评估长时序交互式世界模型的可靠性。

**标签**: `#eval`, `#memory`

---

<a id="item-agent-engineer-3"></a>
### [RoboHarness-RL 框架与 LiteHarness 骨架公开](https://huggingface.co/papers/2611.32016) ⭐️ 6.0/10

2026 年 11 月 30 日 Hugging Face 每日论文推送了面向 VLM 机器人操作的智能体强化学习框架 RoboHarness-RL，以及配套的带层次记忆的智能体骨架 LiteHarness。RoboHarness-RL 先从成功教师演示完成监督微调，再通过多轮带任务结果奖励的强化学习提升 VLM 性能，不依赖视觉语言动作模型或世界动作模型；LiteHarness 通过层次记忆机制压缩多轮交互上下文，同时保留任务性能，当前测试基座为 Qwen3.5-9B。当前摘要内容被截断，无完整性能数据与实现信息，该方案的通用性尚未验证，相关技术对做 Agent 工程、工具调用 VLM 训练、多轮交互记忆设计的开发者有参考价值。

rss · Hugging Face Daily Papers · 11月30日 00:00

**「为什么重要」** 该内容公开了不依赖额外动作模型的 VLM 机器人操作强化学习训练路径，以及层次记忆压缩多轮交互上下文的实现思路，对 Agent 工程中的工具调用 VLM 训练、多轮记忆设计有直接参考价值。但当前摘要被截断，无完整性能与实现细节，方案的通用性尚未得到验证，需结合全文评估实际落地价值。

**「可关注」** 可关注：该方案通过工具调用+多轮强化学习提升 VLM 机器人操作性能、同时用层次记忆压缩多轮交互上下文的组合设计，对轻量 Agent 的训练与上下文管理有参考价值。

**标签**: `#harness`, `#memory`

---

<a id="item-agent-engineer-4"></a>
### [DEAL 测试平台提出单反馈 agent 训练](https://huggingface.co/papers/2611.35765) ⭐️ 6.0/10

2026-11-30，Hugging Face Daily Papers 收录论文，提出 DEAL 可执行测试平台。该平台包含通用工作区辅助与 AI 研究任务流，用于研究小型 LLM agent 从单反馈部署经验中改进的方法。论文指出，现有方案多在固定模型参数下调整 agent harness 的记忆或技能，而基于参数的学习方向仍待探索。当前材料内容被截断，未披露关键技术细节或实验结果。

rss · Hugging Face Daily Papers · 11月30日 00:00

**「为什么重要」** 该工作将单反馈部署经验定位为 agent 训练信号，为 eval、harness 与记忆相关研究提供新评估视角。但论文缺乏实验验证，实际效果尚未证实。

**「可关注」** 可关注：DEAL 测试平台将单反馈部署经验作为 agent 训练信号，与现有记忆/技能调整方案形成对比。

**标签**: `#eval`, `#harness`, `#memory`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Epic 本周免费福利汇总](https://www.appinn.com/eggs-261127/) ⭐️ 8.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/eggs-261127/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br /&gt;&lt;br /&gt;Epic 平台本周（11.27~12.3）限时免费发放 2 款游戏及 1 份游戏礼包：电脑端可领取双人合作平台跳跃游戏《面包和年糕》，手机端可领取解谜冒险游戏《小贴纸故事》，《火之石 – 放置点击英雄 RPG》标注价值 100 美元的礼包电脑、Android、iOS 均可领取。领取《火之石》礼包需通过 Epic 安装并登录游戏，新玩家需先通关第 15 关。

rss · 小众软件 · 11月29日 09:44

**「可关注」** 可关注：Epic 本周免费内容按终端划分领取范围，《火之石》礼包需满足安装登录、新玩家通关第 15 关的限定条件才可领取。

**标签**: `#limited-free`, `#promo`, `#free-game`

---