---
layout: default
title: "Horizon Summary: 2026-12-14 (ZH)"
date: 2026-12-14
lang: zh
---

{% raw %}
> 从 128 条内容中筛选出 1 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [fastmcp v3.4.15 代理不再转发 token](#item-harness-arch-1) ⭐️ 5.3/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [fastmcp v3.4.15 代理不再转发 token](https://github.com/PrefectHQ/fastmcp/releases/tag/v3.4.15) ⭐️ 5.3/10

fastmcp 发布 v3.4.15，只带一个修复（PR \#7263）：3.x 代理一旦启用了调用方认证，就不再把这名客户端的 \`Authorization\` 头透传给后端服务器。此前后端若依赖收到该 token 才能工作，升级后会失效，迁移办法是在代理的后端 transport 上设置 \`auth\` 或 \`headers\`，让后端用自己的凭据。未开启认证的代理行为不变，仍照常转发该头。此项改动由 2 位贡献者完成，版本对比基线为 v3.4.14。

github · github-actions\[bot\] · 12月12日 23:17

**「改了什么」** 相对 v3.4.14，带认证的 3.x 代理停止向下游转发调用方的 \`Authorization\` 头，把认证边界收紧到代理一侧；不带认证的代理保持原样。

**标签**: `#mcp`, `#permissions`, `#runtime`

---
{% endraw %}
