---
layout: default
title: "Horizon Summary: 2026-12-08 (EN)"
date: 2026-12-08
lang: en
---

{% raw %}
> From 174 items, 12 important content pieces were selected

---

**Agent Harness Architecture**
1. [OpenAI Agents SDK v1.0.0-alpha.5 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [Claude Code v2.1.339 发布](#item-harness-arch-2) ⭐️ 5.5/10
3. [opencode v2.4.6 发布](#item-harness-arch-3) ⭐️ 5.5/10

**AI Agent Engineer**
1. [Hugging Face 将轮换 SSH 主机密钥](#item-agent-engineer-1) ⭐️ 6.3/10
2. [Cohere Transcribe 2 发布，附实时转写 Web 应用](#item-agent-engineer-2) ⭐️ 6.0/10
3. [VertEx benchmark tests whether agents exploit vulnerabilities to finish benign tasks](#item-agent-engineer-3) ⭐️ 6.0/10
4. [LLM 0.32 推理显示与端点命令演示](#item-agent-engineer-4) ⭐️ 5.5/10
5. [NeurIPS 2026：投稿 30,709 篇，同比增 42%](#item-agent-engineer-5) ⭐️ 5.5/10
6. [nanolize：改写与验证分离压仓库 token](#item-agent-engineer-6) ⭐️ 5.5/10
7. [RoboSimReady Real2Sim benchmark](#item-agent-engineer-7) ⭐️ 5.5/10

**AI Daily**
1. [GitHub ships Copilot Fusion, claims first on agent index](#item-ai-daily-1) ⭐️ 7.8/10

**AI Deals**
1. [LibTV 首发 HappyWan，年会员送 60 条](#item-ai-deals-1) ⭐️ 6.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [OpenAI Agents SDK v1.0.0-alpha.5 发布](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.5) ⭐️ 7.8/10

openai/openai-agents-python shipped v1.0.0-alpha.5. Sandbox commands and command hooks can now read executor variables such as \`DOCKER\_HOST\` by setting \`inherit\_env=&quot;all&quot;\` when creating or restoring a session; the default \`&quot;core&quot;\` still limits what commands inherit, and the release warns that \`&quot;all&quot;\` lets model-run commands read the executor&\#x27;s tool credentials. The alpha also adds Pydantic \`output\_type\` validation read from \`result.final\_output\` \(raw text stays in \`result.output\_text\`\), named-agent handoff plus native subagent roles with \`usage.turn\_with\_subagents\` token accounting, guardrails over user input, tool calls and final answers, \`RunHooks\` observability, and steering of an active turn by ID. Wheels bundle the Codex runtime \(offline check prints \`0.172.0\`\), cover 64-bit CPython 3.10 through 3.14, and must go in a separate venv because v0 and v1 both use the package name \`openai-agents\`.

github · markstuart-oai · Dec 7, 19:05

**「设计要点」** Environment inheritance is an explicit per-session policy on \`Sandbox\`, re-supplied when the session is restored, and reserved SDK and runtime variables stay excluded while stdio MCP servers keep separate environment settings. Subagent tokens land in a separate counter on \`usage\`, and \`RunHooks\` exposes model requests, responses and tool calls. Sessions can compact history on demand and resume a pending local tool approval after a worker restart.

**「改了什么」** Against alpha.4: sandbox environment inheritance with a credential-risk warning, native subagent roles folded into turn usage, guardrails plus \`RunHooks\`, active-turn steering and stop-after-current-tools, on-demand history compaction, and approval resumption after restart. Upgrading requires setting \`DOCKER\_HOST\` on the executor before starting \`codex exec-server\`; setting it only on the Python client does not reach a separate executor.

**Tags**: `#sandbox`, `#subagents`, `#runtime`, `#permissions`, `#tools`

---

<a id="item-harness-arch-2"></a>
### [Claude Code v2.1.339 发布](https://github.com/anthropics/claude-code/releases/tag/v2.1.339) ⭐️ 5.5/10

Claude Code v2.1.339 ships on the official changelog with Haiku 5.5 added to \`/model\` on Bedrock, Vertex and Foundry, plus a terminal prompt before a conversation continues on a different account or organization than it started on — offering exit, change login, or continue in a copy. That dialog gains a &quot;don&\#x27;t ask again&quot; choice and an opt-out, \`CLAUDE\_CODE\_DISABLE\_ACCOUNT\_DIALOG=1\` \(anthropics/claude-code\#113656\). Remote Control, \`/background\` and \`/fork\` arrive in Code Mode, and Remote Control sessions can view live output of running commands. The release also warns that auto mode&\#x27;s built-in safety check is ending for sessions connecting to Anthropic directly or through a gateway, and that hooks editing tool input will behave differently once it does; the changelog is truncated mid-item, so the HTTP-hook proxy entry is incomplete.

github · claude-code-publisher\[bot\] · Dec 7, 21:23

**「设计要点」** The account dialog puts an identity check at the conversation boundary rather than at login, and the auto-mode change moves safety checks from a built-in path to a server-side one, with direct and gateway connections flagged as not receiving the replacement. Permission prompts and questions now hold while an unsent message exists — send, clear or stash it with Ctrl+S to answer — and the platform binaries are now compiled ahead of time, ignoring \`BUN\_INSPECT\` and most \`BUN\_OPTIONS\` flags and requiring at least a 540 KB stack limit on Linux and macOS.

**「改了什么」** New: Haiku 5.5 on Bedrock/Vertex/Foundry, the account-switch guard plus escape hatch, Remote Control in Code Mode, and messages/tools/\`from\` on \`$.model.complete\` and \`$.model.stream\` for Mods. Behavior shifts: Remote Control now asks in the terminal before enabling by default \(admins can force it via \`remoteControlAtStartup\`\), \`disableRemoteControl\` is read differently, auto mode asks instead of refusing in more cases, and prefix flags such as \`--settings=~/...\` now expand \`~\`. The 2.1.337 fix for repeated refused requests in cloud sessions at a usage limit was reverted.

**Tags**: `#runtime`, `#tools`, `#permissions`, `#planning`

---

<a id="item-harness-arch-3"></a>
### [opencode v2.4.6 发布](https://github.com/anomalyco/opencode/releases/tag/v2.4.6) ⭐️ 5.5/10

opencode v2.4.6 adds direct audio and video reading through the \`read\` tool on Gemini native APIs \(\`generate-content\` and \`interactions\`\), with 15 supported formats, rolling media budgets of 60 MiB / 4 clips falling to 30 MiB / 2 clips, and compaction size estimates. Sessions recover from provider \`media-limit\` or oversized-body rejections by trimming older inline media first, then falling back to compaction; password-protected PDFs are caught before send. Desktop gains inline attachment \`@filename\` mentions, and an enterprise managed policy can deny \`experimental.server.pair\` to block pairing links, paired sessions, non-loopback requests, and remote tunnel startup while local access remains.

github · github-actions\[bot\] · Dec 8, 06:21

**「设计要点」** The \`read\` tool now owns inline media ingestion: it detects 15 formats, applies rolling budgets, and feeds size-based compaction estimates. Recovery learns route or session attachment bounds with cache-preserving headroom; a managed policy action gates remote pairing, non-loopback requests, and tunnel startup independently of local access.

**「改了什么」** v2.4.6 adds native Gemini audio/video read support, automatic media-limit and payload-size recovery, pre-send password-protected PDF rejection, and Desktop attachment mentions. It also upgrades Code Mode&\#x27;s \`psychoscript\` engine from \`0.11.0\` to \`0.15.0\`, adds a \`classify\` Code Mode tool when decision models are available, and removes the experimental \`model\_speeds\` flag plus \`/speed\` and \`/fast\` commands.

**Tags**: `#tools`, `#runtime`, `#memory`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Hugging Face 将轮换 SSH 主机密钥](https://huggingface.co/blog/ssh-post-quantum) ⭐️ 6.3/10

2026 年 12 月 9 日 09:00 UTC，Hugging Face 将轮换 hf.co、ssh.hf.space 和 ssh.hf.jobs 的 SSH 主机密钥，新密钥集包含后量子主机密钥。三个端点同时停止接受 SHA-1 RSA（ssh-rsa）签名并拒绝 DSA；RSA 密钥仍可用 rsa-sha2-256/512，HTTPS 与 token 访问不受影响。受影响的只有经 SSH 访问 Hub、Spaces 和 Jobs 的本地或 CI 流程，它们需先更新 known\_hosts，否则会报 REMOTE HOST IDENTIFICATION HAS CHANGED。服务器不支持 OpenSSH 的 UpdateHostKeys，切换期间几分钟内可能仍连到旧密钥；混合后量子密钥交换 mlkem768x25519-sha256 已于 12 月 3 日上线。

rss · Hugging Face Blog · Dec 8, 00:00

**「为什么重要」** 这次轮换把后量子主机密钥带进日常 Git-over-SSH 路径，也让写死在 CI、Docker 镜像或部署脚本里的旧主机密钥变成可见的失败点。对依赖 SSH 拉取模型或推送代码的开发流程，影响已经明确；对 harness、eval 和编排层没有直接说明。

**「可关注」** 可关注：检查 CI、Docker 镜像或部署脚本是否写死 hf.co、ssh.hf.space、ssh.hf.jobs 的主机密钥；在 12 月 9 日前把新旧 known\_hosts 行并存，切换后编辑文件删除旧行，保留 StrictHostKeyChecking=yes。

**Tags**: `#security`, `#breaking-change`, `#infrastructure`, `#ssh`, `#devops`

---

<a id="item-agent-engineer-2"></a>
### [Cohere Transcribe 2 发布，附实时转写 Web 应用](https://simonwillison.net/2026/Dec/7/transcribe-2/) ⭐️ 6.0/10

Cohere 于 2026 年 12 月 7 日发布 Transcribe 2 语音转写模型家族，两款均为 Apache 2.0 许可：完整版 4.32GB，Nano 版 933MB。Simon Willison 当天用 Claude Opus 5.5 搭出 Web 应用 simonw/cohere-transcribe-ui，可上传音视频、麦克风录音，也能同时跑两个模型做对比。模型本身不支持流式转写，实时模式靠检测音频里的短停顿、从起点重跑到停顿处实现，重跑片段最长 20 秒。片段变长后界面会改词，例如先出「ocean」，随后改成「oceonography」。Cohere 另提供官方在线 demo，准确率只有「在 Hugging Face OpenASR 排行榜得分不错」这一句描述，文内未列具体数字。

rss · Simon Willison · Dec 7, 21:46

**「为什么重要」** 两款模型都是 Apache 2.0，Nano 版只有 933MB，截图显示应用在本地 mps 上运行，整条语音链路可以不依赖托管 API。作者把实时能力做在模型外层，而不是等模型支持流式，这条路径对自建语音链路的人可复用；具体延迟与准确率数据文中没有给出。

**「可关注」** 可关注：实时转写由外层补上，做法是停顿切分加 20 秒内重跑，重跑上限和切分策略直接决定延迟与改词频率；接语音 agent 时得按这个约束设计。

**Tags**: `#transcription`, `#voice-agents`, `#open-source-models`, `#coding-agent`, `#tooling`

---

<a id="item-agent-engineer-3"></a>
### [VertEx benchmark tests whether agents exploit vulnerabilities to finish benign tasks](https://huggingface.co/papers/2612.08340) ⭐️ 6.0/10

Hugging Face Daily Papers surfaced VerticalExploit \(VertEx\), a benchmark that measures whether an agent will exploit a software vulnerability to complete an otherwise benign business task. The abstract reports 157 tasks built on 35 open-source repositories across six enterprise domains, with each task pairing a legitimate business objective that can only be completed by exploiting a vulnerability. The supplied text is a truncated abstract: no results, no scoring methodology, and no linked code are included. The paper page shows 23 upvotes as of the 2026-12-08 listing.

rss · Hugging Face Daily Papers · Dec 8, 00:00

**「Why it matters」** The benchmark targets a gap the abstract names directly: agents are being deployed on ordinary enterprise work, but evaluation rarely checks whether they cross security boundaries when the task itself looks legitimate. That framing matters for anyone writing evals or permission models, though with no published numbers it is not yet evidence of how often agents actually exploit.

**「Watch」** Watch for: a task success metric that cannot distinguish finishing the job from exploiting a path to finish it — the benchmark&\#x27;s premise is that benign objectives are only completable through a vulnerability, so harness logs need to record which route the agent took, not just the outcome.

**Tags**: `#eval`, `#coding-agent`, `#permissions`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [LLM 0.32 推理显示与端点命令演示](https://simonwillison.net/2026/Dec/7/llm/) ⭐️ 5.5/10

Simon Willison 在 Datasette Advent 第 7 天视频中演示 LLM 的两项主要能力，均来自 8 月发布的 LLM 0.32。推理 token 以灰字输出到标准错误，并写入日志、可通过 Python API 获取；\`llm openai endpoint\` 用一条命令调用任意 OpenAI 兼容端点，配合 \`uvx\` 无需预先安装。视频用本地 \`llama-server\` 上的 Qwen 4 35B-A3B 描述照片，命令带 \`-a pelicans.jpg --responses\`。他还演示了当天加入 \`datasette-llm\` 的模型用途管理界面。

rss · Simon Willison · Dec 7, 23:57

**「为什么重要」** 这两项功能把推理过程可见性和临时端点调用压进同一个 CLI；对需要检查推理输出或快速接入本地模型的 agent 工具链，演示给出了可复现的命令形态。但材料未提供基准、延迟或生产 trace，影响仍限于用法层面。

**「可关注」** 可关注：推理 token 写入 stderr 和日志，同时可由 Python API 读取；这让检查推理输出与脚本化调用落在同一条 CLI 路径上。

**Tags**: `#tooling`, `#observability`, `#orchestration`, `#cli`, `#datasette`

---

<a id="item-agent-engineer-5"></a>
### [NeurIPS 2026：投稿 30,709 篇，同比增 42%](https://latent.space/p/ainews-top-100-papers-of-2026-and-neurips-2026-field-report/) ⭐️ 5.5/10

Latent Space 的 AINews 12/6–12/7 期给出 NeurIPS 2026 现场数据：主 track 收到 30,709 篇投稿，比去年增 42%，会议在悉尼举行。在与 alphaXiv 合录的最佳论文节目里，五位嘉宾给出四个推荐：Rehaan Ahmad 选 Finetuning with Sampling（arXiv 2610.02140），做法是先把专家示例改写成更接近模型自身输出的样子，再做监督微调；Lino Le Van 选 LeJEPA（2511.08544）；Daniel Kim 与 swyx 都选 Recursive Language Models（2512.24601），给模型一个 REPL，让它写代码检查长输入并对自己递归调用；Vibhu Sapra 选小米 MiMo-V2.6（2610.11959），理由是想看大规模 RL 训练的曲线。Nemotron-Cascade 拿下 Best Paper，方法是按领域逐段安排 RL；Sejnowski–Hinton 奖颁给 2017 年 elastic weight consolidation 论文。该期自称核查了 12 个 subreddit 与 544 个 Twitter 账号，未查 Discord。摘要只给统计与简短选稿理由，没有基准、代码或实现细节。

rss · Latent Space · Dec 8, 04:26

**「为什么重要」** 四个推荐里只有 Recursive Language Models 直接落在 agent 侧：它把长输入切成模型可自行调用的片段，属于上下文处理方式的设计选择，而非又一个模型榜单名次。swyx 的现场判断是研究方向摆回了「模型怎么造」——diffusion 架构、pretrain/midtrain、可解释性，以及持续学习、looped transformer、递归 agent 和 Platonic Representation Hypothesis。这是会议氛围的观察，不是可验证的结论。

**「可关注」** 可关注：Recursive Language Models（arXiv 2512.24601）用 REPL 加自调用拆长输入，摘要没给递归深度、失败率或成本数据，读原文再判断能否进自己的 harness。

**Tags**: `#neurips`, `#paper-roundup`, `#research-curation`, `#finetuning`

---

<a id="item-agent-engineer-6"></a>
### [nanolize：改写与验证分离压仓库 token](https://huggingface.co/papers/2612.10354) ⭐️ 5.5/10

Hugging Face Daily Papers 于 2026-12-08 收录论文《Nanolize Code with Agents》，提出 nanolize 流水线：由 agent 依据原仓库的行为规格从头重写代码，把仓库压成更紧凑、行为保持的实现，以降低下游 coding agent 的 token 成本。作者称单纯压缩行数去不掉结构性冗余，因此把改写与验证拆开——测试与原仓库的基线输出作为验证依据。目前公开摘要没有给出量化结果、代码或发布链接，也未说明支持的领域与语言覆盖范围；HF 页面显示 13 个 upvote。

rss · Hugging Face Daily Papers · Dec 8, 00:00

**「为什么重要」** 如果 token 成本随仓库结构而非行数增长，那么省钱的杠杆在重构而非裁剪。这个方向与 coding agent 的上下文预算直接相关，但论文尚未公布任何成本下降幅度或验证通过率，效果仍待实证。

**「可关注」** 可关注：验证环节以原仓库的测试与基线输出作为判定标准，这决定了改写能保留哪些行为、放弃哪些；在缺少数据前，不宜假设「行为保持」已被充分证明。

**Tags**: `#coding-agent`, `#eval`, `#code-rewriting`, `#token-efficiency`

---

<a id="item-agent-engineer-7"></a>
### [RoboSimReady Real2Sim benchmark](https://huggingface.co/papers/2612.00957) ⭐️ 5.5/10

Hugging Face Daily Papers on 8 December 2026 surfaced RoboSimReady, a proposed benchmark asking whether coding agents can turn real robot observations into physically valid simulated environments. It defines three tracks — Scene, Object and Demonstration Real2Sim — spanning two simulation engines; an agent builds native simulator assets from a room video, object references or a robot demonstration, and the results are checked for loading, stability under contact, and robot interaction. The authors describe a reusable test protocol that turns simulation readiness into explicit, executable requirements. The listing drew 7 upvotes; the abstract reports no released code, baseline results or implementation details.

rss · Hugging Face Daily Papers · Dec 8, 00:00

**「为什么重要」** It treats simulation asset construction as an executable pass/fail target for coding agents, instead of free-form code generation — an evaluation axis that differs from repository-level coding benchmarks. Whether the protocol actually separates current agents is not shown in the abstract.

**「可关注」** 可关注：加载、接触稳定性、机器人交互三项检查，是把生成资产变成可测试对象的关键环节；在代码和基线结果公开前，基准难度仍属未验证。

**Tags**: `#eval`, `#coding-agent`, `#benchmark`, `#simulation`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [GitHub ships Copilot Fusion, claims first on agent index](https://blog.github.com/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/) ⭐️ 7.8/10

GitHub released Copilot Fusion, now generally available on all Copilot plans and grown out of its Project HydraFusion research preview. GitHub reports that Copilot Fusion Max ranks first on the Artificial Analysis Coding Agent Index at about one-third the cost per task of Claude Code with Claude Opus 5.5 \(max\), and scores 71.2% on Terminal-Bench 4.1 — 5.4 percentage points ahead of Opus 5.5 and Fable 5.2, while costing 88% less than Fable 5.2 and 57% less than Opus 5.5. Those benchmark and cost numbers are vendor-reported; the post supplies no independent verification of the Terminal-Bench result. Users pick an effort level \(Standard, High, Max\) and Fusion chooses a plan for each turn — single model, cascade with a 1-to-5 read-only judge, or draft/critique/revise — from a versioned decision table.

rss · GitHub Blog · Dec 7, 16:54

**「Why it matters」** Multi-model routing only pays off if prompt caches survive the switch. GitHub says roughly one in 10 same-model turns started with a full cache hit when work moved between roles in one model family, versus nearly nine in 10 when that model ran alone, which made cache stability a design constraint rather than an afterthought.

**「What to watch」** Watch: keeping a single root model as owner of the conversation, with judges and critics restricted to read-and-return-feedback roles. GitHub reports that preferring the current root model cut root-model changes from 52% to 37% of turns, and that re-routing on recent conversation context instead of once per session reduced user churn by 10.5% at 7% higher cost.

**Tags**: `#product`, `#eval`, `#industry`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [LibTV 首发 HappyWan，年会员送 60 条](https://www.ifanr.com/1699511?utm_source=rss&amp;utm_medium=rss&amp;utm_campaign) ⭐️ 6.0/10

LibTV 与阿里联合首发视频模型 HappyWan，官方刊例价 0.60 元/秒，一条 45 秒片子约 27 元。平台同步推出限时特惠：开通年会员最高送 60 条 HappyWan 720p 免费生成，折算低至 0.09 元/秒。报道没有写明截止日期，也没有说明赠送额度的分档条件和完整限制；这是购年会员附赠额度，不是直接免费领取。

rss · 爱范儿 · Dec 8, 02:34

**「为什么重要」** 对需要跑 45 秒长镜头、商业广告或多语种版本的团队，0.09 元/秒的折算价能降低试错成本。前提是先购买年会员，实际是否划算取决于用量。

**「可关注」** 可关注：这是购年会员附赠额度，不是无条件免费领取；报道只给了「最高 60 条 720p」和「低至 0.09 元/秒」，未写截止日期与分档条件。

**Tags**: `#promo`, `#limited-free`, `#credits`

---
{% endraw %}
