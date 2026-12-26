---
layout: default
title: "Horizon Summary: 2026-12-26 (EN)"
date: 2026-12-26
lang: en
---

{% raw %}
> From 180 items, 8 important content pieces were selected

---

**Agent Harness Architecture**
1. [vLLM v0.36.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [modelcontextprotocol/servers v2.10.0 ships package updates and a git credential fix](#item-harness-arch-2) ⭐️ 6.3/10

**AI Agent Engineer**
1. [RSIBench 测 agent 自改 harness](#item-agent-engineer-1) ⭐️ 7.0/10
2. [2KB Token：跨层共享 KV cache](#item-agent-engineer-2) ⭐️ 7.0/10
3. [3DGameAgentBench 评估需求变化下的编码代理](#item-agent-engineer-3) ⭐️ 6.5/10
4. [ReSink：保留递归状态破坏混合模型注意力汇](#item-agent-engineer-4) ⭐️ 6.0/10

**AI Daily**
1. [PyTorch KL 散度负值 bug 有开源修复](#item-ai-daily-1) ⭐️ 5.5/10
2. [潜界开源 Versal 具身基座模型三档权重](#item-ai-daily-2) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [vLLM v0.36.0 发布](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) ⭐️ 7.8/10

vLLM v0.36.0 包含 427 位贡献者提交的 1,055 个 commit，其中 107 位是首次参与。该版本在 Hopper SM90 上通过 FlashAttention 4 支持原生 FP8-KV attention，为全注意力层加入 NVFP4 KV cache，并为滑动窗口层搭配 FP8；同时新增基于 FlashInfer Cake FMHA 的 \`--attention-backend CAKE\`。投机解码方面加入独立的 Cohere DSpark draft、供 drafter 使用的 hierarchical LM head，以及 draft temperature scaling。wheel 和镜像覆盖 CUDA 13.2（默认，Python 3.14）、ROCm 10.1、CPU 与 XPU。

github · khluu · Dec 25, 10:21

**「设计要点」** KV cache 路径改为按注意力类型分层量化：全注意力层用 NVFP4，滑动窗口层保留 FP8；KV cache 的尺寸预热写入 null block，不再占用实际块。新增 \`--release-weight-page-cache\`，在权重加载后丢弃 OS 页缓存，把主机内存让给 KV cache。

**「改了什么」** Rust frontend 新增 Anthropic \`/v1/messages\` 与 \`/v1/messages/render\`，支持 disaggregated P/D 转发和 \`tool\_addition\`，另有 \`/v1/responses/render\` 与客户端执行的 tool search。gpt-oss Harmony 渲染器与解析器改为原生实现，\`oss-harmony\` 被移除；同时加入 beam search 与 gRPC KV cache 事件流。

**Tags**: `#runtime`, `#prefix-cache`, `#kv-cache`

---

<a id="item-harness-arch-2"></a>
### [modelcontextprotocol/servers v2.10.0 ships package updates and a git credential fix](https://github.com/modelcontextprotocol/servers/releases/tag/v2.10.0) ⭐️ 6.3/10

modelcontextprotocol/servers v2.10.0 publishes updated MCP server packages: \`@modelcontextprotocol/server-everything\` 2.5.1, \`@modelcontextprotocol/server-filesystem\` 2.6.0, and \`mcp-server-fetch\`, \`mcp-server-git\`, \`mcp-server-time\` at CalVer 2026.12.25. The only security fix is in \`mcp-server-git\`: every error message is now redacted the way \`git\_remote\`&\#x27;s output already was, closing GHSA-wmqp-mjqx-wrvr for versions through 2026.12.18. Python servers now require Python 3.11 or later because MCP Python SDK 2.4 supports no older version; on Python 3.10, pip keeps installing the previous, unfixed versions.

github · cliffhall · Dec 25, 23:44

**「Design note」** The git fix moves redaction from a single tool&\#x27;s return value to the error path shared by tools and prompts, so a credential in a remote URL can no longer reach the model via Git&\#x27;s own message. The tradeoff: truncating after a URL with a query or fragment can remove Git&\#x27;s diagnostic detail along with the credential.

**「What changed」** \`mcp-server-git\` now redacts remote URLs across all tool and prompt errors, not just \`git\_remote\`: a partial clone failure could previously pass Git&\#x27;s message through with a token in the remote URL&\#x27;s username, query or fragment. After a URL with a query or fragment, the rest of the message is withheld, so some errors no longer show Git&\#x27;s reason. Other git fixes: \`git\_checkout\` never treats the name as a path; \`git\_reset\` ends an in-progress merge, cherry-pick or revert; \`git\_create\_branch\` refuses branch names git rejects. \`server-filesystem\` bounds whole-file text reads at 4 MiB, adds \`--compact-tree\` for compact \`directory\_tree\` JSON, refuses a \`move\_file\` source that is a symlink, refuses an empty \`oldText\` in \`edit\_file\`, fixes indentation multiplication when edits mix tabs and spaces, and works under Node&\#x27;s permission model. \`server-everything\` binds a 2025-era HTTP session to the principal that initialized it. Dependencies: MCP TypeScript SDK 2.6.0, TypeScript 7 across TypeScript workspaces, MCP Python SDK 2.4.1 with a Python 3.11 floor, MCP TypeScript SDK Node.js adapter 2.1.3, and hono overridden to ^4.13.26 \(GHSA-fchq-xxfc-3c5m\).

**Tags**: `#mcp`, `#tools`, `#security`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [RSIBench 测 agent 自改 harness](https://huggingface.co/papers/2612.41450) ⭐️ 7.0/10

RSIBench 是一个新基准，用于检验 agent 能否改进自己的 harness。每轮里，agent 依据任务轨迹修改开源的 Pi harness，模型权重保持固定；只有修改在训练任务上提升表现，才会替换当前 harness。论文把收益能否泛化到未见任务列为待答问题，摘要到结果前被截断，因此目前看不到性能数据或代码证据。该条目 2026-12-26 出现在 Hugging Face Daily Papers，获 101 个 upvote。

rss · Hugging Face Daily Papers · Dec 26, 02:43

**「为什么重要」** 如果 agent 能在不动权重的前提下改写 context、工具和反馈的组织方式，自我改进的循环就不必等下一次模型训练。目前这仍是问题而非结论：训练任务上的提升是否迁移到未见任务，材料里没有给出证据。

**「可关注」** 可关注：替换门槛只有一条——训练任务分数上升就换 harness。这种贪心爬坡容易对训练任务过拟合，泛化问题正是该基准要测的东西，读结果时值得先看未见任务这一列。

**Tags**: `#harness`, `#eval`, `#coding-agent`, `#orchestration`, `#memory`

---

<a id="item-agent-engineer-2"></a>
### [2KB Token：跨层共享 KV cache](https://huggingface.co/papers/2612.40502) ⭐️ 7.0/10

Hugging Face Daily Papers 收录的论文提出将一个 token 各层的 keys 和 values 压缩 64–72 倍，存成一份共享的 2 KB int4 编码，并在融合 Triton kernel 里直接对该编码做 attention，不再解包回 bf16。摘要给出的基线是：Qwen3-4B 中一个 token 的 bf16 KV 占 147 KB，24 GB 显存跑到 4 条并发 32k 序列就 OOM，Llama-3.1-8B 上则只能到 2 条。按论文说法，每层只读编码里一段按深度划分的循环切片，单层访存比 bf16 低 2.67 倍且声称无近似；权重保持冻结，仅用自蒸馏 KL healing 在单卡数小时内离线训练轻量线性编码器和解码器。在 Qwen3-4B 与 Llama-3.1-8B-Instruct 上，摘要称保留了 98.8–99.3% 的某项指标，但所给正文在此处被截断，指标名称未完整出现；该条目在 HF daily papers 上拿到 10 个 upvote。

rss · Hugging Face Daily Papers · Dec 26, 02:43

**「为什么重要」** 做 long-context agent 的人多半在自托管 GPU 上跑模型，KV cache 显存是并发和上下文的硬上限，若 64–72 倍压缩站得住，同样一张 24 GB 卡能承载的 32k 并发序列数会明显放开。目前只有一段摘要：没有代码、没有完整评测、也没有独立复现，而且这是推理基础设施的论文，不是 agent 或 harness 本身的更新。

**「可关注」** 2.67 倍单层访存下降和 98.8–99.3% 的指标保留都还是论文自述，先看 Triton kernel 是否开源、评测是否补齐，再决定要不要把它算进长上下文的成本模型。

**Tags**: `#memory`, `#kv-cache`, `#long-context`, `#inference`

---

<a id="item-agent-engineer-3"></a>
### [3DGameAgentBench 评估需求变化下的编码代理](https://huggingface.co/papers/2612.41291) ⭐️ 6.5/10

Hugging Face Daily Papers 收录 3DGameAgentBench，用来评估编码代理在 3D 游戏多轮需求变化中的表现。该基准跟踪 65 个浏览器 3D 游戏、529 条用户请求和 25 套代理配置。对每个保存的构建版本，它按请求历史决定测试哪些行为，以及每项测试应期待什么。论文摘要指出，对仍生效的早期需求补上测试后，排名前两位的代理配置互换了位置。目前只有摘要可读，没有公开代码、产物或可复现实验设置，3D 游戏场景本身也偏窄；其 119 个 upvote 仅来自 Hugging Face Daily Papers 的投票。

rss · Hugging Face Daily Papers · Dec 26, 02:43

**「为什么重要」** 它提供了一个具体案例，说明测试集合的选取会改变代理排名：只测最新请求，用户改动的行为就会被判为失败；复用全部旧测试，又会惩罚用户明确要求的变更。文中排名互换是摘要给出的结果，Paper 尚未公开复现细节，因此结论能外推到其他域的程度仍不明确。

**「可关注」** 可关注：设计 harness 时，如何依据需求历史裁剪回归测试，这是评分口径的一部分，并不只是评测脚手架的细节。

**Tags**: `#eval`, `#coding-agent`, `#benchmark`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [ReSink：保留递归状态破坏混合模型注意力汇](https://huggingface.co/papers/2612.32186) ⭐️ 6.0/10

A preprint on Hugging Face Daily Papers \(72 upvotes, posted 2026-12-26\) diagnoses why hybrid LLMs that interleave fixed-size linear recurrence with softmax attention collapse into repetition loops when historical KV entries are evicted while recurrent state is kept. Across nine hybrid families, a zero initial linear state maps any boundary word to a shared sink key with a non-zero sink value; carrying short-convolution or recurrent state across the eviction seam erases that trigger and strips the boundary sink across layers. Because downstream recurrent layers also depend on the non-zero sink value, zero-value virtual sinks that work on pure Transformers induce state drift in hybrids. Pure-attention controls remain stable. The supplied abstract lists no benchmark numbers, code, or artifact.

rss · Hugging Face Daily Papers · Dec 26, 02:43

**「Why it matters」** KV eviction is the standard way to bound long-context memory in hybrid serving, and the failure mode here appears only in hybrids — pure-attention baselines used as controls do not show it, so a reference comparison will not surface the regression.

**「可关注」** If you evict KV from a hybrid model, check whether recurrent or short-conv state is carried across the seam; sink-repair tricks ported from pure Transformers, such as zero-value virtual sinks, are reported to drift the state rather than restore the sink.

**Tags**: `#kv-cache`, `#long-context`, `#inference-serving`, `#attention-sinks`, `#hybrid-models`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [PyTorch KL 散度负值 bug 有开源修复](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973285&amp;idx=3&amp;sn=91498290e5223ceee0130e0f6478dcb2) ⭐️ 5.5/10

Researchers from six universities — Yale, Oxford, Cambridge, Fudan, Wake Forest, and City University of Hong Kong \(Dongguan\) — report that PyTorch&\#x27;s KL divergence can return negative values and, for very close distributions, can be wrong in value, gradient, and gradient sign. They tested two PyTorch KL interfaces against provably correct high-precision references on 8.5 million inputs, fixed all implementations they tested, open-sourced the fixes, and filed a PyTorch issue. The QbitAI post does not report a maintainer response or a merged patch.

rss · 量子位 · Dec 25, 03:06

**「为什么重要」** KL divergence is used in knowledge distillation, RLHF, and model quantization, often on close distributions. The reported errors include gradients and gradient signs, beyond the negative scalar values that users were previously told to clip to zero.

**「可关注」** 可关注：The team reports errors in both values and gradients for near-identical distributions, and has open-sourced fixes for both PyTorch KL interfaces. The issue is filed, but no PyTorch response is reported.

**Tags**: `#open-source`, `#eval`, `#product`

---

<a id="item-ai-daily-2"></a>
### [潜界开源 Versal 具身基座模型三档权重](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651083111&amp;idx=1&amp;sn=9a4f99eed8d2ac62d4711199560d7d8b) ⭐️ 5.0/10

潜界科技（LatentVerse）发布具身基座模型 Versal，它被定位为连接物理世界的通用动作接口：向上承接大语言模型的任务规划，向下把自然语言指令转成不同构型机器人的连续动作。公司开源了 4B、9B、16A7B 三个参数量版本的权重，并开放 Versal API。预训练数据全部取自公开数据集，清洗过滤后保留 21,446 小时示范数据；训练前做了跨本体对齐，包括对齐视频、状态和控制信号的时间关系，把夹爪指尖操作点统一定义为 TCP，并输入相机内参和腕部相机到 TCP 的相对位姿。同一份权重在未微调的情况下部署到天机和逐际动力 LimX 等机器人，并在 YAM、天机、LimX 三款本体上对照 Poke Aurora、Dream-1、ORA 进行评测，共 22 项真机任务、每任务每款机器人测 10 次、合计 2,640 次。原文为机器之心的二手报道，正文在评测部分截断，没有给出对比结果，相关数字未经过独立核对。

rss · 机器之心 · Dec 25, 04:04

**「为什么重要」** 若“仅用公开数据预训练”的说法成立，端侧机器人控制不再只能依赖云端闭源模型，这正是原文提到的低延迟与作业节拍问题。此次同时放出权重、技术报告和 API，外部可以自行核对。

**「可关注」** 可关注：Versal 的跨本体对齐做法——夹爪指尖定义 TCP、用头部与腕部两个相机坐标系描述位姿、把相机内参和腕部相机到 TCP 的相对位姿作为模型输入——是把异构机器人数据放在一起训练时的一套具体工程约定。

**Tags**: `#model`, `#open-source`, `#industry`, `#product`

---
{% endraw %}
