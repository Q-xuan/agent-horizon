---
layout: default
title: "Horizon Summary: 2026-12-26 (ZH)"
date: 2026-12-26
lang: zh
---

{% raw %}
> 从 150 条内容中筛选出 8 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [vLLM v0.36.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [OmniParser 登 GitHub 热榜](#item-harness-arch-2) ⭐️ 5.5/10
3. [Anthropic Agent Skills 仓库上榜](#item-harness-arch-3) ⭐️ 5.0/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [3DGameAgentBench 评测编程智能体](#item-agent-engineer-1) ⭐️ 7.5/10
2. [RSIBench 评测 harness 自改](#item-agent-engineer-2) ⭐️ 7.0/10
3. [OV2.5 论文：codec 分词统一流式视频](#item-agent-engineer-3) ⭐️ 6.5/10
4. [ReSink：混合模型保留状态破坏注意力汇](#item-agent-engineer-4) ⭐️ 6.0/10

**[AI 日报](#sec-ai-daily)**
1. [PyTorch KL 散度被指算出负值](#item-ai-daily-1) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [vLLM v0.36.0 发布](https://github.com/vllm-project/vllm/releases/tag/v0.36.0) ⭐️ 7.8/10

vLLM 发布 v0.36.0，包含来自 427 名贡献者的 1,055 个提交，其中 107 名是新贡献者。推理运行时侧，在 Hopper SM90 上经 FlashAttention 4 启用原生 FP8-KV attention（\#63139），full attention 层用 NVFP4、sliding-window 层用 FP8 的混合 KV cache（\#69031），并新增 \`--attention-backend CAKE\`（FlashInfer Cake FMHA，\#71023）。Rust 前端补上 Anthropic \`/v1/messages\`、\`/v1/messages/render\`，支持 disaggregated P/D 转发与 \`tool\_addition\`，并加入原生 gpt-oss Harmony 渲染器、移除 \`oss-harmony\` 解析器。发布说明的摘录在调度与启动一节被截断，未给出完整的破坏性变更与迁移说明。

github · khluu · 12月25日 10:21

**「设计要点」** KV cache 按层类型分配精度：full attention 走 NVFP4，sliding-window 层走 FP8，attention backend 可在 FlashAttention 4 与 CAKE 之间切换。KV cache sizing warmup 改为写入 null block（\#72725、\#75342），Rust 前端接管 API 渲染、工具搜索与 P/D 转发。

**「改了什么」** 本版新增 \`--attention-backend CAKE\`、\`--release-weight-page-cache\`（权重加载后丢弃 OS page cache，\#58625），以及 mixed NVFP4/FP8 KV cache 与 Qwen4Exp 的 NVFP4 KV cache。前端新增 \`/v1/messages/render\`、\`/v1/responses/render\`、beam search 和客户端执行工具搜索；打包改为 \`cp311-abi3\` wheel 标签，ROCm 10.1 镜像升级到 PyTorch 2.14。

**标签**: `#prefix-cache`, `#runtime`, `#kv-cache`

---

<a id="item-harness-arch-2"></a>
### [OmniParser 登 GitHub 热榜](https://github.com/microsoft/OmniParser) ⭐️ 5.5/10

GitHub Trending Daily 收录 microsoft/OmniParser，条目只带 README 摘要，没有版本号、变更记录或实现细节。仓库自我定位是面向纯视觉 GUI agent 的屏幕解析工具：把界面截图解析成结构化、易读的元素，README 称这能增强 GPT-4V 生成动作时对界面区域的准确定位。README 指向 V2 博客、V2 与 V1.5 模型卡、Hugging Face Space 演示。这条信息只到入口层，看不出与上一版的差异。

rss · GitHub Trending Daily · 12月25日 23:00

**「设计要点」** 按 README 描述，它处在感知层：输入截图，输出结构化 UI 元素，动作由下游视觉模型生成。harness 需要把这一步接进动作循环。

**标签**: `#tools`, `#planning`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [Anthropic Agent Skills 仓库上榜](https://github.com/anthropics/skills) ⭐️ 5.0/10

Anthropic 的公开仓库 \`anthropics/skills\` 进入 GitHub Trending 日榜。仓库自述为 Claude 的 Agent Skills 实现，Skills 是包含指令、脚本与资源的文件夹，由 Claude 按需动态加载，让特定任务可重复完成，例如按公司品牌规范生成文档，或按组织的数据分析流程处理数据。Agent Skills 标准的说明指向 agentskills.io。本次上榜条目只有 README 级描述，没有版本号、变更日志或实现细节。

rss · GitHub Trending Daily · 12月25日 23:00

**「设计要点」** 技能以文件夹为单位组织指令、脚本和资源，运行时由 Claude 动态加载，不预先注入上下文。

**标签**: `#tools`, `#memory`, `#runtime`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [3DGameAgentBench 评测编程智能体](https://huggingface.co/papers/2612.41291) ⭐️ 7.5/10

Hugging Face Daily Papers 收录基准 3DGameAgentBench，用来评测编程智能体在多轮需求变更下的表现。该基准跟踪 65 个浏览器端 3D 游戏和 529 条用户请求；每次保存构建时，基准根据请求历史决定测哪些行为、每个测试的预期是什么，并跨构建重放选定测试，找出失败首次出现的位置。在 25 组智能体配置中，为仍然生效的早期需求补上测试后，前两名互换了位置。目前只有摘要，没有代码和可复现结果。

rss · Hugging Face Daily Papers · 12月25日 00:00

**「为什么重要」** 现实里的需求会被追加、修改和撤回，只测最新请求可能漏掉被改坏的旧功能，把所有旧测试都留下又会惩罚用户主动要求的改动。该基准把测试集合与需求历史绑定，并指出排名对测试集合的选择敏感；但目前还没有独立验证。

**「可关注」** 可关注：多轮迭代任务的评测里，哪些旧测试该保留、哪些随需求撤回，可能直接改变智能体排名，也会影响失败归因的时点。

**标签**: `#eval`, `#coding-agent`, `#benchmark`, `#requirements`

---

<a id="item-agent-engineer-2"></a>
### [RSIBench 评测 harness 自改](https://huggingface.co/papers/2612.41450) ⭐️ 7.0/10

Hugging Face Daily Papers 收录论文 RSIBench，检验 agent 能否自我修改开源 Pi harness。每一轮，agent 用任务轨迹修订 harness，模型权重保持固定；修订若在训练任务上提分，就替换当前 harness，随后再测试增益是否泛化到未见任务，并分析哪些改动有效。提供的正文被截断，未见基线、提升幅度或代码链接，复现性尚无法确认。

rss · Hugging Face Daily Papers · 12月25日 00:00

**「为什么重要」** harness 决定模型如何使用上下文、工具和反馈。把 harness 修订放进「训练任务提分才替换」的循环，等于把这一层单独拿出来做可测的自我改进评测。

**「可关注」** 可关注：固定模型权重、以训练任务提升为替换门槛，能把 harness 改动与模型能力分开看；但真正要看的是未见任务上的泛化结果。

**标签**: `#harness`, `#eval`, `#coding-agent`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [OV2.5 论文：codec 分词统一流式视频](https://huggingface.co/papers/2612.38897) ⭐️ 6.5/10

Hugging Face Daily Papers 收录预印本 LLaVA-OneVision-2.5（OV2.5）：4B 与 9B 两个规模的多模态模型，共享权重，统一离线与流式视频理解，靠 codec 分词做到最高 30 fps 全帧率流式输入。核心组件 Adaptive Peak-Canvas 直接读视频码流的编码代价，在每个空间位置挑出最活跃的块，在固定视觉 token 预算内保住完整空间覆盖。论文面向 computer-use agents 与具身 AI，HF 页面显示 29 个赞。提供的内容在方法句中途截断，未见 benchmark 数字、消融、延迟数据或代码链接。

rss · Hugging Face Daily Papers · 12月25日 00:00

**「为什么重要」** 高频视觉感知是 computer-use agent 的输入瓶颈，而 APC 把码流本身的编码代价当作选择信号，是在固定 token 预算下决定看哪里的一种具体做法。是否真能在 30 fps 下不掉点，材料里还没有数据支撑。

**「可关注」** 可关注：把视频比特流的编码代价当块选择信号，这一思路不依赖额外打分模型，理论上可以直接接进采集侧；但复现前需先等到精度与延迟评测。

**标签**: `#coding-agent`, `#multimodal`, `#streaming-video`, `#vision-language-model`, `#codec-tokenization`

---

<a id="item-agent-engineer-4"></a>
### [ReSink：混合模型保留状态破坏注意力汇](https://huggingface.co/papers/2612.32186) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 ReSink，解释混合模型（定长线性递推与 softmax 注意力交替）在驱逐历史 KV 条目、却保留递推状态时，会陷入严重重复循环，而纯注意力对照组保持稳定。作者称在九类混合模型上，零初始线性状态会把任意边界词映射到一个共享 sink key 和一个非零 sink value；把 short-convolution 或递推状态带过驱逐接缝，会抹掉这个触发点，并让边界 sink 在多层中被剥离。由于下游递推层仍依赖该非零 sink value，在纯 Transformer 上有效的零值虚拟 sink 会在混合模型中造成状态漂移。原文摘录在提出修复方案前被截断，未见代码或可复现基准，HF 页面显示 72 个赞。

rss · Hugging Face Daily Papers · 12月25日 00:00

**「为什么重要」** 长上下文服务里，混合模型靠固定大小递推状态压缩 KV-cache，但驱逐 KV 与保留状态之间存在直接冲突，注意力汇的触发依赖零初始状态。该诊断只说明机理，尚未给出可验证的修复或基准；对 agent harness、评测与工具链的影响是间接的。

**「可关注」** 可关注：纯注意力上验证过的零值虚拟 sink 与 KV 驱逐策略，不能直接搬到混合模型；驱逐接缝处的状态保留需要单独评估。

**标签**: `#memory`, `#kv-cache`, `#long-context`, `#inference`, `#attention-sinks`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [PyTorch KL 散度被指算出负值](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973285&amp;idx=3&amp;sn=91498290e5223ceee0130e0f6478dcb2) ⭐️ 5.0/10

量子位报道（署名耶鲁大学杨禛投稿）称，耶鲁、牛津、剑桥、复旦、维克森林大学和香港城市大学（东莞校区）团队发现，PyTorch 的 KL 散度实现在两个分布接近时，会在数值、梯度乃至梯度符号上出错；同一行代码在 CPU 上返回负数，在 GPU 上比真实值大出约 11 倍。团队称用可证明正确的高精度参考值，在 850 万个输入上测量了两个 KL 接口，并已开源全部修复代码、向 PyTorch 官方提交 issue。报道未附官方 issue 或 PR 链接、受影响版本或论文原文，上述数字与范围无法独立核实。

rss · 量子位 · 12月25日 03:06

**「为什么重要」** KL 散度是知识蒸馏、RLHF 和模型量化的常用组件，报道点名的出错场景正落在这三类工作负载上。

**「可关注」** 可关注：PyTorch 官方 issue 编号与受影响版本均未公开；若工作流依赖 KL 散度，可用高精度参考值对分布接近的输入做自查。

**标签**: `#open-source`, `#eval`, `#industry`

---
{% endraw %}
