---
type: entity
title: Context Engineering
aliases:
  - Context Engineering
definition: "设计并维护每次模型推理实际可见的信息集合、来源、加载、压缩及恢复机制，使任务质量、权限、成本与连续性满足实际合同。"
created: 2026-04-09
updated: 2026-12-30
evidence_level: medium
claim_type: mixed
tags:
  - AI-Agent
  - OpenClaw
  - architecture
related_entities:
  - "[[Shared-Understanding]]"
  - "[[User-Story-Mapping]]"
  - '[[Agent-Orchestration]]'
  - '[[Multi-Layer-Memory]]'
  - '[[Claude-Code-CLI]]'
  - '[[Conceptual-Model]]'
  - '[[Model-Context-Protocol-MCP]]'
  - '[[CLAUDE-md]]'
  - '[[Three-Layer-Agent-Memory]]'
  - '[[Capability-Map]]'
  - "[[Agentic-Analytics]]"
  - "[[Enterprise-AI-Learning-Gap]]"
  - "[[Agent-Legibility]]"
  - "[[Context-Minimalism]]"
  - "[[Company-Brain]]"
  - "[[Retrieval-as-a-Subagent]]"
  - "[[Cache-Augmented-Generation]]"
  - "[[Compaction]]"
  - "[[Inference-Engineering]]"
  - "[[Recursive-Self-Improvement]]"
source_raw:
  - "[[20261229-latentspace-kwindla-daily-deepgram-pipecat]]"
  - "[[20261126-patrick-kelly-context-drift]]"
  - "[[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]"
  - '[[OpenClaw + 6 个 Agent 运转半个月，从聊天到干活的完整工程实践]]'
  - '[[What Is Code?]]'
  - '[[Building an MCP Ecosystem at Pinterest]]'
  - '[[The-Founders-Playbook-05062026_v3]]'
  - '[[20260526-obsidian-claude-code-brain]]'
  - '[[20260530-cursor-developer-habits-report]]'
  - "[[20260603-anthropic-self-service-data-analytics]]"
  - "[[20260608-become-ai-native-org]]"
  - "[[20260611-openai-harness-engineering]]"
  - "[[20260702-anthropic-context-engineering]]"
  - "[[20260816-earendil-pi-compaction]]"
  - "[[20260912-context-engineering-inside-the-harness]]"
  - "[[20260713-microsoft-ships-ai-agents-enterprise-scale]]"
  - "[[20260805-how-we-use-ai-cloudflare-os]]"
  - "[[20260730-jeff-dean-1-rule-building-ai]]"
  - "[[20260924-claude-opus-5-5-context-cost]]"
  - "[[20261014-langchain-deep-agents-context-memory]]"
  - "[[20261123-gemini-api-file-slicing]]"
  - "[[20261202-openrouter-rag-vs-cag]]"
---

# Context Engineering（上下文工程）

## 实时交谈的 Context Engineering：非阻塞压缩与非文本状态（2026-12）

[[20261229-latentspace-kwindla-daily-deepgram-pipecat]]（**37:03–39:35、46:02–48:31、1:07:24–1:08:06**）提示上下文工程不仅是文本检索与压缩：Voice Agent 必须在**不中断人类对话**时完成长上下文压缩、后台推理与多模型状态共享。嘉宾以早年 Claude Code 同步 compaction 阻塞用户输入作对比，称语音系统已采用非阻塞压缩；这是**特定历史 UI 版本的轶事**，不证明今天 Claude Code 的压缩仍阻塞。

更关键的反例是救护车声音：**Transcript 可能正确，但用户没有听到回复，ASR 置信度也可能下降**。仅把语音转为文字存入 memory，可能遗失用户是否听见、打断发生点、重叠话语、环境噪声和话轮状态。应在权限受控、数据最小化下维护音频事件、时间/信心、来源及上下文版本，并在异步压缩期间防止过期状态覆盖后续消息或用户改变的意图。该事件驱动版本处理属于本库推导，未由访谈实验量化。外部新标准 RCS 被描述为研制中的跨模型共享方案，不能因概念合理而跳过 Schema/可靠性核验。


## Context Drift：可用上下文也必须有正确的权威与版本（2026-11）

[[20261126-patrick-kelly-context-drift]]（What broke、Giving the agent an escape hatch、Running it passively in practice）显示共享 Skill/AGENTS.md、文档、代码和记忆可能矛盾且模型静默选择；98.7%（150/152）是报告工具条件中的记录比例，不是裁决或修复率。Pro 探索更少的观察说明按需加载须同时验证来源可发现性、工具可见性与漏召回。[[Context-Drift]] 将来源维护、运行时感知、权威裁决与资源端控制分离。按作用域/有效期提供最小充分证据，显式区分当前规则、历史/派生文档及合法例外；代码证明已实现行为而非天然规范，更新时间不自动等于权威。记录低风险差异，高风险未决动作升级；不靠全量注入或额外长 Prompt 解决矛盾。

> [!definition] 定义
> 设计并维护每次模型推理实际可见的信息集合、来源、加载、压缩及恢复机制。目标是满足任务质量、权限、成本与连续性合同；不是上下文越长、越短或缓存命中越高越好。

## 共享上下文不等于共同理解（2026-12）

[[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]（附件 L766–926）与 [[20261120-figma-workflow-lab-specs-figma-agent]] 共同补充了上下文工程的一个独立验收目标：让人类与 Agent 不只是访问同一材料，还能对关键目标、用户、概念、流程、约束和成功条件形成可行动的一致理解。

- Story Map 和 Spec 是上下文外化工件，可定位讨论和决策；链接可访问、文件已读取或摘要已生成，都不能证明解释一致。
- 多 Agent 即使读取同一 Wiki，也可能因角色提示、工具、局部上下文和模型差异形成语义偏移。共享记忆不是共同理解的充分条件。
- 高价值任务可使用 teach-back：让不同参与者独立复述目标、关键实体、约束、边界和验收，再用同一场景与反例检查行动是否一致。
- 对机器可判定的关键概念，优先使用类型、Schema、不变量和测试固定；对开放判断，显式记录假设、证据、分歧和责任人。
- 共同理解不要求所有人意见相同，也不意味着扩大上下文或权限；应提供任务最小充分上下文，并验证其关键含义。

参见 [[Shared-Understanding]]、[[User-Story-Mapping]]、[[Human-Agent-Teams]]。复述一致仍不证明事实正确，仍需外部证据和独立验收。

## 文档的旅行照片效应（2026-12）

[[20261213-lenny-jeff-patton-grounding-conversation-ai-not-changing-full-transcript]]（附件 L812–842）提醒：共同经历者可由简短记录唤起大量隐含情境，而新成员和跨会话 Agent 不一定能重建同样理解。上下文交接应区分供熟悉参与者唤回记忆的简洁提示与供陌生参与者重建任务模型的证据、决策理由、术语及反例。以场景复述和可观察行动核验，不以文档数量或长度替代共同理解。参见 [[Shared-Understanding]]。这是对访谈类比的工程推论，并非实测。

## CAG：固定上下文前缀与缓存路由（2026-12）

[[20261202-openrouter-rag-vs-cag]] 将 Cache-Augmented Generation（CAG）作为工程策略：把稳定语料按固定顺序放在 prompt 前缀，并利用 provider prompt cache 降低重复输入成本。其成本仍随上下文规模增长，且缓存命中受 provider 路由、session_id 和前缀一致性影响。DeepSeek 大目录实验中默认分流 11 家 provider、缓存输入 75%；固定 session_id 后集中到 1 家 provider、缓存输入 97%。缓存优化不降低 output token 推理成本，也不保证长上下文聚合准确。

## 关键数据点

### 运行时机制

- [[20260702-anthropic-context-engineering]] 已核[官方原文](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)，官网发布2025-09-29（旧Raw日期2026-06不同）。作者提出最小充分高信号集合、明确指令与工具接口、按需检索/混合预取、compaction、结构化笔记及subagent隔离。全注意力成对计算不能证明每增加token必然降低准确率；复杂研究子Agent增益属其特定案例，摘要1000–2000 token非普适配额。按需探索可能更慢或漏读，保留必要证据。
- [[20261014-langchain-deep-agents-context-memory]] 已核编译回读：入口控制与存量治理；offload保留可寻址内容、summarization保留允许恢复的历史、skill渐进加载、subagent上下文隔离与长期文件记忆。20K tool result/50K human message/85%为历史实现阈值，不能套用其他版本。上下文隔离非安全隔离，恢复路径不保证恢复成功；按权限及保留策略决定是否存储全文。
- [[20260912-context-engineering-inside-the-harness]] 本轮核二手Raw全文及LangChain[2026-01-28原文](https://www.langchain.com/blog/context-management-for-deepagents)、[2026-07-29 v0.7](https://www.langchain.com/blog/deep-agents-v0-7)：工具响应20K卸载、85%摘要阈值为历史设计；强制10–20%触发并测试goal preservation与needle恢复为诊断方法。v0.7组合删默认prompt、工具描述缩43%、todo改opt-in使默认turn base input约6K→2K（−65%，非总任务token）；四模型三类评测reward差的置信区间均跨0，不证明等效。Luna token−34%、cost−15%、reward+4%；Sonnet4.6成本例外升高，作者归因两个困难任务；todo单独三模型比较略高reward/低成本在关闭时，仍有长任务、弱模型、UI适用情况。未核全部原始轨迹、现行版本或其他平台阈值。
- [[20261123-gemini-api-file-slicing]]（Provider-specific context control pattern，已核[Google 2026-11-23 官方原文](https://blog.google/innovation-and-ai/technology/developers-tools/file-slicing-controls/)）：Gemini API 支持服务端文件切片与多轮复用，适用于大 PDF/Office/OpenDocument、表格与音视频的 coarse-to-fine 上下文控制。实施与验收要点：(1) 通过 Files API 上传一次并保留稳定 URI、文件身份、版本与来源元数据，跨轮及在 `function_result` 中复用；(2) 首轮优先用 `page_text`、`transcript` 或低分辨率预览低成本定位目标区域；(3) 第二轮仅读取目标范围——文档/幻灯片按 `start_page`/`end_page`、分辨率（`low`/`medium`/`high`）与 `page_text`/`page_image` 层，表格（`.xlsx`/`.xls`/`.ods`）按 `sheet_index`/`visible_cells` 与 `data`/`formulas`/`visuals` 层，音视频按 `start_offset`/`end_offset`、`fps`、分辨率与 `transcript`/`frames`/`audio` 层，并记录每轮实际读取范围与文件版本；(4) 须以全文件或人工标注 golden set 共同验收内容覆盖、关键信息召回与答案正确性，同时记录 token、费用与延迟。限制：该能力目前是 Gemini API（Gemini 4 模型，受既有文件大小与页数上限约束）的特定产品接口，省略参数时文档默认保布局页面图像、表格默认含全部工作表求值/公式/表名；其他 Provider 的等价能力须单独验证，不得将官方或合作方测试降幅跨平台泛化。

### 组织知识、上下文经济及失败

- [[20260603-anthropic-self-service-data-analytics]] 已核编译：内部离线eval无skill≤21%→有skill aggregate>95%，历史SQL corpus消融变化<1个百分点；约95%→一个月约65%漂移，约90% data-model PR含skill变更。为特定内部评测/维护过程，非可移植增益或RAG无效证明；按canonical语义、owner、更新、独立验收治理，权限不能由skill指令替代。
- [[20260805-how-we-use-ai-cloudflare-os]] 已核编译：Engineering Codex领域owner、审查及magic email提炼技能。四个月近25万potential problems、16,000 blocked merges及近600 designs为作者报告，非唯一真实缺陷或实际避免事故数；不证明上下文恒优于模型。
- [[20260530-cursor-developer-habits-report]] 已核编译：非缓存input/output中input量90%+，价格等效input/output成本份额约50%→70%，缓存读主导token活动但不等于主导账单。[[20260924-claude-opus-5-5-context-cost]] 第79轮：历史context/request 2.6×、input cache miss少逾50%（不是命中率多50个百分点），价格、模型行为和Harness同时改变。稳定前缀、动态工具、压缩和缓存TTL按真实任务、版本与计费验证。
- [[What Is Code?]] 已核编译：稳定术语与清晰概念模型可帮助定位、理解和修改，但不是单独因果或必然token节省。[[Building an MCP Ecosystem at Pinterest]] 已核编译：领域工具组织与权限治理，不证明按需加载单因素准确率。
- [[OpenClaw + 6 个 Agent 运转半个月，从聊天到干活的完整工程实践]] 第87轮回读本地全文文字，235K session/8小时离线、3500→800字报告丢表格、规则遗漏为作者事故复盘，未获日志及独立归因；40K/6h/7d/100MB等历史阈值及强措辞矩阵未实测。其记忆规则≥3次与单次纠正后当晚晋升的示例描述不完全对应；无完整触发/复用日志，不能以晋升次数替代实际改善。Task Watcher将承诺异步通知与外部实际状态分开，业务完成、送达及调用不确定独立记录。其他历史来源保留于frontmatter，未重核的配置及案例不作已证实效果。

## 前提与局限性

| 职责 | 最小必要实现及验收 |
|---|---|
| 任务及规则 | 明确目标、必要限制、当前版本；冲突及权限由可信控制处理 |
| 数据获取 | 权威来源、选择预取/检索、路径/版本/时效、错误与缺失 |
| 活动工作集 | 任务相关信息、工具schema及必要历史；不以长度替代质量 |
| 历史与状态 | 目标、证据、进度、未决问题及恢复地址；敏感内容按政策保留 |
| 压缩与隔离 | 只压缩可丢或可恢复内容，强制中途摘要/重启并核实际续作 |
| 评测及成本 | 真实终态、约束遗漏、事实恢复、失败/返工、token、费用及延迟 |

- 外部存储不是事实保证，active context也可含唯一临时事实；应按权威性及生命周期决定持久化，不强制保存所有历史或每次用Agent总结。缓存命中与新鲜度、独立权限、删改、审计及质量可能冲突。
- 指令位置、格式、优先级和加载规则按模型/harness实测；重复MUST等不保证遵从，权限/关键安全须独立enforcement。不要为压缩绕过必要证据和人工授权。固定阈值及默认机制仅对指定实现有效。
- 删除旧热力学必然崩溃、信息论定理、不可压缩人类下界、强措辞跨模型矩阵等无独立证据的推导。未复跑任何厂商实验或当前平台；主要来源为工程实践及有限评测，high降medium。

## 关联概念

- [[Context-Rot]]、[[Context-Minimalism]]、[[Compaction]]、[[Progressive-Disclosure]] — 信息生命周期。
- [[Multi-Layer-Memory]]、[[Retrieval-as-a-Subagent]]、[[Agent-Knowledge-Management]] — 状态与知识。
- [[Conceptual-Model]]、[[CLAUDE-md]]、[[Agentic-Analytics]]、[[Company-Brain]] — 业务语义及规范。
- [[Agent-Harness]]、[[Agentic-Workflow-Token-Efficiency]]、[[Agent-Verification]] — 执行、成本与验收。
