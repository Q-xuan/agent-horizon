---
layout: default
title: "Horizon Summary: 2026-12-21 (ZH)"
date: 2026-12-21
lang: zh
---

{% raw %}
> 从 177 条内容中筛选出 2 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">2条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [fastmcp-ts 1.20.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [gemini-skills 技能库开源](#item-harness-arch-2) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [fastmcp-ts 1.20.0 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.20.0) ⭐️ 7.8/10

PrefectHQ/fastmcp 发布 @prefecthq/fastmcp-ts@1.20.0。Client 支持 MCP Events 扩展（SEP-3415），用 \`capabilities.extensions\[EVENTS\_EXTENSION\_ID\]\` 显式开启。\`listEvents\(\)\` 查看服务端的 event 类型，\`subscribeEvents\(\)\` 接收事件。订阅自动选 push 或 poll 投递，跟踪游标，丢弃重复事件，并从瞬时故障恢复。MCP SDK 把 Events 标为实验性，相关方法可能在小版本内改动；MCP SDK 依赖要求 2.6.0 起。

github · github-actions\[bot\] · 12月21日 01:00

**「改了什么」** 相对上一版，Client 新增事件类型枚举与事件订阅两个客户端接口。MCP SDK 包的版本下限提到 2.6.0。

**标签**: `#mcp`, `#runtime`, `#tools`

---

<a id="item-harness-arch-2"></a>
### [gemini-skills 技能库开源](https://github.com/google-gemini/gemini-skills) ⭐️ 5.0/10

Google 在 GitHub 开源 google-gemini/gemini-skills 仓库，定位为面向 Gemini API、SDK 与模型/agent 交互的 skills 库；该项目出现在 2026-12-21 的 GitHub trending 日报。README 只交代动机：LLM 知识固定在训练时点，软件开发变化快，形成模型无法自行弥补的知识缺口。所给内容截断于介绍段，未见 skills 的格式、加载方式、与 harness 的集成点或评测数据。

rss · GitHub Trending Daily · 12月21日 02:24

**标签**: `#tools`, `#memory`, `#planning`

---
{% endraw %}
