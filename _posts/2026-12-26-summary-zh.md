---
layout: default
title: "Horizon Summary: 2026-12-26 (ZH)"
date: 2026-12-26
lang: zh
---

{% raw %}
> 从 172 条内容中筛选出 7 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [vLLM v0.36.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [MCP Servers v2.10.0 发布](#item-harness-arch-2) ⭐️ 6.3/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [RSIBench：harness 自改基准](#item-agent-engineer-1) ⭐️ 7.0/10
2. [Omni-Agent：免训练读任意模态](#item-agent-engineer-2) ⭐️ 7.0/10
3. [共享跨层 KV 缓存压缩到 2 KB](#item-agent-engineer-3) ⭐️ 6.5/10
4. [3DGameAgentBench：按需求历史测编程 Agent](#item-agent-engineer-4) ⭐️ 6.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [松一拍送 30 个 Pro 永久兑换码](#item-ai-deals-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [vLLM v0.36.0 发布](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) ⭐️ 7.8/10

vLLM 发布 v0.36.0，含 1,055 个提交、427 名贡献者（107 名新人）。主线是 attention 与 KV cache：Hopper SM90 上经 FlashAttention 4 支持原生 FP8-KV attention；全注意力层用 NVFP4 KV cache，滑动窗口层配 FP8；新增 \`--attention-backend CAKE\`（FlashInfer Cake FMHA）。Intel XPU 加入 \`XPU\_ATTN\` 后端与可扩展 KV Cache，投机解码侧有 ZAYA1.5-8B-Diffusion 自投机解码与独立 Cohere DSpark draft。模型侧新增 Qwen4 MoE（CUDA、ROCm、XPU）、Molmo3 多模态、SigLIP2 NaFlex 等；Rust 前端补上 Anthropic \`/v1/messages\` 与 \`/v1/responses/render\`。wheel 改为 \`cp311-abi3\` 标签，默认镜像为 CUDA 13.2、Python 3.14。

github · khluu · 12月25日 10:21

**「设计要点」** KV cache 精度按层类型分开配置：全注意力走 NVFP4，滑动窗口层走 FP8；容量 sizing 的 warmup 改为写入 null block。投机解码可对 draft 做温度缩放，并支持把层级式 LM head 接到 drafter 上。

**标签**: `#runtime`, `#prefix-cache`, `#kv-cache`

---

<a id="item-harness-arch-2"></a>
### [MCP Servers v2.10.0 发布](https://github.com/modelcontextprotocol/servers/releases/tag/v2.10.0) ⭐️ 6.3/10

modelcontextprotocol/servers 发布 v2.10.0，更新多个参考服务器包：\`@modelcontextprotocol/server-everything\` 2.5.1、\`@modelcontextprotocol/server-filesystem\` 2.6.0，PyPI 侧 \`mcp-server-fetch\`、\`mcp-server-git\`、\`mcp-server-time\` 统一用 CalVer 2026.12.25 发布；\`server-memory\` 2.2.4 与 \`server-sequential-thinking\` 2.2.2 不变。本次修复一个凭据泄露漏洞 GHSA-wmqp-mjqx-wrvr，影响 \`mcp-server-git\` 至 2026.12.18，修复在 2026.12.25：此前只有 \`git\_remote\` 对 URL 脱敏，其它工具或 prompt 的错误会把 Git 原话透传，远端 URL 用户名、query 或 fragment 里的 token 会进入模型；现在所有错误消息都走同一套脱敏，但带 query 或 fragment 的 URL 之后的整段消息也被扣留，部分错误不再显示 Git 的原因。已知问题：\`mcp-server-git\` 与 \`mcp-server-time\` 需要 Python 3.11+，Python 3.10 上 pip 会继续安装上一个版本，拿不到本次修复。

github · cliffhall · 12月25日 23:44

**「设计要点」** \`server-everything\` 把 2025 年时代的 HTTP 会话绑定到初始化该会话的主体。git 服务的所有错误输出改走与 \`git\_remote\` 相同的脱敏层，代价是 URL 之后的内容一并丢弃。

**「改了什么」** \`server-filesystem\` 给整文件文本读取加 4 MiB 上限，新增 \`--compact-tree\` 压缩目录树 JSON，\`edit\_file\` 拒绝空 oldText 并修复 tab 与空格混用时的缩进倍增，\`move\_file\` 拒绝源本身为符号链接的情况，并可在 Node 权限模型下运行。\`mcp-server-git\` 的 \`git\_checkout\` 不再把名字当成路径，\`git\_reset\` 会结束进行中的 merge、cherry-pick 或 revert，\`git\_create\_branch\` 拒绝 Git 本身拒绝的分支名。Python 服务升级 MCP Python SDK 到 2.4.1，TypeScript 工作区升到 TypeScript 7 与 MCP TypeScript SDK 2.6.0，仓库层把 hono 覆盖到 ^4.13.26。

**标签**: `#mcp`, `#tools`, `#security`, `#release`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [RSIBench：harness 自改基准](https://huggingface.co/papers/2612.41450) ⭐️ 7.0/10

Hugging Face Daily Papers 收录论文 RSIBench，测 agent 能否在模型权重冻结的前提下，靠任务轨迹逐轮改写自己的开源 Pi harness。规则是：某一轮修订如果在训练任务上提升了表现，就替换当前 harness，agent 再用新 harness 跑下一轮。摘要提出三个问题：今天的 agent 能否改好自己的 harness、增益能否泛化到未见任务、哪些 harness 改动真正有效。给出的材料只有截断的摘要，没有具体数字、代码链接或复现结果；101 次点赞只是热度指标。

rss · Hugging Face Daily Papers · 12月26日 03:12

**「为什么重要」** harness 决定模型怎么用上下文、工具和反馈，论文把 harness 的递归自改当作近期可尝试的 RSI 路径来检验。目前已发生的是基准被提出；增益能否迁移到未见任务，摘要中仍是待答的问题。

**「可关注」** 可关注：该基准只在训练任务得分提升时才接受 harness 修订，判定条件偏宽松；等公开结果出来，值得按泛化到未见任务以及有没有回退这两项，复核自改循环的实际收益。

**标签**: `#harness`, `#eval`, `#orchestration`, `#coding-agent`

---

<a id="item-agent-engineer-2"></a>
### [Omni-Agent：免训练读任意模态](https://huggingface.co/papers/2612.35524) ⭐️ 7.0/10

Omni-Agent 是一个开源 agent harness，目标是让任意 LLM 无需训练即可感知并推理任意模态数据。其 Sense 层为 11 种数据形态挂载感知算子，在字节层面校验文件如何解码，再按粗到细读取内容；Mind 层负责逐步推理。论文称，自建模态图谱共 126 种模态，原生全模态模型只覆盖 15 种。摘录未提供基准结果、对比基线或代码仓库链接，实际增益尚无法核验；该条目在 Hugging Face Daily Papers 获 31 赞。

rss · Hugging Face Daily Papers · 12月26日 03:12

**「为什么重要」** Coding agent 能打开几乎所有文件，却常读错非文本内容。Omni-Agent 把感知算子绑定到有限的数据形态，而不是穷举开放的模态集合，这一拆分对工具链设计有参考价值，但其效果尚未经过材料中的基准验证。

**「可关注」** 可关注：在字节层面校验解码方式、再按粗到细读取，这套分层流程可以复用到文件读取工具；材料缺少基准与仓库链接，复现前需自行验证。

**标签**: `#harness`, `#coding-agent`, `#multimodal`, `#toolchain`, `#architecture`

---

<a id="item-agent-engineer-3"></a>
### [共享跨层 KV 缓存压缩到 2 KB](https://huggingface.co/papers/2612.40502) ⭐️ 6.5/10

Hugging Face Daily Papers 收录一篇预印本，把每个 token 在所有层的 K/V 压缩成单个共享的 2 KB int4 code，压缩比 64–72x，并由融合 Triton kernel 直接对该编码做注意力，全程不解包回 bf16。每层只读取该 code 中深度局部的循环切片，按作者说法单层内存流量比 bf16 低 2.67x。模型权重冻结，仅离线训练轻量线性编解码器，单卡数小时以自蒸馏 KL 完成。原文给出 Qwen3-4B 单 token 的 bf16 K/V 占 147 KB，24 GB GPU 只能跑四个并发 32k 序列（Llama-3.1-8B 为两个），并称在 Qwen3-4B 和 Llama-3.1-8B-Instruct 上保留 98.8–99.3%，但该指标句子在摘要中被截断，定义无法确认。HF 页面显示 10 个赞，未见代码发布或生产环境实测。

rss · Hugging Face Daily Papers · 12月26日 03:12

**「为什么重要」** 长上下文推理的显存瓶颈直接落在 KV 缓存上，若 64–72x 压缩和不解包 bf16 的融合 kernel 成立，同时运行的长序列数量级会明显抬高，这对 agent 侧的多会话并发有意义。目前只是预印本结论：完整指标被截断，没有代码、没有服务栈中的实测。

**「可关注」** 可关注：把压缩后的共享编码直接喂进 fused Triton kernel，省掉解包回 bf16 这一步，是压缩比之外真正影响带宽的地方；代价是编解码器需要离线训练，且核函数要接入实际 serving 栈。

**标签**: `#memory`, `#inference`, `#long-context`, `#eval`

---

<a id="item-agent-engineer-4"></a>
### [3DGameAgentBench：按需求历史测编程 Agent](https://huggingface.co/papers/2612.41291) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 3DGameAgentBench，把 65 个浏览器 3D 游戏串成 529 条连续用户请求。每个保存的构建都用累计请求历史推导测试项和期望结果，而不是只看最新一条 prompt；选定测试会在多个构建间回放，用来定位失败首次出现的位置，以及用户要求的改动是否保留。在 25 个 Agent 配置中，补上「仍然生效的旧需求」测试后，前两名互换排名。目前只有摘要，正文被截断，未给出代码、论文细节或除排名互换外的具体数字。

rss · Hugging Face Daily Papers · 12月26日 03:12

**「为什么重要」** 它指出一个 eval 效度问题：只测最新请求会漏掉被改坏的旧功能，把所有旧测试都重跑又会惩罚用户明确要求的变更。两种做法都会让 Agent 排名失真，补测旧需求后头名易位就是直接证据。

**「可关注」** 可关注：把测试期望挂到「当前仍生效的需求集合」，并在历史构建上回放，可区分回归首次出现时间与需求变更导致的预期变化。

**标签**: `#eval`, `#coding-agent`, `#harness`, `#orchestration`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [松一拍送 30 个 Pro 永久兑换码](https://www.v2ex.com/t/1267623#reply35) ⭐️ 5.0/10

开发者 gggyyybbb 在 V2EX 分享自荐的工位轻运动 App「松一拍」（Mellow Minute），称用 AI 快速生成，已上架 App Store。App 面向久坐、午饭后和下午犯困场景，提供 1 分钟温和动作，动作、节拍、练习记录和提醒均在设备上运行。本次公开贴出 30 个 Pro 永久会员 Apple 兑换码，先到先得，每码仅能使用一次；开发者希望真实用户试用后给出反馈。

rss · V2EX Hot · 12月25日 08:21

**「为什么重要」** 想试用工位轻运动的人可直接用兑换码获得 Pro 永久会员。码公开发布、先到先得，且每码仅一次有效。

**「可关注」** 可关注：App 的动作、节拍、记录和提醒都在设备上运行，适合久坐场景的短时练习；本次只提到用 AI 快速生成，未说明模型、开发流程或代码开源情况。

**标签**: `#promo`, `#limited-free`, `#coupon`

---
{% endraw %}
