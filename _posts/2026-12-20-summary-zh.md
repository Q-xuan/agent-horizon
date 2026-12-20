---
layout: default
title: "Horizon Summary: 2026-12-20 (ZH)"
date: 2026-12-20
lang: zh
---

{% raw %}
> 从 159 条内容中筛选出 2 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">1条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">1条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [pydantic-ai v2.83.0 发布](#item-harness-arch-1) ⭐️ 6.3/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [Qwen4-35B-A3B 上 HF 趋势榜](#item-agent-engineer-1) ⭐️ 5.5/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [pydantic-ai v2.83.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.83.0) ⭐️ 6.3/10

pydantic-ai 发布 v2.83.0，release notes 主要是一批面向 agent harness 的增量：guardrail、权限、workspace、沙箱与能力决策经 \`ctx.instrumentation\` 记录成 span，guardrail span 走共享 telemetry helper 并标出判定 guard（\#14249）。\`ManagedPrompt\` 新增 \`InstructionPart\(on\_change=&\#x27;append&\#x27;\)\` 的追加形态；durable engine 重放 orchestrator 代码时，\`CodeMode\` 的 \`max\_duration\_seconds\` 被忽略会触发告警（\#15524）。\`GoogleInteractionsModel\` 把对话中途的系统提示作为 \`system\_input\` 步骤发给 Gemini 4（\#16267）；Pax 的 \`auto\` 权限可用 harness 的 \`Permissions\(review=...\)\` 向本轮模型询问规则未决的调用（\#16458）。原文 release notes 在 Bug Fixes 列表处截断，后半部分不可见。

github · dsfaccini · 12月19日 13:25

**「设计要点」** 能力树一侧补了 \`AbstractAgent.effective\_root\_capability\` 表示 \`override\(\)\` 后生效的树，\`CapabilityState\` 提供按 run 的类型化状态，\`on\_activate\`/\`on\_deactivate\` 钩子对运行中加载的能力也会触发。运行中加载的插件按 deferred capability group 处理，指令改为追加而非重写 prompt 前缀；\`Workspace.read\_file\` 把文件读成 \`BinaryContent\`，\`AskUser\` 与 \`HandleDeferredToolCalls\` 可在 Hatchet durable task 里持久等待。

**「改了什么」** 本版新增 \`ClaudeAgentModel\`（经 Claude Code 跑 Pydantic AI agent）、\`Transcriber\` 与 \`TranscriptionModel\` 批量语音转写、\`Agent37Sandbox\` 持久 workspace、\`StatePart\` 与 \`get\_state\(\)\` 钩子；\`Permissions\`、\`PlanMode\`、\`DetectLoops\`、\`ToolBudgets\`、\`Memory\`、\`Skills\` 等决策 span 接入 \`ctx.instrumentation\`，\`ToolOutputLimits\` 截断结果和 workspace 调用也会出现在 trace 里。

**标签**: `#runtime`, `#tools`, `#permissions`, `#planning`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [Qwen4-35B-A3B 上 HF 趋势榜](https://huggingface.co/Qwen/Qwen4-35B-A3B) ⭐️ 5.5/10

Hugging Face 趋势榜出现 Qwen/Qwen4-35B-A3B，trendingScore 1157，likes 10752。页面标签包含 image-text-to-text、qwen4\_moe、transformers、safetensors、eval-results、endpoints\_compatible、deploy:azure，许可证为 Apache-2.0。材料未给出基准成绩、上下文长度、工具调用或编码评测、架构细节和发布说明，因此它是否为新发布的开源多模态 MoE 尚待官方公告或完整模型卡确认。

rss · Hugging Face Trending Models · 12月20日 01:38

**「为什么重要」** 若确为新发布的开源多模态 MoE，会进入 agent 构建者的选型视野。当前只有热度与标签，缺评测与配置参数，还不足以判断实际能力。

**「可关注」** 可关注：等完整模型卡补齐上下文长度、工具调用与编码结果，再决定是否纳入评测。

**标签**: `#model-release`, `#multimodal`, `#moe`, `#open-weights`

---
{% endraw %}
