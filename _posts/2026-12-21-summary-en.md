---
layout: default
title: "Horizon Summary: 2026-12-21 (EN)"
date: 2026-12-21
lang: en
---

{% raw %}
> From 156 items, 1 important content pieces were selected

---

**Agent Harness Architecture**
1. [fastmcp-ts 1.20.0 adds MCP Events client support](#item-harness-arch-1) ⭐️ 7.8/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [fastmcp-ts 1.20.0 adds MCP Events client support](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.20.0) ⭐️ 7.8/10

PrefectHQ/fastmcp shipped @prefecthq/fastmcp-ts 1.20.0, adding opt-in \`Client\` support for the experimental MCP Events extension \(SEP-3415\). Opt in with \`capabilities.extensions\[EVENTS\_EXTENSION\_ID\]\`, then call \`listEvents\(\)\` to see a server&\#x27;s event types and \`subscribeEvents\(\)\` to receive them. The subscription selects push or poll delivery, tracks the cursor, drops repeated events, and recovers from transient failures. The release bumps the MCP SDK requirement to 2.6.0 or later. The SDK marks Events experimental, so these methods may change in a minor release.

github · github-actions\[bot\] · Dec 21, 01:00

**「Design Notes」** Events access is gated behind a client capability declaration rather than enabled by default, and the subscription layer abstracts delivery mode: it picks push or poll, maintains a cursor across events, deduplicates repeats, and retries after transient failures.

**「What Changed」** New \`listEvents\(\)\` and \`subscribeEvents\(\)\` methods on the fastmcp-ts Client, enabled through the Events extension capability flag. MCP SDK packages now require 2.6.0 or later.

**Tags**: `#mcp`, `#runtime`

---
{% endraw %}
