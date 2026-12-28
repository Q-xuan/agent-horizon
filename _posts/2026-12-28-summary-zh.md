---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 从 171 条内容中筛选出 5 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [Graphiti MCP 2.0.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [Agent Lightning 上趋势榜](#item-harness-arch-2) ⭐️ 5.5/10
3. [claude-code-action 再度入选 GitHub Trending](#item-harness-arch-3) ⭐️ 5.0/10
4. [Gemini DemoLab 开源技能库](#item-harness-arch-4) ⭐️ 5.0/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Gemini 新增密码分析防护](#item-agent-engineer-1) ⭐️ 5.8/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [Graphiti MCP 2.0.0 发布](https://github.com/getzep/graphiti/releases/tag/mcp-v2.0.0) ⭐️ 7.8/10

Graphiti MCP Server 2.0.0 发布，升级到 Graphiti Core 1.0.1。所有读取或修改图数据的工具都要求显式传入 group：\`add\_memory\` 用 \`group\_id\`，\`search\_nodes\` 与 \`search\_memory\_facts\` 用 \`group\_ids\`。传输只保留 \`http\` 与 \`stdio\`，HTTP 客户端走 \`/mcp/\` 端点；社区摘要改由独立的 \`build\_communities\` 工具构建。源码运行需 Python 3.11+，两个 Docker 镜像用 \`meteorjson\` 3.13.0 替换存在漏洞的 \`orjson\`。

github · danielchalef · 12月27日 23:00

**「设计要点」** 工具层把图作用域从服务器配置下放到每次调用，读写都绑定 group；社区构建从记忆写入路径拆成显式工具调用。传输层删除 SSE，保留 HTTP 与 stdio，隔离边界由显式 group 参数约束。

**「改了什么」** 相对 1.x，\`add\_memory\` 不再接收 \`update\_communities\`，改调 \`build\_communities\`；\`sse\` 传输与 \`--group-id\`、\`GRAPHITI\_GROUP\_ID\`、\`graphiti.group\_id\` 配置移除。Python 最低版本升至 3.11，Docker 镜像依赖由 \`orjson\` 换成 \`meteorjson\`。

**标签**: `#mcp`, `#memory`, `#tools`, `#permissions`

---

<a id="item-harness-arch-2"></a>
### [Agent Lightning 上趋势榜](https://github.com/microsoft/agent-lightning) ⭐️ 5.5/10

GitHub Trending 收录微软的 microsoft/agent-lightning 项目。项目定位是轻量级 agentic RL 框架，主打用真实 harness 训练 agent，自述约 3,500 行代码，采用 MIT 许可。README 注明项目在 v1.0 完成整体重构，旧版本留在单独分支；新闻栏另提到 2026 年 11 月发布数学推理的 Score Centering 示例，带 GRPO 预设、INT8 推理与 INT4 attention。条目本身只有 README 指引，没有发布说明、PR、基准数字或架构细节。

rss · GitHub Trending Daily · 12月28日 03:00

**「设计要点」** 训练时直接接真实 harness 而非模拟环境，这是它与常见 agent RL 训练栈的主要区别；其余运行时、权限与评测设计，所给材料没有展开。

**标签**: `#eval`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [claude-code-action 再度入选 GitHub Trending](https://github.com/anthropics/claude-code-action) ⭐️ 5.0/10

Anthropic 官方仓库 \`anthropics/claude-code-action\` 再次出现在 GitHub Trending 日报，条目只有仓库简介。它在 GitHub PR 和 issue 上响应 \`@claude\` 提及、issue 指派或显式 prompt，接管问答与代码修改。鉴权支持直连 Anthropic API（API key 或 workload identity federation）、Amazon Bedrock、Google Vertex AI 与 Microsoft Foundry 等后端。此次收录没有附带版本号、commit 或实现变更，信息增量有限。

rss · GitHub Trending Daily · 12月28日 03:00

**「设计要点」** 触发权交由 workflow 上下文判定：action 自行识别该次 @ 提及、指派或显式 prompt 是否构成激活条件，而非由调用方硬编码。模型侧抽象出统一鉴权层，可切换 Anthropic API、Bedrock、Vertex AI 等多个后端。

**标签**: `#tools`, `#permissions`, `#runtime`

---

<a id="item-harness-arch-4"></a>
### [Gemini DemoLab 开源技能库](https://github.com/google-gemini/demolab) ⭐️ 5.0/10

Gemini 团队在 \`google-gemini/demolab\` 放出 DemoLab 仓库，收录团队自用的 agent skills、prompts 与脚本，用来搭建和复现 Gemini 模型的 demo 及前端应用。仓库把 skills 描述为一种轻量、开放的手法：只在任务需要时，给 coding agent 注入可复用的设计方向与工作流指引。内容偏向创意、前端和实验性场景，不是 harness 本身的改动，也没有版本号或接口说明。

rss · GitHub Trending Daily · 12月28日 03:00

**「设计要点」** skills 按任务需要时才进入上下文，不必把全部指引塞进每一个 prompt。

**标签**: `#tools`, `#planning`, `#runtime`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Gemini 新增密码分析防护](https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/) ⭐️ 5.8/10

Google DeepMind 在官方博客发布公告，为 Gemini 引入专门的密码分析（cryptanalysis）防护措施。材料只提供标题与来源，公告正文未随附，具体规则、触发条件和适用范围无法核实。该更新位于模型安全与拒答策略层，未见 harness、评测或工具链改动的证据。直接相关的是用 Gemini 处理安全与密码学工作流的团队。

rss · Google DeepMind · 12月27日 14:50

**「为什么重要」** Gemini 的拒答边界若有调整，跑在它上面的安全类 agent 任务可能遇到新的拒绝或降级响应；这一影响目前只是推断，官方尚未公布细则。

**「可关注」** 可关注：链路中依赖 Gemini 处理逆向、协议分析或密码学请求的 harness，宜在官方规则公开后再确认是否会被新的防护策略拦下。

**标签**: `#safety`, `#permissions`, `#coding-agent`, `#security`

---
{% endraw %}
