---
type: entity
title: Memory Architecture
aliases:
  - Memory Architecture
  - 记忆架构
  - Memory System
  - 记忆系统
definition: "管理LLM跨任务记忆的存储、检索、更新、授权与生命周期的工程架构；目标包括时效、正确性、可扩展性与安全。"
created: 2026-06-06
updated: 2026-12-29
evidence_level: medium
claim_type: mixed
tags:
  - memory-system
  - context-engineering
  - architecture
related_entities:
  - "[[Dreaming]]"
  - "[[Memory-Synthesis]]"
  - "[[Memory-Summary-Page]]"
  - "[[Staleness-Problem]]"
  - "[[Multi-Layer-Memory]]"
  - "[[Three-Layer-Agent-Memory]]"
  - "[[Context-Engineering]]"
  - "[[OpenAI]]"
  - "[[Personal-AI-Assistant]]"
  - "[[Structured-Agent-Memory]]"
source_raw:
  - "[[20261204-openrouter-agent-memory-designs]]"
  - "[[20261217-latentspace-langchain-state-of-agent-engineering]]"
  - "[[20261106-anthropic-components-of-agent-memory]]"
  - "[[20260604-openai-dreaming-memory]]"
  - "[[Agent Memory _ The 5-Layer Playbook]]"
---

# Memory Architecture（记忆架构）

> [!definition] 定义
> 管理LLM跨任务状态的存储、检索、更新、授权和生命周期的工程架构。OpenAI 2026-06发布将staleness、correctness、scalability作为设计挑战，不能认为这些问题已被解决。任务效用、隐私与安全恢复亦须独立验收。

## Anthropic 的四级记忆与跨层 Dreaming（2026-11）

[[20261106-anthropic-components-of-agent-memory]] Figure 1 依抽象与加载方式区分 transcript（可检索事件记录）、memory notes（经验笔记）、representations（如 Wiki）、injected context（启动预载）。Dreaming 是跨层纠错、提炼、晋升与降层过程，非第五种并列存储；不包括模型参数学习、单会话学习或 compaction。

- **判断（综合）**：把记忆写入理解为对未来价值的假设。待检猜测不等于稳定规则；先以真实反馈校验，保留范围与证据；可直接读取的权威动态状态优先留指针。预载层少而可撤回，按需检索原始记录。内容选择可由强模型灵活判断，授权、冲突、并发写入和验收仍由治理合同约束。
- **证据**：[[20261106-anthropic-components-of-agent-memory]] Figures 3–8、13–15。CL-Bench 单一数据库任务中 Opus 5 平均 reward .564→.828，Sonnet 4.6 .330→.364，后者加读记忆及检验假设指令达 .641；只记失败限制降低部分较强模型收益。Pokémon 两个不同模型单次运行记忆量与进度差异仅作 salience 例证。离线回查日志纠正 Mt. Moon 笔记后示例运行到达下一城市，未纠正及无记忆运行未到达。
- **边界**：受任务、模型与反馈设计影响，非普遍效果；transcript 可能含错误推断、过时观测与恶意内容，须区分观察与推断并校验实际状态。Claude Code MEMORY.md 首 200 行或 25 KB 是文章所述产品实例，非通用约束。后台整理有计算代价及延迟，按访问、风险和时效设维护优先级；尚无独立最优频率证据。

## 多人记忆、程序性经验及反馈晋升（2026-12）

[[20261217-latentspace-langchain-state-of-agent-engineering]]（37:29–44:23）中 LangChain 受访者指出 tool 级按用户或服务主体授权与 memory 访问控制是不同问题。其自述 Deep Agents 当时有用户级/Agent 级记忆，后者近似组织级，内容归属主要依赖提示词，承认这不足以处理多人安全。Skill 可表达程序性记忆，但事实、事件、偏好及程序仍需区别；即时召回时机和有效提醒具有独立价值。

**综合**：按主体、租户、角色、用途、来源、有效期、授权及敏感等级落实写入、晋升、召回、衍生、撤销策略；默认个人反馈不直接成为组织规则。通用经验经 owner 审阅、证据/反例及独立回归后才晋升 Skill 或可执行控制，按当前权限取源数据。版本可迁移不意味着用户私有记忆可公开。对会议/设备采集先核对合法目的、知情授权、最小化和保留，摘要/转录也可能泄露原始隐私。参见 [[Shared-Memory-Contamination]] 与 [[Policy-as-Code-for-Agent-Governance]]；未验证 Deep Agents 具体安全实现。

## 跨会话注入机制的四种基线对照（2026-12）

[[20261204-openrouter-agent-memory-designs]]（OpenRouter 合成实验，12 会话 × 2 seeds × 3 模型、每设计 48 个精确匹配答案）在同一任务上比较 Full history、Summary notes、Retrieval 与 Notes plus retrieval：三种非全量回放设计（Summary notes、Retrieval、Notes plus retrieval）均得 47/48，Full history 得 46/48（作者明确称 1 题差为噪声）；但 Full history 中位 prompt 为 97,341 tokens，Summary notes 仅 639（约 0.66%）。这支持把“跨会话默认注入”与“按需回取原文”分开：摘要文件提供小而稳定的语义/规则工作集，检索在追问精确主机名、ID、错误串或日期时补回原始证据；单次运行的断点恢复状态（如会话 checkpoint）不应等同于跨会话记忆反复回放。

- **更新的替换而非并存**：其 Summary notes 提示词明确要求新值替换旧值，Jest→Vitest、Lisbon→Berlin 两类更新各设计全对；Retrieval 侧则靠给消息标注 session 编号帮助模型选最新值。但软字数上限（<250 words，实际 170–340）未被模型稳定遵守。
- **计数与总额不是散文记忆的本职**：跨会话 staging 失败计数在记忆运行中表现最差（四种设计逐项失误相加为 20/24；含追加 JSON 设计才合为 22/30）。摘要提示词要求保留 counts 仍写出无数字的事件描述；LLM 维护 append-only JSON 事件日志总分反降至 43/48、计数仅 2/6。结论与 [[Deterministic-Retrieval]] 一致：可计数业务事件由代码落库、Agent 调工具查询，模型只维护当前值与叙事上下文。
- **信任通道边界**：原文提醒检索回取的旧 transcript 须作为不可信 user/context 数据隔离；本库补充，重写自不可信历史的 Summary notes 若直接注入 system prompt，同样存在把旧工具/外部文本指令“洗”进高信任通道的风险，notes 需来源与写入约束治理（关联 [[Shared-Memory-Contamination]]）。
- **边界**：厂商合成小样本、无公开数据/脚本，成本对比未交代 prompt cache 命中口径；不同模型既写笔记又答题，记录者与读者角色未解耦。来源页对 22/30 分母与“19 项植入”列举口径作了独立核算。

## 核心设计维度

| 维度 | 问题与验收 |
|---|---|
| 信息类型 | 区分事实、偏好、事件、程序、推断和待办；避免把计划日期已过当成事件已发生 |
| 存储与组织 | 文件、结构化记录、向量索引、图及数据库可组合；按实际规模、成本、权限与查找需求选型 |
| 召回 | 按需加载、核验相关性、有效时间、来源与覆盖；活动上下文不是全部状态 |
| 生命周期 | 写入、合成、晋升、冲突处理、撤销、过期与修复；版本和访问权限分别管理 |
| 评估 | 测量任务正确性、约束遵循、时效、延迟、成本、正常知识保留与实际副作用 |

## 代表实现与证据

- Saved memories（2024历史形态）：会话内通过显式请求或强信号记录，跨会话使用。
- Dreaming V3（2026-06）：后台综合并提供记忆摘要；未公开内部索引、时间字段、调度或事务实现。摘要非完整状态，个性化设置也不同于数据训练授权。
- [[Three-Layer-Agent-Memory]]：个人Vault按画像、程序性经验、历史分层，按需加载；个人报告非普适架构或收益保证。
- [[Structured-Agent-Memory]]：按任务属性、适用条件及来源组织经验；与信息类型、生命周期及实际存储相互独立。
- [[Multi-Layer-Memory]]：其他分层视角；不要求与三层或五层一一映射。

## 从“存得下”到“能维护”

《[[Agent Memory _ The 5-Layer Playbook]]》按working/episodic/semantic/procedural/forgetting组织记忆。此前编译定位第2–8页，其中第4页晋升、第5–6页过期/替代/冲突、第7–8页agent loop；遗忘可作为横切生命周期控制，而非独立存储层。本轮仅回看已有Source Summary，未重开原PDF。独立汇编的TTL、晋升次数与效果数字不是通用默认值。高风险任务按风险、法规和保留策略确定验证与删除范围，不一律保留更久。

## 关键数据点

- [OpenAI 2026-06-04官方发布](https://openai.com/index/chatgpt-memory-dreaming/)评价跨会话相关信息、偏好/约束与时效，报告Free用户dreaming计算需求约降至原先1/5，非整体服务成本或全部套餐收益。未估算图表分数。
- [[20260729-memsecbench-memory-lifecycle]]：成功污染条件下，修复目标语义86.3%、保留所需正常记忆62.5%、同时满足56.1%（各配置宏平均，Forget独立分支）。受控实验非生产风险率。
- [[20260610-smsr-runtime-memory-provenance]]：认证来源不等于内容真实或授权；论文采样证书存在待核的聚合条件缺口，见来源页复核。
- [[20261014-langchain-deep-agents-context-memory]]：外置状态、可回查压缩、按需加载是厂商设计实例，需验收原文可访问性与恢复质量。

## 前提与局限性

以上为跨来源工程综合，不是统一标准或已实施架构。后台综合可能增加成本、产生摘要失真或过期判断；按需检索可能漏召回。不同模型、来源和访问范围影响结果。敏感信息仍可能进入记忆；依据实际权限、用途、删除与保留政策治理。2026-11-28回核OpenAI发布和帮助中心、相关论文关键章节及本地实践材料，未运行系统或独立评估效用。

**本库综合**：LLM WiKi现有Raw/Source Summary/Entity等层次已提供证据与解释分离的基础。应检验写入授权、来源独立性、真实召回、晋升与纠错传播，而不是先增加数据库、模型或层级。

## 关联概念

- [[Dreaming]]、[[Memory-Synthesis]]、[[Memory-Summary-Page]] — 综合与用户可见性。
- [[Staleness-Problem]] — 时间与实际状态。
- [[Three-Layer-Agent-Memory]]、[[Multi-Layer-Memory]]、[[Structured-Agent-Memory]] — 不同组织视角。
- [[Shared-Memory-Contamination]] — 记忆生命周期安全。
- [[Context-Engineering]]、[[Agent-Harness]] — 上下文与执行合同。
- [[Memex]]、[[Personal-AI-Assistant]]、[[OpenAI]] — 历史范式、产品场景和发布者。
