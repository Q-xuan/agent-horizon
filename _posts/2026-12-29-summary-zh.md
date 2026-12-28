---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: zh
---

{% raw %}
> 从 154 条内容中筛选出 10 条重要资讯。

<nav id="ah-toc" class="ah-toc" aria-label="目录"><span class="ah-toc-title">目录</span><ul><li><a href="#sec-harness-arch"><span class="ah-toc-name">Harness 架构</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-agent-engineer"><span class="ah-toc-name">Agent 工程师日报</span><span class="ah-toc-count">4条</span></a></li><li><a href="#sec-ai-daily"><span class="ah-toc-name">AI 日报</span><span class="ah-toc-count">2条</span></a></li></ul></nav>

---

**[Harness 架构](#sec-harness-arch)**
1. [pydantic-ai v2.85.0 发布](#item-harness-arch-1) ⭐️ 7.3/10
2. [FastMCP v4.2.12 发布](#item-harness-arch-2) ⭐️ 5.5/10
3. [Agent Lightning 1.0 重构](#item-harness-arch-3) ⭐️ 5.5/10
4. [claude-code-action 触发与鉴权](#item-harness-arch-4) ⭐️ 5.0/10

**[Agent 工程师日报](#sec-agent-engineer)**
1. [SteerGen 提出 WO-TDL 策略语言](#item-agent-engineer-1) ⭐️ 6.0/10
2. [Talk2Switch 语音任务切换基准](#item-agent-engineer-2) ⭐️ 5.5/10
3. [Obs2Act：工具与任务记忆共同进化](#item-agent-engineer-3) ⭐️ 5.5/10
4. [Basil 1B：块扩散语言模型训练](#item-agent-engineer-4) ⭐️ 5.5/10

**[AI 日报](#sec-ai-daily)**
1. [Gemini 4 数学能力设限](#item-ai-daily-1) ⭐️ 5.0/10
2. [CoCoder 提出依赖感知分工](#item-ai-daily-2) ⭐️ 5.0/10

---

## Harness 架构
{: #sec-harness-arch .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-harness-arch" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-harness-arch-1"></a>
### [pydantic-ai v2.85.0 发布](https://github.com/pydantic/pydantic-ai/releases/tag/v2.85.0) ⭐️ 7.3/10

pydantic-ai 发布 v2.85.0。新增 DurableTraits.deferred\_replay\_patches，在 run 启动时询问按需加载的能力；DynamicWorkflow 和 RepoContext 的 run 作用域部分可通过 lifetime=&\#x27;run&\#x27; 跨 compaction 保留；defer\_loading=True 的 SubAgents 可用任务控制，MCP\(include\_skills=True\) 可把 MCP server 技能作为延迟能力。修复项包括父 run 用量限制应用到自带 usage\_limits 的子代理、失败 run 已保存的请求不再重复投递入队内容。发布说明仅为条目式 changelog，未给实现路径和破坏性变更说明。

github · dsfaccini · 12月28日 17:07

**「设计要点」** 运行时把能力加载、状态保留和子代理控制挂到运行作用域：延迟能力在 run 启动时登记回放补丁，compaction 后保留 run 级组件，延迟加载的子代理继续接入任务控制。MCP server 技能通过 MCP\(include\_skills=True\) 作为延迟能力提供。

**「改了什么」** 相对上一版，新增延迟能力回放补丁、run 作用域组件跨 compaction 保留、延迟加载子代理的任务控制，以及 MCP server 技能的延迟能力入口。修复父 run 用量限制覆盖子代理、失败 run 请求重复投递等问题。

**标签**: `#runtime`, `#subagents`, `#mcp`, `#memory`

---

<a id="item-harness-arch-2"></a>
### [FastMCP v4.2.12 发布](https://github.com/PrefectHQ/fastmcp/releases/tag/v4.2.12) ⭐️ 5.5/10

FastMCP 发布 v4.2.12，属补丁级更新，含 OAuth 安全修复与一项破坏性变更。客户端把 refresh token 与签发它的 token endpoint 一起保存，只向原端点回发；4.2.10 及更早保存的登录，以及 4.2.11 保存的登录，升级后仍需重新登录或设置 \`issuer=\`。工具、资源或 prompt 的参数若只来自 FastAPI 的 \`Depends\(function\)\`，现在注册即失败，需改用 \`fastmcp.dependencies\` 的 \`Depends\` 或移除。新增 \`JWTVerifier\(algorithms=\[...\]\)\` 多算法支持与 \`AWSCognitoMCPProvider\`。

github · github-actions\[bot\] · 12月28日 22:05

**「改了什么」** 相对上一版：HTTP 服务收到 SIGTERM 或 Ctrl+C 后先等 lifespan 清理完成；\`enable\(\)\`、\`disable\(\)\` 和 \`ctx\` 对应方法不再忽略空集合，空过滤不匹配任何组件。代理为共享后端的客户端隔离日志、进度和输入请求，重叠调用时丢弃日志并拒绝输入请求；未声明能力的输入请求改为返回 \`-32021\`；OpenAPI 输出校验保留 tagged union 变体的必填字段。

**标签**: `#mcp`, `#permissions`, `#tools`, `#runtime`

---

<a id="item-harness-arch-3"></a>
### [Agent Lightning 1.0 重构](https://github.com/microsoft/agent-lightning) ⭐️ 5.5/10

microsoft/agent-lightning 出现在 GitHub Trending，项目定位为 3,500 行的轻量 agentic RL 框架，用真实 harness 训练 agent，采用 MIT 许可。README 写 v1.0 已完全重构，早于 v1.0 的版本放在单独分支；2026/11 的 Score Centering 示例面向数学推理，提供 GRPO 与 score centering 预设、INT8 推理，以及 INT4 Attention。所给材料仅到 README 摘要，没有发布说明、代码路径或架构细节。

rss · GitHub Trending Daily · 12月28日 23:00

**标签**: `#eval`, `#tools`, `#runtime`

---

<a id="item-harness-arch-4"></a>
### [claude-code-action 触发与鉴权](https://github.com/anthropics/claude-code-action) ⭐️ 5.0/10

\`anthropics/claude-code-action\` 进入 GitHub 每日 trending。这是一个通用 Claude Code Action，在 PR 和 issue 里回答问题、提交代码改动。触发时机由工作流上下文判断：@claude 提及、issue 指派，或带显式 prompt 的自动化任务。鉴权支持多条路径：Anthropic 直连 API（API key 或 workload identity federation）、Amazon Bedrock、Google Vertex AI、Microsoft Foundry。仓库页面只有 README 级概述，没有版本号、release note 或实现细节。

rss · GitHub Trending Daily · 12月28日 23:00

**「设计要点」** 激活判定放在 workflow 上下文层，鉴权按云厂商切换，同一个 action 可走 Anthropic 直连或 Bedrock、Vertex AI、Microsoft Foundry。

**标签**: `#tools`, `#permissions`

---

## Agent 工程师日报
{: #sec-agent-engineer .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-agent-engineer" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-agent-engineer-1"></a>
### [SteerGen 提出 WO-TDL 策略语言](https://huggingface.co/papers/2612.39241) ⭐️ 6.0/10

Hugging Face Daily Papers 收录论文 SteerGen，提出声明式策略语言 write-once temporal data logic（WO-TDL），用来表达多工具调用任务中动作顺序与数据值关系。论文指出，现有 guardrails 常在拦截动作后缺少纠正指引，模型容易重复错误或放弃任务；WO-TDL 意在让策略在被拒动作上给出可执行的纠正反馈。当前只看到截断摘要和 15 个赞，没有仓库、基准数字或对比结果。

rss · Hugging Face Daily Papers · 12月28日 00:00

**「为什么重要」** 对做 agent harness 和 guardrail 的人，这篇论文把重点从「拦截错误」转向「拦截后如何纠偏」。收益是否成立，仍要看全文。

**「可关注」** 可关注：多工具调用里，拒绝动作时返回什么反馈，可能和拒绝本身同样影响任务完成率；WO-TDL 的表达能力和实测效果还需全文验证。

**标签**: `#permissions`, `#orchestration`, `#harness`

---

<a id="item-agent-engineer-2"></a>
### [Talk2Switch 语音任务切换基准](https://huggingface.co/papers/2612.37610) ⭐️ 5.5/10

Hugging Face Daily Papers 收录 12 月 28 日的论文 Talk2Switch，提出一套面向机器人 VLA 的基准与交互测试框架，覆盖不重置环境的任务切换和语音修改用户意图。基准含 LIBERO-Goal-Switch 与 Audio-Switch 两部分；论文定义 Instruction SR，用来衡量修订后的目标是否达成、所有指定执行约束是否满足，并定义 Interaction SR，用来衡量任务管理动作或对口头请求的回答是否正确。论文提出的方法名为 SHINE，摘要中的名称在这里截断，场景记忆的描述不完整；目前未见代码、仓库或基线数字，条目有 30 个 upvotes。

rss · Hugging Face Daily Papers · 12月28日 00:00

**「为什么重要」** 把语音改口后的任务切换与物理约束纳入评测，是机器人持续交互的新评测角度。它与编码 agent harness 的直接关联有限，但按约束判成功、保留历史动作状态的评测思路可以迁移。

**「可关注」** 可关注：Talk2Switch 没有只判断最终目标，还把“所有指定执行约束是否满足”写进成功率。这种判分口径可对照多轮 agent 评测；但目前只有摘要，复现细节未知。

**标签**: `#eval`, `#harness`, `#memory`, `#orchestration`

---

<a id="item-agent-engineer-3"></a>
### [Obs2Act：工具与任务记忆共同进化](https://huggingface.co/papers/2612.40783) ⭐️ 5.5/10

Hugging Face Daily Papers 收录论文 Obs2Act，现有 11 个赞，面向具身操作智能体。框架按功能拆分执行经验：任务策略存为文本记忆，感知部分做成可执行、带自检的验证工具；执行期间由共享 Blackboard 记录结构化反馈。摘要称既有方法把历史轨迹压成文本，感知与控制原语固定，算不出跨视觉、触觉、力反馈的 3D 几何与接触判据。当前公开的只是截断摘要，没有基准结果、代码或产物。

rss · Hugging Face Daily Papers · 12月28日 00:00

**「为什么重要」** 文本记忆承担策略复用，可执行工具承担感知计算，这种分工与 coding agent 的工具合成、记忆分层同构。论文出自具身操作场景，对自建 agent 工具链的收益尚未在材料中验证。

**「可关注」** 可关注：把策略写成文本记忆，感知写成带自检的可执行工具，并用共享 Blackboard 记录结构化执行反馈，可作为工具合成与记忆分层的一种参考。

**标签**: `#memory`, `#orchestration`, `#tool-use`

---

<a id="item-agent-engineer-4"></a>
### [Basil 1B：块扩散语言模型训练](https://huggingface.co/papers/2612.37545) ⭐️ 5.5/10

Hugging Face 每日论文收录 Basil 1B：一个 10 亿参数的块扩散语言模型，从零训练，面向数学、代码与科学推理。预训练加微调约用 89B token、单节点 1,500 H200 GPU 小时，含强化学习的整条流水线约 2×10²¹ FLOPs，作者称远低于其对比模型。模型在 32 token 的块内做 uniform-state 扩散，扩散 Transformer 的中间层循环复用，去噪轮次之间用 self-conditioning；监督微调后再做强化学习，另训三个领域专家并合并，合并时对每项更新重新缩放以免求和后破坏模型。四项推理基准上的对比句在给定文本里被截断，没有具体数字。

rss · Hugging Face Daily Papers · 12月28日 00:00

**「为什么重要」** 它把训练预算写得很细：参数规模、token 数、GPU 小时、FLOPs 都给出，方便判断 1B 级扩散语言模型做推理训练的实际成本。目前只公布方法，基准成绩尚未出现，能否与扩散模型基线持平仍待完整结果。

**「可关注」** 可关注：多领域专家合并时逐项重缩放更新的做法，以及块内 32 token 扩散配置，在后续复现或对比扩散语言模型训练效率时是可直接核对的细节。

**标签**: `#diffusion-lm`, `#training-efficiency`, `#reasoning`, `#post-training`, `#eval`

---

## AI 日报
{: #sec-ai-daily .ah-section}

<p class="ah-sec-meta"><a class="ah-anchor" href="#sec-ai-daily" aria-label="链接到本节">#</a><a class="ah-back" href="#ah-toc">↑ 回到目录</a></p>

<a id="item-ai-daily-1"></a>
### [Gemini 4 数学能力设限](https://mp.weixin.qq.com/s?__biz=MzIzNjc1NzUzMw==&amp;mid=2247973729&amp;idx=3&amp;sn=e18afe028491f0b8fc977a147a8b9b86) ⭐️ 5.0/10

量子位 2026 年 12 月 28 日报道称，Google DeepMind 对 Gemini 4 Carbon 和 Neon 的密码分析相关能力设限，并划出三条红线：破解广泛使用的密码方案、削弱密码学依赖的计算困难性假设，以及以影响密码学安全的方式缩小计算复杂性类别差距。报道称相关请求会被直接拒答，限制还延伸到部分理论数学与理论计算机科学研究。该报道未附官方公告链接、限制条款原文或生效范围，相关说法目前无法独立核对。

rss · 量子位 · 12月28日 03:36

**「为什么重要」** 若限制属实，头部模型的安全策略将从拦截直接破解，扩展到可能动摇密码学底层假设的理论研究，影响数学与理论计算机科学的使用边界。

**「可关注」** 可关注：三类限制的判定标准和拒答边界；报道未给出官方条款与生效范围。

**标签**: `#model`, `#lab`, `#policy`

---

<a id="item-ai-daily-2"></a>
### [CoCoder 提出依赖感知分工](https://mp.weixin.qq.com/s?__biz=MzA3MzI4MjgzMw==&amp;mid=2651083571&amp;idx=3&amp;sn=70ac0fb9ab7fc9fdf0835663a8796053) ⭐️ 5.0/10

机器之心报道，UT Austin 与牛津大学团队的 CoCoder 在写代码任务中先显式生成架构设计与依赖图，再由划分算法分配 Agent，把强耦合文件交给同一个 Agent。文章称，在 CodeProjectEval 上使用 Claude Sonnet 4.6，CoCoder 通过率为 39.4%，比 Claude Code 的 Agent Teams 高 9.8 个百分点；速度是单个 Agent 的 3.13 倍，并称成本降低 42%、比 Agent Teams 更快更省。对照中，Agent Teams 虽比单个 Agent 快 2.26 倍，通过率仅 29.6%，低于单个 Agent 的 34.0%。文章称该工作已被 NeurIPS 2026 接收，论文与代码均已公开。

rss · 机器之心 · 12月28日 04:00

**「为什么重要」** 多 Agent 写代码的关键矛盾是并行提速与接口一致性。文章给出的做法是先显式写出依赖关系，再按耦合度决定哪些文件合并、哪些并行，为 harness 的任务拆分提供了具体思路。

**「可关注」** 可关注：主 Agent 隐式派活时，耦合紧的文件容易被拆散，接口细节在多次交接中走样；CoCoder 先产出依赖图，再按耦合度决定合并或并行。

**标签**: `#eval`, `#lab`, `#industry`

---
{% endraw %}
