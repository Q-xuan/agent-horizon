---
layout: default
title: "Horizon Summary: 2026-12-26 (EN)"
date: 2026-12-26
lang: en
---

{% raw %}
> From 150 items, 8 important content pieces were selected

---

**Agent Harness Architecture**
1. [vLLM v0.36.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [microsoft/OmniParser appears on GitHub Trending](#item-harness-arch-2) ⭐️ 5.5/10
3. [anthropics/skills hits GitHub trending](#item-harness-arch-3) ⭐️ 5.0/10

**AI Agent Engineer**
1. [3DGameAgentBench：需求变化下的3D游戏评测](#item-agent-engineer-1) ⭐️ 7.5/10
2. [RSIBench：测 agent 能否自改 harness](#item-agent-engineer-2) ⭐️ 7.0/10
3. [LLaVA-OneVision-2.5: codec-based streaming video](#item-agent-engineer-3) ⭐️ 6.5/10
4. [ReSink: KV Eviction Breaks Sinks in Hybrid LLMs](#item-agent-engineer-4) ⭐️ 6.0/10

**AI Daily**
1. [PyTorch KL 散度被曝返回负值](#item-ai-daily-1) ⭐️ 5.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [vLLM v0.36.0 发布](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) ⭐️ 7.8/10

vLLM 发布 v0.36.0，包含 1,055 个 commit、427 位贡献者。注意力与 KV cache 有多处机制变更：Hopper SM90 上经 FlashAttention 4 的原生 FP8-KV attention（\#63139），full attention 层用 NVFP4 KV cache、sliding-window 层用 FP8 的混合方案（\#69031），以及新增 \`--attention-backend CAKE\`（FlashInfer Cake FMHA， \#71023）。Intel XPU 加入 \`XPU\_ATTN\` 后端与 Extensible KV Cache；新增 \`--release-weight-page-cache\`，加载权重后丢弃 OS page cache（\#58625）。Rust 前端补齐 Anthropic \`/v1/messages\`、\`/v1/messages/render\` 与 \`/v1/responses/render\`，原生 gpt-oss Harmony renderer 取代 \`oss-harmony\` 渲染路径。wheel 改为 \`cp311-abi3\` 标签（\#61283），默认镜像基于 CUDA 13.2 与 Python 3.14。

github · khluu · Dec 25, 10:21

**「设计要点」** KV cache 的量化格式按层类型分配：full attention 层存 NVFP4、sliding-window 层存 FP8，Qwen4Exp 也上 NVFP4 KV cache 并覆盖 SM80–SM12x 与 XPU。注意力后端做成可插拔，CAKE 与 XPU\_ATTN 都以独立 backend 形式接入。KV cache sizing 的 warmup 改为写入 null block，避免真实分配。Rust 前端把 \`/v1/messages\` 渲染与 disaggregated P/D 转发放在同一层，gRPC 侧新增 KV cache 事件流。

**「改了什么」** 推理侧新增 FP8-KV attention、NVFP4/FP8 混合 KV cache、CAKE backend 与 \`--release-weight-page-cache\`。投机解码扩展了自投机与 draft 复用：ZAYA1.5-8B-Diffusion 自投机（\#73426）、独立 Cohere DSpark draft（\#73757）、hierarchical LM head 给 drafter（\#67300）。模型侧新增 Qwen4 MoE（CUDA/ROCm/XPU）、Molmo3、Cohere Transcribe 2.0、SigLIP2 NaFlex 嵌入等。API 侧新增 Anthropic messages 端点、beam search（\#64862）与 \`vllm-rs frontend --dry-run\`（\#72400）。

**Tags**: `#prefix-cache`, `#runtime`, `#kv-cache`

---

<a id="item-harness-arch-2"></a>
### [microsoft/OmniParser appears on GitHub Trending](https://github.com/microsoft/OmniParser) ⭐️ 5.5/10

GitHub Trending Daily listed microsoft/OmniParser on 2026-12-25. The entry carries only the README abstract: OmniParser parses UI screenshots into structured, easy-to-understand elements, and the project claims this improves GPT-4V&\#x27;s ability to emit actions grounded in the correct screen regions. The repo links to a project page, a V2 blog post, Models V2 and V1.5 model cards, and a Hugging Face Space demo. The listing itself includes no version delta, implementation paths, benchmarks, or stated limitations.

rss · GitHub Trending Daily · Dec 25, 23:00

**Tags**: `#tools`, `#planning`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [anthropics/skills hits GitHub trending](https://github.com/anthropics/skills) ⭐️ 5.0/10

Anthropic&\#x27;s public Agent Skills repository, anthropics/skills, appeared in GitHub Trending Daily on 2026-12-25. The README describes skills as folders of instructions, scripts, and resources that Claude loads dynamically to improve performance on specialized tasks, teaching repeatable procedures such as building documents with company brand guidelines or analyzing organizational data. The repo holds Anthropic&\#x27;s implementation of skills for Claude; the Agent Skills standard is pointed to agentskills.io. The item carries no release notes, changelog, version numbers, or code paths.

rss · GitHub Trending Daily · Dec 25, 23:00

**「Design Notes」** A skill is a folder that bundles instructions, scripts, and resources, loaded dynamically by Claude at runtime rather than compiled into a static prompt. This is the packaging unit Anthropic uses to hand task-specific procedures and tooling to the model.

**Tags**: `#tools`, `#memory`, `#runtime`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [3DGameAgentBench：需求变化下的3D游戏评测](https://huggingface.co/papers/2612.41291) ⭐️ 7.5/10

Hugging Face Daily Papers 收录 3DGameAgentBench（96 赞），一个面向编码 Agent 的 3D 游戏基准。基准跟踪 65 个浏览器端 3D 游戏、529 条用户请求，覆盖 25 种 Agent 配置。每个存档构建都依据请求历史决定测哪些行为、每个测试该期待什么；再跨构建重放选定测试，定位失败首次出现的时刻，并检查用户要求的改动是否保留。结果显示，加入“仍在生效的旧需求”测试后，排名前两位互换。目前只有摘要，无代码、论文细节或可复现结果，也未经独立验证。

rss · Hugging Face Daily Papers · Dec 25, 00:00

**「为什么重要」** 多轮对话里用户会增改、撤回需求，只测最新一条会漏掉已坏的功能，把全部旧测试都留着又会惩罚用户自己要求的改动。这个基准把“哪些旧需求仍在生效”当作测试选择依据，并给出了能改变头名的实际数据。但结论目前只来自作者摘要，尚无独立复现。

**「可关注」** 可关注：榜单名次会随“保留哪些旧需求测试”的策略翻转，Agent 评测需要把需求生命周期写进回归挑选规则，而不是固定复用全部历史测试。

**Tags**: `#eval`, `#coding-agent`, `#benchmark`, `#requirements`

---

<a id="item-agent-engineer-2"></a>
### [RSIBench：测 agent 能否自改 harness](https://huggingface.co/papers/2612.41450) ⭐️ 7.0/10

Hugging Face Daily Papers 收录 RSIBench，一个测试 agent 能否改进自身 harness 的基准（页面显示 100 upvotes，收录日期 2026-12-25）。每轮中，agent 借助任务轨迹修改开源 Pi harness，模型权重固定；只有当修订在该轮的训练任务上提升表现时，才用它替换当前 harness，随后 agent 用新 harness 继续下一轮。论文把「增益能否泛化到未见任务」列为待检验问题，但正文被截断，目前的节选里看不到基线配置、提升幅度或代码与复现链接，也看不到泛化结果。

rss · Hugging Face Daily Papers · Dec 25, 00:00

**「为什么重要」** 递归自我改进依赖一个循环：系统改自己，新版本再重复。随着 agent harness 越来越多地决定模型如何用上下文、工具和反馈，改 harness 是一条对近期可行的路径。RSIBench 把这条路径变成可测量的实验设置：固定权重、按训练任务增益决定是否保留修订。是否真的能测出可泛化的自我改进，目前材料还不足以判断。

**「可关注」** 可关注：替换规则只认训练任务的提升，这个接受门槛是否筛选出可迁移的 harness 改动，是这篇论文留下的关键问题。

**Tags**: `#harness`, `#eval`, `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [LLaVA-OneVision-2.5: codec-based streaming video](https://huggingface.co/papers/2612.38897) ⭐️ 6.5/10

A preprint surfaced by HF Daily Papers on 2026-12-25 \(29 upvotes\) presents LLaVA-OneVision-2.5 \(OV2.5\), a 4B and 9B multimodal model family that shares weights between offline and streaming video understanding and claims full-frame-rate streaming at up to 30 fps. The mechanism is codec-based tokenization: Adaptive Peak-Canvas \(APC\) reads coding costs from the video bitstream and selects the most active block at each spatial location across frames, holding full spatial coverage inside a fixed visual token budget. The stated targets are computer-use agents and embodied AI. The supplied excerpt is truncated and carries no benchmark numbers, ablations, latency data, or code links, and its motivating claim that GPT-6.3 Astra can perceive motion directly from video comes from the paper&\#x27;s own text rather than independent verification.

rss · Hugging Face Daily Papers · Dec 25, 00:00

**「Why it matters」** Harness builders feeding video to VLMs hit one wall: token budget versus frame rate. APC&\#x27;s answer is to let the bitstream decide what to keep, so a stated 30 fps streaming claim is testable against the simpler baseline of uniform frame sampling. That the family reuses one set of weights for offline and streaming paths is the other claim worth checking; neither has published evaluation behind it yet.

**「What to watch」** Worth watching: APC spends a fixed token budget by picking the highest coding-cost block per spatial location, a selection rule that could be compared directly against uniform frame sampling once code or evaluation numbers appear.

**Tags**: `#coding-agent`, `#multimodal`, `#streaming-video`, `#vision-language-model`, `#codec-tokenization`

---

<a id="item-agent-engineer-4"></a>
### [ReSink: KV Eviction Breaks Sinks in Hybrid LLMs](https://huggingface.co/papers/2612.32186) ⭐️ 6.0/10

A Hugging Face Daily Papers entry \(72 upvotes\) examines why hybrid language models that interleave fixed-size linear recurrence with softmax attention fall into repetition loops. Across nine hybrid families, the authors report that a zero initial linear state maps any boundary word to a shared sink key and a non-zero sink value. Carrying short-convolution or recurrent state across a KV eviction seam erases that trigger and strips the boundary sink across layers, while zero-value virtual sinks that work on pure Transformers still cause state drift in hybrid models. The excerpt is truncated before the proposed fix and includes no code or reproducible benchmarks.

rss · Hugging Face Daily Papers · Dec 25, 00:00

**「为什么重要」** Hybrid attention/recurrence designs are used to bound KV-cache memory during long-context serving, so a failure mode tied to eviction boundaries matters for cache policy, not just model architecture. The paper offers a diagnosis, but the excerpt does not yet show a validated remedy.

**「可关注」** 可关注：如果 serving 层在驱逐 KV 时保留 recurrent 或 short-convolution state，attention sink 可能跨层消失；纯 Transformer 上可用的零值虚拟 sink 在 hybrid 模型里未必成立。

**Tags**: `#memory`, `#kv-cache`, `#long-context`, `#inference`, `#attention-sinks`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [PyTorch KL 散度被曝返回负值](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973285&amp;idx=3&amp;sn=91498290e5223ceee0130e0f6478dcb2) ⭐️ 5.0/10

量子位报道称，来自耶鲁、牛津、剑桥、复旦、维克森林大学和香港城市大学（东莞校区）的团队发现，PyTorch 的 KL 散度实现会返回负值，而按数学定义 KL 散度不可能为负。两个分布非常接近时，数值、梯度乃至梯度符号也会出错。团队以可证明正确的高精度参考值为基准，在 850 万组输入上系统测试了 PyTorch 的两个 KL 接口，称已修复测过的全部实现，修复代码已开源，并向 PyTorch 官方提交了 issue。该来源是量子位的二手转述，未给出 PyTorch 官方 issue/PR、论文或修复版本号链接，因此这些说法尚无法独立核实。

rss · 量子位 · Dec 25, 03:06

**「为什么重要」** 量子位文章称，受影响场景包括知识蒸馏、RLHF 与模型量化，而这些场景中的两个分布往往非常接近。按报道所述，误差出现在分布接近时，还会污染梯度符号，属于静默错误。

**「可关注」** 可关注：若训练流程依赖 PyTorch 的 KL 散度，可留意这份关于负值、梯度数值与梯度符号出错的报告。报道未给出受影响版本范围，修复是否已进入主线发行版也未见证据。

**Tags**: `#open-source`, `#eval`, `#industry`

---
{% endraw %}
