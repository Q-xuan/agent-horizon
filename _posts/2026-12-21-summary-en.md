---
layout: default
title: "Horizon Summary: 2026-12-21 (EN)"
date: 2026-12-21
lang: en
---

{% raw %}
> From 177 items, 2 important content pieces were selected

---

**Agent Harness Architecture**
1. [fastmcp-ts 1.20.0 adds MCP Events client support](#item-harness-arch-1) ⭐️ 7.8/10
2. [google-gemini/gemini-skills 开源 Gemini API skills 库](#item-harness-arch-2) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [fastmcp-ts 1.20.0 adds MCP Events client support](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.20.0) ⭐️ 7.8/10

fastmcp-ts 1.20.0 adds opt-in client support for the MCP Events extension \(SEP-3415\). Clients enable it via \`capabilities.extensions\[EVENTS\_EXTENSION\_ID\]\`, then use \`listEvents\(\)\` to inspect a server&\#x27;s event types and \`subscribeEvents\(\)\` to receive events. Subscriptions choose push or poll delivery, track a cursor, drop duplicate events, and recover from transient failures. The extension is experimental, and MCP SDK packages now require 2.6.0 or later.

github · github-actions\[bot\] · Dec 21, 01:00

**「Design notes」** Events support sits in the client layer and is gated by extension capability negotiation. Delivery can be push or poll, with cursor tracking handling deduplication and recovery across transient failures.

**「What changed」** fastmcp-ts 1.20.0 adds opt-in MCP Events support to \`Client\` through \`listEvents\(\)\` and \`subscribeEvents\(\)\`, and raises the MCP SDK dependency floor to 2.6.0.

**Tags**: `#mcp`, `#runtime`, `#tools`

---

<a id="item-harness-arch-2"></a>
### [google-gemini/gemini-skills 开源 Gemini API skills 库](https://github.com/google-gemini/gemini-skills) ⭐️ 5.0/10

Google 在 \`google-gemini/gemini-skills\` 开源了一组 skills，面向 Gemini API、SDK 以及模型与 agent 的交互，README 指向 ai.google.dev/gemini-api/docs。README 开头说明动机：LLM 的知识固定在训练时刻，而软件开发中每天都有新库发布、最佳实践变化快，模型自身填不上这个知识缺口。本条提供的正文在此处截断，没有给出 skills 的格式、加载方式、版本号或评测数据，无法判断它如何接入 harness。

rss · GitHub Trending Daily · Dec 21, 02:24

**Tags**: `#tools`, `#memory`, `#planning`

---
{% endraw %}
