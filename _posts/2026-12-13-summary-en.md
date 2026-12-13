---
layout: default
title: "Horizon Summary: 2026-12-13 (EN)"
date: 2026-12-13
lang: en
---

{% raw %}
> From 162 items, 5 important content pieces were selected

---

**Agent Harness Architecture**
1. [OpenHands v1.54.0 发布](#item-harness-arch-1) ⭐️ 6.8/10
2. [FastMCP v3.4.15 proxy auth fix](#item-harness-arch-2) ⭐️ 5.3/10
3. [google/skills Agent Skills](#item-harness-arch-3) ⭐️ 5.0/10

**AI Deals**
1. [Kado offers free DeepSeek V4.1 Flash API](#item-ai-deals-1) ⭐️ 6.0/10
2. [观影助手送 10 个永久 Pro 兑换码](#item-ai-deals-2) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [OpenHands v1.54.0 发布](https://github.com/OpenHands/OpenHands/releases/tag/v1.54.0) ⭐️ 6.8/10

OpenHands v1.54.0 shipped on 2026-12-12 via Release Please, a routine minor over v1.53.0. The release surfaces all SDK ACP providers and generalizes model discovery \(\#20341\), adds a new Conversation limits settings page with a default conversation budget \(\#19741\), routes the git panel and composer git chips through a self-hosted GitLab host for merge requests, issues, and links \(\#19742, \#20643\), and keeps Projects&\#x27; own profiles out of normal conversations&\#x27; pickers \(\#20552\). Remaining items are UI fixes \(webhook URL labelling, Show Agent Tools &amp; Metadata state, long event source wrapping, Canvas OpenAI custom model IDs\), lint, and dependency bumps; the release notes carry no breaking changes, config semantics, or migration detail.

github · openhands-release-bot\[bot\] · Dec 12, 19:42

**「设计要点」** Two harness-adjacent surfaces shift: the ACP layer now enumerates providers and discovers their models rather than hardcoding a list, and cost control moves into settings as a default conversation budget with its own page. GitLab-host handling is threaded through the git panel and composer chips, implying host config reaches beyond the git backend. The notes give no code paths or config schema, so read the provider and budget semantics from source before depending on them.

**「改了什么」** Against v1.53.0: ACP providers are no longer a fixed subset — all SDK providers are listed and model discovery is generalized; conversation budgets become a settings-level default on a dedicated Conversation limits page; self-hosted GitLab hosts now back MR, issue, and composer git-chip links, not just gitlab.com; Projects profiles are excluded from normal conversation pickers. Bundled components move to agent-server 1.69.0, automation 1.40.0, extensions 0.46.0 \(\#20670\).

**Tags**: `#tools`, `#permissions`, `#acp`, `#release`

---

<a id="item-harness-arch-2"></a>
### [FastMCP v3.4.15 proxy auth fix](https://github.com/PrefectHQ/fastmcp/releases/tag/v3.4.15) ⭐️ 5.3/10

FastMCP v3.4.15, a patch release on the 3.x line, stops an authenticating proxy from forwarding the caller&\#x27;s \`Authorization\` header to the backend server. Backends that relied on receiving that client token must now be given their own credentials via \`auth\` or \`headers\` on the proxy&\#x27;s backend transport. Proxies that do not authenticate callers still pass the header through unchanged. The release carries a single fix \(PR \#7263\) and credits 2 contributors.

github · github-actions\[bot\] · Dec 12, 23:17

**「Design notes」** The change draws a credential boundary at the proxy: when the proxy itself authenticates the caller, the caller token stops at that hop, and backend identity must be configured separately on the backend transport. Proxies without caller authentication keep the existing pass-through behavior.

**「What changed」** Relative to v3.4.14, an authenticated 3.x proxy no longer relays the client&\#x27;s \`Authorization\` header to the backend; operators whose backends depended on that token must set \`auth\` or \`headers\` on the backend transport.

**Tags**: `#mcp`, `#permissions`, `#security`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [google/skills Agent Skills](https://github.com/google/skills) ⭐️ 5.0/10

Google published \`google/skills\`, a repository of Agent Skills for Google products and technologies, including Google Cloud. Installation runs through \`npx skills add google/skills\`; the CLI prompts for which skills to install, which target agents to configure, and whether scope is project or global. Node.js, which bundles npm and npx, is required when npx is unavailable. A separate update path refreshes previously installed skills to the latest version. The supplied README covers installation and updating only — no permission model, runtime detail, or evaluation is disclosed.

rss · GitHub Trending Daily · Dec 13, 09:52

**「Design notes」** Distribution is per-agent configuration rather than a bundled runtime: one skill set is written into each selected target agent, at project or global scope, and refreshed by an update command. No sandbox, permission, or memory design is described in the available content.

**Tags**: `#tools`, `#runtime`, `#skills`, `#agents`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Kado offers free DeepSeek V4.1 Flash API](https://kado.so/) ⭐️ 6.0/10

Kado launched a free, OpenAI-compatible API for DeepSeek V4.1 Flash, plus free web search, aimed at consumer app developers. Developers use a Kado key, change the base URL, and pass an opaque per-user identifier that Kado uses to apply per-user usage limits. The service says ads will fund it later and that it plans to share ad revenue with developers. The announcement gives no concrete quotas, rate limits, expiry date, region, or card requirement.

rss · HN Free API / Credits · Dec 12, 14:17

**「Why it matters」** The OpenAI-compatible endpoint and bundled web search lower the setup cost for prototyping consumer agents. But with no published limits or terms and an ad model that is not yet live, treat it as an experimental free tier, not a dependable production dependency.

**「What to watch」** Worth watching: usage limits are tied to the opaque user identifier you pass, so design stable per-user IDs and verify quotas, rate limits, and ad-injection behavior before shipping.

**Tags**: `#free-tier`, `#api`, `#promo`, `#limited-free`

---

<a id="item-ai-deals-2"></a>
### [观影助手送 10 个永久 Pro 兑换码](https://www.v2ex.com/t/1264178#reply19) ⭐️ 5.0/10

开发者 Finly 的「观影助手 / Media Companion」已上架 App Store，覆盖 iPhone、iPad 和 Mac，支持接入 Emby、Jellyfin 与飞牛影视。帖子送出 10 个正式版永久 Pro 兑换码，同一 Apple ID 下三端通用，后续 Apple TV 版也能用，并支持家人共享。领取需准备非中国大陆、非欧盟区 Apple ID，在本帖回复设备、常用媒体服务器、外区地区和邮箱 Base64；开发者选 10 人后邮件发码，未写截止时间。TestFlight 公开测试全区可用，沙盒内购不扣费，测试结束或名额满后关闭。

rss · V2EX Hot · Dec 12, 13:13

**「为什么重要」** 对同时跑多个媒体库的人，Pro 码可跨 iPhone、iPad、Mac 和后续 Apple TV 通用，还能家人共享；正式版暂未上架国区和欧盟区。

**「可关注」** 可关注：名额只有 10 个，需外区 Apple ID 并公开回复邮箱 Base64；帖子没写筛选标准和截止时间，发完会在附言更新。

**Tags**: `#promo`, `#coupon`, `#limited-free`, `#app-store`

---
{% endraw %}
