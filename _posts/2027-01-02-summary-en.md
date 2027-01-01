---
layout: default
title: "Horizon Summary: 2027-01-02 (EN)"
date: 2027-01-02
lang: en
---

{% raw %}
> From 136 items, 7 important content pieces were selected

---

**Agent Harness Architecture**
1. [FastMCP TS 1.22.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [opencode-native v0.1.0-preview.12 ships](#item-harness-arch-2) ⭐️ 7.3/10
3. [MCP servers v2.11.0 ships security fixes and filesystem 3.0.0](#item-harness-arch-3) ⭐️ 5.8/10

**AI Agent Engineer**
1. [unkernel：Linux 内核编译为 WASM](#item-agent-engineer-1) ⭐️ 6.0/10
2. [webProgramBench：黑盒交互重建实时应用基准](#item-agent-engineer-2) ⭐️ 6.0/10
3. [MetaEnv proposes adapting worlds to agents](#item-agent-engineer-3) ⭐️ 5.5/10

**AI Daily**
1. [Ant open-sources LLaDA3.0-Live speech model](#item-ai-daily-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [FastMCP TS 1.22.0 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/%40prefecthq/fastmcp-ts%401.22.0) ⭐️ 7.8/10

FastMCP TypeScript v1.22.0 adds \`ClientGroup\` for aggregating separately configured \`Client\`s: each keeps its own handlers and protocol era, tools are exposed as \`\{server\}\_\{tool\}\`, and calls route to the client that listed the tool; duplicate final tool names are an error. \`listTools\(\)\`, \`listResources\(\)\`, \`listResourceTemplates\(\)\`, \`listPrompts\(\)\`, and \`readResource\(\)\` accept \`cacheMode: &\#x27;refresh&\#x27;\` to ask the server even when cached results are fresh. On Windows, \`fastmcp run\`, \`inspect\`, \`list\`, and \`call\` load TypeScript servers without a local \`tsx\`. The release also adds experimental MCP tasks/events and changes OpenAPI resource decoding.

github · github-actions\[bot\] · Jan 1, 02:56

**「设计要点」** \`ClientGroup\` composes client-owned handlers and protocol-era state, then applies a server-name namespace at the tool layer; \`resolveTool\(\)\` maps a namespaced tool back to its owning client, and skill methods span servers. On the server side, \`addExtension\(\)\` serves MCP protocol extensions, while \`EventsExtension\` lets clients subscribe to published events; both are experimental. Experimental tasks use \`TASKS\_EXTENSION\_ID\` for client opt-in, \`task: true\` for background tool execution, and \`ctx.signal\` for client cancellation.

**「改了什么」** Adds multi-client aggregation, cache refresh controls, Windows TypeScript execution without \`tsx\`, and experimental tasks/events. The OpenAPI resource change is breaking for clients: YAML, \`+xml\` types, JavaScript, and NDJSON bodies now arrive as charset-decoded \`.text\` instead of base64-encoded \`.blob\`; SVG and undecodable bodies remain in \`.blob\`.

**Tags**: `#mcp`, `#tools`, `#runtime`, `#caching`

---

<a id="item-harness-arch-2"></a>
### [opencode-native v0.1.0-preview.12 ships](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.12) ⭐️ 7.3/10

opencode-native, a Rust-written terminal client for OpenCode, published preview.12; it mirrors the existing opencode TUI and reuses the same server, bundled here as opencode 2.7.0. The release is incremental: auth login no longer waits on usage-limit reload or hangs on the post-login account label lookup, model selection appears when OpenCode Go has no eligible model, and the TUI renders generate\_text, generate\_image, generate\_video and classify tool calls natively. Still a preview: only Linux x64 has been run interactively; macOS, Windows and Linux arm64/musl builds are signed and CI-verified but not interactively tested on every platform.

github · github-actions\[bot\] · Jan 1, 19:21

**「Design notes」** The Rust client and the TypeScript opencode share sessions, settings and one background server, so first start must match opencode v2.7.0 or newer; a version mismatch makes each side restart the server with its own version, and a session may repeat its last step, running a command twice. The new device subcommand and four-word pairing codes need a newer dev server exposing /api/experimental/device; URL/QR pairing still works against the bundled opencode 2.7.0.

**「What changed」** The experimental machine subcommand is replaced by device, matching the TypeScript list columns, remove warnings and interactive confirmation, and update filtering including linked desktop workers; pair and the TUI Pair dialog accept four-word codes. Also: CLI commands survive SIGUSR2, OTLP headers are decoded and trailing endpoint slashes stripped, standard OTEL\_SDK\_DISABLED, OTEL\_LOGS\_EXPORTER and OTEL\_EXPORTER\_OTLP\_\* variables are honored \(uncompressed http/json logs only\), ACP permission unified-diff work is bounded on large edits, and generated types sync for full\_codemode default-on, disabling inherited MCP servers with \{ disabled: true \}, browser tunnel moving to core, and dual-key device capabilities.

**Tags**: `#runtime`, `#tools`, `#release`

---

<a id="item-harness-arch-3"></a>
### [MCP servers v2.11.0 ships security fixes and filesystem 3.0.0](https://github.com/modelcontextprotocol/servers/releases/tag/v2.11.0) ⭐️ 5.8/10

The modelcontextprotocol/servers monorepo published v2.11.0, a maintenance release that updates four packages: \`@modelcontextprotocol/server-filesystem\` 3.0.0, \`@modelcontextprotocol/server-memory\` 2.2.5, \`mcp-server-fetch\` 2027.1.1 and \`mcp-server-git\` 2027.1.1. Two security fixes target the Git and fetch servers: GHSA-767g-jfjh-q6cm completes the credential-redaction work from v2.10.0 by checking every address a Git remote can resolve to, and GHSA-787h-3pcj-2q7j closes a \`robots.txt\` bypass on Windows where alternate path spellings \(trailing dots or spaces, NTFS stream suffixes, short names\) let disallowed pages through. \`server-filesystem\` 3.0.0 is a breaking major: tools now reject undeclared arguments, and the server refuses to start on an unknown CLI option.

github · cliffhall · Jan 1, 21:21

**「What changed」** Relative to v2.10.0, \`server-filesystem\` 3.0.0 rejects any argument a tool does not declare \(\#6045\), so a mistyped \`dry\_run\` no longer silently edits a file, and it exits instead of warning on unrecognized flags such as \`--readonly\` \(\#6068\). It also bounds \`read\_media\_file\` and file resources \(\#6036\), computes a one-line diff per edit call \(\#6055\), and requires minimatch 11.0.25 or later \(\#6077\). \`mcp-server-fetch\` refuses non-http\(s\) URLs up front \(\#6054\) and now matches \`robots.txt\` rules case-insensitively, which can refuse pages the rules technically allow; the check applies only to model-initiated fetches. \`mcp-server-git\` limits \`git\_diff\` to paths \(\#6062\), stops \`git\_create\_branch\` from accepting an existing \`refs/heads/&lt;name&gt;\` \(\#6056\), and fixes \`git\_show\` on merge commits \(\#6059\) and submodule paths \(\#6064\). \`server-memory\` 2.2.5 fixes \`search\_nodes\` matching sigma regardless of form \(\#6053\).

**Tags**: `#mcp`, `#tools`, `#memory`, `#security`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [unkernel：Linux 内核编译为 WASM](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 6.0/10

Simon Willison 发帖推荐 unkernel，这是 Nitro、H3、UnJS 作者 Pooya Parsa 的新项目，自称「a real Linux kernel, compiled to WebAssembly」。它与 Willison 之前用过的 v86 差别在于：v86 模拟整台计算机，unkernel 让系统调用直接交给以原生 WASM 运行的内核处理，作者称这条路径更小、更快。项目在 11 月上线，按 Willison 的说法「已经引来一波活动」；他说浏览器里跑得很好，并看好它作为服务端代码沙箱的潜力，但这些都只是他的个人观感，帖子里没有基准测试或架构细节。目前可以直接试：\`unkernel-rs\` 提供 Rust 与 Python 包，用 Wasmtime 运行 Linux 7.x 微型虚拟机，作者贴出的 \`uv\` 一行命令返回 \`Linux unkernel 7.3.4+ \#603f80190af8 SMP Mon Nov 30 11:42:45 UTC 2026 aarch64 Linux\`。Willison 是在研究 Steve Faulkner 的 computerplease 时发现它的，那个项目用 unkernel 在 Cloudflare Durable Objects 里跑极便宜的全功能 Linux 机器。

rss · Simon Willison · Dec 31, 23:47

**「为什么重要」** 对做 coding agent 与 harness 的人来说，沙箱的隔离成本和启动开销一直是硬约束：如果系统调用由 WASM 里的内核直接处理，而不是靠整机模拟，沙箱的体量和延迟理论上能压得更低。但这仍是潜力，不是结论：目前既没有性能数据，也没有隔离性保证的说明。

**「可关注」** 可关注：\`uv run --with unkernel-rs\` 那行命令无需配置就能启动一个 Linux 7.x 微型虚拟机；Durable Objects 里跑 Linux 已有实际项目在用。要把它当服务端沙箱用，还得等仓库补上性能与隔离模型。

**Tags**: `#sandbox`, `#wasm`, `#coding-agent`, `#tooling`

---

<a id="item-agent-engineer-2"></a>
### [webProgramBench：黑盒交互重建实时应用基准](https://huggingface.co/papers/2612.44359) ⭐️ 6.0/10

Hugging Face Daily Papers 收录了一篇题为《webProgramBench: Can Coding Agents Reconstruct Live Applications from Scratch via Black-Box Interaction?》的论文，提出一个基于执行（execution-based）的基准，用来测试 coding agent 能否只靠黑盒交互，从零重建真实运行中的应用程序。论文认为，现有软件开发基准只看需求驱动的生成和基于截图的界面复刻，判分依赖视觉相似度、部分功能检查和模型打分，因此留下了捷径解可通过评分的空间；webProgramBench 则要求 agent 主动探索。所给摘要在此处截断。材料中没有给出实验结果、代码仓库、数据集或复现细节，也没有公布代理实际表现。截至 2027-01-01 的收录页面显示 21 个 upvotes（点赞），未提供社区评论。

rss · Hugging Face Daily Papers · Jan 1, 00:00

**「为什么重要」** app 生成评测长期受限于视觉比对和抽样功能检查，识别捷径的能力弱。这个基准把判分放到真实执行上，改的都是评测口径，而不是 agent 能力本身。是否好用，取决于未公布的结果和复现材料，目前无法确认。

**「可关注」** 可关注：用执行结果代替截图相似度来判分，先要保证重建目标本身可观测、可自动校验；摘要里没交代 agent 通过什么界面与目标应用交互，也没交代如何判定“重建成功”。在结果、仓库和数据集公开之前，这个基准只能作为评审设计参考，不能作为对 coding agent 能力的测量基线。

**Tags**: `#eval`, `#coding-agent`, `#benchmark`

---

<a id="item-agent-engineer-3"></a>
### [MetaEnv proposes adapting worlds to agents](https://huggingface.co/papers/2612.39189) ⭐️ 5.5/10

A Hugging Face Daily Papers entry titled &quot;MetaEnv: Learning to Build an Agent-Native World&quot; proposes Agentic World Optimization, a paradigm that adapts human-oriented environments to AI agents instead of the reverse. The paper introduces MetaEnv, an experience-guided framework that uses shared human-centered conventions to transfer adaptation experience across environments; it draws on adaptation experience at two complementary levels, with the second level truncated in the available abstract. The entry has 21 upvotes and, at present, no linked code, experimental setup, or benchmark numbers, and no community comments were provided.

rss · Hugging Face Daily Papers · Jan 1, 00:00

**「Why it matters」** The framing moves the unit of work from agent to harness environment, which is where most agent research assumes the burden lies. What has happened so far is a paradigm proposal plus a framework sketch; whether experience transfer across environments actually holds is untested in the available material.

**「Takeaway」** Worth noting: the paper&\#x27;s claim is broad, which means only tools and benchmarks will test it. The gap between &quot;environments can be adapted&quot; and &quot;experience transfers across environments&quot; is exactly what a harness engineer would want data on. None is available yet.

**Tags**: `#harness`, `#memory`, `#agent-environments`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [Ant open-sources LLaDA3.0-Live speech model](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247975313&amp;idx=1&amp;sn=dfdfc81ef09c1760e8567c1fbbaec036) ⭐️ 5.0/10

QbitAI reports that Ant has open-sourced LLaDA3.0-Live, a full-duplex speech model with 7.9B total and 1.3B active parameters, built on a combined diffusion and autoregressive backbone. The post cites 94.3 average on Artificial Analysis&\#x27;s AAIndex full-duplex dialogue benchmark, 53.0% on Full-Duplex-Bench v3 task delegation, and average latencies of 0.73s to take a turn, 0.60s to stop when interrupted, and 0.99s to restart after a user cuts in. It also lists Chinese and English plus 9 dialects, 8 emotions, and 11 non-verbal expressions, with a prototype wiring the model to Ant&\#x27;s desktop agent Agent-Venus for voice-driven computer control. The article carries no link to an official repository, blog post, or technical report, and the benchmark figures are not independently verified.

rss · 量子位 · Jan 1, 05:01

**「为什么重要」** If the numbers hold, it is the only open model the post lists with all four AAIndex sub-scores at 90 or above, averaging 94.3 against 93.9 for the closed GPT-Realtime and 97.3 for GPT-Live. Whether that holds depends on an official technical report or repository that has not yet been linked.

**「可关注」** 可关注: the diffusion plus autoregressive dual-track design at 7.9B total / 1.3B active, and the prototype that routes the speech model&\#x27;s output to the Agent-Venus desktop agent so mid-task corrections do not require restating the whole request.

**Tags**: `#model`, `#open-source`, `#industry`

---
{% endraw %}
