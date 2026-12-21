---
layout: default
title: "Horizon Summary: 2026-12-21 (ZH)"
date: 2026-12-21
lang: zh
---

{% raw %}
> 从 156 条内容中筛选出 1 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [fastmcp-ts 1.20.0 接入事件扩展](#item-harness-arch-1) ⭐️ 7.8/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [fastmcp-ts 1.20.0 接入事件扩展](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.20.0) ⭐️ 7.8/10

PrefectHQ 发布 \`@prefecthq/fastmcp-ts@1.20.0\`。\`Client\` 新增对实验性 MCP Events 扩展（SEP-3415）的支持：通过 \`capabilities.extensions\[EVENTS\_EXTENSION\_ID\]\` 显式开启，然后调用 \`listEvents\(\)\` 查看服务端事件类型，调用 \`subscribeEvents\(\)\` 接收事件。订阅会自动在 push 与 poll 两种投递方式中选择，跟踪 cursor、丢弃重复事件，并在瞬时失败后恢复。MCP SDK 将这些方法标记为 experimental，可能在小版本中变更；依赖要求升至 MCP SDK 2.6.0 及以上。

github · github-actions\[bot\] · 12月21日 01:00

**「改了什么」** 新增客户端侧的事件扩展能力，需显式 opt-in，默认不开启。同时把 MCP SDK 依赖下限提到 2.6.0，旧版本不再受支持。

**标签**: `#mcp`, `#runtime`

---
{% endraw %}
