---
layout: default
title: "Horizon Summary: 2026-12-01 (EN)"
date: 2026-12-01
lang: en
---

> From 217 items, 17 important content pieces were selected

---

**Agent Harness Architecture**
1. [openai-agents 0.23.0](#item-harness-arch-1) ⭐️ 6.8/10
2. [adk-go v2.9.0 发布](#item-harness-arch-2) ⭐️ 6.8/10
3. [Claude Code v2.1.333 发布](#item-harness-arch-3) ⭐️ 5.3/10

**AI Agent Engineer**
1. [Olmicro 5 款小模型全开源](#item-agent-engineer-1) ⭐️ 7.8/10
2. [Cloudflare Clairic 开源权重模型发布](#item-agent-engineer-2) ⭐️ 7.0/10
3. [Bowerbird 改进长程视觉编码Agent训练](#item-agent-engineer-3) ⭐️ 7.0/10
4. [HF 论文：EmbodiedExploreGym 发布](#item-agent-engineer-4) ⭐️ 6.0/10
5. [MarrBench 多模态智能体视觉基准发布](#item-agent-engineer-5) ⭐️ 6.0/10
6. [Skill-Venus 技能按需检索框架](#item-agent-engineer-6) ⭐️ 6.0/10
7. [IBM Granite Docling V2 发布](#item-agent-engineer-7) ⭐️ 5.8/10
8. [NVIDIA AutoFA 失败分析预览](#item-agent-engineer-8) ⭐️ 5.8/10
9. [27B 2-bit GGUF 模型上 HF trending](#item-agent-engineer-9) ⭐️ 5.5/10

**AI Daily**
1. [GitHub Copilot 代码评审 tiers 更新](#item-ai-daily-1) ⭐️ 7.8/10
2. [GitHub PVR 2026 前8月提交量破 8.5 万](#item-ai-daily-2) ⭐️ 6.8/10
3. [腾讯 JetSpec++ 投机解码提速40%](#item-ai-daily-3) ⭐️ 5.5/10
4. [组织 AI 差距：小团队 10-100 倍生产力](#item-ai-daily-4) ⭐️ 5.0/10

**AI Deals**
1. [CloudCone 2026 黑五加场 VPS 年付 11.99 美元起](#item-ai-deals-1) ⭐️ 8.0/10

---

## Agent Harness Architecture

<a id="item-harness-arch-1"></a>
### [openai-agents 0.23.0](https://github.com/openai/openai-agents-js/releases/tag/%40openai/agents-openai%400.23.0) ⭐️ 6.8/10

OpenAI 发布 openai-agents-js SDK 的补丁版本 @openai/agents-openai@0.23.0。本次更新集中修复核心运行时边缘场景，包括会话压缩、提示缓存、审批流、工具流式传输及响应历史回放。未引入新功能、架构变更或破坏性更新。

github · openai-sdks\[bot\] · Nov 30, 19:08

**「改了什么」** 修复会话压缩失败后历史丢失及自动压缩与审批流冲突问题。修正提示缓存写入 token 统计、流式函数工具参数传输、历史回放时图像生成结果、Gemini thought signature 与 MCP 工具输出保留，以及审批恢复后兄弟结果和回调值保持。

**Tags**: `#runtime`, `#memory`, `#prefix-cache`, `#tools`, `#permissions`

---

<a id="item-harness-arch-2"></a>
### [adk-go v2.9.0 发布](https://github.com/google/adk-go/releases/tag/v2.9.0) ⭐️ 6.8/10

google/adk-go v2.9.0 发布，扩展 REST 接口、模型调用链路与本地存储。新增 artifact 版本 REST 列表与版本化加载、RunConfig 请求标签合并至模型调用、GCP mTLS 端点选择、实验性 FallbackModel、SQLite 事件存储与内存搜索、skill registry 支持，以及 Gemini 上下文缓存生命周期管理。v2.9.0 相对 v2.8.0 覆盖工具层、认证层和会话层多项增量改进。

github · adk-go-bot · Dec 1, 09:35

**「设计要点」** SQLite 提供本地事件存储和语义搜索，skill registry 支持动态插件加载，FallbackModel 实验性引入模型故障转移。认证层统一遵循 adk-python 客户端证书规则，向 Google API 主机和 Vertex AI 呈现 mTLS 证书，RunConfig 标签和 HTTP 选项合并注入模型请求并附带 agent 名称。

**「改了什么」** 新增 REST artifact 版本列表与版本化加载、RunConfig 标签与 HTTP 选项合并到模型请求、GCP mTLS 端点选择、FallbackModel 实验性移植、SQLite 内存后端（含搜索）、skill registry 框架、Gemini 上下文缓存生命周期管理、LLM Capabilities\(\) 与响应访问器、plugin FromContext、session NodeInfo 字段。修复包括任务历史按时间排序、失败任务默认脱敏原始错误、Anthropic 工具 schema 稳定序列化、artifact 版本从 0 开始编号等。

**「评论」** 无社区评论。

**Tags**: `#runtime`, `#tools`, `#permissions`, `#auth`

---

<a id="item-harness-arch-3"></a>
### [Claude Code v2.1.333 发布](https://github.com/anthropics/claude-code/releases/tag/v2.1.333) ⭐️ 5.3/10

Claude Code v2.1.333 adds agent workflow control, REVIEW.md support, and extensive mod API expansions. The release enables stopping one running agent while others continue, and makes \`/code-review\` respect the repository&\#x27;s root REVIEW.md. New mod capabilities include session load/rewind, file compare-and-set, streaming HTTP and model access, and OpenTelemetry event emission. Multiple fixes target hangs from slow git status, unresponsive token counts, and memory growth during rapid file changes.

github · claude-code-publisher\[bot\] · Nov 30, 22:30

**「设计要点」** No harness protocol or sandbox architecture changes. Mod extensions operate within the existing plugin runtime without introducing new permission boundaries or memory mechanisms.

**「改了什么」** Multi-agent workflow control now permits stopping individual agents. REVIEW.md integration landed for local code reviews. Mod API gained session manipulation, file versioning, streaming interfaces, and UI rendering hooks. Bug fixes address PowerShell parser overlap, git status timeouts, MCP stream hangs, and Linux memory leaks from file churn.

**Tags**: `#runtime`, `#subagents`, `#plugins`, `#sandbox`

---

## AI Agent Engineer

<a id="item-agent-engineer-1"></a>
### [Olmicro 5 款小模型全开源](https://huggingface.co/blog/allenai/olmicro) ⭐️ 7.8/10

2026 年 11 月 30 日，Allen AI 与 Hugging Face 发布 Olmicro 系列五款开源基础模型，参数规模覆盖 275M 至 2.7B。模型采用 80% 循环 Gated DeltaNet 层与 20% 全注意力层的混合架构，去除位置编码，统一三阶段训练流程，支持最长 64K 上下文；2.7B 模型在 OlmoBaseEval 上平均分 56.5，与 SmolLM3 3B（56.7）相当，但训练 token 不足其一半。全套产出公开，包括权重、代码、1,707 个中间检查点、训练数据及技术报告；275M 模型预训练约需单台 8 卡 NVIDIA B300 节点一天，2.7B 模型约需 16 台同类节点一周。

rss · Hugging Face Blog · Nov 30, 16:17

**「为什么重要」** Olmicro 以统一配方提供可控的规模研究基线，使低算力环境下的能力涌现与长上下文行为研究具备可复现性。其混合架构在 65K 上下文下将 2.7B 模型的 KV 缓存显存压至约 1.55 GiB，对轻量级 agent 的长文档处理有直接参考意义，但具体 harness 集成性能仍有待社区实测。

**「可关注」** 可关注：Olmicro 将 65K 上下文下的 KV 缓存显存需求降至 2.7B 模型约 1.55 GiB，不足同规模全注意力模型的五分之一，为有限 GPU 内存下的长上下文 agent 运行提供了可量化基线。

**Tags**: `#eval`, `#coding-agent`, `#harness`

---

<a id="item-agent-engineer-2"></a>
### [Cloudflare Clairic 开源权重模型发布](https://blog.cloudflare.com/open-clairic/) ⭐️ 7.0/10

Cloudflare 于 2026-12-01 将 Clairic System One 文档提取模型以开源权重形式发布，支持本地部署。社区实测显示其精度与 Scaledown 相当，但 flash 与 full 版本价格分别为 Scaledown 的 2 倍和 5 倍。当前版本无法提取不定长对象列表（如收据中的多商品条目）。输入 1080×1920 像素图像约消耗 2042 个输入 token，按 $0.24/百万 token 计费，单页成本约 $0.00049，社区测算比 Mistral OCR 4.1 低约 8 倍。

hackernews · reddmachine · Dec 1, 03:08 · [Discussion](https://news.ycombinator.com/item?id=50710269)

**「为什么重要」** 这为 agent 文档处理流水线提供了新的本地部署选项，但成本结构与功能限制需在选型时权衡。社区已开始对比其与现有商业方案的实际精度与价格差异。

**「可关注」** 可关注：开源权重虽降低部署门槛，但当前版本对不定长列表提取的缺失，以及 flash/full 版本相对 Scaledown 的价差，可能限制其在 receipts、invoices 等结构化文档场景的适用性。

**「评论」** 社区共识认为精度已接近 Scaledown，但对其无法提取不定长对象列表普遍表示失望。部分用户指出其价格低于 Mistral OCR，另有用户希望出现更小的 backbone（如 Qwen）以改善本地运行体验。

**Tags**: `#toolchain`, `#eval`, `#ocr`

---

<a id="item-agent-engineer-3"></a>
### [Bowerbird 改进长程视觉编码Agent训练](https://huggingface.co/papers/2611.37943) ⭐️ 7.0/10

2026年12月1日 Hugging Face 每日论文收录 Bowerbird 框架相关研究，该摘要获得30次平台点赞。该框架针对现有长程视觉编码多模态Agent训练的痛点设计：传统SFT基于最终任务结果筛选训练轨迹、RL使用轨迹级奖励，均无法对中间步骤提供足够反馈，成功轨迹也可能存在冗余动作、回归、验证不足问题。Bowerbird 通过结合步骤级评估、反馈引导策略演化与策略内部化，用奖励新通过的任务步骤提供密集进度反馈。当前公开内容仅为论文摘要，未披露完整性能对比、实现细节与复现信息，主要面向编码Agent训练、评测体系的从业者。

rss · Hugging Face Daily Papers · Dec 1, 00:00

**「为什么重要」** 该框架直接针对当前编码Agent训练中间步骤反馈不足的核心痛点，提出了替代传统结果级监督SFT/RL的新训练思路；但完整性能数据、实现路径与落地可行性尚未公开，实际效果仍需后续验证。

**「可关注」** 可关注：Bowerbird 以步骤级评估替代轨迹级奖励、结合策略演化与内部化的训练范式，或可缓解编码Agent冗余动作与验证不足问题，但需等完整论文公开后验证复现成本与效果增益。

**Tags**: `#coding-agent`, `#eval`, `#harness`

---

<a id="item-agent-engineer-4"></a>
### [HF 论文：EmbodiedExploreGym 发布](https://huggingface.co/papers/2611.36464) ⭐️ 6.0/10

2026年12月1日Hugging Face每日论文推送了一篇arXiv预印本，介绍EmbodiedExploreGym可配置3D具身智能体评估环境与EmbodiedExploreBench基准，该论文在频道获得61次点赞。该环境基于UnrealZoo搭建，提供第一人称观测与统一工具接口，封装空间计算与路径执行逻辑，可将评估重点聚焦于任务规划。配套的EmbodiedExploreBench包含307个验证过的任务，覆盖12类任务类型、11个室内外场景，用于评估多模态大模型在具身探索、交互与记忆相关规划任务上的表现。当前公开内容为截断版本，缺少关键评估结果与实现细节，影响目前限于具身智能子领域。

rss · Hugging Face Daily Papers · Dec 1, 00:00

**「为什么重要」** 该工作提出了具身智能体评估的可配置环境框架与标准化基准，对从事具身智能体评估的工程师有参考价值，但当前公开内容为截断版本，缺少核心评估结果，实际效用需等待完整论文发布。

**「可关注」** 可关注：EmbodiedExploreGym 基于 UnrealZoo 构建、提供统一工具接口的设计，可作为具身智能体评估Harness的参考实现。

**Tags**: `#eval`, `#harness`, `#memory`

---

<a id="item-agent-engineer-5"></a>
### [MarrBench 多模态智能体视觉基准发布](https://huggingface.co/papers/2611.38006) ⭐️ 6.0/10

2026年12月1日Hugging Face Daily Papers收录多模态智能体视觉评测基准MarrBench。该基准设定唯一规则：图像仅输入智能体视觉编码器，要求智能体编写程序输出结果图，脱离图像重执行后与隐藏真值比对，包含8大类共54个经典视觉任务，旨在解决当前相关评测过度依赖外部工具或VQA、无法衡量智能体自身感知能力的痛点。目前仅公开摘要，无实现细节、性能对比数据及完整任务规格，对多模态智能体评测从业者有参考价值但需结合全文使用。

rss · Hugging Face Daily Papers · Dec 1, 00:00

**「为什么重要」** 它首次针对多模态智能体自身视觉感知能力设计了无工具干扰的评测框架，填补了当前评测维度的空白；但具体任务设计细节、基准难度及对行业评测标准的实际影响尚未公开，需等待全文发布验证。

**「可关注」** 可关注：MarrBench 将图像输入严格限制在智能体视觉编码器、要求程序化输出结果图并脱离图像重执行，绕开了工具和VQA的干扰，为衡量多模态智能体自身视觉感知能力提供了新的评测思路。

**Tags**: `#eval`, `#multimodal-agent`

---

<a id="item-agent-engineer-6"></a>
### [Skill-Venus 技能按需检索框架](https://huggingface.co/papers/2611.38132) ⭐️ 6.0/10

2026年12月1日Hugging Face每日论文栏目公开Skill-Venus面向LLM Agent的技能搜索框架，该条目获得51次upvote。该框架通过元技能实现Agent在执行任务过程中动态按需检索、加载外部技能，解决传统技能搜索仅依赖初始用户请求、无法适配执行中动态能力需求的痛点：Agent可通过该元技能自主生成当前步骤的检索query、检查候选技能、加载适配项，并在出现新需求时重复检索流程。当前公开内容仅为论文摘要片段，无性能对比、评测结果或实现细节，无法评估实际落地价值。

rss · Hugging Face Daily Papers · Dec 1, 00:00

**「为什么重要」** 该框架提出的元技能按需检索范式，与LLM Agent编排、工具链能力扩展直接相关，填补了现有技能搜索无法适配执行动态需求的空白。但当前无公开性能数据，实际落地价值尚未得到验证。

**「可关注」** 可关注：现有Agent技能检索链路普遍依赖初始请求静态匹配，动态按需检索范式的落地成本与效果验证仍待公开数据支撑。

**Tags**: `#orchestration`, `#tool-use`, `#agent-skill-management`

---

<a id="item-agent-engineer-7"></a>
### [IBM Granite Docling V2 发布](https://huggingface.co/blog/ibm-granite/granite-docling-v2-compact-vision-language-models) ⭐️ 5.8/10

IBM 2026-11-30 发布 Granite Docling V2，含 500M 与 2B 两个开源视觉-语言模型，用于端到端文档转换。500M 模型在单 GPU 上速度达 18.49 页/秒，2B 模型在十个文档转换基准上声称准确率最高。两者均以 Apache 2.0 协议开源，输出 DocLang 格式，可转为 Markdown、HTML 或 JSON。材料未提供具体基准分数、TTFT 或与 coding agent harness 集成的技术细节，且内容经截断。

rss · Hugging Face Blog · Nov 30, 15:10

**「为什么重要」** 文档结构化输出对 RAG 与 agent 管道有潜在价值，但当前材料缺乏可验证的性能指标与集成细节，无法判断对现有工具链的实际影响。

**「可关注」** 可关注：模型提供 watsonx 专属 Flash 版本，但未公开独立 serving 的 TTFT 或吞吐数据，难以评估自托管 agent 管道的集成成本。

**Tags**: `#toolchain`

---

<a id="item-agent-engineer-8"></a>
### [NVIDIA AutoFA 失败分析预览](https://huggingface.co/blog/nvidia/autofa) ⭐️ 5.8/10

2026-11-30，Hugging Face Blog 发布 NVIDIA AutoFA 预览文章，介绍开源失败分析工具思路。AutoFA 分上下两层：上层用 Scale AI 分类体系给已知失败归因（模型 / harness / 任务），下层通过自动化研究循环从轨迹中发现未知模式并生成 Python 检测器。文章给出两个案例：CharXiv 上模型因训练数据缺少“无答案”而养成答案惯例偏差（占 CharXiv 失败 21%）；DeepSWE 上 GLM-5.3 自行发明负索引赋值禁令（占其失败 9/35）。初步运行于 BabyVision、ChartMuseum、CharXiv、ChartQA Pro，显示 55% 失败始于图像误读，8% 为任务或评分器缺陷。当前文本仅为预览性质，未提供代码、完整结果或底层发现机制细节。

rss · Hugging Face Blog · Nov 30, 13:56

**「为什么重要」** 评估分数只报失败不报原因，修复方向依赖人工猜测。AutoFA 试图把失败模式变成可跨 checkpoint 复现的检测器，若落地可降低 harness 工程师的归因成本。但本文仅为概念预览，未公开工具链或实证数据，实际效果尚未证实。

**「可关注」** 可关注：AutoFA 用可执行 Python 检测器替代静态标签，使失败模式可跨 checkpoint 追踪，但上层 taxonomy 与下层发现存在覆盖边界，工程上需明确两者互斥或叠加规则。

**Tags**: `#eval`, `#harness`

---

<a id="item-agent-engineer-9"></a>
### [27B 2-bit GGUF 模型上 HF trending](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF) ⭐️ 5.5/10

Hugging Face 于 2026-12-01 将 prism-ml/Ternary-Bonsai-2.5-27B-GGUF 加入 trending 列表（trendingScore=840，likes=1043）。该模型为 27B 参数的 2-bit ternary 量化 GGUF 文本生成模型，针对 llama.cpp 的 on-device 推理优化，支持 CUDA 与 Metal。当前 listing snippet 未包含技术性能细节、基准测试或评估结果，无法从材料中验证其实际推理质量或与 baseline 的量化损失对比。

rss · Hugging Face Trending Models · Dec 1, 11:25

**「为什么重要」** 该模型代表 2-bit ternary 量化在 27B 规模上的 on-device 部署尝试，若实际可用，可降低 coding agent 本地运行的内存门槛。但材料未提供 perplexity、推理速度或任务完成率等可验证指标，其实际价值仍需访问模型页面确认。

**「可关注」** 可关注：27B 模型压缩至 2-bit ternary 后，llama.cpp 在消费级硬件上的实际显存占用与代码生成任务保真度，需等待社区 benchmark 验证。

**Tags**: `#harness`, `#coding-agent`, `#quantization`, `#on-device-inference`

---

## AI Daily

<a id="item-ai-daily-1"></a>
### [GitHub Copilot 代码评审 tiers 更新](https://github.blog/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/) ⭐️ 7.8/10

GitHub 更新 Copilot 代码评审 tiers，新增面向高 stakes PR 的 Max tier，同时重构 Lite、Balanced tier，采用多小模型互补独立代理替代单大模型方案。关键数据：在 ReviewBench 测试中，每 PR 3 美元预算下，混合 GPT-6.1 Sol 与 Claude Opus 5.5 的模型组合比单模型重复跑的关键 bug 召回率高 4.9 个百分点（从 61.3% 提升至 66.2%）；独立代理召回率符合公式 1-\(1-p\)^n，p=0.6 时 3 次独立运行召回率达 94%，但同模型重复跑超过 3 次会出现收益递减。评审结果聚合采用投票（单次 LLM 调用，低成本）和代理聚合（agent reconcile，高成本高精准）两种策略，平衡速度、成本与准确率。

rss · GitHub Blog · Nov 30, 17:30

**「为什么重要」** 该方案在固定成本约束下同时提升了 AI 代码评审的漏检控制与误报过滤能力，多模型互补的思路突破了单模型家族的能力边界限制，新增的 Max tier 也为高风险 PR 提供了更严格的评审选项。

**「可关注」** 可关注：多互补小模型代理聚合在固定成本下比单大模型重复跑的关键 bug 召回率更高，同模型重复跑超过 3 次会出现收益递减。

**Tags**: `#product`, `#model`, `#lab`, `#industry`

---

<a id="item-ai-daily-2"></a>
### [GitHub PVR 2026 前8月提交量破 8.5 万](https://github.blog/security/vulnerability-research/private-vulnerability-reporting-is-reshaping-open-source-security-on-github/) ⭐️ 6.8/10

GitHub 官方博客披露，2026 年 1 至 8 月共收到 85520 份私有漏洞报告（PVR），为 2025 年全年总量的 8.4 倍。截至 2026 年 8 月底，共有 189.16 万个近 6 个月活跃的符合条件的公共仓库开启了 PVR 功能，2026 年前 8 个月新增开启仓库数较 2025 年全年增长 40.2%。维护者分流速度未跟上报告增速，待分流报告占比从 2025 年底的 28.5% 升至 2026 年 8 月底的 37.6%。

rss · GitHub Blog · Nov 30, 16:00

**「为什么重要」** PVR 是开源漏洞私密披露的核心渠道，其爆发式增长既印证开源安全关注度提升，也暴露了维护者分流能力不足的行业共性瓶颈。

**「可关注」** 可关注：PVR 开启率与仓库星数正相关，10k+ 星仓库开启率达 36.8%；且 2026 年 1 至 8 月 PVR 来源的已发布安全公告中，78.1% 包含 CVSS 评分，完整率比其他公告高 15.1 个百分点。

**Tags**: `#security`, `#open-source`, `#product`, `#github`, `#industry`

---

<a id="item-ai-daily-3"></a>
### [腾讯 JetSpec++ 投机解码提速40%](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651077389&amp;idx=3&amp;sn=1da4ce6e26c108ec5f8ee54c6f864afe) ⭐️ 5.5/10

腾讯发布投机解码方案 JetSpec++，基于块并行草稿模型 DFlash 思路演进，将草稿生成移出关键路径，通过前瞻模块预判目标模型输出，让草稿模型在目标模型验证的窗口期内预生成并多轮修正下一轮候选 token。在 Qwen3-8B 模型与 MATH-500 基准测试中，其单请求解码速度达 1,361 tok/s，为自回归解码的 7.45 倍，较同双 GPU 配置的 DeepSeek DSPark 提速约 40%；权重与激活采用 NVFP4 量化后速度可达 4,117 tok/s，全流程输出均经目标模型验证，无精度损失。

rss · 机器之心 · Dec 1, 03:36

**「为什么重要」** 投机解码是当前大模型推理加速的主流方向，JetSpec++ 绕过草稿模型的关键路径限制，为 Agent 高频调用场景的延迟与成本优化提供了新路径。

**「可关注」** JetSpec++ 的前瞻模块不依赖草稿模型内部实现，DFlash、DSpark 等现有并行草稿方案可直接接入复用。

**Tags**: `#model`, `#lab`, `#industry`, `#product`

---

<a id="item-ai-daily-4"></a>
### [组织 AI 差距：小团队 10-100 倍生产力](https://www.oneusefulthing.org/p/the-organizational-ai-gap) ⭐️ 5.0/10

Ethan Mollick 援引跨行业高管访谈称，采用 AI 的 2-3 人小团队已实现 10-100 倍生产力提升，能快速完成数十人团队数月的工作，但引发组织协调困境与部门间冲突。他指出 AI 当前仍是单人技术：万名员工各配 AI 仅等于万个独立账户，无组织协同优势；与此同时，AI 能力曲线持续陡峭上升（如最新模型数周内证明黎曼猜想）。文章提出 multiplayer AI 的 2x2 分类框架，并分析 AI 作为队友等模式在社交规则理解、层级互动、团队忠诚度方面的局限。

rss · One Useful Thing · Nov 30, 22:03

**「为什么重要」** 当 AI 能力曲线陡峭上升时，组织协调滞后已成为核心瓶颈。这篇文章提供了可操作的分类框架，帮助理解如何从单人 AI 使用转向组织级 multiplayer AI。

**「可关注」** 可关注：团队级 AI 需预设角色与交互规则（如默认静默、举手发言），避免因社交规则理解不足引发协调成本。

**Tags**: `#industry`, `#policy`

---

## AI Deals

<a id="item-ai-deals-1"></a>
### [CloudCone 2026 黑五加场 VPS 年付 11.99 美元起](https://www.appinn.com/cloudcone-cyber-monday-2026/) ⭐️ 8.0/10

你看到的内容可能由第三方 AI 基于小众软件文章提炼总结而成，可能与原文真实意图存在偏差。不代表小众软件观点和立场。请&lt;a href=&quot;https://www.appinn.com/cloudcone-cyber-monday-2026/&quot; target=&quot;\_blank&quot;&gt;点击链接阅读原文&lt;/a&gt;细致比对和校验。&lt;br /&gt;&lt;br /&gt;CloudCone 推出 2026 网络星期一洛杉矶 VPS 促销，年付 11.99 美元起，共三款套餐，最低档剩余 204 台先到先得，三档均支持活动价续费；购买需先注册账户再充值，支持支付宝自动换算人民币，促销套餐不可升级或更换。

rss · 小众软件 · Nov 30, 11:44

**「为什么重要」** 当前最低档仅剩 204 台库存，先到先得，且三档均支持活动价续费，适合有轻量 VPS 需求的用户及时入手。

**「可关注」** 可关注：11.99 美元档配备 40 GB SSD 缓存盘，容量高于 23.99 美元纯 SSD 档，但缓存盘性能稳定性弱于纯 SSD，不适合生产环境或高负载场景。

**Tags**: `#promo`, `#limited-free`, `#vps`

---