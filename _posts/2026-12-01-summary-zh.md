---
layout: default
title: "Horizon Summary: 2026-12-01 (ZH)"
date: 2026-12-01
lang: zh
---

> 从 238 条内容中筛选出 16 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">2条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">6条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">5条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">3条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [@openai/agents-extensions 0.23.0 发布](#item-harness-arch-1) ⭐️ 7.8/10
2. [google/adk-go v2.9.0 发布](#item-harness-arch-2) ⭐️ 6.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Clairic 提取模型开源权重](#item-agent-engineer-1) ⭐️ 7.0/10
2. [Lambert 后训练 Talks 公开](#item-agent-engineer-2) ⭐️ 7.0/10
3. [MarrBench 基准发布，评估多模态 Agent 视觉感知](#item-agent-engineer-3) ⭐️ 7.0/10
4. [Bowerbird 论文提出步骤级评估框架](#item-agent-engineer-4) ⭐️ 7.0/10
5. [Olmicro 开源小规模混合模型发布](#item-agent-engineer-5) ⭐️ 6.8/10
6. [LoopTitan：MoE 参数重访几乎无增益](#item-agent-engineer-6) ⭐️ 6.0/10

**[AI 日报](#sec-ai-daily)**
1. [GitHub Copilot 代码审查改多智能体架构](#item-ai-daily-1) ⭐️ 8.8/10
2. [ReMind 解决视频遮挡时序问题 获 STEVO-Bench 第一](#item-ai-daily-2) ⭐️ 5.5/10
3. [百度开源文心 Unlimited SVG 0.5B 参数](#item-ai-daily-3) ⭐️ 5.5/10
4. [JetSpec++ 发布 较 DSpark 提速 40%](#item-ai-daily-4) ⭐️ 5.5/10
5. [Last Week in AI \#349 速览](#item-ai-daily-5) ⭐️ 5.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [Device 开源跨平台 DAW 上线](#item-ai-deals-1) ⭐️ 8.0/10
2. [BitSong AI 音乐生成免费试点开放](#item-ai-deals-2) ⭐️ 6.0/10
3. [ToHD 免费浏览器端视频放大工具上线](#item-ai-deals-3) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [@openai/agents-extensions 0.23.0 发布](https://github.com/openai/openai-agents-js/releases/tag/%40openai/agents-extensions%400.23.0) ⭐️ 7.8/10

OpenAI 官方发布 \`@openai/agents-extensions\` 0.23.0 次要版本。本次更新包含沙箱安全破坏性变更：恢复环境值必须校验当前受信任清单，且拒绝未绑定持久化密钥引用。追踪能力新增敏感数据捕获开启时记录函数与交接定义，供自定义处理器检查名称、描述、严格性及输入模式结构，但省略提供程序特定工具、默认值与未知模式关键字，托管 OpenAI 跟踪导出亦不包含这些定义。此外修复流式推理项 ID 重复、Gemini 并行函数结果分组错误、函数工具输入流式传输及会话恢复时被拒绝工具结果丢失等问题。

github · openai-sdks\[bot\] · 11月30日 19:08

**「设计要点」** 运行时层在沙箱环境值恢复路径引入信任清单校验与持久化密钥绑定检查，收紧权限边界。追踪层通过 AI SDK 生成跨度（spans）暴露函数与交接定义元数据，支持自定义处理器和导出插件检查，但托管导出主动省略定义以降低敏感数据暴露面。

**「改了什么」** 沙箱安全收紧为破坏性变更：恢复环境值需匹配当前受信任清单，未绑定持久化密钥引用被拒绝。追踪增强：敏感数据捕获开启时，AI SDK 生成跨度记录函数与交接定义的结构化快照。流式与多提供商修复：为流式推理项分配独立 ID 避免重放签名冲突；修正 Gemini 并行函数结果分组逻辑；实现函数工具输入随参数到达流式传输至 UI；会话恢复时保留被拒绝工具结果并取消挂起流读取。

**标签**: `#sandbox`, `#tools`, `#permissions`, `#runtime`, `#eval`

---

<a id="item-harness-arch-2"></a>
### [google/adk-go v2.9.0 发布](https://github.com/google/adk-go/releases/tag/v2.9.0) ⭐️ 6.8/10

google/adk-go 发布 v2.9.0。本次 minor release 引入 \`exp.FallbackModel\` 实现模型故障转移，将 \`RunConfig\` 的 HTTP 选项与标签合并进模型请求并用 agent 名称标记。\`adkrest\` 新增 REST 工件版本列表接口，GCP 认证与 mTLS 端点选择对齐 adk-python 规则。同时扩展 SQLite 内存存储、Skill registry 及 Gemini 上下文缓存生命周期管理。

github · adk-go-bot · 12月1日 09:35

**「设计要点」** 运行时将 \`RunConfig\` 的 HTTP 选项和标签透传到模型请求，并用 agent 名称标记；GCP 认证统一遵循 adk-python 的 mTLS 规则，向 Google API 主机和 Vertex AI 呈现客户端证书。记忆层新增 SQLite 事件存储与搜索，工具层通过 \`adkrest\` 暴露 REST 工件版本列表并支持 Skill registry 多源加载。

**「改了什么」** 相对 v2.8.0，v2.9.0 新增 \`exp.FallbackModel\` 实验性故障转移，\`RunConfig\` 的 HTTP 选项与标签合并进模型请求，\`adkrest\` 支持列出工件历史版本，GCP 认证改用 mTLS 客户端证书规则。SQLite 内存搜索与事件存储、Gemini 上下文缓存生命周期管理及 Skill registry 同步可用。

**标签**: `#runtime`, `#permissions`, `#tools`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Clairic 提取模型开源权重](https://blog.cloudflare.com/open-clairic/) ⭐️ 7.0/10

Cloudflare 于 2026 年 12 月 1 日发布开源权重的 Clairic System One 提取模型，该模型包含针对计算、估算、结构化数据提取场景训练的专用头，为官方首次公开的权重版本。社区反馈显示该模型基础提取性能已与 Scaledown 相当，但 Flash、Full 版本价格分别为 Scaledown 的 2 倍、5 倍。另有用户指出该模型暂不支持未知数量对象列表的提取需求，同时社区分享了适配该模型的本地 OCR 实践 pipeline。

hackernews · reddmachine · 12月1日 03:08 · [社区讨论](https://news.ycombinator.com/item?id=50710269)

**「为什么重要」** 这是 Cloudflare 官方首次公开的面向特定提取场景的开源权重模型，已发布的社区性能对比与实践讨论可直接服务于 agent 文档处理、数据提取工作流的选型与落地。

**「可关注」** 可关注：该模型基础提取性能已与 Scaledown 持平，但 Flash、Full 版本价格更高，且暂不支持未知数量对象列表提取，需结合实际场景需求评估选型。

**「评论」** 社区共识认为该模型基础提取性能已与 Scaledown 相当，分歧点在于其 Flash、Full 版本价格更高，且暂不支持未知数量对象列表提取；另有用户分享了适配该模型的本地 OCR 实践 pipeline，同时希望推出更小骨干版本方便本地部署。

**标签**: `#harness`, `#eval`, `#coding-agent`

---

<a id="item-agent-engineer-2"></a>
### [Lambert 后训练 Talks 公开](https://www.interconnects.ai/p/my-recent-talks-on-the-state-of-post) ⭐️ 7.0/10

2026 年 11 月 30 日，研究者 Nathan Lambert 公开了近期 3 场关于开放模型后训练（post-training）的演讲录像与幻灯片，内容同时关联其任职的后训练非营利组织 Trillium Labs 的研究方向，覆盖后训练研究前沿、开放模型生态现状、开放模型经济模式三大主题。关键细节包括：康奈尔大学 CS 系 AI Seminar 的演讲向提出 RLVR 概念的 Tülu 3 论文致敬，同时列出 6 个当前文献严重不足的后训练研究方向，涉及强化学习环境设计、推理效率控制、多智能体扩展等；哈佛演讲梳理开放模型许可证演变、蒸馏影响、风险收益平衡；Fireworks Forge 演讲分析开放模型“后训练+推理”产品形态的经济可持续性问题。所有幻灯片由其开源的 Markdown 幻灯片工具 Colloquium 生成，因内容偏视觉化未发布在播客流中，受众为 AI agent 开发、开放模型微调相关的工程与研究团队。

rss · Interconnects · 11月30日 14:15

**「为什么重要」** 后训练是当前前沿模型进步的核心杠杆，开放模型微调也是 AI agent 开发的常用基础能力，这些演讲直接给出了该领域的前沿研究问题列表与产业观察，可填补公开资料里针对工程实践的后训练方向梳理空白。

**「可关注」** 可关注：康奈尔演讲列出的 6 个后训练未充分研究方向里，「harness specialization and design」「reasoning efficiency in RL」「multi-agent scaling laws」均直接关联 AI agent 的上下文管理、推理效率、多智能体协作等核心工程问题，可对照现有工作查漏补缺。

**标签**: `#eval`, `#coding-agent`, `#harness`

---

<a id="item-agent-engineer-3"></a>
### [MarrBench 基准发布，评估多模态 Agent 视觉感知](https://huggingface.co/papers/2611.38006) ⭐️ 7.0/10

Hugging Face Daily Papers 于 2026-12-01 介绍 preprint MarrBench。该基准测试要求多模态 Agent 在仅接触图像视觉编码器的条件下，编写程序生成结果图；程序随后在无图像环境下重新执行，结果与隐藏 ground truth 比对评分。测试套件包含 54 个任务，覆盖 8 个视觉家族。设计目标是隔离 Agent 自身视觉感知能力，避免现有评估对工具使用或 VQA 回答的过度 credit。

rss · Hugging Face Daily Papers · 12月1日 00:00

**「为什么重要」** 现有视觉评估多通过问答或调用预训练模型完成，结果受工具能力影响，无法反映 Agent 自身感知水平。MarrBench 通过代码生成、无图重跑和隐藏标签三层约束，将感知能力与工具使用解耦。这为多模态 Agent 和 harness 开发者提供了新的 perception-focused 评估资源。

**「可关注」** 可关注：MarrBench 的「代码生成+无图重跑」评估范式，可复用到其他模态的 Agent 能力校验中，减少工具链对能力度量的干扰。

**标签**: `#eval`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [Bowerbird 论文提出步骤级评估框架](https://huggingface.co/papers/2611.37943) ⭐️ 7.0/10

Hugging Face Daily Papers 于 2026-12-01 聚合一篇 arXiv 预印本，提出 Bowerbird 框架。该框架针对长期视觉编码智能体，以步骤级评估和反馈引导的策略进化替代现有仅依赖最终结果的监督微调（SFT）与强化学习（RL）训练方式。现有方法在成功轨迹中仍可能包含冗余动作或验证不足，而 Bowerbird 通过密集进度反馈试图解决这一问题。该论文尚未经过同行评审，结论需进一步验证。

rss · Hugging Face Daily Papers · 12月1日 00:00

**「为什么重要」** 该工作直接针对 coding agent 训练中的反馈粒度问题，步骤级评估机制或为 eval 系统设计提供新思路。但作为未经过同行评审的预印本，其实际效果与泛化性尚未得到社区验证。

**「可关注」** 可关注：步骤级评估与策略进化机制，或可补充现有仅结果导向的智能体训练管线。

**标签**: `#coding-agent`, `#eval`

---

<a id="item-agent-engineer-5"></a>
### [Olmicro 开源小规模混合模型发布](https://huggingface.co/blog/allenai/olmicro) ⭐️ 6.8/10

Hugging Face 官方博客 2026-11-30 宣布 Allen AI 发布 Olmicro 全开源小型混合基座模型套件，包含 275M、450M、810M、1.4B、2.7B 五个参数规模，定位低算力研究场景，作为 2023 年 Pythia 套件的现代化替代，是「Beyond the Model」系列四个全开源发布中的第一个。所有模型采用 80% 循环 Gated DeltaNet 层 + 20% 全注意力层的混合架构，支持最长 64K 上下文，统一三阶段训练 recipe，开源全部模型、1707 个中间 checkpoint、训练数据、代码与评估结果。最小 275M 模型单 8 卡 NVIDIA B300 节点约 1 天可完成训练，最大 2.7B 模型 16 个同规格节点约 1 周完成训练。Olmicro 2.7B 在 OlmoBaseEval 上平均得分 56.5，接近同规模 SmolLM3 3B 的 56.7，训练 token 用量不到后者一半；生成式问答任务上得分 68.6，超过 SmolLM3 3B 的 67.8 和 Qwen2.5 3B 的 64.5；65K 上下文下 2.7B 模型仅需 1.55 GiB 上下文内存，为同规模全注意力模型的约 1/5。

rss · Hugging Face Blog · 11月30日 16:17

**「为什么重要」** Olmicro 全开源的低算力友好特性，为学术实验室、独立开发者以及做 coding agent 的工程师提供了轻量级的可复现研究基座，可用于本地测试、边缘部署或小模型 agent 评估，无需 frontier 级算力即可开展模型学习与训练技术验证。目前公开材料未包含针对 agent 任务的专项评估，其对 coding agent 或 harness 的实际增益尚未证实。

**「可关注」** 可关注：其 4:1 循环层/全注意力层的混合架构将 65K 上下文内存占用压至 1.55 GiB，低于模型权重体积，为低显存设备上的长上下文 agent 推理提供了可参考的实现路径；统一训练 recipe 与全量中间 checkpoint 也降低了小模型 scaling 规律验证与定制化微调的复现成本。

**标签**: `#eval`

---

<a id="item-agent-engineer-6"></a>
### [LoopTitan：MoE 参数重访几乎无增益](https://huggingface.co/papers/2611.34821) ⭐️ 6.0/10

Hugging Face Daily Papers 于 2026-12-01 推荐 arXiv 论文 2611.34821（LoopTitan），该文受控检验循环 Mixture-of-Experts（MoE）架构中参数重访的独立收益。研究者在匹配网络形状、残差尺度及参数、FLOPs、KV cache 预算的条件下，构建非重访对照组，发现参数重访本身几乎不带来性能提升。论文认为重访仅提供 MoE 已有的自由度，即以深度换取专家数，且当前分析仅覆盖最先进循环配方的部分分解（重访置于最后）。该结论对 LLM 后端架构设计有参考价值，但与 agent harness、工具链或评估工作流直接相关性有限，属中等优先级阅读。

rss · Hugging Face Daily Papers · 12月1日 00:00

**「为什么重要」** 该研究以受控实验挑战了近期循环 MoE 文献中将参数重访视为独立增益来源的常见假设，为架构设计提供了更清晰的归因基准。对工程师而言，这意味着在评估模型架构改进时，需更严格地分离参数重访与其他设计变量的贡献，避免将网络形状或残差尺度的优化误归因于重访机制。

**「可关注」** 可关注：在复现或对比循环 MoE 实验结果时，应优先构建匹配的非重访对照组，以隔离参数重访的真实贡献。

**标签**: `#eval`, `#model-architecture`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [GitHub Copilot 代码审查改多智能体架构](https://github.blog/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/) ⭐️ 8.8/10

GitHub 官方宣布重构 Copilot 代码审查功能，以多模型协作的智能体架构替代原有单一 reviewer，同时重建 Lite、Balanced 两个 tier，并新增面向高要求 PR 的 Max tier。Copilot 代码审查支持调用不同提供商的模型，可灵活搭配互补的 reviewer 以匹配对应预算档位的效果。基于 ReviewBench 的测试数据显示，在每 PR 3 美元的预算下，混合使用 GPT-6.1 Sol 与 Claude Opus 5.5 的关键 bug 召回率为 66.2%，比仅重复运行单一模型高 4.9 个百分点；同模型独立运行 3 次时，bug 召回概率可从 60% 提升至 94%，但边际收益在 3 次后出现递减。合并多 reviewer 结果有两种策略：投票策略通过单次 LLM 调用完成去重，速度快、成本低；智能体聚合策略可进一步校验、解决分歧，但耗时更长、成本更高。

rss · GitHub Blog · 11月30日 17:30

**「为什么重要」** 当前 AI 代码审查需同时满足高 bug 召回、低误报、可控延迟与成本的要求，多模型混合架构可突破单一模型的固有盲区，在同等预算下提升关键问题检出率，为团队选择 PR 审查方案提供了可量化的参考依据。

**「可关注」** 可关注：多模型混合评审在每 PR 3 美元预算下关键 bug 召回率比同模型重复跑高 4.9 个百分点，且可通过投票或智能体聚合策略合并多 reviewer 输出。

**标签**: `#product`, `#lab`, `#model`

---

<a id="item-ai-daily-2"></a>
### [ReMind 解决视频遮挡时序问题 获 STEVO-Bench 第一](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247957804&amp;idx=3&amp;sn=8eb97f3d50c3511a26c14a8c3b73156c) ⭐️ 5.5/10

Applied Intuition 团队提出 ReMind，解决视频世界模型在镜头被遮挡、移开或关灯期间无法保持时序连续性的问题——遮挡结束后场景状态无法接续此前的变化过程。在 2026 年 3 月推出的专项评测基准 STEVO-Bench 中，ReMind 总分 300.9 排名第一，相关论文已被 NeurIPS 2026 接收。该信息来自量子位二手报道，未附官方原始发布地址，可核对性有限。

rss · 量子位 · 12月1日 08:59

**「为什么重要」** 当前主流视频世界模型普遍存在遮挡后时序断裂的缺陷，ReMind 的成果针对性补全了该场景的能力缺口，STEVO-Bench 作为专项评测基准，其排名结果可直接反映模型在该场景的实用表现。

**「可关注」** 可关注：ReMind 通过召回遮挡前的可靠历史状态接续后续变化的思路，为长遮挡场景下的视频生成优化提供了可参考的方向。

**标签**: `#model`, `#eval`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [百度开源文心 Unlimited SVG 0.5B 参数](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247957804&amp;idx=1&amp;sn=6e6e6fddb0a9665ff9b3a53401f4d9ff) ⭐️ 5.5/10

量子位报道百度文心多模态团队开源视觉模型文心 Unlimited SVG，宣称其仅需约 0.5B 激活参数，具备接近 GPT-6.2 的视觉能力，可将普通图片转为可编辑 SVG 矢量图，支持梗图、论文架构图、CAD 工程图等内容的可编辑重绘，放大 32 倍仍保持清晰。该报道为二手转述，未附官方一手发布链接，相关性能宣称暂无公开官方验证依据。

rss · 量子位 · 12月1日 08:59

**「为什么重要」** 若相关能力属实，该模型以极小参数规模实现可编辑矢量图重绘，可降低科研、设计等领域的绘图成本，且支持本地部署。

**「可关注」** 可关注百度开源的文心 Unlimited SVG，其宣称仅需约 0.5B 激活参数即可在本地运行，实现图片到可编辑 SVG 矢量图的重绘。

**标签**: `#model`, `#open-source`, `#lab`, `#industry`

---

<a id="item-ai-daily-4"></a>
### [JetSpec++ 发布 较 DSpark 提速 40%](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651077389&amp;idx=3&amp;sn=1da4ce6e26c108ec5f8ee54c6f864afe) ⭐️ 5.5/10

据机器之心 2026 年 12 月 1 日报道，在 DeepSeek 今年 6 月发布 DSpark、腾讯近期发布 DSpine 后，JetSpec 团队发布投机解码后续工作 JetSpec++，针对此前方案中草稿模型处于关键路径、耗时占比约四分之一的限制，提出将草稿生成移出关键路径的技术方案。在 Qwen3-8B 模型与 MATH-500 基准测试中，其单请求解码速度达 1361 tok/s，为自回归解码的 7.45 倍，较同双 GPU 配置的 DSpark 快 1.46 倍（即提速约 40%）；采用英伟达 NVFP4 量化后速度可达 4117 tok/s，预判目标模型输出的命中率达 91.7%，所有输出 token 均经目标模型验证，生成过程无损。该报道为二手科技媒体转载，未提供官方一手发布链接，相关技术细节与复现信息尚未完全公开。

rss · 机器之心 · 12月1日 03:36

**「为什么重要」** 当前投机解码领域的演进焦点已从并行草稿的实现转向草稿质量提升，JetSpec++ 通过将草稿生成嵌入目标模型验证窗口、利用空闲算力预生成与修正候选，为突破大模型推理延迟瓶颈提供了新路径，且其前瞻模块设计不绑定特定草稿模型，可兼容 DFlash、DSpark 等现有并行草稿框架。

**「可关注」** 可关注：JetSpec++ 的前瞻模块由 adapter 与 decoder 组成，仅依赖目标模型结构与权重即可完成预判，无需修改草稿模型内部实现，DFlash、DSpark 等读取目标隐藏状态的并行草稿模型均可直接接入。

**标签**: `#model`, `#lab`, `#industry`, `#product`

---

<a id="item-ai-daily-5"></a>
### [Last Week in AI \#349 速览](https://lastweekin.ai/p/last-week-in-ai-349-jensens-back) ⭐️ 5.0/10

本期为 Last Week in AI 第 349 期二手行业动态汇总，核心提及两件事：一是英伟达 CEO 黄仁勋在特朗普政府干预下复职，英伟达董事会于 11 月 23 日全票通过其回归 CEO、总裁及董事职位，距其 11 月 12 日因与 Alice Huang 的关系传闻辞职仅 11 天，黄仁勋已承认违反公司行为准则并称正在接受心理治疗，白宫公开确认特朗普深度参与此事，英伟达同步成立国家安全与出口管制监督委员会，Colette Kress 回归 CFO 职位，董事会将继续独立调查相关外国情报报告；二是 Claude 辅助的黎曼猜想证明引发学界验证潮，同时出现 AI 已破解危险数学秘密的传闻。

rss · Last Week in AI · 12月1日 09:59

**「为什么重要」** 这两件事分别触及科技公司治理中政府干预的边界，以及 AI 数学突破对现有加密体系的潜在冲击，是当前行业关注的核心变量。

**「可关注」** 可关注：AI 辅助数学证明的验证机制与潜在加密风险，以及科技公司高管变动中政府干预的治理信号。

**标签**: `#industry`, `#lab`, `#policy`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Device 开源跨平台 DAW 上线](https://devicedaw.github.io/) ⭐️ 8.0/10

Hacker News 社区用户 devicedaw 分享免费开源跨平台数字音频工作站 Device，支持 Mac、Windows、Linux 系统，无付费门槛可直接下载使用。

rss · HN Free API / Credits · 11月30日 19:18

**「为什么重要」** 开源免费且覆盖三大主流桌面系统，无需付费即可获取，适合有数字音频制作需求的用户直接使用。

**「可关注」** 可关注：Device 为开源免费的数字音频工作站，支持 Mac、Windows、Linux 三端，无付费门槛可直接下载使用。

**标签**: `#free-tier`, `#open-source`, `#promo`

---

<a id="item-ai-deals-2"></a>
### [BitSong AI 音乐生成免费试点开放](https://news.ycombinator.com/item?id=50713441) ⭐️ 6.0/10

BitSong AI 团队推出 AI 音乐生成工作室免费私有试点，底层自托管开源权重模型 YuE2-3B，持有该模型的商业使用许可。试点每周为用户提供 5 首歌曲生成额度，整个试点总配额为 2500 首，当前剩余约 2000 首，配额用尽将提前关闭，试点截止至 2026 年 12 月 19 日。用户需前往 bitsong.ai 注册候补名单，通过审核后即可获得登录链接，每次生成新歌前需对上一首作品进行评分。

rss · HN Free API / Credits · 12月1日 11:13

**「为什么重要」** 试点期间生成的歌曲可用于商业用途，每周评选的平台优秀作品创作者可提前重置周额度；工具当前处于早期迭代阶段，每周上线新功能，用户反馈将直接影响后续开发方向。

**「可关注」** 可关注：该工具基于开源权重模型 YuE2-3B 自托管部署，当前功能仍处早期阶段，周生成额度为 5 首，总试点配额剩余约 2000 首。

**标签**: `#limited-free`, `#promo`

---

<a id="item-ai-deals-3"></a>
### [ToHD 免费浏览器端视频放大工具上线](https://tohd.video/) ⭐️ 5.0/10

HN 用户 flreey 发布免费浏览器端 AI 视频放大工具 ToHD，基于 Real-ESRGAN 与 WebGPU 实现，可免费使用，暂未公布使用限额、有效期、地区限制等规则。

rss · HN Free API / Credits · 12月1日 09:43

**「为什么重要」** 若需临时处理视频放大需求，且设备浏览器支持 WebGPU，可免费用云端模型能力，无需本地部署 Real-ESRGAN 运行环境。

**「可关注」** 可关注：仅支持开启 WebGPU 的现代浏览器运行，暂未公布限速、排队、输出分辨率限制等使用规则。

**标签**: `#free-tier`, `#ai-video`, `#webgpu`

---