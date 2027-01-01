---
type: entity
title: Coding Agents
aliases:
  - Coding Agents
definition: "具备目标导向工具循环及代码读取、编辑、执行与反馈能力的智能体；实际自主程度、任务成功、权限及交付质量需要独立验证。"
created: 2026-04-10
updated: 2026-12-29
evidence_level: medium
claim_type: mixed
tags:
  - ai-agent
  - coding-agents
related_entities:
  - '[[Boris-Cherny]]'
  - '[[Agentic-Engineering]]'
  - '[[Code-Execution]]'
  - '[[Claude-Code-CLI]]'
  - '[[Vibe-Coding]]'
  - '[[Harness-Engineering]]'
  - '[[Decision-Quality]]'
  - '[[Founder-Mode]]'
source_raw:
  - "[[20261207-openrouter-deepseek-vs-claude]]"
  - "[[Anthropic's Boris Cherny: Why Coding Is Solved, and What Comes Next]]"
  - '[[What is agentic engineering? - Agentic Engineering Patterns]]'
  - '[[building-effective-agents-complete]]'
  - '[[20260413-why-ai-first-strategy-wrong]]'
  - '[[20260528-agentic-ai-2026-landscape]]'
  - '[[20260530-cursor-developer-habits-report]]'
  - '[[20260530-ceo-knee-deep-building-ai]]'
  - '[[20260613-coding-agent-organizational-engineering]]'
  - '[[20260613-qoder-human-bottleneck]]'
  - "[[20260617-anthropic-claude-code-expertise]]"
  - "[[20260615-normaltech-ai-hasnt-replaced-software-engineers]]"
  - "[[20260816-earendil-pi-compaction]]"
  - "[[20261130-google-antigravity-varun-mohan-autonomous-agents.md]]"
  - "[[20261204-openrouter-ai-coding-agents-usage-cost]]"
---

# Coding Agents（编码智能体）

## 同一 Harness × 不同模型：单个通过任务不能替代任务分布（OpenRouter，2026-12）

[[20261207-openrouter-deepseek-vs-claude]] 固定 Claude Code **v2.1.294** 与同一个多币种账本规格，改变模型 slug，让 DeepSeek Flash/Pro 与 Claude Haiku/Sonnet/Opus 各跑两次，均通过 **10/10 隐藏测试**。在这项清晰、可验证任务，模型间更有区分力的是成本、轮次、延迟与缓存：Opus 只用 4 turns 但不比 Sonnet 运行时间短；DeepSeek V4 Pro 两次成本 0.095/0.88 美元、第二次输入 640,934 未缓存 tokens；Haiku 缓存读取 210,630–233,016 tokens，显示账单依赖协议和 cache。

**可重复利用的经验**：给 Coding Agent 的 Benchmark 需要真实任务族和失败场景（含需求歧义、依赖变更、工具/权限失败、长期维护、隐藏测试之外的安全质量），区分通过率、任务成功的全成本、P95/失败分布、人工审核和稳定性。原文 Claude Code 集成**正式仅支持 Anthropic 模型**，经 OpenRouter 切换非 Anthropic slug 的可用性不构成官方兼容承诺。本文只证明该单任务中的可行性；Claude 在复杂推理的优势来自另一套 AA 综合基准，不能借“10/10”证明或推翻。与 [[20261204-openrouter-ai-coding-agents-usage-cost]] 的平台工具使用量排名分开计量。


> [!definition] 定义
> 具备目标导向工具循环及代码读取、编辑、执行与反馈能力的智能体。与逐步补全相比，区别主要在控制流及多步执行，而非品牌、代码质量或是否有人参与。能够提出PR不等于可靠完成所有编程任务。

## 从单文件 Copilot 到仓库级任务代理（2026-11）

[[20261130-google-antigravity-varun-mohan-autonomous-agents.md]] 记录了 Coding Agent 的工作单位变化：从单轮补全和短对话，转向跨整个仓库的长任务委派。Subagents 承担多步骤工作，Remote Agents 在云端环境异步执行，最终以测试结果和 PR 作为可审查交付。

这要求代码库具备快速确定性测试、明确编译/Lint 信号、隔离环境和可复用仓库上下文。工程师的核心职责更集中于架构、产品判断、任务拆解与验证结果审查，而不是简单地减少编码参与。

## 网关侧采用度与跨模型组合（2026-12 补充）

[[20261204-openrouter-ai-coding-agents-usage-cost]] 提供 OpenRouter 网关 2026-10-04 至 11-02 的实际推理流量横截面（衡量采用量而非代码质量）：CLI Agent 约消耗 200T tokens，其中专用编码第一为 Claude Code（44.69T，22.3%，环比 +74%），Kilo Code（23.59T）、pi（16.58T）、Codex（13.20T）随后，Cline 逆势 -37%；通用 Agent Hermes Agent 总量最高（52.54T）但含大量非编码任务。前 7 个专用编码 Agent 合计约占总 CLI token 的 60.7%（本库按表加总）。

- **Harness 与模型供应商解耦可观测**：Claude Code 在 OpenRouter 上可跑 44 个有成本数据的模型（不只 Anthropic），OpenAI 的 Codex 也有 23 个模型的成本数据（含 Claude Opus 5.5、Gemini 4 Argon、GLM 5.3）。这类数据度量的是 Harness 在开放 API 市场上的跨模型吸引力，不覆盖 Anthropic 订阅版 Claude Code 或 Cursor 自有通道，不能当作整体市场份额。
- **采用量与单位成本分开看**：网关 token 排名受会话数、上下文长度与非编码流量共同影响；成本侧同模型跨 Harness 差异通常较小但特定模型组合可达数倍，详见 [[Agentic-Workflow-Token-Efficiency]]。

## 关键数据点

- [[What is agentic engineering? - Agentic Engineering Patterns]] 第90轮核Willison原文：coding agents写与执行代码，循环工具并反馈。人可定义任务、编写代码、协作、审查或授权；程序员从作者变编辑是角色隐喻，不是必须退出实现或普遍职业预测。
- [[20260613-coding-agent-organizational-engineering]] 第91轮核Raw及Open SWE 2026-03-17[发布文章](https://www.langchain.com/blog/open-swe-an-open-source-framework-for-internal-coding-agents)：参考模式为隔离环境、精选工具、现有入口、预加载上下文、subagents；Open SWE另有持久thread、确定性路由、middleware、PR兜底。Stripe、Ramp、Coinbase不因此具有完全相同架构；所链Coinbase原文是业务自动化而非Cloudbot技术细节。
- [Stripe 02-09](https://stripe.dev/blog/minions-stripes-one-shot-end-to-end-coding-agents)自报每周逾1000个Minion生成且合并的PR，仍需人审；Toolshed逾400工具、Agent获精选子集；预热devbox、局部lint、至多两轮CI是该部署策略。[Modal Ramp 02-19](https://modal.com/blog/how-ramp-built-a-full-context-background-coding-agent-on-modal)正文称约半数前后端合并PR由Inspect发起，非完全自主编写占比；30min环境snapshot、session队列/锁及浏览器/编辑器支持续作。无统一尝试分母、独立质量或成本对照，不能从PR数量推出净生产率。
- [[20260528-agentic-ai-2026-landscape]] 已核编译：226项目多标签样本Coding Agent78项目/14019参与者；OpenRank Top100中92个配置痕迹、均2.8种、Claude Code81%痕迹，不是实际运行或市场份额。CLI/IDE/云端是接口与部署方式，可在同一产品并存。
- [[20260530-cursor-developer-habits-report]] 已核：平均工具调用113.63→145.08（03-01至05-16，约+28%），已接受AI代码行60min保留76.6→80.6%（01-07至05-16），Mega PR≥1000变更行、01月跳升；P75每PR新增行同比约2.5×。遥测排除部分隐私用户，活动/留存非复杂度、正确率或生产收益。
- [[20260413-why-ai-first-strategy-wrong]] 已核：CREAO25人公司99%生产代码AI编写、14日每天3–8部署均自报无独立审计。[[20260613-qoder-human-bottleneck]] 已核：单周634 issue→190判有效→25 CR→12合入，非未合入均失败；并行有审查及切换成本。[[20260530-ceo-knee-deep-building-ai]] 已核：Vercel公司历史数据经媒体转述，Claude客户略高于1%/部署近15%，Agent相关部署近5→超21%、后者近70%来自Claude Code；无CEO分母或质量，PLG为Rauch判断。
- [[20260816-earendil-pi-compaction]] 第91轮：08月文章20K最近token及独立摘要；现文档16384 reserve/20000 keep、追加entry及历史投影、分支摘要与失败hook；压缩、状态恢复与目标验收不同。详见Source。
- 其他frontmatter来源保留；本轮未重核Boris Cherny访谈、Normaltech、Claude Code expertise或building-effective-agents全部原文，不将历史工具能力或个人意见作为通用自主性结论。

## 前提与局限性

| 合同 | 应核验 |
|---|---|
| 任务与能力 | 目标、规格、依赖、实际测试能力及不确定项 |
| 执行与隔离 | 目标仓库/分支、身份、资源端授权、环境及预算 |
| 持久状态 | 会话、工作区、版本、在途动作及重新接手条件 |
| 质量与交付 | 实际diff、独立测试、安全审查、PR/合并/发布及真实业务结果 |
| 运营 | 失败、重试、并发冲突、人工审查时间、全部成本及维护 |

- 长程能力由模型、任务分布、数据、工具、Harness与人的判断共同决定。创意探索及复杂遗留问题不是绝对不适用，需按成功标准、风险及实际效果选择；清晰任务也可能失败。远端/离线候选与即时协作可以并存。
- 服务化无需默认引入所有组件；确定性控制不能仅靠prompt，沙箱隔离不替代外部权限。Review/CI各有覆盖边界，不能用提交或PR计数代替正确性。按合格任务全成本与质量测量收益，保留必要人工决定及实际责任。
- 本轮核两篇Source及相关原始材料、回读既核编译，未运行产品、获取全部企业日志或独立测生产率；high降medium。

## 关联概念

- [[Agentic-Engineering]]、[[Code-Execution]]、[[Vibe-Coding]] — 方法、能力及质量。
- [[Agent-Harness]]、[[Harness-Engineering]]、[[Plan-as-Agent-Checkpoint]]、[[Context-Engineering]] — 运行与恢复。
- [[Agent-Verification]]、[[Agent-Containment]]、[[Agent-PR-Review]] — 安全与验收。
- [[Sleep-Token]]、[[Decision-Quality]]、[[Founder-Mode]] — 工作组织与角色。
