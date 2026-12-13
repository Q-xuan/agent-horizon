---
layout: default
title: "Horizon Summary: 2026-12-13 (ZH)"
date: 2026-12-13
lang: zh
---

{% raw %}
> 从 162 条内容中筛选出 5 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">2条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [OpenHands v1.54.0 发布](#item-harness-arch-1) ⭐️ 6.8/10
2. [FastMCP v3.4.15 修复鉴权头透传](#item-harness-arch-2) ⭐️ 5.3/10
3. [google/skills 收纳 Google 产品 Agent Skills](#item-harness-arch-3) ⭐️ 5.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [Kado 上线免费广告支持 LLM API](#item-ai-deals-1) ⭐️ 6.0/10
2. [观影助手送 10 个永久 Pro 兑换码](#item-ai-deals-2) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [OpenHands v1.54.0 发布](https://github.com/OpenHands/OpenHands/releases/tag/v1.54.0) ⭐️ 6.8/10

OpenHands 发布 v1.54.0，基于 v1.53.0 的常规版本。新增 ACP 全部 SDK provider 暴露与通用模型发现、默认对话预算设置页、自托管 GitLab 主机用于 MR/issue 与链接，并把 Projects 自身 profile 隔离出普通会话选择器；同时修复 Canvas 自定义 OpenAI 订阅模型 ID 被改写等 UI 问题。发布说明未给出 ACP 与预算配置的代码路径、默认值语义或迁移说明。macOS 桌面构建仍未签名，安装后需清除 quarantine 标记。

github · openhands-release-bot\[bot\] · 12月12日 19:42

**「设计要点」** ACP 层把 SDK 提供的 provider 全量暴露，并把模型发现做成通用流程；Conversation limits 页把默认对话预算变成设置项。GitLab 自托管主机同时接入 git panel 与 composer 链接，Projects 的 profile 选择器与普通会话隔离。

**「改了什么」** 相对 v1.53.0，新增 ACP provider 全量暴露与通用模型发现、默认对话预算设置、自托管 GitLab 主机用于 MR、issue 与链接，以及 Projects profile 选择器隔离。另修复 Canvas 保留自定义 OpenAI 订阅模型 ID、Home 页面 Agent Tools &amp; Metadata 开关残留等 UI 问题。

**标签**: `#tools`, `#permissions`, `#acp`, `#release`

---

<a id="item-harness-arch-2"></a>
### [FastMCP v3.4.15 修复鉴权头透传](https://github.com/PrefectHQ/fastmcp/releases/tag/v3.4.15) ⭐️ 5.3/10

FastMCP 发布 v3.4.15 补丁，改掉 3.x 鉴权代理把调用方 \`Authorization\` 头转发给后端服务器的行为。依赖该 token 的后端要在代理的后端 transport 上配置 \`auth\` 或 \`headers\`；未启用鉴权的代理仍原样转发。改动来自 PR \#7263，两位贡献者参与。

github · github-actions\[bot\] · 12月12日 23:17

**「设计要点」** 鉴权与后端凭证解耦：代理校验调用方身份，后端 transport 单独持有自己的 \`auth\` 或 \`headers\`，调用方 token 不再跨信任边界传给后端。

**「改了什么」** 相对 v3.4.14，仅合入 PR \#7263：3.x 代理在鉴权调用方后不再把客户端 \`Authorization\` 头透传给后端。依赖该 token 的部署需要迁移到后端自配凭证。

**标签**: `#mcp`, `#permissions`, `#security`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [google/skills 收纳 Google 产品 Agent Skills](https://github.com/google/skills) ⭐️ 5.0/10

Google 上线 \`google/skills\` 仓库，收纳面向 Google 产品与技术的 Agent Skills，覆盖 Google Cloud。安装走 \`npx skills add google/skills\`，执行后按提示选择具体技能或全部技能、要配置的目标 agent，以及安装范围（项目级或全局）。环境里没有 npx 时需先装 Node.js，因为 Node.js 自带 npm 与 npx。更新已装技能需重新执行同一流程，以获取最新版本。现有材料只包含安装与更新说明，未给出代码结构、权限模型或运行时实现细节。

rss · GitHub Trending Daily · 12月13日 09:52

**标签**: `#tools`, `#runtime`, `#skills`, `#agents`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Kado 上线免费广告支持 LLM API](https://kado.so/) ⭐️ 6.0/10

Kado 上线一个免费、广告支持的 OpenAI 兼容 API，提供 DeepSeek V4.1 Flash 和免费网页搜索，面向消费级应用开发者。接入时替换 base URL、使用 Kado key，并为每个用户传入不透明标识；Kado 用该标识分配各自的使用额度。公告未给出具体额度、速率限制、地区限制或截止时间。广告变现计划后置，并称会与开发者分成。

rss · HN Free API / Credits · 12月12日 14:17

**「为什么重要」** 对做消费级应用的团队，OpenAI 兼容接口只需改 base URL 就能先跑通调用链。免费层没有公开额度与时限，只能先验证，不宜按固定配额做容量规划。

**「可关注」** 可关注：Kado 按每个用户的不透明标识分配额度，适合需要多用户隔离的消费应用；具体限额和限速尚未公开，接入前需确认。

**标签**: `#free-tier`, `#api`, `#promo`, `#limited-free`

---

<a id="item-ai-deals-2"></a>
### [观影助手送 10 个永久 Pro 兑换码](https://www.v2ex.com/t/1264178#reply19) ⭐️ 5.0/10

开发者 Finly 为「观影助手 / Media Companion」上架 App Store 送出 10 个永久 Pro 兑换码。同一 Apple ID 下 iPhone、iPad、Mac 通用，支持家人共享，后续上线的 Apple TV 版同样可用。领取需在本帖回复设备、常用媒体服务器和外区 Apple ID 地区，并附上邮箱的 Base64 编码；开发者按回复选出 10 位，通过邮件发码，发完在附言更新。兑换需准备非中国大陆、非欧盟区 Apple ID，正式版暂未上架国区与欧盟区。TestFlight 公开测试全区可用，沙盒内购不扣费，测试阶段结束或名额满后关闭，材料未写具体截止时间。

rss · V2EX Hot · 12月12日 13:13

**「可关注」** 可关注：名额只有 10 个，选谁由开发者按回复内容决定，没有公开的筛选标准和截止时间；国区 Apple ID 无法兑换，邮箱建议用备用地址。

**标签**: `#promo`, `#coupon`, `#limited-free`, `#app-store`

---
{% endraw %}
