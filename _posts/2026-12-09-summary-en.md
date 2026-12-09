---
layout: default
title: "Horizon Summary: 2026-12-09 (EN)"
date: 2026-12-09
lang: en
---

{% raw %}
> From 206 items, 16 important content pieces were selected

---

**Agent Harness Architecture**
1. [openai-agents-python v1.0.0-alpha.6](#item-harness-arch-1) ⭐️ 8.3/10
2. [Microsoft Agent Framework Python 1.27.0 发布](#item-harness-arch-2) ⭐️ 8.3/10
3. [Codex rust-v0.175.0 发布](#item-harness-arch-3) ⭐️ 7.8/10

**AI Agent Engineer**
1. [AllenAI releases SPECTER3 retrieval embeddings](#item-agent-engineer-1) ⭐️ 7.8/10
2. [RSI-Exam 1.0 自改进泛化基准](#item-agent-engineer-2) ⭐️ 7.0/10
3. [Google Anneal lowers Rust to Lean 4 for proofs](#item-agent-engineer-3) ⭐️ 6.0/10
4. [Cloudflare CLI 1.0 正式可用](#item-agent-engineer-4) ⭐️ 6.0/10
5. [四家推历史网页检索，服务模型后训练](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Google announces Nano Banana 3 image model](#item-agent-engineer-6) ⭐️ 5.5/10
7. [dbshare.town 发布 SQLite 数据库](#item-agent-engineer-7) ⭐️ 5.5/10
8. [Earshot: ONNX 4-bit STT in Mobile Safari](#item-agent-engineer-8) ⭐️ 5.5/10
9. [HF 论文：全双工语音模型分离说话与推理](#item-agent-engineer-9) ⭐️ 5.5/10
10. [ZGCM-1.5-27B study: benchmaxxing gains stay unverified](#item-agent-engineer-10) ⭐️ 5.5/10

**AI Daily**
1. [OpenAI describes Codex-assisted vulnerability response](#item-ai-daily-1) ⭐️ 6.8/10
2. [gh secure 检查五项仓库安全设置](#item-ai-daily-2) ⭐️ 5.8/10

**AI Deals**
1. [Themby 播放器上架国区，发 5 个 Pro 兑换码](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [openai-agents-python v1.0.0-alpha.6](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6) ⭐️ 8.3/10

openai/openai-agents-python shipped v1.0.0-alpha.6. The alpha adds per-agent model providers, local ChatGPT sign-in through the bundled Codex CLI, server-managed conversation history on the Responses API or import from Classic SQLite, and scoped handoff history. The breaking change: the alpha.5 default \`max\_turns=10\` is gone \(\`max\_turns=None\`\), so tool and handoff loops can run without a call cap; Classic still defaults to 10.

github · markstuart-oai · Dec 9, 05:58

**「设计要点」** \`Agent.provider\` overrides the provider passed to \`run\(\)\`, \`stream\(\)\`, or \`session\(\)\`; a handoff receiver uses its own provider or the session default, and a model name alone does not select one. Server history is off by default \(\`store\_response=False\`\), continuing via \`previous\_response\_id\`; \`ChatGPTProvider\` requires local CLI credentials and never falls back to an API key.

**「改了什么」** Relative to alpha.5, each agent can select a provider, local ChatGPT accounts can authenticate without an API key, and handoffs can carry only visible messages plus trusted runtime guidance. The default call cap is removed, Guardian reviews every \`mcp\_tools\(\)\` call including read-only tools, fixed-key 401s terminate without \`RunRetrying\`, and \`ModelRequest\` now includes tool schemas and settings that may hold secrets.

**Tags**: `#runtime`, `#memory`, `#subagents`, `#permissions`

---

<a id="item-harness-arch-2"></a>
### [Microsoft Agent Framework Python 1.27.0 发布](https://github.com/microsoft/agent-framework/releases/tag/python-1.27.0) ⭐️ 8.3/10

Microsoft released Agent Framework Python 1.27.0 on 2026-12-08. The release preserves MCP server information-flow labels on generated tool results and keeps those restrictions through retries, persistence, and replay across core, Hyperlight, and Monty. It also lands several breaking changes: FileCheckpointStorage rejects absolute, rooted, and drive-prefixed IDs before path resolution; shell and Docker tools require full binary paths and reject relative PATH entries; injected Cosmos and Azure AI Search clients become caller-owned. Monty runs guest code in worker processes with a default 30-second limit, serializing calls that share writable mounts.

github · eavanvalkenburg · Dec 8, 15:16

**「设计要点」** MCP tool metadata is now treated as a permission-bearing artifact: labels ride on generated tool results and survive retries, persistence, and replay. Tool runtimes resolve shells and Docker binaries only through full paths, while Monty isolates guest execution in workers and serializes shared writable mounts.

**「改了什么」** Relative to the previous Python release, MCP information-flow labels persist across retry, persistence, and replay; checkpoint IDs must be relative; shell and Docker tools reject relative PATH entries and rename \`confine\_workdir\`; injected Cosmos and Azure AI Search clients are no longer owned by the framework. Declarative runs checkpointed by older versions while waiting for external input cannot resume.

**Tags**: `#mcp`, `#tools`, `#permissions`, `#sandbox`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [Codex rust-v0.175.0 发布](https://github.com/openai/codex/releases/tag/rust-v0.175.0) ⭐️ 7.8/10

openai/codex shipped rust-v0.175.0, adding scriptable Cloud task execution through \`codex exec --cloud\`, with resume for existing Cloud threads and JSON streaming. \`/diff\` now shows staged, unstaged, and untracked changes across the whole worktree, including from a subdirectory, and Agent Plugins can declare hooks in \`plugin.json\` through the existing hook approval flow. The release also adds \`tui.max\_conversation\_width\`, Unicode keybindings, and custom-provider rate limits in \`/status\`. It removes \`codex cloud\` and \`codex apply\`, and deprecates \`-c\`/\`--config\` outside legacy configuration keys; the notes do not detail implementation or breaking changes beyond those removals and deprecations.

github · github-actions\[bot\] · Dec 9, 01:53

**「设计要点」** Cloud execution now runs through the non-interactive \`codex exec\` path with JSON streaming and resumable Cloud threads; Agent Plugin hooks use the existing hook approval flow. The permission model also stops \`--approve-for-me\` from carrying into later conversations opened with \`/new\` or \`/resume\`.

**「改了什么」** Relative to rust-v0.174.0, v0.175.0 adds \`codex exec --cloud\` with JSON streaming and Cloud thread resume, makes \`/diff\` worktree-wide with staged and untracked changes, and lets Agent Plugins declare hooks. It removes \`codex cloud\` and \`codex apply\`, and restricts \`-c\`/\`--config\` to legacy keys.

**Tags**: `#runtime`, `#tools`, `#permissions`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [AllenAI releases SPECTER3 retrieval embeddings](https://huggingface.co/blog/allenai/specter3) ⭐️ 7.8/10

AllenAI released SPECTER3, a family of four embedding models for scientific-paper and patent retrieval, together with SPECTER-Bench, a suite of datasets and tasks for training and evaluating scientific search. The models span 270M to 4B parameters: SPECTER3-small and SPECTER3-base are fine-tuned from Microsoft&\#x27;s 270M and 0.6B Harrier models, SPECTER3-large from Octen-Embedding-4B, and SPECTER3-late from Perplexity&\#x27;s pplx-embed-v2-late-0.6b using late interaction. The release raises input length from SPECTER2&\#x27;s 512 tokens to 32,000, replaces task-specific adapters with per-task instructions, and adds training signal from opt-in Asta query logs plus patents newly added to the Semantic Scholar corpus. Models, data, code, a tech report, and experimental results are linked, but the supplied excerpt carries no retrieval scores, so the size of any gain over SPECTER2 or over off-the-shelf LLM embedders is not verifiable from the material here.

rss · Hugging Face Blog · Dec 8, 20:06

**「Why it matters」** SPECTER2, released in 2023, has passed 12 million Hugging Face downloads and is offered by OpenReview as an option for matching submissions to reviewers, so a successor aimed at full-text papers and patents reaches an already deployed retrieval stack. SPECTER-Bench is the concrete artifact for anyone building retrieval tools or eval harnesses for research agents: it claims 2x the retrieval tasks of SciRepEval, adds patents and recent papers, includes Asta-log queries from RAG agents, and supports long-context retrieval benchmarking.

**「Watch for」** Watch for the benchmark&\#x27;s false-negative handling — BM25-mined hard negatives, cross-encoder filtering against LLM labels, and a released ModernBERT filter — since the same pipeline is reusable when building retrieval eval sets outside the science domain.

**Tags**: `#eval`, `#retrieval`, `#embeddings`, `#rag`, `#benchmark`

---

<a id="item-agent-engineer-2"></a>
### [RSI-Exam 1.0 自改进泛化基准](https://huggingface.co/papers/2612.12838) ⭐️ 7.0/10

Hugging Face Daily Papers 收录 arXiv 基准 RSI-Exam 1.0：80 个研究任务，分属六个领域，35 个公开、45 个私有。每个任务给 agent 最多 12 小时改进一个已能运行的方法；自检只看可见输入，摘要随后写到独立 verifier 执行验证，但句子在此截断。它测的是自改进收益能否泛化到未见输入，而不只是 agent 能否按规格完成任务。当前材料只有截断摘要，没有基线数值、通过率或确认的代码与数据链接；HF 页面显示 30 个赞。

rss · Hugging Face Daily Papers · Dec 9, 00:00

**「为什么重要」** 它把可见输入上的自检与 held-out 验证拆开，针对“循环能跑”和“循环带来可泛化改进”之间的评测缺口。这个区分对长程 agent 的基准设计有直接参考价值，但任务与 verifier 是否足够稳健，材料尚未给出数据。

**「可关注」** 可关注：给自改进 loop 设评测时，把自检输入与 held-out 输入分开；否则指标上涨可能只发生在 agent 看得见的那部分输入上。

**Tags**: `#eval`, `#coding-agent`, `#orchestration`, `#harness`

---

<a id="item-agent-engineer-3"></a>
### [Google Anneal lowers Rust to Lean 4 for proofs](https://github.com/google/anneal) ⭐️ 6.0/10

Google&\#x27;s \`google/anneal\` repository is an alpha-stage tool that lowers Rust programs into Lean 4 so properties can be stated and proved in Lean. In this alpha, specifications live out-of-line in Lean modules, and the Rust-syntax lowering tool in \`tools/anneal-spec/\` is explicitly described as untrusted; first-class inline Rust specification syntax is listed as roadmap work. The release ships no benchmarks, traces, or evaluation data. On Hacker News the thread \(submitted by droidjj\) centered on the missing definition of the inline spec language and on how Anneal compares with Aeneas.

hackernews · droidjj · Dec 9, 03:30 · [Discussion](https://news.ycombinator.com/item?id=50818064)

**「Why it matters」** A lowering from Rust into Lean 4 gives an agent loop something it usually lacks: a machine-checkable objective, so an edit-then-prove cycle can reject wrong programs rather than argue about them. Commenters describe exactly this shape for game decompilation and for verified stateful applications. What is not yet established is the authoring cost — with specs out-of-line and the lowering tool untrusted, the amount of Lean a programmer or agent must write is still undefined.

**「Watch for」** Watch for: the specification surface. Whether an agent proof loop is tractable depends on what must be written — entry and exit conditions, loop invariants, struct invariants — and that syntax is roadmap, not shipped.

**「Comments」** Commenters agree the direction is interesting but split on maturity. Animats quotes the alpha caveat and says he could not find any definition of the inline specification language, calling it a key design issue. gr\_norm asks for a comparison with Aeneas, another Rust-to-Lean verification framework he has tried; brandonpelfrey and neprotivo describe LLM-driven equivalence-proving loops for decompilation and for verified SQL respectively, both extrapolating past what Anneal currently documents.

**Tags**: `#coding-agent`, `#formal-verification`, `#lean4`, `#rust`, `#toolchain`

---

<a id="item-agent-engineer-4"></a>
### [Cloudflare CLI 1.0 正式可用](https://developers.cloudflare.com/changelog/post/2026-12-08-general-availability/) ⭐️ 6.0/10

Cloudflare 官方 changelog 宣布 CLI（cf）1.0 正式可用，日期为 2026-12-08。公告本身没有给出架构、基准或迁移细节。HN 讨论中，Simon Willison 引用产品经理的说法称，CLI 应能覆盖登录 dashboard 可做的全部操作，从而可由 Claude Code 等工具配置所有 Cloudflare 功能；该能力范围尚未在公告文本中得到验证。另有评论指出可用只读 token 让 agent 调试，但 IaC 场景建议用 alchemy.run。

hackernews · qainsights · Dec 8, 20:39 · [Discussion](https://news.ycombinator.com/item?id=50814250)

**「为什么重要」** 如果 agent 工具链需要操作 Cloudflare，这类 CLI 可能把配置和调试从浏览器搬到可脚本化命令。当前能确认的只是 1.0 GA 与社区转述的能力范围，实际覆盖度和稳定性仍待验证。

**「可关注」** 可关注：为 agent 单独创建 Cloudflare 只读 token，用 CLI 做调试与状态查询；写入操作再按权限边界隔离。

**「评论」** 共识是 CLI 对 agent 调试有用，且只读 token 降低了授权成本；分歧在它是否只是公开 API 的封装，IaC 需求是否该转向 alchemy.run。也有评论追问它是否覆盖全部公开 API，未获明确回答。

**Tags**: `#coding-agent`, `#harness`, `#permissions`, `#tooling`

---

<a id="item-agent-engineer-5"></a>
### [四家推历史网页检索，服务模型后训练](https://latent.space/p/time-travel/) ⭐️ 6.0/10

Latent Space 2026 年 12 月 8 日综述四家公司的“web time travel”检索：按日期截断搜索存档网页，让 agent 回答时间受限问题，再由评分器对照后来发生的事实打分，用于后训练提升预测能力。Parallel 本月发布 Parallel for Model Labs 与 Lookback；产品负责人 Ipshita Agarwal 称，这能把网页变成“可验证的 RL 环境”，并抑制 live search 的 reward hacking。Perplexity 推出 Time Machine，Exa 9 月上线 Snapshot，Epochal 发布 Time Portal；Perplexity 的发布材料称，在训练时留出的 Polymarket 问题上，用 Time Machine 训练的模型得分高于用 live search 训练的模型，但摘录未给数字。文章正文被截断，缺少 API 细节、成本与性能对比，也没有可复核的评测。

rss · Latent Space · Dec 8, 15:00

**「为什么重要」** 如果按日期截断的检索能在生产工具链里复现，预测类 eval 和后训练可共用同一套检索接口，并把未来信息泄漏变成可控变量。现阶段公开证据仍主要是厂商自述，缺少独立复现。

**「可关注」** 可关注：Exa Snapshot 返回存档页版本，却仍用当前搜索信号定位它们；这种实现会让时间截断的泄漏边界需要单独验证。

**Tags**: `#eval`, `#memory`, `#retrieval`, `#post-training`, `#forecasting`

---

<a id="item-agent-engineer-6"></a>
### [Google announces Nano Banana 3 image model](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) ⭐️ 5.5/10

Google published an announcement for Nano Banana 3, an image-generation model, dated 8 December 2026; the supplied material has no body text, so capabilities, availability and benchmarks are unverified. HN reaction is anecdotal: one commenter says a zipper-merge traffic diagram finally made sense after earlier models drew cars crashing and spinning into ditches, and another built a throwaway head-to-head app using 30 randomly generated animal-and-action prompts and reports the new model keeps quirks seen in the previous generation. A commenter identifying as a Googler linked a colleague&\#x27;s demo that pairs transparent-image generation with parallax scrolling on the web; a separate commenter says the model still fails their sailing-knot test. No harness, protocol or production-trace detail appears in the discussion.

hackernews · ollin · Dec 8, 17:03 · [Discussion](https://news.ycombinator.com/item?id=50810966)

**「Why it matters」** The visible signal is evaluation practice rather than the model: side-by-side prompt sets and single-case failure tests are still how practitioners judge image output. Whether Nano Banana 3 improves on 2.1 in any measured way is not established by the supplied evidence.

**「What to watch」** Watch: if image generation sits inside an agent toolchain, one commenter&\#x27;s preference for code, SVG or Blender output over raw generated pixels makes reproducibility of assets the concrete trade-off to weigh.

**「Comments」** Commenters agree the model handles structured scenes better than earlier versions, citing the zipper-merge diagram, but disagree on how much of a step forward it is: the head-to-head tester notes recurring quirks, and a knot-drawing test still fails. A Googler&\#x27;s demo link is promotion, not independent evaluation.

**Tags**: `#image-generation`, `#eval`, `#toolchain`, `#multimodal`

---

<a id="item-agent-engineer-7"></a>
### [dbshare.town 发布 SQLite 数据库](https://simonwillison.net/2026/Dec/9/dbshare-town/) ⭐️ 5.5/10

dbshare.town 上线，可把 SQLite 数据库发布到用户自己的 AT Protocol PDS。公开库写入用户仓库，私有库依赖 12 月 1 日进入公测的 Spaces。Simon Willison 上传了 616.0 KB 的 2018 中央公园松鼠普查库；文件用带 did 和 cid 的 getBlob URL 提供，Bluesky PDS 返回开放 CORS 头，Datasette Lite 能直接打开。应用申请 SQLite 与图片 blob、三个 repo collection，以及 town.dbshare.vault space 的读取、创建、更新、删除和 manage=create 权限。

rss · Simon Willison · Dec 9, 04:01

**「为什么重要」** dbshare.town 只做工具和聚合，托管与 DMCA 处理由用户选择的 PDS 提供方承担；这给分享类应用提供了不自建存储的路径。滥用与合规成本是否真能随之转移，材料没有给出验证。

**「可关注」** 可关注：getBlob URL 用 did 标识身份、cid 作内容哈希，配合 PDS 的开放 CORS，浏览器端可直接拉取 SQLite 文件；但 &amp;name= 参数未出现在 getBlob 文档里，用途和稳定性仍不清楚。

**Tags**: `#sqlite`, `#atproto`, `#data-sharing`, `#developer-tools`

---

<a id="item-agent-engineer-8"></a>
### [Earshot: ONNX 4-bit STT in Mobile Safari](https://simonwillison.net/2026/Dec/8/earshot/) ⭐️ 5.5/10

Robert Wittams ported Cohere Transcribe 2 Nano to ONNX and quantized it to 4 bits, cutting the model from 933MB to roughly 290MB, then got it running real-time transcription in a browser. Simon Willison reports the Hugging Face Spaces demo \(rjwittams/earshot\) loaded and transcribed in real time in Mobile Safari on his iPhone. Willison notes the port was done with help from Opus 5.5, and that the full-precision model he tested on his Mac the day before was still too large to run comfortably in WebAssembly. The post gives no latency, word-error-rate, or memory figures, so transcription quality after 4-bit quantization is unmeasured in the source.

rss · Simon Willison · Dec 8, 22:38

**「Why it matters」** The demonstrated change is size and reach: a 933MB speech model now fits a ~290MB browser download and runs on a phone, with no server round trip. Whether the quantized model transcribes accurately enough for real use is not established in the post.

**「What to watch」** Worth checking: the recipe is plain ONNX export plus 4-bit quantization, and the claims to verify yourself are WER and latency after quantization — neither is reported, so run the Space against your own audio before wiring it into a voice-input path.

**Tags**: `#speech-to-text`, `#on-device`, `#onnx`, `#quantization`, `#browser`

---

<a id="item-agent-engineer-9"></a>
### [HF 论文：全双工语音模型分离说话与推理](https://huggingface.co/papers/2612.12517) ⭐️ 5.5/10

Hugging Face Daily Papers 于 2026-12-09 收录论文《Speak Early, Commit Late: An Anchor-Producer Architecture for Thinking While Speaking in a Full-Duplex Voice Model》，摘要描述 Sophon-Realtime v2：单个 27B 全双工音频-语言模型跑在一块 GPU 上，判断用户是否说完、以「EP」身份私下从音频推理、以「anchor」身份按从句逐步朗读已到达的推理结果。核心问题是口头发言何时可以「承诺」答案，因为话一旦说出只能撤回；其承诺策略允许 anchor 自由讲话，但不允许给出结论或具体数字。页面显示 46 个赞。材料仅有截断摘要，没有代码、评测数据、基准协议或延迟与准确率对比。

rss · Hugging Face Daily Papers · Dec 9, 00:00

**「为什么重要」** 它把「首字延迟」与「输出正确性」的冲突写成显式策略：语音流不可回滚，所以需要一条规则决定说到哪一步可以下结论。这条思路与流式 agent 输出的取舍同构，但摘要未给出任何量化证据，实际收益尚未证实。

**「可关注」** 可关注：把「已说出的内容」当作不可撤销的副作用，用独立的承诺闸门区分可自由生成的填充语句与必须准确的结论、数字。

**Tags**: `#orchestration`, `#eval`, `#full-duplex-voice`, `#streaming-latency`, `#commitment-policy`

---

<a id="item-agent-engineer-10"></a>
### [ZGCM-1.5-27B study: benchmaxxing gains stay unverified](https://huggingface.co/papers/2612.09708) ⭐️ 5.5/10

Hugging Face Daily Papers listed a study introducing ZGCM-1.5-27B, described as a fully open 27B agent model built from Qwen3.8-27B, published 2026-12-09 with 46 upvotes. Its method, 

rss · Hugging Face Daily Papers · Dec 9, 00:00

**Tags**: `#eval`, `#post-training`, `#coding-agent`, `#orchestration`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [OpenAI describes Codex-assisted vulnerability response](https://openai.com/index/vulnerability-response-with-ai) ⭐️ 6.8/10

OpenAI published a blog post describing how it uses Codex to coordinate vulnerability response, assess risk across its software products, and test defenses before patches are available. The post is a workflow description, not a release: it names no version, metric, latency figure, or specific product scope. Everything it claims is about OpenAI&\#x27;s own internal practice.

rss · OpenAI Blog · Dec 8, 18:00

**「为什么重要」** Vulnerability triage is one of the few security tasks where an agent&\#x27;s output can be checked against a patch, which makes it a plausible early target for coding-agent deployment. The post shows a lab publishing its own internal practice, but supplies no evidence on whether response time or coverage actually changed.

**「可关注」** 可关注：the post&\#x27;s framing of testing defenses before patches exist — that ordering puts agent-generated probes upstream of the fix, and the post gives no detail on how those probes are validated or what error rate they carry.

**Tags**: `#product`, `#lab`, `#policy`

---

<a id="item-ai-daily-2"></a>
### [gh secure 检查五项仓库安全设置](https://blog.github.com/security/secure-your-repository-in-two-minutes-gh-secure/) ⭐️ 5.8/10

GitHub Security Lab released \`gh secure\`, a free GitHub CLI extension that checks and configures five baseline repository security settings: branch protection, private vulnerability reporting, secret scanning with push protection, Dependabot alerts and security updates, and CodeQL code scanning. It requires administrator access to a public repository; install with \`gh extension install GitHubSecurityLab/gh-secure\` and run \`gh secure --yes\`. A \`--dry-run\` flag previews changes, and the tool changes repository settings only, not source code. Enabling Dependabot, secret scanning, and code scanning does not alter code without approval.

rss · GitHub Blog · Dec 8, 20:06

**「为什么重要」** Maintainers can apply a defined security baseline through one CLI command instead of navigating repository settings, but code scanning and Dependabot findings still need human review, and code scanning alerts do not block merges unless configured separately.

**「可关注」** 可关注：先在公开仓库运行 \`gh secure --dry-run\`，确认五项设置会改什么，再决定是否执行 \`gh secure --yes\`。

**Tags**: `#product`, `#industry`, `#security`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [Themby 播放器上架国区，发 5 个 Pro 兑换码](https://www.v2ex.com/t/1263163#reply20) ⭐️ 5.0/10

开发者 Chicring 在 V2EX 发帖，Themby 播放器支持 Emby、Jellyfin 与 WebDAV，iOS 与 macOS 版已上架国区 App Store，另有 Android 端。免费版不限媒体服务器数量，每月可播 15 次；永久 Pro 为 ¥38 一次性买断，iOS 与 macOS 通用。帖子放出 5 个永久 Pro 兑换码，先到先得，未写截止时间。兑换路径为 App Store 右上角头像 → 兑换充值卡或代码；若未立即生效，在 App 内点「恢复购买」。

rss · V2EX Hot · Dec 8, 12:32

**「为什么重要」** 码只有 5 个，先到先得且无截止时间，能不能领到取决于看到帖子的早晚。免费版每月 15 次播放，可以先验证它能否连上自己的媒体库，再决定是否花 ¥38 买断。

**「可关注」** 可关注：赠送名额仅 5 个，且兑换限国区 App Store 账号，非国区账号用不上这批码；免费额度按月重置 15 次，重度播放需要 Pro。

**Tags**: `#promo`, `#coupon`, `#limited-free`, `#free-tier`

---
{% endraw %}
