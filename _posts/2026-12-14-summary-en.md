---
layout: default
title: "Horizon Summary: 2026-12-14 (EN)"
date: 2026-12-14
lang: en
---

{% raw %}
> From 176 items, 5 important content pieces were selected

---

**AI Agent Engineer**
1. [Robota-RSI: coding agent 自改 harness，权重冻结](#item-agent-engineer-1) ⭐️ 6.5/10
2. [OpenSauce 把任务技能与环境 MCP 分离](#item-agent-engineer-2) ⭐️ 6.0/10
3. [shot-scraper video 让 agent 录浏览器操作](#item-agent-engineer-3) ⭐️ 5.5/10
4. [Lento 1.0 提出最小完备机器人接口](#item-agent-engineer-4) ⭐️ 5.5/10

**AI Deals**
1. [韩国推全民免费 AI 服务，领取细则未公布](#item-ai-deals-1) ⭐️ 5.0/10

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Robota-RSI: coding agent 自改 harness，权重冻结](https://huggingface.co/papers/2612.13193) ⭐️ 6.5/10

Hugging Face Daily Papers 于 2026-12-14 收录预印本 Robota-RSI：模型权重保持不变，由 coding agent 依据执行反馈改写 harness 指令与可执行工具。预训练阶段跨源任务学一套共享策略与可执行库；consolidation 把工具组合、检查与恢复流程封装成以原生工具形式暴露的 skill，产出 Robota-Harness；post-training 再为每个目标任务复制一份策略做适配，并保留继承的 skill。作者称在 34 个 RoboDojo 配置上，Opus 5.5 成功率从 9.1% 升到 49.4%；在共同成功的布局上，相比预训练 harness 快 1.49 倍、模型成本降低 45.5%。目前只有摘要级信息，无代码或仓库链接，数据与指标均为作者单方声明，未复核。

rss · Hugging Face Daily Papers · Dec 14, 00:00

**「为什么重要」** 这条路线把改进压力放在 harness 而非权重上：指令、工具、skill 组合都可被 agent 递归修改，权重固定。若数字站得住，它给出一套可复用的划分——跨任务共享策略、consolidation 沉淀、按任务适配——对做 harness 与 eval 的人是直接参照。但迁移与成本优势目前只来自作者自报的 RoboDojo 结果，尚无第三方复现。

**「可关注」** 可关注：材料把「工具组合 + 检查 + 恢复」显式定义为可封装的 skill 单元，并作为原生工具暴露；这一层抽象是否可迁移到非机器人任务，摘要未给方法细节，需读原文验证。

**Tags**: `#harness`, `#eval`, `#orchestration`, `#coding-agent`, `#memory`

---

<a id="item-agent-engineer-2"></a>
### [OpenSauce 把任务技能与环境 MCP 分离](https://huggingface.co/papers/2612.17072) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-14 收录论文《From My Robot to Yours》，研究 coding agent 能否把开发者调试机器人的经验蒸馏成显式任务技能，再由另一个 agent 适配到不同机器人，无需新数据、不重训权重。作者提出 OpenSauce 框架与共享平台，把与平台无关的任务技能，同平台绑定的环境 MCP（告诉 agent 如何操作各平台的接口）分开。评测覆盖 sim-to-sim、sim-to-real、real-to-real 三类迁移，跨 8 个仿真平台和 2 个真实机器人本体。摘要在此处截断，未见官方仓库、代码或量化结果；该条目获 50 次 upvote。

rss · Hugging Face Daily Papers · Dec 14, 00:00

**「为什么重要」** 值得看的是分层方式：任务技能做成可移植资产，平台操作留在环境 MCP 里。这套划法对 coding agent harness 的技能与环境解耦有参照价值，但跨 8 个仿真平台的实际迁移效果目前没有数据支撑，结论仍属未证实。

**「可关注」** 可关注：把任务知识写成显式技能、把平台操作收进 MCP 接口，是一条可复用的分层路径；在量化结果公开前，不宜把它当作已验证的零样本迁移方案。

**Tags**: `#mcp`, `#coding-agent`, `#eval`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [shot-scraper video 让 agent 录浏览器操作](https://simonwillison.net/2026/Dec/13/shot-scraper-video/) ⭐️ 5.5/10

Simon Willison 在 Datasette Advent Day 13 发文，介绍 shot-scraper CLI 里的 \`shot-scraper video\` 命令。该命令今年早些时候加入，用 YAML 描述一串针对网站的动作，执行的同时录制视频。这个格式按 agent 易写来设计：agent 先读 \`shot-scraper video --help\` 学会语法，再自己写出脚本。原文只是一段指向 YouTube 视频和文档页的简短引子，没有给出示例脚本、性能数字或实现细节。

rss · Simon Willison · Dec 13, 23:45

**「为什么重要」** 录制浏览器操作从人工点击变成一段 agent 可以自己写的 YAML，演示与文档录屏的门槛因此降低。实际可用性尚未验证：原文没有附产出视频，也没有对比基线。

**「可关注」** 可关注：把 \`--help\` 输出当作 agent 的接口文档，是一条廉价的学习入口，值得看它在真实 agent 会话里够不够用。

**Tags**: `#coding-agent`, `#browser-automation`, `#tooling`, `#shot-scraper`

---

<a id="item-agent-engineer-4"></a>
### [Lento 1.0 提出最小完备机器人接口](https://huggingface.co/papers/2612.18627) ⭐️ 5.5/10

Hugging Face 每日论文收录 Lento 1.0（2026-12-14，45 赞），研究 VLM 驱动机器人 agent 的实时控制问题。论文给的动机是：闭源大 VLM 泛化好，但远程 API、冗长的 CoT 代码、不断膨胀的视觉历史拖慢实时控制；紧凑开源 VLM 快得多，却在操作任务上明显落后。作者把 VLM 与机器人硬件之间的动作与反馈层称为 Agent-Robot Interface（ARI），指出其中存在偏差-方差权衡：缺原语或缺闭环反馈会带来近似偏差，API 冗余与无约束写码会抬高有限数据下的学习方差；两侧平衡后 ARI 呈现倒 U 形，最优落在「最小完备」接口。目前只见到摘要片段，没有基准数字、代码或实现细节。

rss · Hugging Face Daily Papers · Dec 14, 00:00

**「为什么重要」** 同一套权衡也出现在 agent harness 的工具接口上：工具太少，模型只能猜；工具太多，选择成本和上下文负担上升。论文提供了机制层面的解释框架，但可迁移性尚未被实验证实——摘要里没有给出量化结果。

**「可关注」** 可关注：论文把「缺原语」「缺闭环反馈」「API 冗余」「无约束写码」列为四个独立误差来源，可以拿来逐项对照自己 agent 的工具集与反馈回路；这只是概念框架，尚无数据支撑。

**Tags**: `#harness`, `#eval`, `#robot-use-agents`, `#vlm`, `#tool-interface`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [韩国推全民免费 AI 服务，领取细则未公布](https://www.reuters.com/business/media-telecom/south-korea-launch-free-homegrown-ai-service-challenge-foreign-rivals-2026-12-14/) ⭐️ 5.0/10

韩国宣布面向本国约 5100 万民众推出一项免费的国产 AI 服务，路透社于 2026 年 12 月 14 日报道，定位是对标境外同类产品。目前公开的材料只有报道链接与标题层面的信息：没有公布具体模型、额度、价格档位，也没有发放个人账号的入口页面或申请流程。适用对象限于韩国居民，其他地区读者无法直接领取。截止时间同样未在材料中出现。

rss · HN Free API / Credits · Dec 14, 08:33

**「可关注」** 可关注：原文未给出额度、资格细则与领取入口，暂时无法判断实际可用性；只对在韩国境内、能走本地实名与申请流程的人有意义。

**Tags**: `#free-tier`, `#limited-free`, `#region-restricted`

---
{% endraw %}
