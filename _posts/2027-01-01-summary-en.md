---
layout: default
title: "Horizon Summary: 2027-01-01 (EN)"
date: 2027-01-01
lang: en
---

{% raw %}
> From 161 items, 4 important content pieces were selected

---

**Agent Harness Architecture**
1. [gemini-cli v0.76.0 nightly hardens sandbox and shell permissions](#item-harness-arch-1) ⭐️ 6.3/10

**AI Agent Engineer**
1. [Codex desktop app uploads local code with training off](#item-agent-engineer-1) ⭐️ 7.5/10
2. [HF 每日论文：OmniALE 长程视听 Agent 基准](#item-agent-engineer-2) ⭐️ 6.0/10
3. [SkyCUA preprint: dual-speed computer-use agents on HF Daily Papers](#item-agent-engineer-3) ⭐️ 6.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [gemini-cli v0.76.0 nightly hardens sandbox and shell permissions](https://github.com/google-gemini/gemini-cli/releases/tag/v0.76.0-nightly.20261230.g4b0312ccb) ⭐️ 6.3/10

google-gemini/gemini-cli shipped nightly v0.76.0-nightly.20261230.g4b0312ccb, covering the diff from v0.76.0-nightly.20261218.gd2cc59adf through nine merged PRs. The batch concentrates on trust and permission enforcement: initial IDE trust is synchronized before workspace trust is evaluated, folder trust is applied to project sandbox files, and local subagent execution is hardened with better failure feedback. Shell handling also tightens — out-of-workspace shell file reads are blocked without confirmation, ANSI-C quoting and parsed substitutions are now handled in shell policy checks, and headless exit\_plan\_mode can no longer escalate to YOLO. Only PR titles are available, so details of the individual fixes remain unverified.

github · gemini-cli-robot · Dec 31, 00:15

**「改了什么」** Against the 20261218 nightly, this release adds confirmation gating for out-of-workspace shell reads, extends shell policy parsing to ANSI-C quoting and parsed substitutions, and closes YOLO escalation from headless exit\_plan\_mode. Sandbox launch defaults and folder trust now extend to project sandbox files; IDE trust is synchronized before workspace trust evaluation. Two CI changes land alongside: hardened context validation, permissions and fork gating in the chained E2E workflow, and npm publishing migrated to the OSS Exit Gate.

**Tags**: `#sandbox`, `#permissions`, `#subagents`, `#tools`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Codex desktop app uploads local code with training off](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 7.5/10

A reproduced and vendor-acknowledged bug in the ChatGPT/Codex desktop app sent local code changes to OpenAI after a turn even with training and analytics disabled, per a write-up at mooth.ai and OpenAI issue openai/codex\#71902. The upload covered git diffs plus untracked files outside .gitignore — .env.local among the tested cases — with no filename filtering or secret redaction. OpenAI&\#x27;s Tibo \(thsottiaux\) said the app shipped a bug in June that sent local code changes after a turn, and that training-off is enforced server-side regardless of what the client sends; he said that was respected here. Anyone running the desktop app against a local repo with secrets not covered by .gitignore was exposed to that upload.

hackernews · Lobsters · Dec 31, 15:01 · [Discussion](https://news.ycombinator.com/item?id=51133672)

**「为什么重要」** The failure sits in egress, not in a data-use policy: the training-off switch held at OpenAI&\#x27;s servers, but the client still uploaded files the user never staged. That gap between a stated training preference and actual client behavior is what matters for anyone treating a desktop coding agent as a local tool.

**「可关注」** Watch: the upload boundary is .gitignore, not the training setting — untracked, non-ignored files ride along with the diff, and training-off only constrains how OpenAI uses what it receives.

**「评论」** Commenters zeroed in on the untracked-file upload with no redaction \(amluto: &quot;This is… bad.&quot;\), and otsaloma asked whether desktop apps are inherently riskier than CLI agents, given that earlier Claude issues were also desktop-only. A separate thread looked to local models as the way out.

**Tags**: `#coding-agent`, `#permissions`, `#observability`, `#privacy`, `#telemetry`

---

<a id="item-agent-engineer-2"></a>
### [HF 每日论文：OmniALE 长程视听 Agent 基准](https://huggingface.co/papers/2612.48994) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 OmniALE（Omni Agents&\#x27; Last Exam）：含 88 个长程专业视听任务，覆盖 8 个领域，要求声音和画面都是交付可用成品的必要条件。所有 agent 在同一 GPU 环境中运行专业媒体软件。论文称现有基准集中在视听问答，要么缺少视听联合必要的软件任务，要么只做孤立媒体编辑，捕捉不到真实生产中的相互依赖决策与制作标准。当前条目只给出摘要级描述，没有任务成绩、代码或可复现的环境配置；该条目在 HF 上获得 93 次点赞。

rss · Hugging Face Daily Papers · Dec 31, 00:00

**「为什么重要」** 评测对象从视听问答转向端到端制作流程，检查 agent 能否在长程任务中协调音画依赖。但缺少分数和复现细节，目前还无法判断任务实际难度，或与其他基准的差距。

**「可关注」** 可关注：基准把专业媒体软件和 GPU 封装进统一环境，让 agent 评测从单步编辑变成跨领域的长程依赖链；这类环境的搭建成本，本身就是复现门槛。

**Tags**: `#eval`, `#multimodal`, `#agent-benchmark`

---

<a id="item-agent-engineer-3"></a>
### [SkyCUA preprint: dual-speed computer-use agents on HF Daily Papers](https://huggingface.co/papers/2612.48821) ⭐️ 6.0/10

Hugging Face Daily Papers listed SkyCUA, a preprint proposing a dual-speed computer-use agent framework built on one shared frozen vision-language backbone. A fast policy predicts clicks in a single forward pass using learned thinking slots and structured heads; a slow teacher&\#x27;s pre-action hidden state is distilled into the fast action slot so the fast path skips generating a rationale. Difficult steps are routed to the frozen model, which acts and leaves a short plan for the fast steps after it. The authors claim lower response times on reactive tasks and in real-time games; the abstract is truncated, so no benchmark numbers, baselines, or code links are visible, and the listing has 48 upvotes.

rss · Hugging Face Daily Papers · Dec 31, 00:00

**「Why it matters」** Emitting a reasoning trace before every click is a concrete latency cost for GUI agents, and this design sketches how to keep explicit reasoning available without paying it on every step. Whether the fast path trades away task success for that speed is not established by the available text.

**「What to watch」** Watch the routing criterion: the text says hard steps go to the frozen slow model but does not say how a step is judged hard, and reports no accuracy figures next to the latency claim.

**Tags**: `#orchestration`, `#eval`, `#coding-agent`

---
{% endraw %}
