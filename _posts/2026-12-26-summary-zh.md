---
layout: default
title: "Horizon Summary: 2026-12-26 (ZH)"
date: 2026-12-26
lang: zh
---

{% raw %}
> 从 180 条内容中筛选出 8 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">2条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [vLLM v0.36.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [MCP servers v2.10.0 发布](#item-harness-arch-2) ⭐️ 6.3/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [RSIBench：Agent 自改 harness](#item-agent-engineer-1) ⭐️ 7.0/10
2. [跨层 KV cache 压到 2KB 直读](#item-agent-engineer-2) ⭐️ 7.0/10
3. [3DGameAgentBench：测需求变更](#item-agent-engineer-3) ⭐️ 6.5/10
4. [ReSink：保留循环状态破坏注意力汇](#item-agent-engineer-4) ⭐️ 6.0/10

**[AI 日报](#sec-ai-daily)**
1. [PyTorch KL 散度可算出负值](#item-ai-daily-1) ⭐️ 5.5/10
2. [潜界开源 Versal 具身基座模型](#item-ai-daily-2) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [vLLM v0.36.0 发布](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) ⭐️ 7.8/10

vLLM 发布 v0.36.0，含 1,055 个提交、427 名贡献者（其中 107 名新贡献者）。引擎侧新增 Hopper SM90 上经 FlashAttention 4 的原生 FP8-KV 注意力（\#63139）、全注意力 NVFP4 KV cache 搭配滑窗层 FP8（\#69031），以及 \`--attention-backend CAKE\`（FlashInfer Cake FMHA，\#71023）和 Intel XPU 的 \`XPU\_ATTN\` 后端。投机解码加入 ZAYA1.5-8B-Diffusion 自投机、独立的 Cohere DSpark draft 与分层 LM head。Rust 前端支持 Anthropic \`/v1/messages\` 与 \`/v1/messages/render\`（含 P/D 分离转发与 \`tool\_addition\`）、\`/v1/responses/render\` 与客户端执行的工具搜索，并新增原生 gpt-oss Harmony 渲染器、移除 \`oss-harmony\`。发行物改打 \`cp311-abi3\` wheel，PyPI 走 CUDA 13.2。

github · khluu · 12月25日 10:21

**「设计要点」** 注意力后端通过 \`--attention-backend CAKE\` 可选切换，KV cache 按层类型分精度：全注意力层用 NVFP4，滑窗层保留 FP8。KV cache 容量测算的 warmup 写入 null block，避免真实分配。Rust 前端把 render 与执行拆成独立接口（\`/v1/messages/render\`、\`/v1/responses/render\`），gRPC 增加 KV cache 事件流与 \`extra\_args\` 透传。

**「改了什么」** 相比上一版，引擎多出 Hopper FP8-KV 注意力、CAKE 后端与 NVFP4/FP8 混合 KV cache；投机解码侧新增自投机 draft、独立 draft 模型与 draft 温度缩放（\#72219）；Rust 前端补齐 Anthropic 与 Responses 渲染路径，原生 Harmony 渲染器取代 \`oss-harmony\`；打包改为 \`cp311-abi3\` 并锁定 CUDA 13.2 运行时依赖。

**标签**: `#runtime`, `#prefix-cache`, `#kv-cache`

---

<a id="item-harness-arch-2"></a>
### [MCP servers v2.10.0 发布](https://github.com/modelcontextprotocol/servers/releases/tag/v2.10.0) ⭐️ 6.3/10

modelcontextprotocol/servers 发布 v2.10.0。本版在 npm 发布 \`@modelcontextprotocol/server-everything\` 2.5.1 与 \`@modelcontextprotocol/server-filesystem\` 2.6.0，在 PyPI 发布 \`mcp-server-fetch\`、\`mcp-server-git\`、\`mcp-server-time\` 的 2026.12.25；\`server-memory\` 与 \`server-sequential-thinking\` 未变。\`mcp-server-git\` 修复 GHSA-wmqp-mjqx-wrvr：此前部分错误消息会带出 remote URL 中的凭据并传给模型，现在所有错误消息统一脱敏。\`mcp-server-git\` 与 \`mcp-server-time\` 因 MCP Python SDK 2.4 要求，最低 Python 提升到 3.11。

github · cliffhall · 12月25日 23:44

**「设计要点」** 工具层把脱敏放到统一错误出口：所有错误消息与 \`git\_remote\` 的返回值一样处理，URL 后带 query 或 fragment 时，消息剩余部分也不返回。代价是部分错误不再显示 Git 的原因，换来 token 不进入模型上下文。

**「改了什么」** \`server-filesystem\` 2.6.0 给整文件文本读取设 4 MiB 上限，新增 \`--compact-tree\`，修复 \`edit\_file\` 混用 tab 与空格时的缩进放大，拒绝符号链接作为 \`move\_file\` 源和空 \`oldText\`，并适配 Node 权限模型。\`server-everything\` 2.5.1 把 2025 版 HTTP session 绑定到初始化它的 principal。\`mcp-server-git\` 修复上游 URL 凭据泄露，并收紧 \`git\_checkout\`、\`git\_reset\`、\`git\_create\_branch\` 的边界处理。

**标签**: `#mcp`, `#tools`, `#security`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [RSIBench：Agent 自改 harness](https://huggingface.co/papers/2612.41450) ⭐️ 7.0/10

Hugging Face 日报收录论文 RSIBench（101 赞），评测 agent 能否改进自己的 agent harness，以及这些改进能否泛化到未见任务。方法上，每一轮由 agent 读取任务轨迹，修改开源的 Pi harness，模型权重全程固定；修改如果在训练任务上提升表现，就替换当前 harness，再进入下一轮修改。摘要截断在结果之前，没有公开性能数据，也没有代码证据，哪些改动有效、跨任务泛化如何都仍是论文自己提出的待答问题。

rss · Hugging Face Daily Papers · 12月26日 02:43

**「为什么重要」** harness 越来越决定模型怎么用上下文、工具和反馈，在权重不动的前提下改 harness，是当下一条可操作的自我改进路径。材料里已有 benchmark 设计和迭代替换机制，但收益幅度尚未给出。

**「可关注」** 可关注：把「训练任务提分才替换」当作接受判据，本质是一轮带验证门槛的搜索，值得盯它替换后的 harness 在未见任务上是否失效。

**标签**: `#harness`, `#eval`, `#coding-agent`, `#orchestration`, `#memory`

---

<a id="item-agent-engineer-2"></a>
### [跨层 KV cache 压到 2KB 直读](https://huggingface.co/papers/2612.40502) ⭐️ 7.0/10

Hugging Face Daily Papers 收录一篇论文：它把每个 token 各层的 keys 和 values 压成一份共享的 2 KB int4 编码，压缩 64–72 倍，并在融合 Triton kernel 里直接 attend 该编码，不再把 K/V 解包回 bf16。作者称每层只读一段按深度循环切片的编码，单层内存流量降到 bf16 的 1/2.67，且无近似；模型权重冻结，轻量线性编码器与解码器用一个 GPU 离线训练数小时完成，采用自蒸馏 KL 修复。Qwen3-4B 的 bf16 单 token KV 占 147 KB，24 GB GPU 只能容纳 4 条 32k 并发序列，Llama-3.1-8B 只能容纳 2 条；作者称在 Qwen3-4B 与 Llama-3.1-8B-Instruct 上保留 98.8–99.3% 的指标。目前只有摘要，代码、完整评测与独立复现均未见。

rss · Hugging Face Daily Papers · 12月26日 02:43

**「为什么重要」** 长上下文自托管推理的并发度受 KV cache 显存限制。若 64–72 倍压缩与「零近似」这两个数字成立，单卡能同时运行的 32k 序列数量会明显变化。影响集中在推理基础设施，与 agent 或 harness 本身的更新无关。

**「可关注」** 可关注：把 K/V 压成一份跨层共享编码并直接 attend，同时降低显存和逐层访存；但这只是论文摘要的数字，等公开代码与独立复现后再考虑改部署。

**标签**: `#memory`, `#kv-cache`, `#long-context`, `#inference`

---

<a id="item-agent-engineer-3"></a>
### [3DGameAgentBench：测需求变更](https://huggingface.co/papers/2612.41291) ⭐️ 6.5/10

Hugging Face Daily Papers 收录论文 3DGameAgentBench，基准跟踪 65 款浏览器 3D 游戏中的 529 条用户请求，按请求历史决定每次构建要测哪些行为及期望结果。作者用它给 25 种 agent 配置排名，并跨构建回放选定测试，定位首次失败。加入针对仍在生效的早期需求的测试后，前两名排名互换。当前只有摘要，未见代码或复现细节。

rss · Hugging Face Daily Papers · 12月26日 02:43

**「为什么重要」** 编码 agent 多轮接需求时，用户会新增、修订或撤回要求：只测最新请求可能漏掉被改坏的功能，沿用全部旧测试又会惩罚用户明确要求的改动。该基准把请求历史纳入测试选择，并给出排名随测试集合变化的实例；目前影响范围限于 3D 游戏任务，复现材料未公开。

**「可关注」** 可关注：测试集合随需求历史变化时，agent 排名也会变化；该基准用请求历史决定测试内容与期望值。

**标签**: `#eval`, `#coding-agent`, `#benchmark`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [ReSink：保留循环状态破坏注意力汇](https://huggingface.co/papers/2612.32186) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-26 收录预印本 ReSink（72 个赞），诊断混合注意力/循环模型在 KV 淘汰时陷入重复循环的原因。做法是交错固定大小的线性递推与 softmax 注意力，以限制长上下文 KV-cache 内存；但淘汰历史 KV 条目却保留合法循环状态时，混合模型出现严重重复循环，纯注意力对照组保持稳定。作者跨九个混合模型家族发现：零初始线性状态会把任意边界词映射到共享 sink key 和一个非零 sink 值；把短卷积或循环状态带过淘汰接缝，会抹掉这一触发点，并逐层剥掉边界 sink。下游循环层依赖该非零 sink 值，所以在纯 Transformer 上有效的零值虚拟 sink 在混合模型上会引起状态漂移。目前公开内容只有摘要，没有基准数字和代码。

rss · Hugging Face Daily Papers · 12月26日 02:43

**「为什么重要」** 给混合架构做长上下文服务时，KV 淘汰与循环状态保留常同时存在，这个机制说明二者交界处会直接掉进重复循环。诊断来自九个模型家族，但目前没有公开的基准数字或修复实现，效果尚未验证。

**「可关注」** 可关注：混合模型上照搬纯 Transformer 的零值虚拟 sink 会引入状态漂移；保留短卷积或循环状态跨过 KV 淘汰接缝，也会逐层去掉边界 sink。

**标签**: `#kv-cache`, `#long-context`, `#inference-serving`, `#attention-sinks`, `#hybrid-models`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [PyTorch KL 散度可算出负值](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973285&amp;idx=3&amp;sn=91498290e5223ceee0130e0f6478dcb2) ⭐️ 5.5/10

来自耶鲁、牛津、剑桥、复旦、维克森林大学和香港城市大学（东莞校区）的研究团队发现，PyTorch 的 KL 散度实现在两个分布接近时会出错：数值可能为负，梯度甚至出现符号错误；同一行代码在 CPU 上算出负数，在 GPU 上算出的值比真实值大约 11 倍。团队用可证明正确的高精度参考值测试了 850 万组输入，覆盖 PyTorch 的两个 KL 接口，并修复全部实现。修复代码已开源，团队已向 PyTorch 提交 issue，材料未显示官方是否合入。

rss · 量子位 · 12月25日 03:06

**「为什么重要」** KL 散度常用于知识蒸馏、RLHF 和模型量化，而缺陷集中出现在两个分布非常接近的区间。出错的不只是标量输出，还包括梯度和梯度符号。

**「可关注」** 可关注：PyTorch 两个 KL 接口在分布接近时的输出与梯度；团队已开源修复并向官方提交 issue，但目前没有看到合入信息。

**标签**: `#open-source`, `#eval`, `#product`

---

<a id="item-ai-daily-2"></a>
### [潜界开源 Versal 具身基座模型](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651083111&amp;idx=1&amp;sn=9a4f99eed8d2ac62d4711199560d7d8b) ⭐️ 5.0/10

潜界科技发布具身基座模型 Versal，定位为连接物理世界的通用动作接口，开源 4B、9B、16A7B 三个版本的权重并开放 API。公司称预训练机器人数据全部来自公开数据集，清洗后保留 21,446 小时示范数据。团队通过跨本体数据对齐，把同一份预训练权重部署到多款机器人，并称无需针对目标机型微调。文中列出 22 项真机任务、合计 2,640 次对比评测，但所给正文在评测结果处截断，未见具体数值；该文为媒体发布稿，相关宣称尚待独立核对。

rss · 机器之心 · 12月25日 04:04

**「为什么重要」** 发布试图把动作执行与闭源大模型、云端调用解耦，让端侧模型承接自然语言指令并适配不同构型机器人。其跨本体数据对齐和单权重迁移方案，提供了观察通用操作模型如何与大语言模型分工的具体样本；目前信息来自公司口径，适合作为后续核对的线索。

**「可关注」** 可关注：其把夹爪指尖操作点统一定义为工具中心点 TCP，用头部与腕部相机坐标系描述动作，并把相机内参、腕部相机与 TCP 的相对位姿输入模型；这套跨本体对齐方案比参数量本身更值得拆解。

**标签**: `#model`, `#open-source`, `#industry`, `#product`

---
{% endraw %}
