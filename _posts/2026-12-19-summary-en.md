---
layout: default
title: "Horizon Summary: 2026-12-19 (EN)"
date: 2026-12-19
lang: en
---

{% raw %}
> From 234 items, 16 important content pieces were selected

---

**Agent Harness Architecture**
1. [MCP Python SDK v2.4.0](#item-harness-arch-1) ⭐️ 8.8/10
2. [Agents Python SDK v0.28.0](#item-harness-arch-2) ⭐️ 7.8/10
3. [google/adk-python v1.40.0 security hardening](#item-harness-arch-3) ⭐️ 7.8/10
4. [OpenAI details Intelligent UI for ChatGPT](#item-harness-arch-4) ⭐️ 7.8/10
5. [openai/plugins: Codex plugin surface taxonomy](#item-harness-arch-5) ⭐️ 6.0/10

**AI Agent Engineer**
1. [Google introduces Gemini Helium](#item-agent-engineer-1) ⭐️ 7.0/10
2. [llm-openai-via-codex 0.1a1 修复 Codex 拒绝 schema](#item-agent-engineer-2) ⭐️ 6.3/10
3. [OpenAI 发布 GPT-Live-1.2，主打全双工视频](#item-agent-engineer-3) ⭐️ 6.0/10
4. [Anthropic releases Rattle, an early research language](#item-agent-engineer-4) ⭐️ 6.0/10
5. [Anthropic Rattle 解析器三个 bug 被点名](#item-agent-engineer-5) ⭐️ 5.5/10
6. [Databricks open-sources Unity Ontology](#item-agent-engineer-6) ⭐️ 5.5/10
7. [Atlassian CEO on dark factories](#item-agent-engineer-7) ⭐️ 5.5/10

**AI Daily**
1. [GPT-Live-1.2 加入全双工视频](#item-ai-daily-1) ⭐️ 9.3/10
2. [OpenAI measures human oversight of Codex-led research](#item-ai-daily-2) ⭐️ 7.3/10
3. [How OpenAI Built ChatGPT&\#x27;s Intelligent UI](#item-ai-daily-3) ⭐️ 6.8/10
4. [Claude 生物猜想悬赏 1 亿美元](#item-ai-daily-4) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [MCP Python SDK v2.4.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0) ⭐️ 8.8/10

MCP Python SDK v2.4.0 adds a built-in OAuth client, server-published Agent Skills, an expanded extensions API, and both client-side and typed server-side middleware. The OAuth package ships \`BrowserAuth\`, \`OAuthApp\`, \`ClientCredentialsAuth\`, and \`BearerAuth\`, plus token stores; \`mcp.client.auth\` providers are now deprecated. The Skills extension \(SEP-2640\) is in beta, extension API additions \(SEP-3371\) are provisional, and both may change in a 2.x minor release. The release adds Python 3.15 support, \*\*drops Python 3.10\*\*, and includes a documented breaking-change upgrade guide.

github · maxisbey · Dec 18, 23:33

**「Design notes」** The extensions API defines a request once with \`Method\` \(method name, params type, result type\) and binds it on both server and client; extensions can also add middleware, hook server start/stop, and declare dependencies and required capabilities. Server middleware subclasses \`MethodMiddleware\` with typed per-request hooks such as \`on\_call\_tool\`; client middleware can inspect or modify outgoing messages. \`OAuthApp\` centralizes tokens for many users and servers, raises \`AuthorizationRequiredError\` when sign-in is needed, and lets any process sharing the store handle callbacks. The Skills client verifies each file against the size and SHA-256 digest published by the server.

**「What changed」** In 2.3, signing a user in to an MCP server required writing token storage, redirect, and callback handlers yourself; v2.4.0 adds \`mcp.client.oauth\` with built-in token storage, refresh, and browser authorization, while deprecating \`OAuthClientProvider\` and other \`mcp.client.auth\` providers. New client middleware and typed server middleware allow requests to be inspected, changed, or rejected on both sides. The extensions API now supports shared request definitions, middleware, lifecycle hooks, and dependencies. Python 3.10 support is removed and Python 3.15 is added; on Windows and macOS, the new OAuth client requires \`truststore\` 0.10.5 or newer.

**Tags**: `#mcp`, `#permissions`, `#runtime`, `#tools`

---

<a id="item-harness-arch-2"></a>
### [Agents Python SDK v0.28.0](https://github.com/openai/openai-agents-python/releases/tag/v0.28.0) ⭐️ 7.8/10

openai/openai-agents-python released v0.28.0 on 2026-12-18. The feature set adds an optional typed A2A client for Python agents, identifies whether a model or a guardrail caused a failure in streamed runs, lets integrations inspect and remove trace processors, and adds optional speech-synthesis limits to VoicePipeline. On the MCP side, expired Streamable HTTP sessions can now renew on an opt-in basis, and local MCP tool calls can be approved per agent. The changelog lists PR links only, with no implementation details and no breaking-change notes.

github · openai-sdks\[bot\] · Dec 18, 17:02

**「Design Notes」** Approval is scoped per agent for local MCP tool calls, and resuming a run re-validates shell and patch tool approvals, so consent can&\#x27;t carry over from a prior state. MCP session handling treats expiry as an opt-in renewal rather than a silent default.

**「What Changed」** Six new features relative to v0.27.0: typed A2A client \(\#6725\), streamed-run failure attribution across model and guardrail paths \(\#6727\), trace-processor inspection and removal \(\#6688\), optional VoicePipeline synthesis limits \(\#6730\), opt-in Streamable HTTP session renewal in MCP \(\#6658\), and per-agent approval for local MCP tool calls \(\#6660\). Fixes tighten the permission path: resuming a run rechecks shell and patch tool approvals \(\#6692\), nested approval lookup no longer re-traverses \(\#6638\), and host credentials stay out of explicit Codex tool environments \(\#6685\). A2A fixes check request size before copying message fields \(\#6784\) and cut memory use when reading nested replies \(\#6783\); sandbox sessions are cleaned up when memory storage is cancelled \(\#6771\), and runner teardown continues cleanup after a cancellation \(\#6775\).

**Tags**: `#a2a`, `#runtime`, `#tools`, `#observability`, `#agents`

---

<a id="item-harness-arch-3"></a>
### [google/adk-python v1.40.0 security hardening](https://github.com/google/adk-python/releases/tag/v1.40.0) ⭐️ 7.8/10

google/adk-python v1.40.0 is a security-hardening release over v1.39.1. It blocks YAML and ruamel deserialization entry points and private built-in tool names in YAML agent configs, tightens CLI and Dockerfile generation, and constrains dependencies including authlib and OpenTelemetry. It also adds SSRF protections to web and API tools, BigQuery SQL injection guards, Spanner database\_id validation, and scoped LiteLLM upload handling, alongside Gemini model fixes and a session ID header.

github · gao-yuhan · Dec 18, 01:52

**「设计要点」** Security work is concentrated at input and execution boundaries: explicit unpickling allowlists, fail-closed proxy endpoint checks, IP pinning and redirect blocking for outbound requests, and exec-form Dockerfile instructions. Dependency ceilings plus SQL and grammar validation limit tool-level escape routes.

**「改了什么」** Adds SSRF protection with host and IP validation, IP pinning, redirect blocking, and private-network opt-in to RestApiTool, OpenAPIToolset, APIHubToolset, ApplicationIntegrationToolset, load\_web\_page, and ComputerUseToolset, plus BigQuery SQL injection guards and Spanner database\_id validation. Blocks YAML deserialization gadgets and private tool names, restricts legacy v0 events.actions unpickling to an allowlist, requires authlib&gt;=1.9.1,&lt;2, and changes LiteLLM upload routing, Gemini model handling, and StaticPool reset behavior.

**Tags**: `#permissions`, `#tools`, `#runtime`

---

<a id="item-harness-arch-4"></a>
### [OpenAI details Intelligent UI for ChatGPT](https://openai.com/index/how-we-built-intelligent-ui) ⭐️ 7.8/10

OpenAI&\#x27;s engineering blog describes Intelligent UI, a new response format that lets ChatGPT answer with a purpose-built interface instead of text. The model composes interfaces from low-level JSX primitive components \(box, text, Heading\) with JavaScript interactivity — React-style state, bindings, and callbacks. Supporting it required a new server-side compiler, a client runtime, and platform-native renderers inside ChatGPT&\#x27;s response stack, which OpenAI calls some of the largest changes to that stack since launch. The excerpt is truncated and gives no implementation constraints, sandboxing model, or failure modes.

rss · OpenAI Engineering · Dec 18, 08:00

**「设计要点」** Two earlier approaches set the baseline. Inline HTML was expressive but token-expensive, reserving it for long-running requests, and on mobile it rendered in a WebView, where multiple open WebViews caused app crashes and the seam with chat stayed visible. Prebuilt answer cards were fast and native but fixed; a small change in the ask \(comparing two cities&\#x27; forecasts\) broke them. Intelligent UI targets all three at once: HTML-grade expressivity, card-grade polish, and everyday chat responsiveness. Component granularity is the explicit design axis — low-level enough for unanticipated interfaces, abstracted enough that the model does not rebuild a UI system each time. Syntax leans on Markdown, JSX, and JavaScript, already present in pretraining, so training effort goes to taste and judgment instead of a new language.

**Tags**: `#runtime`, `#tools`, `#sandbox`

---

<a id="item-harness-arch-5"></a>
### [openai/plugins: Codex plugin surface taxonomy](https://github.com/openai/plugins) ⭐️ 6.0/10

The official \`openai/plugins\` repo, surfaced via a GitHub Trending RSS feed, is a curated collection of Codex plugin examples. Each plugin sits under \`plugins/&lt;name&gt;/\`, and it must contain \`.codex-plugin/plugin.json\` as its manifest. It then declares optional companion surfaces: \`skills/\`, \`.app.json\`, \`.mcp.json\`, plugin-level \`agents/\`, \`commands/\`, \`hooks.json\`, \`assets/\`, and other supporting files. The source is a truncated README excerpt, with no spec detail, version numbers, or changelog.

rss · GitHub Trending Daily · Dec 19, 01:50

**「Design notes」** Plugins use a manifest-first model: required manifest, optional skill, agent, command, and hook surfaces. A default marketplace manifest sits at \`.agents/plugins/marketplace.json\` and points at the standard \`plugins/\` directory. The excerpt cuts off while saying API key login users get a separate marketplace.

**Tags**: `#tools`, `#mcp`, `#subagents`, `#runtime`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Google introduces Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) ⭐️ 7.0/10

Google&\#x27;s official blog posted an introduction to a Gemini model family called Gemini Helium, submitted to Hacker News on 2026-12-18. The supplied item contains no post text: no benchmark numbers, pricing, context limits, or availability date. HN discussion centers mostly on confusion over Gemini model naming, plus one commenter&\#x27;s pointer to a third-party multi-agent Minecraft benchmark that lists a Gemini 4 Helium entry as Google&\#x27;s best model for latency-sensitive work — a single unverified claim with no figures attached.

hackernews · \_hmj · Dec 18, 16:33 · [Discussion](https://news.ycombinator.com/item?id=50953587)

**「Why it matters」** A new Gemini family is the kind of release that forces agent harnesses to re-check model routing and eval baselines. As supplied, nothing confirms capability, price, or availability, so no decision to re-baseline is supported yet.

**「What to watch」** Watch the post itself for latency, price, and context-limit figures before touching any router or eval baseline; the only performance signal in the thread is an outside latency-sensitivity claim.

**「Comments」** Commenters agree the naming is hard to follow \(legitster, charlesabarnes, alexandre\_m\) and say it blocks cross-provider comparison; legitster argues Gemini is competitive on value but suffers from perception inherited from Google&\#x27;s search and assistant products. throw03172019 reports poor Gmail/Docs email drafts on a paid Workspace plan, and vikrum cites the KradleBench Minecraft run without publishing numbers.

**Tags**: `#eval`, `#orchestration`, `#model-release`, `#coding-agent`

---

<a id="item-agent-engineer-2"></a>
### [llm-openai-via-codex 0.1a1 修复 Codex 拒绝 schema](https://github.com/simonw/llm-openai-via-codex/releases/tag/0.1a1) ⭐️ 6.3/10

simonw released \`llm-openai-via-codex\` 0.1a1, an alpha of the plugin that routes \`llm\` requests to OpenAI models through Codex. It fixes two bugs: apps such as Datasette Agent could send Codex an empty prompt, resolved by upgrading for compatibility with \`llm&gt;=0.32\` \(PR \#9\); and Codex rejected schemas generated by \`llm --schema\` and \`llm --schema-multi\` because they omitted \`additionalProperties\` \(commit 41d670b\). It also adds \`-o reasoning\_effort none\` and \`-o reasoning\_effort max\` for models that support those values.

github · simonw · Dec 18, 07:10

**「为什么重要」** Anyone passing \`llm --schema\` or \`--schema-multi\` output into Codex-backed models hit a hard rejection until this fix, so structured output through the plugin now depends on schema generators emitting \`additionalProperties\`. The reasoning\_effort options only apply to models that support them.

**「可关注」** Watch: Codex rejects \`llm\`-generated JSON schemas that omit \`additionalProperties\`, so check its output before wiring structured output into pipelines.

**Tags**: `#coding-agent`, `#harness`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [OpenAI 发布 GPT-Live-1.2，主打全双工视频](https://openai.com/index/introducing-gpt-live-1-2/) ⭐️ 6.0/10

OpenAI 发布了 GPT-Live-1.2，宣称支持全双工视频流；该条目于 2026-12-18 发布到 Hacker News。当前材料只有公告标题和评论，没有 API 接口、延迟、定价、基准测试或破坏性变更的细节，因此无法核验“全双工”具体指什么。评论者质疑这个说法：一人指出，你并不是同时发送视频和接收视频。另有评论者描述了把该模型接入自行搭建的 PS5 MCP 配置，接收完整的 h264 视频流。

hackernews · ilkkao · Dec 18, 16:04 · [Discussion](https://news.ycombinator.com/item?id=50953208)

**「为什么重要」** 构建实时语音和多模态 agent 的团队会想知道：这次发布是否改变了视频输入的处理方式。在拿到 API 接口和延迟数字之前，能确认的只有命名和消费者角度的讨论。

**「可关注」** 可关注：在围绕它设计之前，先确认“全双工视频”是否真的双向；评论里描述的使用场景是模型只接收 h264 视频流，而不是回传视频。

**「评论」** 有评论者认为“全双工视频”这个叫法有误导性，另一人则因为全双工音频暗示机器人也能说话，而误以为这个说法指的是拟人化 avatar 视频。也有人说自己不清楚这个产品面向谁、解决什么问题，还有人报告 OpenAI 近期音频模型在一年半的测试中相比早期版本性能下降——这些说法未经验证。

**Tags**: `#realtime`, `#multimodal`, `#voice-agent`, `#video`

---

<a id="item-agent-engineer-4"></a>
### [Anthropic releases Rattle, an early research language](https://github.com/anthropics/rattle) ⭐️ 6.0/10

Anthropic researchers Ben Driscoll, Rohan Yadav, and sujayakar published Rattle on GitHub \(anthropics/rattle\) as an early research language and compiler with a refinement-verification angle, surfaced on Hacker News on 2026-12-18. In the thread sujayakar said the team is sharing it early as a research artifact to gather feedback on the language. No benchmarks or agent-harness integration are included. One commenter found the refinement theorem&\#x27;s assumptions, such as which fairness notion is assumed, under-documented, with the READMEs instead listing examples of constructs that are not supported.

hackernews · guybedo · Dec 18, 16:15 · [Discussion](https://news.ycombinator.com/item?id=50953345)

**「Why it matters」** It is a public view of Anthropic&\#x27;s programming-language and verification research, and the thread shows the critique it is still open to. Impact on agent toolchains is speculative: there are no benchmarks, harness hooks, or integration evaluation yet.

**「Watch for」** Watch for: whether the refinement theorem&\#x27;s assumptions and supported-construct list get spelled out; one commenter argued verification applicability is hard to judge from unsupported examples alone.

**「Comments」** Creators answered questions in-thread while critic johnbender pressed on missing fairness assumptions and the READMEs&\#x27; reliance on one-off counterexamples. Other commenters announced parallel projects \(Cinch, Naut\) and proposed &\#x27;human understanding&\#x27; as a design pillar for new AI-era languages.

**Tags**: `#coding-agent`, `#programming-language`, `#verification`, `#compiler`, `#research`

---

<a id="item-agent-engineer-5"></a>
### [Anthropic Rattle 解析器三个 bug 被点名](https://modulovalue.com/blog/bugs-in-a-verified-parser/) ⭐️ 5.5/10

博客作者 modulovalue 于 2026-12-18 发文，记录 Anthropic「已验证」Rattle 编译器解析器中的三个 bug，该文在 Hacker News 上引发讨论。评论者 pastel8739 引用 Rattle README 指出，由于表层语言尚无已定义语义，从 Rattle 源码到 MIR 的前端编译被列为 trusted，威胁模型文档中另有专门的「Known bugs in the front end」一节，即解析器本身并未经过验证。

hackernews · Lobsters · Dec 18, 23:17 · [Discussion](https://news.ycombinator.com/item?id=50958822)

**「为什么重要」** 争议的焦点不在三个 bug 本身，而在「verified compiler」一词的边界：已证明的是后端，前端仍靠信任。olaird25 与 tgma 进一步指出，软件的正确性规格往往长达数千行且带有主观性，若规格本身也由代码或提示生成，验证就退化为冗余校验，无法保证意图被正确形式化。

**「可关注」** 可关注：引用「verified」结论时先查清证明覆盖了哪一层，项目自己声明为 trusted 的前端不在证明范围内。

**「评论」** Havoc 把这条线索放进一条轨迹：先是 Python 因训练数据而流行，再转向 Rust，因为「能编译大概率就对」，随后是 Lean 数学证明，再到 Rattle，最后发现只是把问号上移到了规格层面。skissane 的评论在材料中被截断，只提到这些 bug 都涉及某一类情况。

**Tags**: `#coding-agent`, `#eval`, `#formal-verification`, `#compilers`

---

<a id="item-agent-engineer-6"></a>
### [Databricks open-sources Unity Ontology](https://latent.space/p/databricks-unity-ontology/) ⭐️ 5.5/10

Databricks open-sourced Unity Ontology, the context layer previously called Genie Ontology, for enterprise agents. The initial implementation is on a branch in Unity Catalog OSS, alongside an Ontology Manager control plane, a Unity Ontology MCP, and APIs. Databricks plans to support import and export in RDF, OWL, OKF, and Apache Ossie; the newsletter report gives no schema or agent-harness integration details. The release follows last month&\#x27;s Genie update.

rss · Latent Space · Dec 18, 17:59

**「Why it matters」** Databricks CTO Matei Zaharia says context layers are increasingly the bottleneck for enterprise AI and should be open and extendable. Among the closest comparisons — Snowflake, Palantir, Microsoft, and NVIDIA — only NVIDIA has also open-sourced its product, according to the report.

**「What to watch」** Watch the Unity Catalog OSS ontology branch and the Unity Ontology MCP: the initial release is a branch implementation, and the report does not describe its schema or how it plugs into an agent harness. RDF, OWL, OKF, and Apache Ossie import/export are planned, not confirmed as shipped.

**Tags**: `#memory`, `#orchestration`, `#context-layer`

---

<a id="item-agent-engineer-7"></a>
### [Atlassian CEO on dark factories](https://latent.space/p/atlassian/) ⭐️ 5.5/10

Latent Space published an interview with Atlassian CEO Mike Cannon-Brookes on 2026-12-18, in which he argues that fully autonomous &quot;dark factories&quot; are overhyped. The episode description names a concrete product direction: Jira connects specs and team decisions to Claude Code, Codex and Cursor, and Teamwork Graph selects the context for a single Jira issue while Rovo makes it searchable across apps. Listed topics also include Atlassian&\#x27;s DX index data covering 340,000+ engineers across 500+ organizations, and a claim that AI&\#x27;s share of merged code reached 70% in October, alongside the question of how much of it stuck around. The published excerpt is a chapter list with no benchmarks or architecture detail, and the episode is sponsored by Atlassian, which arranged the interview.

rss · Latent Space · Dec 18, 15:00

**「Why it matters」** Per-issue context selection from a ticket tracker would be a different input path for coding agents than repo-local retrieval. The &quot;dark factories&quot; claim is an executive opinion from a sponsored interview, not a measured result.

**「What to watch」** Watch: the 70% AI-merged-code figure comes with an unanswered retention question, and the excerpt gives no detail on how Teamwork Graph ranks or evaluates the context it hands to each agent.

**Tags**: `#coding-agent`, `#orchestration`, `#memory`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [GPT-Live-1.2 加入全双工视频](https://openai.com/index/introducing-gpt-live-1-2) ⭐️ 9.3/10

OpenAI 宣布推出 GPT-Live-1.2，在 ChatGPT 和 OpenAI API 中支持全双工视频。该模型可以在实时收听并回应用户的同时，看到用户分享的内容。官方公告只有一段说明，未给出延迟、规格、定价、开放范围或与上一版的对比数据。

rss · OpenAI Blog · Dec 18, 08:00

**「为什么重要」** 全双工视频让对话模型同时处理视觉输入和语音输出，不再依赖轮流上传或分步骤调用。ChatGPT 与 API 同步覆盖，意味着这套能力能直接进入实时应用，不必由用户另行拼接视频管道。

**「可关注」** 可关注：API 侧的具体限制。公告没有写清视频帧率、并发与延迟上限，因此接入前需要实测。

**Tags**: `#model`, `#lab`, `#product`

---

<a id="item-ai-daily-2"></a>
### [OpenAI measures human oversight of Codex-led research](https://openai.com/index/human-oversight-of-ai-research) ⭐️ 7.3/10

OpenAI published a post on measuring human oversight of AI research. It tracks the decisions Codex makes while designing experiments and how often researchers can identify those decisions. The supplied excerpt is a single sentence: it reports no methodology, sample size, or findings, so the results cannot be verified from what is available here.

rss · OpenAI Blog · Dec 18, 11:30

**「为什么重要」** Oversight of an agent&\#x27;s design choices is a concrete eval question for anyone building a harness: can the person in the loop tell what the agent decided and why. This post poses that question for experiment design, though the answers are not in the excerpt.

**「可关注」** Worth watching: read the original post for methodology, sample, and results. None of those details appear in the supplied text, so no numbers should be cited from it.

**Tags**: `#eval`, `#policy`, `#lab`, `#product`

---

<a id="item-ai-daily-3"></a>
### [How OpenAI Built ChatGPT&\#x27;s Intelligent UI](https://openai.com/index/how-we-built-intelligent-ui) ⭐️ 6.8/10

OpenAI published an engineering post on how Intelligent UI in ChatGPT is built. The post says the system rests on a new response format, a server-side compiler, a client runtime, and platform-native renderers. The supplied excerpt gives no versions, dates, metrics, or before-and-after comparison for any of the four components.

rss · OpenAI Blog · Dec 18, 08:00

**「Why it matters」** The post splits the work along a server-side compiler and a client runtime, then hands rendering to each platform&\#x27;s own layer. For readers tracking how ChatGPT draws interactive UI, that division is the part worth reading; the excerpt alone supplies no performance numbers or rollout details.

**「What to watch」** Worth watching: how the new response format constrains what the server-side compiler can emit and what the client runtime must execute.

**Tags**: `#product`, `#lab`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [Claude 生物猜想悬赏 1 亿美元](https://mp.weixin.qq.com/s?__biz=MzIwNzc2NTk0NQ==&amp;mid=2247624457&amp;idx=1&amp;sn=58388cb52a3ac8acdcb9d789879aa62b) ⭐️ 5.0/10

微信科技媒体转述称，Anthropic 公开了 270 条由 Claude 提出的生物学猜想“Claude Conjectures”，并悬赏最高 1 亿美元，邀请高校和非营利实验室验证。报道还称，团队把约 53 万个基因组与序列片段切成最长 6.4 万碱基的窗口，直接交给 Claude 寻找模式；其中 4 条已获初步实验支持。上述内容缺少 Anthropic 官方一手链接，数字与结论仍待官方材料核实。

rss · 夕小瑶科技说 · Dec 18, 02:44

**「为什么重要」** 若属实，这是把模型输出直接转成可检验科研假设的一次大规模试验：模型提出猜想，外部实验室负责验证，按每十亿输出 token 的高分线索比较发现效率。

**「可关注」** 可关注：报道称数千个 Claude 会在公开数据库中分工、互相挑刺并自行调用或制造工具，验证环节则交由高校和非营利实验室。

**Tags**: `#model`, `#lab`, `#industry`

---
{% endraw %}
