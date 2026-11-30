---
layout: default
title: "Horizon Summary: 2026-11-30 (ZH)"
date: 2026-11-30
lang: zh
---

> 从 162 条内容中筛选出 6 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [fastmcp v4.2.7a2 预发布](#item-harness-arch-1) ⭐️ 5.3/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [HF 每日论文：BaseRSI 免微调递归自改进](#item-agent-engineer-1) ⭐️ 7.0/10
2. [LongWM-Bench 长期世界模型基准](#item-agent-engineer-2) ⭐️ 6.0/10
3. [HF 论文：RoboHarness-RL](#item-agent-engineer-3) ⭐️ 6.0/10
4. [HF 每日论文：DEAL 单反馈部署学习](#item-agent-engineer-4) ⭐️ 6.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [本周 Epic 免费福利汇总（11.27~12.3）](#item-ai-deals-1) ⭐️ 8.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [fastmcp v4.2.7a2 预发布](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.7a2) ⭐️ 5.3/10

这是 PrefectHQ 出品的 MCP 服务器框架 fastmcp 的 v4.2.7a2 预发布版本，核心新增 fastmcp-events 的 webhook 事件投递能力，同时修复多类安全与运行时问题。新能力允许客户端向服务器提供 HTTPS 地址与密钥，服务器通过带签名的 POST 按 webhook-id 重试投递事件，适配无法维持长连接的客户端场景，接口为 \`EventsExtension\(webhooks=WebhookDelivery\(...\)\)\`，且内置验证挑战与速率限制防止滥用。本次还修复了 OAuthProxy 刷新令牌撤销竞态、TaskContextSnapshot  repr 凭据泄露、lifespan 持有 task group 时的关闭崩溃等问题，共 8 位贡献者参与，其中 3 位为首次贡献者。

github · github-actions\[bot\] · 11月29日 23:43

**「设计要点」** webhook 投递采用签名 POST + 按 webhook-id 重试机制，适配无法维持长连接的客户端事件接收场景；OAuthProxy 竞态修复覆盖刷新令牌撤销的权限边界，TaskContextSnapshot 凭据隐藏降低内存状态泄露风险。

**「改了什么」** 新增 fastmcp-events 的 webhook 事件投递能力；修复 OAuthProxy 刷新令牌撤销竞态、TaskContextSnapshot  repr 凭据泄露、lifespan 持有 task group 时的运行时关闭崩溃，同时修正技能代理的路径解析、参数校验等问题。

**「评论」** 暂无社区评论。

**标签**: `#mcp`, `#tools`, `#permissions`, `#runtime`, `#memory`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [HF 每日论文：BaseRSI 免微调递归自改进](https://huggingface.co/papers/2611.24578) ⭐️ 7.0/10

2026 年 11 月 30 日 Hugging Face 每日论文收录 BaseRSI 相关研究，该研究提出免微调的递归 Harness 内化范式，解决现有递归自改进（RSI）的三类核心问题：Harness 带来的增益仅停留在外部工具层、监督仅能读取模型输出的黑盒模式、编辑的位置与强度预定义导致不精准。研究配套提出 ReGap 监督机制，通过 Harness 对基座模型产生的高维激活差监督每个 Transformer 块，迭代多轮将 Harness 增益写入基座模型自身权重。当前仅公开论文摘要，完整性能数据与实现细节未披露，该条目当日获 33 次 upvote。

rss · Hugging Face Daily Papers · 11月30日 00:00

**「为什么重要」** 该范式突破了传统 RSI 依赖外部 Harness 的边界，为设计可自主迭代优化的 Agent 提供了无需额外微调的技术路径，相关机制可直接指导现有 Harness 系统的改进方向。

**「可关注」** 可关注：免微调权重写入机制是否能在主流开源基座模型上复现，以及 ReGap 激活差监督的通用性边界。

**标签**: `#harness`, `#eval`, `#observability`

---

<a id="item-agent-engineer-2"></a>
### [LongWM-Bench 长期世界模型基准](https://huggingface.co/papers/2611.36088) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-11-30 发布论文摘要，介绍 LongWM-Bench 基准。该基准包含 300 个任务，目标 rollout 时长 60-180 秒，通过两个任务套件评估交互式世界模型的持续控制与重访记忆能力。评估覆盖 12 个模型，指标包括视觉质量、时间一致性、重访保留、物理和因果有效性及相机响应。源内容截断，未披露完整技术实现与模型对比结果，且该领域相对小众，对多数 agent 工程工作的直接适用性有限。

rss · Hugging Face Daily Papers · 11月30日 00:00

**「为什么重要」** 长期交互式世界模型的可靠性评估缺乏标准化工具。LongWM-Bench 提供了任务设计与指标框架，但内容不完整且领域小众，实际价值需待完整论文验证。

**「可关注」** 可关注：LongWM-Bench 将自动视觉运动测量与场景定制检查表结合，这种多维度评估思路可能影响 agent 环境模拟器的评测标准设计。

**标签**: `#eval`, `#memory`

---

<a id="item-agent-engineer-3"></a>
### [HF 论文：RoboHarness-RL](https://huggingface.co/papers/2611.32016) ⭐️ 6.0/10

2026 年 11 月 30 日 HF 每日论文 feed 收录了《RoboHarness-RL: Agentic Reinforcement Learning for VLM-Based Robot Manipulation》的截断摘要，该摘要在当日获得 8 次 upvote，提出面向紧凑开源 VLM 的机器人操作 agentic RL 框架 RoboHarness-RL，以及配套的分层记忆 harness LiteHarness，支持多轮 agent 训练且无需专用视觉语言动作（VLA）模型。实验基于 Qwen3.5-9B 开展，RL 训练可提升任务成功率，该成果对做机器人操作 agent、紧凑开源 VLM 多轮训练的工程师有参考价值。但当前公开内容为截断版本，缺少完整技术细节、性能基准、可复现实现信息，且结论仅针对机器人操作场景，泛化性未证实。

rss · Hugging Face Daily Papers · 11月30日 00:00

**「为什么重要」** 它提出了一种不依赖专用 VLA 模型、通过分层记忆压缩交互上下文来提升紧凑开源 VLM 多轮 agent 训练效率的方案，对机器人操作 agent 的研发有参考价值。但目前论文内容截断，该框架在其他 agent 场景的泛化性、实际性能表现均未得到完整验证。

**「可关注」** 可关注：分层记忆压缩多轮交互上下文的方案，为紧凑开源 VLM 的多轮 agent 训练提供了不依赖专用 VLA 模型的可行路径。

**标签**: `#harness`, `#memory`, `#reinforcement-learning`, `#vlm`

---

<a id="item-agent-engineer-4"></a>
### [HF 每日论文：DEAL 单反馈部署学习](https://huggingface.co/papers/2611.35765) ⭐️ 6.0/10

2026 年 11 月 30 日，Hugging Face Daily Papers 发布论文摘要，介绍可执行测试床 DEAL，用于训练小尺寸 LLM agent，通过部署阶段的单反馈数据提升性能，解决任务顺序到达时用户不愿重复评估相同任务的问题。DEAL 覆盖通用工作区辅助、AI 研究两类相关任务流，当前公开摘要内容截断，未提供完整技术细节、性能数据或实现说明，需查阅完整论文获取全量信息。

rss · Hugging Face Daily Papers · 11月30日 00:00

**「为什么重要」** 该研究瞄准小自托管 agent 部署后的实际迭代痛点，若单反馈参数训练方案可行，可降低用户重复评估成本，对 agent harness 开发与部署后优化场景有参考价值。

**「可关注」** 可关注：小 LLM agent 部署后，参数更新路线与现有记忆/技能适配路线的落地成本对比。

**标签**: `#eval`, `#harness`, `#agent-learning`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [本周 Epic 免费福利汇总（11.27~12.3）](https://www.appinn.com/eggs-261127/) ⭐️ 8.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/eggs-261127/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br /&gt;&lt;br /&gt;少数派整理本周 Epic 限时免费福利，共包含 2 款游戏及 1 份标注价值 100 美元的游戏礼包：《面包和年糕》仅电脑端可领取，《小贴纸故事》仅 Android、iOS 端可领取，《火之石 – 放置点击英雄 RPG》礼包电脑、Android、iOS 均可领取。领取《火之石》礼包需通过 Epic 安装并登录游戏，新玩家需通关第 15 关，所有内容均为限时免费，材料未标注具体截止时间。

rss · 小众软件 · 11月29日 09:44

**「可关注」** 可关注：Epic 本周限免内容按平台划分领取范围，《火之石》礼包存在新玩家需通关第 15 关的前置限制。

**标签**: `#free-tier`, `#promo`, `#limited-free`

---