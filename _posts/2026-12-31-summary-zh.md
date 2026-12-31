---
layout: default
title: "Horizon Summary: 2026-12-31 (ZH)"
date: 2026-12-31
lang: zh
---

{% raw %}
> 从 177 条内容中筛选出 6 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">3条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-ai-deals"><span class="ah-toc-name">AI 羊毛</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [gemini-cli 夜间版权限与沙箱收紧](#item-harness-arch-1) ⭐️ 6.8/10
2. [OpenCode Rust 客户端预览 11](#item-harness-arch-2) ⭐️ 6.8/10
3. [agents 0.39.0 发布](#item-harness-arch-3) ⭐️ 5.8/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [DECAF：预算约束下的动态 Agent 规划](#item-agent-engineer-1) ⭐️ 6.0/10

**[AI 日报](#sec-ai-daily)**
1. [Sand.ai 开源 MAGI-2 视频模型](#item-ai-daily-1) ⭐️ 5.0/10

**[AI 羊毛](#sec-ai-deals)**
1. [Korgino 送 30 个终身 License](#item-ai-deals-1) ⭐️ 7.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [gemini-cli 夜间版权限与沙箱收紧](https://github.com/google-gemini/gemini-cli/releases/tag/v0.76.0-nightly.20261230.g4b0312ccb) ⭐️ 6.8/10

google-gemini/gemini-cli 发布夜间版 v0.76.0-nightly.20261230.g4b0312ccb，基线为 12 月 18 日的 nightly。改动集中在权限与沙箱：folder trust 应用到项目 sandbox 文件，工作区外 shell 文件读取需确认，headless 下 exit\_plan\_mode 不再升级为 YOLO，shell 策略检查补齐 ANSI-C 引用与解析后替换的识别。发布说明只有 PR 标题，没有实现细节、配置语义或破坏性变更说明。

github · gemini-cli-robot · 12月31日 00:15

**「设计要点」** 权限模型把信任判定前移到启动阶段：先同步初始 IDE 信任状态，再评估 workspace trust，避免顺序错位跳过检查。子代理执行单独加固并改进失败反馈。沙箱侧把 folder trust 覆盖到项目 sandbox 文件并调整启动默认值。

**「改了什么」** 相对 nightly.20261218，新增工作区外 shell 读取的确认拦截、headless 模式禁止 exit\_plan\_mode 提权到 YOLO、项目 sandbox 文件受 folder trust 约束。另有构建清理 bundle/、E2E 工作流权限与 fork 门控加固、npm 发布流程迁移到 OSS Exit Gate。

**标签**: `#sandbox`, `#permissions`, `#subagents`, `#runtime`

---

<a id="item-harness-arch-2"></a>
### [OpenCode Rust 客户端预览 11](https://github.com/anomalyco/opencode/releases/tag/cli-rs-v0.1.0-preview.11) ⭐️ 6.8/10

\`opencode-native\` 发布 \`cli-rs-v0.1.0-preview.11\`。这是 OpenCode 用 Rust 写的终端客户端，界面和操作沿用 \`opencode\` TUI，复用同一 server，安装包内置 \`opencode 2.7.0\`。本次更新集中在登录与接入引导、TUI 侧线程兼容、CLI 与插件修复、ACP 与生成 API 同步，属于 preview 阶段增量。官方只在 Linux x64 实际运行，macOS、Windows 与 arm64/musl 仅做 CI 构建和签名验证，未逐平台交互测试。

github · github-actions\[bot\] · 12月30日 21:05

**「设计要点」** \`opencode-native\` 用 Rust 实现 TUI，复用同一 OpenCode server 与现有会话、设置和后台服务；安装包内置 server，两个客户端可随时切换。

**「改了什么」** 相对 \`0.1.0-preview.10\`，登录与接入引导改进：连接选择器、设备授权、\`Recommended\` OAuth 徽章、浏览器自动打开、Claude Agent 设置对话框和就绪检查，并修复 Go 升级结算竞态。TUI 支持回复文本先于同步骤工具展示、保留文件改动回退消息、侧线程 \`/btw\` 与 \`/side\` 别名，并把内置 \`opencode\` 从 2.6.7 升到 2.7.0。

**标签**: `#runtime`, `#mcp`, `#tools`

---

<a id="item-harness-arch-3"></a>
### [agents 0.39.0 发布](https://github.com/cloudflare/agents/releases/tag/agents%400.39.0) ⭐️ 5.8/10

cloudflare/agents 发布 0.39.0，新增对 Pi 1.12 和 capnweb 0.13 的兼容，并在 \`ai.decision\(\)\` 中加入 Clef 2 与 Clef Omni。该接口可提示这两个模型 id，允许发送超过四张图片，Clef Omni 还接受音频和视频。此版本移除 \`agents/schedule\`、四个旧 ai-chat 导入路径和 \`agents/experimental/webmcp\`，并修复 Workers AI 回复在未设 \`maxTokens\` 时停在 256 token、语音转写丢句以及聊天响应处理问题。升级前需按升级说明完成破坏性迁移。

github · github-actions\[bot\] · 12月30日 14:50

**「改了什么」** 与上一版相比，0.39.0 接受 Pi 1.12 和 capnweb 0.13，\`ai.decision\(\)\` 增加 Clef 2 与 Clef Omni（支持超过四张图片，Omni 支持音频和视频）。同时移除 \`agents/schedule\`、四个旧 \`agents/ai-\*\` 导入路径和 \`agents/experimental/webmcp\`，并修复 Workers AI 输出上限、语音转写与聊天响应处理。

**标签**: `#runtime`, `#tools`, `#harness`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [DECAF：预算约束下的动态 Agent 规划](https://huggingface.co/papers/2612.47551) ⭐️ 6.0/10

Hugging Face Daily Papers 收录 DECAF，一种在单一预算下协调 Agent 规划与执行的方法：先为执行预留资金，再扩展计划图，为可行路径定价，并在进度明显低于预测时请求修复。作者在五个基准上对比同等调参预算下选出的基线，控制器只能看到公开任务、观测和自身历史，每次在线调用都计入成本。DECAF 花费更少，四个基准上原生成功率提升，第五个持平；在不设上限的另一次对比中，相对固定宽度 TAPE，平均准确率高 4.2 分，token 成本为其 0.65 倍。另有 100 次 AppWorld 决策的 replay 用于说明选择性修复的作用。目前仅有摘要，无代码、详细方法与可复现产物，HF 点赞数为 0。

rss · Hugging Face Daily Papers · 12月31日 00:00

**「为什么重要」** Agent harness 里规划开销与执行预算共用一份配额，搜索路径本身会挤占执行额度。DECAF 把预留、定价、限额修复放进同一预算框架，并给出可比的成本—准确率数字，但涨幅属于增量级别，且缺少实现细节可供验证。

**「可关注」** 可关注：把「搜索与执行共享预算」写进 harness 的成本记账，并记录失败决策的 replay 日志，用来判断修复触发点是否有效。

**标签**: `#orchestration`, `#eval`, `#harness`, `#observability`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Sand.ai 开源 MAGI-2 视频模型](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651084024&amp;idx=1&amp;sn=5ad4d020dd93269779be1b3c017ad01c) ⭐️ 5.0/10

12 月 29 日，Sand.ai 开放 MAGI-2 基础模型权重和推理代码，并在 GitHub 和 Hugging Face 提供仓库地址。据机器之心报道，该模型有 4800 亿参数，单次推理激活约 270 亿参数，BF16 精度下主模型权重约 965 GB，支持多模态参考与音画同步生成。与 8 月的预览版（约 1140 亿参数）相比，正式版参数规模扩大到四倍以上，预训练数据扩至 4 万亿 token。文章给出的 Artificial Analysis 四项视频盲测平均 Elo 从 998.5 升到 1150.3，并称 11 月 25 日发布后连续十余天位居有声图生视频榜首、截至 12 月 28 日仍列第七；这些数字来自 Sand.ai 的统计，尚无第三方复核，文章也未说明许可证条款。

rss · 机器之心 · 12月30日 04:00

**「为什么重要」** 数千亿参数、能改能续训的视频基础模型选择仍然有限，而视频推理加速、解码器精简这类研究需要进入模型内部，仅靠 API 难以完成。此前，Sand.ai 曾开源 MagiAttention，以解决多卡忙闲不均；该组件后来被英伟达集成，也被 MiniMax 用于训练 M4。

**「可关注」** 可关注：权重约 965 GB，单次推理仅激活约 270 亿参数，因此可在该模型上复现解码器精简、算子优化与音画同步评测。不过，前面提到的 Elo 与榜首名次都来自厂商自述，许可证和基准细节仍需以官方仓库为准。

**标签**: `#model`, `#open-source`, `#industry`

---

## AI 羊毛
{: #sec-ai-deals .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-deals" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-deals-1"></a>
### [Korgino 送 30 个终身 License](https://www.v2ex.com/t/1268781#reply71) ⭐️ 7.0/10

独立开发者 irvinglove 在 V2EX 为 Mac 原生翻译工作台 Korgino 放出 30 个终身 License 激活码，码直接列在帖中，需到购买页兑换。每码可绑 3 台 Mac，超出后最先绑定的机器会被踢掉，也可自行解绑。产品用纯 Swift（AppKit + SwiftUI，无 Electron）写成，支持 40+ AI 服务与 Ollama 离线运行，含双路会议实时双语字幕、Fn 按住语音输入、连按三下空格就地翻译、划词翻译与 SecretCover 发出前本地脱敏。作者称公证包版本已正式上架，无遥测无统计；码兑完可在帖中留邮箱。

rss · V2EX Hot · 12月30日 06:46

**「为什么重要」** 激活码公开列在帖子里，先到先得，没有抽奖环节。终身授权不限时长，每码覆盖 3 台 Mac，多机党可以直接兑。

**「可关注」** 可关注：帖子未说明已兑出多少，码可能已被领完；绑定按先到先得覆盖，换机前先在账号页解绑。

**标签**: `#promo`, `#limited-free`, `#license-giveaway`

---
{% endraw %}
