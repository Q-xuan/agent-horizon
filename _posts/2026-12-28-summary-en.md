---
layout: default
title: "Horizon Summary: 2026-12-28 (EN)"
date: 2026-12-28
lang: en
---

{% raw %}
> From 173 items, 4 important content pieces were selected

---

**Agent Harness Architecture**
1. [Graphiti MCP Server v2.0.0 发布](#item-harness-arch-1) ⭐️ 7.3/10
2. [Microsoft Agent Lightning v1.0 走红 GitHub 趋势榜](#item-harness-arch-2) ⭐️ 6.0/10
3. [GitHub 趋势：anthropics/claude-code-action](#item-harness-arch-3) ⭐️ 5.0/10

**AI Agent Engineer**
1. [Simon Willison：编码 agent 让技术债容忍度大降](#item-agent-engineer-1) ⭐️ 5.5/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [Graphiti MCP Server v2.0.0 发布](https://github.com/getzep/graphiti/releases/tag/mcp-v2.0.0) ⭐️ 7.3/10

getzep/graphiti 发布 Graphiti MCP Server 2.0.0，底层升级到 Graphiti Core 1.0.1。这是破坏性版本：凡读写图数据的工具都必须显式传组，服务器级 group 配置被移除，\`sse\` 传输方式被删除，社群构建从 \`add\_memory\` 中拆成独立工具。两个 Docker 镜像把存在漏洞的 \`orjson\` 换成 \`meteorjson\` 3.13.0 及其 \`orjson\` 兼容层，从源码运行需要 Python 3.11 或更高版本。

github · danielchalef · Dec 27, 23:00

**「设计要点」** 作用域从服务器级配置下沉到单次工具调用：\`add\_memory\` 接受 \`group\_id\`，\`search\_nodes\` 与 \`search\_memory\_facts\` 接受 \`group\_ids\`。传输层只保留 \`http\`（客户端走 \`/mcp/\` 端点）与 \`stdio\`；社群摘要刷新独立为 \`build\_communities\` 工具，不再挂在写入路径上。

**「改了什么」** 相对 mcp-v1.1.5：移除 \`--group-id\`、\`GRAPHITI\_GROUP\_ID\`、\`graphiti.group\_id\`；\`sse\` 配置在启动前必须改掉；\`add\_memory\` 不再接受 \`update\_communities\`；依赖从 \`orjson\` 换为 \`meteorjson\`。Docker 镜像分两个：自带 FalkorDB 的 \`zepai/knowledge-graph-mcp:2.0.0\`，以及外接 Neo4j 或 FalkorDB 的 \`2.0.0-standalone\`，都支持 Linux AMD64 与 ARM64。已有数据库升级前需先看 group 迁移说明，使用自定义 FalkorDB 图时尤其如此。

**Tags**: `#mcp`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [Microsoft Agent Lightning v1.0 走红 GitHub 趋势榜](https://github.com/microsoft/agent-lightning) ⭐️ 6.0/10

Microsoft 的 Agent Lightning 以约 3,500 行的轻量代码训练 AI agent，主打直接驱动真实 harness 做 agentic RL，仓库由 MIT 许可证发布，并提供文档和技术报告。该仓库在 2026-12-28 上榜 GitHub Daily Trending，条目来源是趋势 RSS，不是发布说明。仓库已在 v1.0 完成整体重构，v1.0 之前的旧版本保留在单独分支；条目没有给出破坏性变更清单，也没有迁移步骤。公开说明集中在一处示例：2026/11 发布的数学推理 Score Centering，配套 GRPO 和 score centering 预设、INT8 推理，以及一条被截断的 INT4 attention 相关说明。

rss · GitHub Trending Daily · Dec 28, 02:36

**「设计要点」** 设计要点在于训练循环直接对接 agent 的真实 harness，不在简化环境里重放策略；仓库规模约 3,500 行，文档标明 MIT 许可证，但条目没有展开运行时、工具层或权限细节。

**「改了什么」** v1.0 是整体重构，v1.0 之前的版本另置分支；重构内容与兼容性影响未见具体说明。2026/11 新增数学推理的 Score Centering 示例，带 GRPO、score centering 预设与 INT8 推理。

**Tags**: `#eval`, `#runtime`, `#rl-training`

---

<a id="item-harness-arch-3"></a>
### [GitHub 趋势：anthropics/claude-code-action](https://github.com/anthropics/claude-code-action) ⭐️ 5.0/10

The official \`anthropics/claude-code-action\` repo appeared on GitHub Trending Daily. Its blurb describes a general-purpose GitHub Action that runs Claude Code in pull request and issue workflows, answering questions and implementing code changes. Instead of a fixed trigger, activation is decided from workflow context: \`@claude\` mentions, issue assignment, or automation tasks launched with an explicit prompt. Authentication covers the Anthropic direct API \(API key or workload identity federation\), Amazon Bedrock, Google Vertex AI, and Microsoft Foundry, with the last name cut off in the truncated description. The listing carries no release, changelog, version, or implementation detail on sandboxing and permissions.

rss · GitHub Trending Daily · Dec 28, 02:36

**「设计要点」** Two design choices stand out: activation is inferred from workflow context rather than an explicit command, and the model backend is pluggable across first-party, Bedrock, Vertex, and Foundry endpoints. The truncated blurb gives no visibility into the runner, sandbox, or permission model.

**Tags**: `#tools`, `#permissions`, `#ci-integration`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Simon Willison：编码 agent 让技术债容忍度大降](https://simonwillison.net/2026/Dec/27/hn-51072289/) ⭐️ 5.5/10

Simon Willison 在 2026-12-27 转述了他在 Hacker News 上关于 Colin Percival 访谈的评论（HN 51035138，评论 51072289）。他说，自从重度使用编码 agent 以来，他对技术债的容忍度“大幅下降”。过去积累技术债是用开发时间做权衡；现在把方法重构成新类、并同步更新测试、文档和全部调用点，变成了一句 prompt，可以当作支线任务运行，几分钟后审阅结果。这只是从业者的经验判断，文中没有代码、基准测试或可复现数据。

rss · Simon Willison · Dec 27, 10:05

**「为什么重要」** 如果重构的执行成本真的降到了“几分钟后审阅”，那么决定何时偿还技术债的就不再是写代码的时间，而是审阅的成本。这一转向目前只是一位从业者的自述，还没有量化证据。

**「可关注」** 可关注：这个判断成立的关键在审阅环节。测试、文档和调用点由 agent 一并改动，验证它们的责任仍然回到人手上。

**Tags**: `#coding-agent`, `#technical-debt`, `#orchestration`

---
{% endraw %}
