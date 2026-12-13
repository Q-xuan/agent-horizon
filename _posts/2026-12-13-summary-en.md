---
layout: default
title: "Horizon Summary: 2026-12-13 (EN)"
date: 2026-12-13
lang: en
---

{% raw %}
> From 146 items, 1 important content pieces were selected

---

**Agent Harness Architecture**
1. [OpenHands v1.54.0 Released](#item-harness-arch-1) ⭐️ 5.8/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [OpenHands v1.54.0 Released](https://github.com/OpenHands/OpenHands/releases/tag/v1.54.0) ⭐️ 5.8/10

OpenHands shipped v1.54.0 on 2026-12-12, a routine Release Please build with no documented breaking changes. Four features land: all SDK ACP providers surface in the UI with generalized model discovery \(\#20341\); git panel and composer chips route merge requests, issues and links to a self-hosted GitLab host \(\#19742, \#20643\); Projects&\#x27; own profiles are filtered out of normal conversation pickers \(\#20552\); and a new Conversation limits settings page sets a default conversation budget \(\#19741\). Bug fixes preserve custom OpenAI subscription model IDs in Canvas \(\#20624\) and keep the Show Agent Tools &amp; Metadata toggle from persisting on Home after leaving a conversation \(\#20598\). Bundled components bump to agent-server 1.69.0, automation 1.40.0, extensions 0.46.0 \(\#20670\).

github · openhands-release-bot\[bot\] · Dec 12, 19:42

**「Design Notes」** The budget lives in settings and applies as a default to newly created conversations, not as a hard runtime cap on running ones. ACP provider enumeration moves to an SDK-driven path, so the harness lists providers and models rather than maintaining a fixed registry.

**「What Changed」** Versus v1.53.0: ACP model discovery is no longer per-provider hardcoded but generalized across all SDK ACP providers; GitLab integration now honors the self-hosted host instead of the public one; Projects profiles no longer leak into ordinary conversation pickers; and a per-conversation budget default is configurable from a dedicated Conversation limits page. The desktop/Canvas build remains unsigned for Apple Developer ID, so macOS marks downloaded builds as damaged until quarantine is cleared with \`xattr -dr com.apple.quarantine\`.

**Tags**: `#tools`, `#permissions`, `#runtime`

---
{% endraw %}
