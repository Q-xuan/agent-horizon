---
layout: default
title: "Horizon Summary: 2026-12-26 (EN)"
date: 2026-12-26
lang: en
---

{% raw %}
> From 172 items, 7 important content pieces were selected

---

**Agent Harness Architecture**
1. [vLLM v0.36.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [MCP Servers v2.10.0 修复 Git 凭据泄露](#item-harness-arch-2) ⭐️ 6.3/10

**AI Agent Engineer**
1. [RSIBench: can agents rewrite their own harness?](#item-agent-engineer-1) ⭐️ 7.0/10
2. [Omni-Agent: 字节层 harness 读取任意模态](#item-agent-engineer-2) ⭐️ 7.0/10
3. [2 KB shared cross-layer int4 KV cache](#item-agent-engineer-3) ⭐️ 6.5/10
4. [3DGameAgentBench：需求历史决定测什么](#item-agent-engineer-4) ⭐️ 6.0/10

**AI Deals**
1. [松一拍 App 送 30 个 Pro 永久兑换码](#item-ai-deals-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [vLLM v0.36.0 发布](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) ⭐️ 7.8/10

vLLM 发布 v0.36.0，包含 1,055 次提交、来自 427 名贡献者（107 名新贡献者）。运行时新增 Hopper SM90 上基于 FlashAttention 4 的原生 FP8-KV attention、全注意力层用 NVFP4 KV cache 搭配滑动窗口层用 FP8，以及新的 \`--attention-backend CAKE\` 选项（FlashInfer Cake FMHA）。同时附带大量模型适配、投机解码改动、Rust 前端新增 Anthropic \`/v1/messages\` 与 \`/v1/messages/render\` 接口，以及 CUDA 13.2、ROCm 10.1、CPU、XPU 的 wheel 与 Docker 镜像。

github · khluu · Dec 25, 10:21

**「设计要点」** KV cache 精度按层类型拆分配置：全注意力层用 NVFP4，滑动窗口层用 FP8，attention backend 通过 CLI 参数切换。Rust 前端承担 Anthropic \`/v1/messages\`、\`/v1/responses/render\`、分离式 P/D 转发和 gRPC KV cache 事件流。

**「改了什么」** 新增 Hopper SM90 原生 FP8-KV attention、NVFP4 KV cache 与 FP8 滑动窗口层组合、\`--attention-backend CAKE\`，以及 Intel XPU 的 \`XPU\_ATTN\` backend 和 Extensible KV Cache。Rust 前端增加 Anthropic \`/v1/messages\`、\`/v1/responses/render\`、beam search 和 gRPC KV cache 事件流。

**Tags**: `#runtime`, `#prefix-cache`, `#kv-cache`

---

<a id="item-harness-arch-2"></a>
### [MCP Servers v2.10.0 修复 Git 凭据泄露](https://github.com/modelcontextprotocol/servers/releases/tag/v2.10.0) ⭐️ 6.3/10

modelcontextprotocol/servers released v2.10.0, publishing \`@modelcontextprotocol/server-everything\` 2.5.1, \`@modelcontextprotocol/server-filesystem\` 2.6.0, and CalVer \`2026.12.25\` builds of \`mcp-server-fetch\`, \`mcp-server-git\`, and \`mcp-server-time\`; \`server-memory\` and \`server-sequential-thinking\` are unchanged. The release fixes a credential leak in \`mcp-server-git\`: errors from any tool or prompt could pass through Git&\#x27;s message and expose a token in a remote URL, while \`git\_remote\` already redacted its own output. \`mcp-server-git\` versions through \`2026.12.18\` are affected; upgrade to \`2026.12.25\`. \`mcp-server-git\` and \`mcp-server-time\` now require Python 3.11 or later because MCP Python SDK 2.4 supports no older version, and pip on Python 3.10 keeps installing the previous, unfixed releases.

github · cliffhall · Dec 25, 23:44

**「设计要点」** \`mcp-server-git\` now applies the same redaction used for \`git\_remote\` output to every tool-error message. After a URL with a query or fragment, it withholds the rest of the message, so some errors no longer show Git&\#x27;s original reason. \`server-everything\` binds a 2025-era HTTP session to the principal that initialized it.

**「改了什么」** \`server-filesystem\` 2.6.0 caps whole-file text reads at 4 MiB, adds \`--compact-tree\` for compact \`directory\_tree\` JSON, refuses a \`move\_file\` source that is itself a symlink, refuses an empty \`oldText\` in \`edit\_file\`, fixes indentation multiplication when an edit mixes tabs and spaces, and works under Node&\#x27;s permission model. \`mcp-server-git\` also refuses branch names Git rejects, ends an in-progress merge, cherry-pick, or revert in \`git\_reset\`, and stops \`git\_checkout\` from taking the name as a path. The release upgrades MCP TypeScript SDK 2.6.0, TypeScript 7, MCP Python SDK 2.4.1, and the Node.js adapter 2.1.3.

**Tags**: `#mcp`, `#tools`, `#security`, `#release`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [RSIBench: can agents rewrite their own harness?](https://huggingface.co/papers/2612.41450) ⭐️ 7.0/10

RSIBench, posted to Hugging Face Daily Papers \(2612.41450\), tests whether an agent can improve its own harness while model weights stay frozen. Each round, the agent uses task trajectories to revise its open-source Pi harness, and a revision replaces the current harness only if it raises performance on training tasks. The supplied abstract cuts off mid-sentence, so there are no reported numbers, code link, or results on whether gains transfer to unseen tasks; the 101 upvotes reflect attention, not evidence.

rss · Hugging Face Daily Papers · Dec 26, 03:12

**「为什么重要」** Harness edits are the near-term lever the paper targets: an agent revising how the model sees context, tools, and feedback without retraining. The unseen-task generalization question is the one harness engineers would need answered, but this listing carries no outcome yet.

**「可关注」** 可关注：这份设计把 harness 修改做成由 eval 把关的循环——只有跑赢当前 harness 的改法才被保留——并额外检查这些改动能否迁移到未见任务；缺结果时，这套判定规则本身仍可借用。

**Tags**: `#harness`, `#eval`, `#orchestration`, `#coding-agent`

---

<a id="item-agent-engineer-2"></a>
### [Omni-Agent: 字节层 harness 读取任意模态](https://huggingface.co/papers/2612.35524) ⭐️ 7.0/10

Hugging Face Daily Papers 收录 Omni-Agent，一个开源的 agent harness，目标是不做训练就让任意 LLM 感知并推理非文本模态。它的出发点是：模态是开集，承载模态的数据形式是闭集。Sense 层为 11 种数据形式挂上感知算子，先在字节层校验文件如何被解码，再由粗到细读取内容；Mind 层负责逐步推理。论文同时给出一个对比基线：原生全模态模型只覆盖作者整理的 126 种模态中的 15 种，而 coding agent 几乎能打开任何文件，却经常读错内容。该条目 31 个 upvote；摘要未给出 benchmark 结果、对比实验或代码仓库链接，可复现性与实际收益尚未验证。

rss · Hugging Face Daily Papers · Dec 26, 03:12

**「为什么重要」** 读错非文本文件是 coding agent 已知的短板，本文把它归因到解码环节，而不是模型能力，并给出可复用的 harness 结构。收益有多大，目前还只有架构描述，没有公开数字。

**「可关注」** 可关注：把「模态开放、数据形式封闭」当作文件读取工具的契约——在解码前用字节级校验确认格式，再逐层细读，是一条可以单独测试的工程约束。

**Tags**: `#harness`, `#coding-agent`, `#multimodal`, `#toolchain`, `#architecture`

---

<a id="item-agent-engineer-3"></a>
### [2 KB shared cross-layer int4 KV cache](https://huggingface.co/papers/2612.40502) ⭐️ 6.5/10

A preprint listed on Hugging Face Daily Papers \(10 upvotes, no code link\) proposes storing every layer&\#x27;s keys and values for a token in one shared 2 KB int4 code, attended directly by a fused Triton kernel that never unpacks back to bf16. The authors claim 64–72x compression over bf16 and 98.8–99.3% retention on Qwen3-4B and Llama-3.1-8B-Instruct, with each layer reading a depth-local cyclic slice that cuts per-layer memory traffic 2.67x below bf16. Baseline stated: one token&\#x27;s bf16 K/V on Qwen3-4B is 147 KB, so a 24 GB GPU runs out of memory at four concurrent 32k-token sequences, or two on Llama-3.1-8B-Instruct. Model weights stay frozen; the linear encoder and decoder are trained offline in a few hours on one GPU by self-distilled KL healing, and the retention figure is truncated in the available abstract text.

rss · Hugging Face Daily Papers · Dec 26, 03:12

**「为什么重要」** If the numbers hold, it targets the exact regime where KV cache caps long-context agent serving: single-digit concurrency at 32k tokens on a 24 GB card. Nothing is verified yet — no released code, no serving-stack measurement, and the retention metric is cut off in the source text.

**「可关注」** Worth tracking: the memory arithmetic is spelled out for 4B and 8B models, so the compression claim is reproducible, but the fused-kernel path behind the 2.67x traffic reduction is not published and would need integration work in a real serving stack.

**Tags**: `#memory`, `#inference`, `#long-context`, `#eval`

---

<a id="item-agent-engineer-4"></a>
### [3DGameAgentBench：需求历史决定测什么](https://huggingface.co/papers/2612.41291) ⭐️ 6.0/10

Hugging Face Daily Papers 收录新基准 3DGameAgentBench，跟踪 65 款浏览器端 3D 游戏、529 条用户需求。每份已保存的构建里，测试哪些行为、每条测试期望什么，都由完整的请求历史推出，包括用户后来修改或撤回的要求；选定测试会在多份构建间回放，定位失败首次出现的版本，并检查用户要求的改动是否留存。在 25 组 agent 配置中，补上「仍然生效的早期需求」对应的测试后，前两名互换位置。该条目仅有截断的摘要，未给出代码或其他数字，评分场景限于浏览器端 3D 游戏。

rss · Hugging Face Daily Papers · Dec 26, 03:12

**「为什么重要」** 只测最新一条请求，会漏掉被改坏却仍然生效的功能；照搬全部旧测试，又会把用户主动要求的改动判成错误。前两名配置的排名位次翻转，是测试集选择本身能改变 agent 排序的具体证据。

**「可关注」** 可关注：把测试期望从累积的请求历史推出而非最新提示词，并在保存的构建上回放，定位回归首次出现的版本。

**Tags**: `#eval`, `#coding-agent`, `#harness`, `#orchestration`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [松一拍 App 送 30 个 Pro 永久兑换码](https://www.v2ex.com/t/1267623#reply35) ⭐️ 5.0/10

V2EX 用户 gggyyybbb 分享 iOS App「松一拍」（Mellow Minute），开发者称自己用 AI 快速做了一款面向工位场景的 1 分钟轻运动应用，适合久坐、午饭后和下午犯困时使用，动作、节拍、练习记录和提醒都在设备上运行，已上架 App Store。帖内贴出 30 个 Pro 永久会员 Apple 兑换码，来自 App Store Connect 同一批次，每个只能用一次，先到先得、发完即止，发帖者想找真实用户试用后给反馈。帖中没有写兑换码金额或有效期，也没有给截止日期。

rss · V2EX Hot · Dec 25, 08:21

**「为什么重要」** Pro 永久会员码直接公开发在帖内，先到先得，发帖时该帖已有 35 条回复，码是否还在只能自己兑换时确认。

**「可关注」** 可关注：面向久坐人群的 1 分钟轻运动，动作、节拍、记录、提醒都在本地设备上运行；限制是兑换码来自同一批次，每个只能用一次，帖子未标注有效期限。

**Tags**: `#promo`, `#limited-free`, `#coupon`

---
{% endraw %}
