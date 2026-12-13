---
layout: default
title: "Horizon Summary: 2026-12-13 (ZH)"
date: 2026-12-13
lang: zh
---

{% raw %}
> 从 146 条内容中筛选出 1 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [OpenHands v1.54.0 发布](#item-harness-arch-1) ⭐️ 5.8/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [OpenHands v1.54.0 发布](https://github.com/OpenHands/OpenHands/releases/tag/v1.54.0) ⭐️ 5.8/10

OpenHands 发布 v1.54.0。这是一次常规版本：新增 ACP 能力开放、GitLab 自托管 host 处理、Projects profile 选择器过滤，以及默认会话预算设置。配套组件同步升级：agent-server 1.69.0、automation 1.40.0、extensions 0.46.0。macOS 安装包仍未做 Apple Developer ID 签名，下载后可能被 Gatekeeper 判为“damaged”，需手动清除隔离标记（跟踪 issue \#16774）。

github · openhands-release-bot\[bot\] · 12月12日 19:42

**「设计要点」** ACP 一侧把 SDK 里的所有 provider 都暴露出来，并把模型发现做成通用逻辑，不再逐个写死。会话预算落在新增的 Conversation limits 设置页，作为新会话的默认上限。

**「改了什么」** 相对 v1.53.0：ACP provider 与模型发现泛化；GitLab 自托管 host 贯通 merge request、issue、链接和输入框 git chip；Projects 自有 profile 不再出现在普通会话的 profile 选择器中；新增默认对话预算配置。

**标签**: `#tools`, `#permissions`, `#runtime`

---
{% endraw %}
