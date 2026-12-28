---
layout: default
title: "Horizon Summary: 2026-12-28 (EN)"
date: 2026-12-28
lang: en
---

{% raw %}
> From 171 items, 5 important content pieces were selected

---

**Agent Harness Architecture**
1. [Graphiti MCP Server 2.0.0 released](#item-harness-arch-1) ⭐️ 7.8/10
2. [Agent Lightning v1.0 重构](#item-harness-arch-2) ⭐️ 5.5/10
3. [GitHub Trending 再次收录 claude-code-action](#item-harness-arch-3) ⭐️ 5.0/10
4. [Gemini team&\#x27;s demolab skills repo trends on GitHub](#item-harness-arch-4) ⭐️ 5.0/10

**AI Agent Engineer**
1. [Gemini 新增密码分析专项防护](#item-agent-engineer-1) ⭐️ 5.8/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [Graphiti MCP Server 2.0.0 released](https://github.com/getzep/graphiti/releases/tag/mcp-v2.0.0) ⭐️ 7.8/10

getzep/graphiti shipped MCP Server 2.0.0 on top of Graphiti Core 1.0.1. Every tool that reads or changes graph data now demands an explicit group; SSE transport is dropped, leaving \`http\` \(clients hit \`/mcp/\`\) and \`stdio\`. Community building splits out of \`add\_memory\` into a separate \`build\_communities\` tool, and running from source requires Python 3.11 or later. Both Docker images publish as \`zepai/knowledge-graph-mcp:2.0.0\` \(bundled FalkorDB\) and \`:2.0.0-standalone\` \(external Neo4j or FalkorDB\) for Linux AMD64 and ARM64, swapping the vulnerable \`orjson\` package for \`meteorjson\` 3.13.0 and its \`orjson\` compatibility layer.

github · danielchalef · Dec 27, 23:00

**「设计要点」** Group scope moves from server-level configuration to an argument on each graph tool call, so a running server no longer holds a default group. Community summarization becomes an on-demand tool rather than a side effect of memory writes.

**「改了什么」** Upgrading from 1.x means per-call scoping: pass \`group\_id=&quot;main&quot;\` to \`add\_memory\` and \`group\_ids=\[&quot;main&quot;\]\` to \`search\_nodes\` and \`search\_memory\_facts\`, then drop \`--group-id\`, \`GRAPHITI\_GROUP\_ID\`, and \`graphiti.group\_id\` from server config. Configs set to \`sse\` must move to \`http\` or \`stdio\` before startup. Callers that relied on \`add\_memory\` refreshing summaries must remove \`update\_communities\` and invoke \`build\_communities\` with \`group\_ids\` instead. The release also removes some provider settings and CLI options; existing databases, particularly custom FalkorDB graphs, need the group migration steps before upgrade.

**Tags**: `#mcp`, `#memory`, `#tools`, `#permissions`

---

<a id="item-harness-arch-2"></a>
### [Agent Lightning v1.0 重构](https://github.com/microsoft/agent-lightning) ⭐️ 5.5/10

GitHub Trending 指向 \`microsoft/agent-lightning\`：一个 3,500 行的轻量级 agentic RL 框架，主打用真实 harness 训练 agent。README 只说明 v1.0 已完整重构，早于 v1.0 的旧版本留在单独分支查询。2026 年 11 月的消息提到新增一个数学推理用的 Score Centering 示例，带 GRPO 与 score centering 预设、INT8 推理和 INT4 attention。条目本身没有 release notes、PR、接口变更或 benchmark 数字，采用 MIT 许可，附文档与技术报告链接。

rss · GitHub Trending Daily · Dec 28, 03:00

**「设计要点」** README 声称该框架直接在真实 harness 上训练 agent，而非另建模拟环境；条目未给出训练循环、工具层接入方式或与具体 harness 的绑定细节。

**Tags**: `#eval`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [GitHub Trending 再次收录 claude-code-action](https://github.com/anthropics/claude-code-action) ⭐️ 5.0/10

GitHub Trending Daily 之外，\`anthropics/claude-code-action\` 仓库再次出现在榜单，条目只包含仓库简介。该 Action 面向 GitHub PR 与 issue：按 \`@claude\` 提及、issue 指派，或显式 prompt 触发的自动化任务，判断是否执行并回答或改代码。鉴权支持 Anthropic 直连 API（API key 或 workload identity federation）、Amazon Bedrock、Google Vertex AI，以及源文末尾被截断的 Microsoft Foundry。本条没有版本号、变更记录或实现细节。

rss · GitHub Trending Daily · Dec 28, 03:00

**「设计要点」** 触发环节依赖 workflow 上下文判定是否激活，而非单一事件钩子。鉴权层抽象出多种后端，覆盖直连 API、云厂商托管模型与 workload identity federation。

**Tags**: `#tools`, `#permissions`, `#runtime`

---

<a id="item-harness-arch-4"></a>
### [Gemini team&\#x27;s demolab skills repo trends on GitHub](https://github.com/google-gemini/demolab) ⭐️ 5.0/10

google-gemini/demolab is an official Gemini team repo collecting agent skills, prompts, and scripts used to build and reproduce Gemini model demos. The library covers creative, frontend, and experimental skills for designing and building apps and web interfaces. The repo frames skills as a lightweight, open technique that gives a coding agent reusable craft, design direction, and workflow guidance at the moment a task needs them, without bloating every prompt. It appeared on GitHub Trending Daily on 2026-12-28; the supplied description is truncated and carries no release notes or implementation details.

rss · GitHub Trending Daily · Dec 28, 03:00

**「设计要点」** The design bet is on-demand skill loading: craft, design direction, and workflow guidance are attached when a task calls for them instead of living in a standing system prompt. Prompts and scripts are versioned alongside the skills in the same repo for demo reproduction.

**Tags**: `#tools`, `#planning`, `#runtime`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Gemini 新增密码分析专项防护](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) ⭐️ 5.8/10

Google DeepMind published a blog post titled &quot;Dedicated cryptanalysis safeguards for Gemini&quot;, dated 2026-12-27. The item carries no body text, so the scope, trigger conditions, and refusal or filtering behavior are unverified. From the title alone, this is a dedicated guardrail for cryptanalysis-related requests in Gemini; no harness, evaluation, or toolchain changes are described.

rss · Google DeepMind · Dec 27, 14:50

**「为什么重要」** Teams that send security or cryptanalysis tasks to Gemini may see different handling on those requests. Whether earlier prompts still behave the same is not established by the supplied material.

**「可关注」** 可关注：若 agent 工作流里含密码分析类提示，Gemini 可能走单独的策略路径；先读原文确认触发边界，再决定是否照旧依赖。

**Tags**: `#safety`, `#permissions`, `#coding-agent`, `#security`

---
{% endraw %}
