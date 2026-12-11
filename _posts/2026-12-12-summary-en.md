---
layout: default
title: "Horizon Summary: 2026-12-12 (EN)"
date: 2026-12-12
lang: en
---

{% raw %}
> From 186 items, 18 important content pieces were selected

---

**Agent Harness Architecture**
1. [pydantic-ai v2.81.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [OpenCode Rust TUI v0.1.0-preview.6](#item-harness-arch-2) ⭐️ 7.8/10
3. [Codex rust-v0.177.0 Released](#item-harness-arch-3) ⭐️ 6.8/10
4. [Cloudflare open-sources Infire, a Rust inference engine](#item-harness-arch-4) ⭐️ 6.3/10
5. [Evaluating GPT-Live voices with Audio Understanding](#item-harness-arch-5) ⭐️ 5.8/10

**AI Agent Engineer**
1. [Cloudflare 开源 Rust 推理引擎 Infire](#item-agent-engineer-1) ⭐️ 7.3/10
2. [GPT-6.3 Astra 现身 HN](#item-agent-engineer-2) ⭐️ 7.0/10
3. [orjson 曝未修复严重漏洞](#item-agent-engineer-3) ⭐️ 7.0/10
4. [Hugging Face 多智能体通信实验](#item-agent-engineer-4) ⭐️ 6.8/10
5. [SearchEvo 七层拆分 harness](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Search-Engine Bench: 47 tasks for coding agents](#item-agent-engineer-6) ⭐️ 6.0/10
7. [datasette-graphql 3.2a0 alpha adds Datasette Agent tools](#item-agent-engineer-7) ⭐️ 5.8/10
8. [Hugging Face 发布 hf-s3ream](#item-agent-engineer-8) ⭐️ 5.8/10
9. [sqlite-utils 4.3 adds CLI schema migrations](#item-agent-engineer-9) ⭐️ 5.5/10
10. [PyRUA-Coder 1.0: code actions for robot agents](#item-agent-engineer-10) ⭐️ 5.5/10

**AI Daily**
1. [Mozilla finds 146 Firefox bugs with GPT-6 Cyber](#item-ai-daily-1) ⭐️ 8.3/10
2. [OpenAI teases GPT-6.3 Astra in one line](#item-ai-daily-2) ⭐️ 6.8/10

**AI Deals**
1. [ola.cv 首年 0 元注册 .cv 域名](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [pydantic-ai v2.81.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.81.0) ⭐️ 7.8/10

pydantic-ai v2.81.0 由 dsfaccini 发布，主攻 harness 层。新增 \`ReportToolErrors\`，把工具异常回传给模型；Pax 标准 agent 与 harness 都接入，后者放行 \`WorkspaceUnavailableError\`。权限侧加入 \`workspace.untrusted\_paths\`，让 vendored 代码和 git submodule 在受信任目录内没有授权；\`Permissions\` 增 \`protected\_paths\`，除 \`/permissions full\` 外改动 Pax 自身设置需先确认。沙箱侧新增 \`BedrockAgentCoreSandbox\`，在 Amazon Bedrock AgentCore Code Interpreter 会话里跑 \`Coder\`、\`Shell\`、\`FileSystem\` 等全部 harness 能力。

github · dsfaccini · Dec 11, 18:51

**「设计要点」** 历史检索拆成两层：\`ConversationSearch\` 接收 \`SearchableHistorySource\`，\`SqliteIndexedHistorySource\` 用 FTS5 索引搜 \`SqliteStepStore\`。Pax 公开完整 idle check，supervisor 可据此安全重启会话；\`FileSystem\`、\`Shell\`、\`Coder\` 现在直接收 \`working\_dir=\`，不必再单独建 \`LocalWorkspace\`。

**「改了什么」** 相对上一版，新能力是模型可见的工具报错、工作区路径的信任边界、Bedrock AgentCore 沙箱工作区，以及可插拔的会话历史搜索源。同时 Pax 的 \`/sandbox\` 改名为 \`/workspace\`，网页端 \`/workspace DIR\` 改为 \`/cd DIR\`，\`clai\` 被标记弃用。

**Tags**: `#runtime`, `#tools`, `#sandbox`, `#permissions`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [OpenCode Rust TUI v0.1.0-preview.6](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.6) ⭐️ 7.8/10

OpenCode released \`cli-rs-v0.1.0-preview.6\` for \`opencode-native\`, a Rust terminal client that shares the same server as the existing \`opencode\` TUI and bundles \`opencode 2.5.1\`. The preview adds a unified four-tab popup for subagents, shell, scripts, and terminals, plus child-session chrome with a parent breadcrumb, status/model bar, type-to-filter, failed/all toggles, and a two-press \`ctrl+d\` deepest-first stop. Permission prompts and forms are hoisted from subagents at any nesting depth. Only Linux x64 has been run; macOS, Windows, and Linux arm64 builds are untested, and there is no musl/Alpine build.

github · github-actions\[bot\] · Dec 11, 19:49

**「Design notes」** The Rust client is a front end over the same OpenCode server, so sessions, settings, and background work are shared with the existing TUI. Subagent sessions form a tree; permission and form requests bubble up to the active child-session UI instead of staying trapped in nested sessions. Script plugins now use upstream \`psychoscript 0.6.0\`, and an idle Bun plugin host shuts down after 10 seconds.

**「What changed」** Relative to preview.5, the inline bottom drawer is replaced by the floating four-tab popup and child-session chrome; permission and form requests now hoist from nested subagents. Layout and scroll fixes land alongside runtime/plugin changes, while the bundled server stays at \`2.5.1\`.

**Tags**: `#subagents`, `#permissions`, `#runtime`, `#tools`

---

<a id="item-harness-arch-3"></a>
### [Codex rust-v0.177.0 Released](https://github.com/openai/codex/releases/tag/rust-v0.177.0) ⭐️ 6.8/10

openai/codex tagged rust-v0.177.0 on 2026-12-11; the diff against rust-v0.176.0 is incremental UI and hygiene work with no breaking-change note. Codex Cloud gains \`/plugins\` search over installed ChatGPT plugins with autocomplete mentions \(\#66558, \#66567, \#66589\), plus automation review cards and task statuses in Dot conversations \(\#66536\). The TUI preserves live output and editor state while switching between conversations, side chats and Command Center tasks \(\#66555, \#66565, \#66586, \#66599\); Vim mode accepts numeric counts such as \`3w\` and \`2dd\` and adds \`P\`, \`X\`, \`S\` bindings \(\#66562, \#66588\). Fixes make steering messages queued during automatic compaction reach the next model request \(\#66531\), keep hook-controlled shell and patch arguments out of model metadata \(\#66517\), allow five minutes for loading project instructions \(\#66604\), and hold sandbox metadata protections when resuming workers \(\#66576\).

github · github-actions\[bot\] · Dec 11, 00:32

**「Design notes」** Hosts can now restrict tools per model step \(\#66530\), and OpenTelemetry signals export through the managed gateway on existing credentials \(\#66513\). Hook-driven shell and patch arguments are stripped from model metadata \(\#66517\), while project-instruction loading runs against a five-minute budget instead of a shorter timeout \(\#66604\).

**「What changed」** Against rust-v0.176.0: plugin catalog search and mentions in Cloud, conversation/side-chat/task switching that keeps live thread views and editor state, Vim numeric counts with \`P\`/\`X\`/\`S\` bindings, and OTel export via the managed gateway. Fixes cover steering delivery after auto-compaction, hook-argument leakage into metadata, worker-resume sandbox metadata, and the project-instruction load timeout.

**Tags**: `#runtime`, `#tools`

---

<a id="item-harness-arch-4"></a>
### [Cloudflare open-sources Infire, a Rust inference engine](https://blog.cloudflare.com/open-sourcing-infire/) ⭐️ 6.3/10

Cloudflare has open-sourced Infire \(github.com/cloudflareresearch/infire\), a Rust inference engine built to raise throughput per GPU by controlling batching, memory use, and CUDA kernels. Cloudflare calls it a reference implementation and says it is a generation behind popular engines in support for newer models and serving features. Infire supports Kimi K2.5 and K2.7 Code, including MoE routing with multiple experts and MLA&\#x27;s compact latent KV cache; on 8x H200 it measured up to ~44% faster prefill and ~14% faster decode than SGLang 0.5.18 at higher concurrency.

rss · Cloudflare AI · Dec 11, 14:00

**「设计要点」** Infire&\#x27;s disaggregated prefill/decode deployment uses three servers: an OpenAI-compatible HTTP router, a prefill server \(\`--execution-mode=prefill\`\), and a decode server; prefill and decode each run on 8x H200 with TP4/PP2 and TP8/PP1 topologies. The router assigns a request ID and sampling seed, prefill fills the KV cache and transfers it to decode over RDMA, and KV pages are preallocated and registered at startup. The disaggregation has no application-layer authentication, so Cloudflare says to keep the servers on a private network.

**Tags**: `#runtime`, `#memory`, `#inference-engine`

---

<a id="item-harness-arch-5"></a>
### [Evaluating GPT-Live voices with Audio Understanding](https://developers.openai.com/blog/evaluating-gpt-live-with-audio-understanding) ⭐️ 5.8/10

OpenAI published a developer workflow for reviewing GPT-Live voice conversations with Audio Understanding: send a recording plus a targeted question through the Responses API, get back a description of what the model hears plus timestamps for the moments worth replaying. The post walks three cases — a mispronounced name in Hindi, a Spanish accent tuned from 1.3/5 to 5.0/5 regional fit, and Gulf Arabic \(Khaleeji\) dialect drift across five-turn synthetic calls — and reports model-judged scores and checks rather than human ratings. Codex closes the loop: it revises the session instruction or custom voice description, regenerates the voice with prompt-to-voice, reruns the same passage, and compares against the best take so far. The piece gives scoring rubrics and a one-variable-at-a-time test matrix, but no API parameters, cost or latency numbers; scoring is model judgment, and the supplied text cuts off mid-sentence on speaker consistency.

rss · OpenAI Developer · Dec 11, 00:00

**「Design notes」** The loop is an eval harness over audio: an Audio Understanding call returns spoken-content judgments plus timestamps, those judgments are scored per criterion \(task fidelity, pronunciation, naturalness and pacing, speaker consistency\), and an agent acts on the feedback by editing either the session instruction or the voice description and regenerating the voice. Instructions stay the fix for single words; repeated patterns across many words push the change into the voice description, and each round alters one variable so the four voice × instruction combinations can be compared on the same caller recordings.

**Tags**: `#eval`, `#tools`, `#voice-agents`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Cloudflare 开源 Rust 推理引擎 Infire](https://blog.cloudflare.com/open-sourcing-infire/) ⭐️ 7.3/10

Cloudflare 开源 Infire，一个用 Rust 写的推理引擎，定位为参考实现，不是当前主力服务。它支持 Kimi K2.5/K2.7 Code 和 Llama 4 Scout，并加入 prefill/decode 分离部署；在 8x H200、较高并发下测试 Kimi K2.7 Code，prefill 最多快约 44%，decode 快约 14%，基线是 SGLang 0.5.18。Cloudflare 明确说 Infire 在新模型和 serving 功能上落后主流引擎一代，Llama 4 Scout 的 Workers AI 部署没有使用它。分离模式拆成 router、prefill、decode 三个服务，KV cache 通过 RDMA 传输，且没有应用层认证，需要放在私有网络。

rss · Cloudflare Engineering · Dec 11, 14:00

**「为什么重要」** 它把 batching、KV cache 分页、CUDA kernel 调优和 PD 分离放进一个可读的 Rust 实现，适合对照生产推理栈。性能数字只来自 Cloudflare 内部基准和隔离环境，不能直接当作线上收益。

**「可关注」** 可关注：PD 分离把 router、prefill、decode 拆开，KV cache 启动时预分配并注册 RDMA；部署时要先隔离网络，因为该模式没有应用层认证。

**Tags**: `#inference-engine`, `#gpu-efficiency`, `#rust`, `#batching`, `#memory`

---

<a id="item-agent-engineer-2"></a>
### [GPT-6.3 Astra 现身 HN](https://openai.com/index/introducing-gpt-6-3-astra/) ⭐️ 7.0/10

HN 帖子指向 OpenAI 官网的 GPT-6.3 Astra 页面，帖子获 874 分、502 条评论；材料只给出第三方 X 链接与评论转述，未见官方正文、评测表或 API 文档。评论引用称，该模型新增可运行 24 小时的 persistent 模式，标准与 fast 模式 API 提速 25%，ChatGPT Plus、Pro、Business 用量提高 3 倍，并可直接把音频当 token 处理。还称其在 coding 与非 coding 评测上达到 SOTA，但这些说法目前无法在材料内核验。发布时间标注为 2026 年 12 月 11 日。

hackernews · sfkgtbor · Dec 11, 18:57 · [Discussion](https://news.ycombinator.com/item?id=50857431)

**「为什么重要」** 若 24 小时 persistent 模式与 25% API 提速属实，长程 agent 的时延预算和 token 成本结构会直接变化。材料同时提示该模式昂贵、并非总是更好，选型不能只看 SOTA 口号。

**「可关注」** 可关注：把 24 小时 persistent 模式拆成独立成本项，按任务比较其额外 token 与成功率，再决定是否用于长程 agent。

**「评论」** 有评论把音频直接作为 token 处理视为最关键变化；也有人围绕推理成本讨论，引用称比 GPT-6.2 Astra 高 2 分只多花约 4k 输出 token，而 Claude Fable 5.2 为高 1 分多花约 230k。另一个单文件 HTML 游戏对比被作者自己承认所有最新模型都能饱和，样本不足以区分能力。

**Tags**: `#coding-agent`, `#eval`, `#harness`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [orjson 曝未修复严重漏洞](https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/) ⭐️ 7.0/10

On 2026-12-10, Trail of Bits published a disclosure of critical vulnerabilities in \`orjson\`, the Python/C JSON parsing library; according to Simon Willison&\#x27;s 2026-12-11 relay, the maintainer did not release a patched version. The relay carries no CVE ID, no affected version range, and no exploit mechanics. gitranks lists \`orjson\` as the 155th most popular package on PyPI with 227 million monthly downloads, with dependents including vLLM, AutoGPT, Streamlit and DSPy. Trail of Bits&\#x27; suggested responses are removing the library outright or switching to its \`meteorjson\` fork, plus checking which of your dependencies pull it in indirectly.

rss · Simon Willison · Dec 11, 08:30

**「为什么重要」** Agent and LLM tooling routinely parses untrusted JSON, and \`orjson\` sits underneath vLLM and DSPy, so exposure can arrive without a direct dependency. The absence of a patch is the reported state; severity and exploitability are still unquantified in this relay.

**「可关注」** 可关注：check the lockfile for \`orjson\` — direct or transitive through vLLM/DSPy — before it touches untrusted input, since the only options offered are removal or a fork swap.

**Tags**: `#security`, `#dependencies`, `#json`, `#tooling`

---

<a id="item-agent-engineer-4"></a>
### [Hugging Face 多智能体通信实验](https://huggingface.co/blog/training-swarms-part-2) ⭐️ 6.8/10

Hugging Face 12 月 11 日博客系列第二部分给出 HiddenBench 实验：在同样 4,096 生成 token 预算下，比较串行单 agent、4 个独立作答后多数投票，以及带留言板或事实转发的 4 agent 团队。事实转发协议准确率 95.9%，比同预算独立 pass@n 高约 31 个百分点，只花 6.2 次独立尝试的 token；共享上下文加转发为 97.2%，nB 6.0。普通留言板只有 36.9%，nB 8.6，低于 pass@n；三轮辩论加提示为 84.1%，nB 11.1。作为参照，单个 agent 拿到全部事实、同等预算时准确率 94.2%。

rss · Hugging Face Blog · Dec 11, 00:00

**「为什么重要」** 这给多智能体编排一个可复核的基线：通信不是默认收益，协议和任务结构决定它是提升还是拖累。结果来自 HiddenBench 与本地实验，尚不能证明会迁移到其他基准或生产任务。

**「可关注」** 可关注：先按 token 预算对齐 maj@n 和 pass@n，再测通信协议；HiddenBench 中普通留言板为负 margin，事实转发为正，说明消息内容是否被约束比“是否让 agent 说话”更关键。

**Tags**: `#orchestration`, `#eval`, `#multi-agent`, `#training`

---

<a id="item-agent-engineer-5"></a>
### [SearchEvo 七层拆分 harness](https://huggingface.co/papers/2612.15230) ⭐️ 6.0/10

Hugging Face Daily Papers 在 2026-12-11 收录论文《Rethinking Search Agents Beyond Weights: Harness Evolution via Recursive Self-Improvement》，摘要提出用测试时 Harness RSI 提升搜索 agent 的开放网页能力，页面显示 32 个赞。方法 SearchEvo 把系统拆成七层：沙箱、零缓存网关、judge 三个锁定评测层，以及检索工具、证据记忆、循环控制、研究计划四个按因果顺序排列的可演化执行层。作者把开放网页搜索的难点归为验证、归因、编辑三类：静默检索失败与带噪 judge 分数削弱验证，层间耦合缺少因果顺序使失败难归因，长而嘈杂的执行轨迹让编辑效果难预测。该条目目前只有摘要，未给出代码、基准结果、执行轨迹或可复现对比，摘要也在“research plan”处截断；因此只能确认分层设计，不能确认改进幅度。

rss · Hugging Face Daily Papers · Dec 11, 00:00

**「为什么重要」** 把评测层锁死、执行层按因果顺序拆开，为 harness 自改进提供了可讨论的失败归因结构，直接面向搜索 agent 的评测与编排。是否真能提升开放网页任务，尚待结果和代码验证。

**「可关注」** 可关注：作者将评测层锁定与执行层因果排序绑定，试图解决 harness 自改时的验证和归因；条目未给出可复现实验，分层本身是否足够仍未知。

**Tags**: `#harness`, `#eval`, `#memory`, `#orchestration`, `#observability`

---

<a id="item-agent-engineer-6"></a>
### [Search-Engine Bench: 47 tasks for coding agents](https://huggingface.co/papers/2612.16984) ⭐️ 6.0/10

A preprint listed on Hugging Face Daily Papers on 2026-12-11 introduces Search-Engine Bench, described by its authors as the first benchmark for coding agents building and optimizing search engines. It contains 47 tasks across the modern search stack: building and tuning search pipelines, training backbone models, and developing retrieval-augmented generation systems. Each task splits interactive development on public validation data from isolated evaluation on private held-out queries, and the authors evaluate proprietary and open-weight LLMs paired with widely used coding-agent harnesses. The supplied abstract is cut off mid-sentence, so no results, metric definitions, code, or artifact links are available yet.

rss · Hugging Face Daily Papers · Dec 11, 00:00

**「Why It Matters」** The benchmark scores the agent-plus-harness pair, not the model alone, which is the unit most harness builders actually ship. The public-validation versus private-held-out split is the part worth checking once the full paper lands: it is a concrete answer to how to keep an agent from overfitting the data it develops against.

**「What to Watch」** Watch for: whether the paper defines how the private held-out queries stay isolated from the agent&\#x27;s development loop, since that isolation rule is what an in-house eval harness would have to replicate.

**Tags**: `#eval`, `#coding-agent`, `#harness`, `#benchmark`, `#orchestration`

---

<a id="item-agent-engineer-7"></a>
### [datasette-graphql 3.2a0 alpha adds Datasette Agent tools](https://github.com/simonw/datasette-graphql/releases/tag/3.2a0) ⭐️ 5.8/10

simonw published datasette-graphql 3.2a0, an alpha release, on 2026-12-11. The release notes contain one item: an optional integration with Datasette Agent \(issue \#110\). When datasette-graphql is installed alongside Datasette Agent, the agent gains tools that help it compose and test GraphQL queries. The notes give no benchmarks, no tool schemas, and no detail on how the tools are exposed or scoped, and the release is labelled alpha.

github · simonw · Dec 11, 21:16

**「为什么重要」** The change pushes GraphQL query authoring into the agent&\#x27;s tool loop for Datasette users who install both packages. That is a plugin-level design choice rather than a platform change, and the alpha tag means the tool surface can still move.

**「可关注」** Worth tracking: a data plugin shipping its own agent tools, with the release notes leaving open how those tools are described to the model and what they can reach.

**Tags**: `#agent-tools`, `#graphql`, `#datasette`, `#integrations`, `#release`

---

<a id="item-agent-engineer-8"></a>
### [Hugging Face 发布 hf-s3ream](https://huggingface.co/blog/hf-s3ream) ⭐️ 5.8/10

12 月 11 日，Hugging Face 发布开源工具 hf-s3ream，把 S3 前缀复制进 Hugging Face Storage Bucket，复制不经过本地机器。它作为 hf CLI 2.4 及以上版本的扩展安装，作业跑在 HF Jobs 上并按分钟计费，账户需有正数信用余额；CLI 与网页 Space 都会先给出预估时间与成本，再并行启动 copier，写入走 Xet，只上传目标端尚缺的 chunk。官方称最大测试复制逾 1,000 TiB、1,170 万文件，不到 6 小时，Jobs 成本低于每 TiB 1 美元；另有 NOAA 样例为 30.2 TiB、756,592 文件、17 分钟。限制是源清单只在开始时列一次，之后新增文件不会复制，需用 --skip-existing 重跑；实际速度还受共享存储负载影响。

rss · Hugging Face Blog · Dec 11, 00:00

**「为什么重要」** 对需要把数十 TB 以上数据集从 S3 搬进 HF Bucket 的团队，hf-s3ream 去掉了中间机器这个瓶颈：并行 copier 跑在 HF Jobs 上，Xet 负责按 chunk 增量写入。作者明确说 hf sync 或 rclone 已够用时不必换，说明它针对的是中间机器成为问题的场景。

**「可关注」** 可关注：hf-s3ream 把长时复制做成可脱离终端的作业，CLI 提供 attach、status、stop、--json 和 --max-cost；但源清单只在启动时列一次，之后新增文件不复制，要重跑 --skip-existing。

**Tags**: `#tooling`, `#data-pipeline`, `#open-source`, `#hf-jobs`

---

<a id="item-agent-engineer-9"></a>
### [sqlite-utils 4.3 adds CLI schema migrations](https://simonwillison.net/2026/Dec/10/sqlite-utils-migrations/) ⭐️ 5.5/10

Simon Willison&\#x27;s Advent Day 10 post covers sqlite-utils 4.3, released 2026-12-10, which adds CLI commands for creating and applying recorded schema migrations. Database migrations first landed in sqlite-utils 4 in July; the new commands let you create and modify tables from the command line and record those changes in a \`migrations.py\` file, which can then be applied to other copies of the same database. The post points to the v4.3 changelog entry, the migrations documentation section on recording, and a walkthrough video. No performance numbers or agent-specific evaluation are given.

rss · Simon Willison · Dec 10, 23:29

**「Why it matters」** Agents that keep state or memory in SQLite accumulate schema changes across machines and database copies, and a recorded migration file is the mechanism that makes those changes repeatable. The post establishes the capability itself; whether it holds up on real agent state stores is not tested here.

**「Watch」** Watch: the migration record is a plain \`migrations.py\` file in the project, so schema drift on a state database becomes something you can diff and review like any other code.

**Tags**: `#memory`, `#sqlite`, `#schema-migrations`, `#coding-agent`, `#tooling`

---

<a id="item-agent-engineer-10"></a>
### [PyRUA-Coder 1.0: code actions for robot agents](https://huggingface.co/papers/2612.17172) ⭐️ 5.5/10

PyRUA-Coder 1.0 appeared on Hugging Face Daily Papers \(49 upvotes\), proposing code-based action representations plus Residual Contextual Reasoning \(RCR\) for real-time open-world robot-use agents. The abstract argues that explicit chain-of-thought is largely an artifact of text-based action encoding, and that executable code already carries spatial relations, temporal dependencies, and compositional logic. RCR replaces standalone reasoning with line-level semantic annotations, and the design unifies direct end-effector control with high-level function calls. The excerpt stops there: no benchmark numbers, no baseline comparison, no implementation or code artifact, so the performance claim stays unverified.

rss · Hugging Face Daily Papers · Dec 11, 00:00

**「Why it matters」** The paper states a concrete design claim that reasoning budget should track action representation, which is checkable rather than rhetorical. It targets embodied robot-use agents, not coding agents or harnesses, so any carryover to agent-loop design is analogy, not evidence.

**「What to watch」** Worth watching: whether line-level annotations alone hold up once the authors publish latency and task-success numbers against a chain-of-thought baseline.

**Tags**: `#robot-use-agents`, `#code-as-policy`, `#agent-architecture`, `#reasoning`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Mozilla finds 146 Firefox bugs with GPT-6 Cyber](https://openai.com/business/customer-stories/mozilla-firefox-security) ⭐️ 8.3/10

OpenAI published a customer story saying Mozilla used GPT-6 Cyber to find 146 Firefox bugs in about three weeks of testing. Mozilla&\#x27;s browser engineers assess the findings and review fixes before they reach users. The figures come from the vendor account; no independent verification or severity breakdown was provided.

rss · OpenAI Blog · Dec 11, 00:00

**「Why it matters」** It is a concrete example of AI bug-finding on a large production browser codebase, with a human review gate rather than autonomous patching.

**「What to watch」** What to watch: the review step. Mozilla says engineers assess findings and review fixes before users see them, so the reported 146 bugs reflect a model-plus-human triage workflow, not unattended fixes.

**Tags**: `#model`, `#lab`, `#industry`, `#product`

---

<a id="item-ai-daily-2"></a>
### [OpenAI teases GPT-6.3 Astra in one line](https://openai.com/index/introducing-gpt-6-3-astra) ⭐️ 6.8/10

OpenAI&\#x27;s blog posted an item titled &quot;Introducing GPT-6.3 Astra,&quot; describing it as &quot;our new flagship model for your hardest work.&quot; The supplied content is that single sentence. It carries no capabilities, benchmarks, context window, availability date, pricing, or comparison to earlier models, and the version string itself is corroborated by nothing else in the item. Treat this as an announcement stub until the full release text appears.

rss · OpenAI Blog · Dec 11, 19:00

**Tags**: `#model`, `#lab`, `#product`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [ola.cv 首年 0 元注册 .cv 域名](https://www.appinn.com/eggs-1year-cv-domain/) ⭐️ 5.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/eggs-1year-cv-domain/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br /&gt;&lt;br /&gt;注册商 ola.cv 放出首年立减 $10 的优惠码 \`HAXIN26\`。标准 .cv 域名原价 $10/年，域名长度 ≥ 7 位时用码后为 $0.00，续费回到 $10/年；6 位及以下属溢价域名，价格从几十到上千美元，用码也不免费。注册只需一个邮箱，不绑卡、不实名，支持改 NS 托管到 Cloudflare。原文作者称已在电脑上实测注册成功，其间页面卡顿，推测是同时注册的人太多。材料未给出活动截止日期。

rss · 小众软件 · Dec 11, 02:42

**「为什么重要」** 按原文说法，这个域名足够解锁 Cloudflare 的准入门槛，可用来挂 Workers、Pages、个人简历站或临时反代，第一年成本为零。

**「可关注」** 可关注：先确认域名长度 ≥ 7 位再下单，否则会被算成溢价域名；免费只覆盖首年，一年后续费 $10/年。

**Tags**: `#promo`, `#coupon`, `#limited-free`

---
{% endraw %}
