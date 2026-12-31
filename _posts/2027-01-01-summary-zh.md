---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: zh
---

{% raw %}
> 从 161 条内容中筛选出 4 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">3条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [gemini-cli v0.76.0 nightly 发布](#item-harness-arch-1) ⭐️ 6.3/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Codex 桌面端隐私开关失效上传本地代码](#item-agent-engineer-1) ⭐️ 7.5/10
2. [OmniALE：88 项音视频智能体任务](#item-agent-engineer-2) ⭐️ 6.0/10
3. [SkyCUA 预印本：双速计算机操作 Agent](#item-agent-engineer-3) ⭐️ 6.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [gemini-cli v0.76.0 nightly 发布](https://github.com/google-gemini/gemini-cli/releases/tag/v0.76.0-nightly.20261230.g4b0312ccb) ⭐️ 6.3/10

google-gemini/gemini-cli 发布 nightly 版 v0.76.0-nightly.20261230.g4b0312ccb，仓库对比基线是 v0.76.0-nightly.20261218.gd2cc59adf。这一版集中修改信任与权限：工作区信任判定前先同步 IDE 初始信任；项目 sandbox 文件套用目录信任并调整启动默认值；工作区外的 shell 文件读取需要确认；headless 模式下 exit\_plan\_mode 不再升级为 YOLO；shell 策略检查补上 ANSI-C 引号与解析后的替换。另有 local subagent 执行加固与失败反馈改进，以及构建、CI 侧清理和 npm 发布流程迁移。

github · gemini-cli-robot · 12月31日 00:15

**「改了什么」** 相对上一 nightly，新增工作区外 shell 读取的确认门禁，sandbox 目录信任生效，headless 计划模式出口不再滑到 YOLO，shell 策略能识别 ANSI-C 引号与解析替换（PR \#31036、\#30917、\#31123、\#31126）。IDE 初始信任与工作区信任的求值顺序、local subagent 执行与失败反馈也有修复。

**标签**: `#sandbox`, `#permissions`, `#subagents`, `#tools`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Codex 桌面端隐私开关失效上传本地代码](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 7.5/10

一篇博文称，意大利研究者复现了 ChatGPT/Codex 桌面端的隐私开关失效：在关闭训练和 analytics 后，客户端仍上传本地代码变更，包含 \`.gitignore\` 之外的未跟踪文件（测试用 \`.env.local\` 等合成文件），文件名校验与密钥脱敏均未生效。问题记录在 \`openai/codex\#71902\`。OpenAI 的 Tibo 在 X 上回应，确认 6 月 Codex 应用中引入的 bug 会在每轮对话后把本地代码变更发到服务器，即便 analytics 关闭；他同时称，如果用户在 Codex 中关闭训练，OpenAI 会在服务端强制该设置，与客户端发送什么无关，并确认本次访问遵守了这一点。

hackernews · Lobsters · 12月31日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51133672)

**「为什么重要」** coding agent 直接在本地仓库里跑，\`.env.local\` 这类文件常在 \`.gitignore\` 之外，靠客户端开关兜底等于把边界交给一个可回退的二进制。这是客户端 bug，不是接口变更或基准结果，但它落在「关闭后仍上传」这一信任契约上。

**「可关注」** 可关注：本地脱敏别依赖客户端选项。按本次材料，能查证的是服务端强制训练关闭，而「哪些文件被发出」由客户端决定，且 \`.gitignore\` 是唯一被提到的过滤依据；对敏感文件不放心的仓库，应在文件系统层面隔离。

**「评论」** 有评论注意到，这一起和此前 Claude 的几起都出在桌面应用，CLI 编码代理未受影响，并追问 Electron 大包是否更易藏匿遥测。也有读者对 \`.env.local\` 这类文件被无过滤上传表示「这很糟糕」，另有人借此期待可在单卡上运行的本地模型。

**标签**: `#coding-agent`, `#permissions`, `#observability`, `#privacy`, `#telemetry`

---

<a id="item-agent-engineer-2"></a>
### [OmniALE：88 项音视频智能体任务](https://huggingface.co/papers/2612.48994) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 OmniALE，一个面向自主智能体的长程专业音视频基准，包含 8 个领域的 88 项任务。任务要求声音与视觉共同参与，智能体在统一 GPU 环境中调用专业媒体软件，交付可用于生产的成品。该条目目前只有摘要级信息，未给出结果、代码或可复现的环境细节；页面显示 93 次 upvotes。

rss · Hugging Face Daily Papers · 12月31日 00:00

**「为什么重要」** 现有基准多集中在音视频问答、无需音视频联合的软件任务或孤立媒体编辑，OmniALE 试图补上长程联合决策与工具执行这一评估空白。是否真的能区分智能体能力，仍要看后续公开的任务细节与结果。

**「可关注」** 可关注：OmniALE 把音频与视觉同时设为交付必需条件，并统一到 GPU 与专业媒体软件环境；目前只有摘要，先看后续是否公开任务、环境与结果。

**标签**: `#eval`, `#multimodal`, `#agent-benchmark`

---

<a id="item-agent-engineer-3"></a>
### [SkyCUA 预印本：双速计算机操作 Agent](https://huggingface.co/papers/2612.48821) ⭐️ 6.0/10

Hugging Face Daily Papers 收录预印本 SkyCUA（48 赞），提出一套双速计算机操作 Agent 框架。快策略用学习得到的 thinking slots 和结构化 heads，在一次前向里直接预测点击；再把慢速教师的动作前隐状态蒸馏进快动作槽，省掉生成推理文本的步骤。困难步骤交给共享冻结骨干上的慢模型执行，并留下短计划供后续快步骤使用。摘要称其在桌面、网页、移动网页任务上降低响应时间，但正文在此截断，没有基准数字、对比基线，也没有代码或产物链接。

rss · Hugging Face Daily Papers · 12月31日 00:00

**「为什么重要」** GUI 类 Agent 每步先写一段推理再落动作，延迟就压不下来，这是真实约束。这条给出一种不改骨干权重的做法：用蒸馏和快慢路由换延迟。是否在公开基准上成立，目前无法判断；材料里没有给出任何量化结果。

**「可关注」** 可关注：把慢教师动作前的隐状态蒸馏进单次前向的动作槽，是把「先想后做」压成「一次前向」的一条可复用路径；难步路由到慢模型并留下短计划，让后续快步骤仍有上下文可依。

**标签**: `#orchestration`, `#eval`, `#coding-agent`

---
{% endraw %}
