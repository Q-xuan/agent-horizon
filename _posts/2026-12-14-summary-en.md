---
layout: default
title: "Horizon Summary: 2026-12-14 (EN)"
date: 2026-12-14
lang: en
---

{% raw %}
> From 128 items, 1 important content pieces were selected

---

**Agent Harness Architecture**
1. [fastmcp v3.4.15](#item-harness-arch-1) ⭐️ 5.3/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [fastmcp v3.4.15](https://github.com/PrefectHQ/fastmcp/releases/tag/v3.4.15) ⭐️ 5.3/10

fastmcp v3.4.15 changes proxy authentication behavior: a 3.x proxy that authenticates its callers no longer forwards the client&\#x27;s \`Authorization\` header to the backend. Backends that relied on that token must now receive their own credentials through \`auth\` or \`headers\` on the proxy&\#x27;s backend transport. Proxies without authentication still forward the header. The release contains a single fix, PR \#7263.

github · github-actions\[bot\] · Dec 12, 23:17

**「Design note」** The change separates caller authentication from backend authentication: the proxy validates the incoming caller but does not reuse that token upstream. Backend credentials are configured on the backend transport rather than inherited from the incoming request.

**「What changed」** Relative to v3.4.14, authenticated 3.x proxies stop passing the caller&\#x27;s token to the backend, while unauthenticated proxies keep the previous forwarding behavior. Migration requires setting \`auth\` or \`headers\` on the backend transport.

**Tags**: `#mcp`, `#permissions`, `#runtime`

---
{% endraw %}
