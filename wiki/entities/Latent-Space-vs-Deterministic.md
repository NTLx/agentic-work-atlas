---
type: entity
title: Latent-Space-vs-Deterministic
aliases:
  - Latent Space vs Deterministic
  - 潜在空间 vs 确定性
definition: "GBrain倡导将语义判断与可执行规则分工：模型提出候选解释或计划，程序按显式契约执行和检查；确定性不等同正确性、安全性或事实可信度"
created: 2026-05-13
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - AI
  - agent
  - architecture
related_entities:
  - "[[GBrain]]"
  - "[[Thin-Harness-Fat-Skills]]"
  - "[[Progressive-Disclosure]]"
  - "[[Verifiability]]"
  - "[[Jagged-Intelligence]]"
  - "[[Knowledge-Compilation]]"
source_raw:
  - "[[深度解析LLM Wiki  Obsidian-Wiki  GBrain：Agent时代知识的“自组织”与“自进化”]]"
---

# Latent-Space-vs-Deterministic

> [!definition] 定义
> GBrain的架构设计主张：模型负责开放式语义判断、综合与候选生成，代码执行明确的约束、计算与状态变更。本页沿用项目的latent space称呼，指模型介导的判断层，而不是严格的神经网络潜在表示定义。任务可能同时包含两类步骤。

## 分工原则

| 任务 | 推荐方式 | 验收边界 |
|---|---|---|
| 判断材料与实体的关系、识别矛盾 | 模型结合来源提出候选；必要时人工裁定 | 核实证据、时间与关系语义 |
| 解析YAML、计数、解析链接、校验字段 | 程序化规则 | 核对解析规范、边界输入及目标状态 |
| 检索与排序 | 关键词、图遍历、embedding或reranker按需求组合 | 分别测召回、权限、完整性及成本 |
| 文件及数据库变更 | 授权后由工具执行、校验前后状态 | 幂等、并发保护、真实结果、失败处理 |

“由代码执行”不自动意味着确定性：数据库状态、时钟、外部服务、随机算法及模型推理仍可能改变结果。固定输入、状态及版本下的可复现性与正确性是两个性质；错误规则可以稳定地产生错误。模型也可完成有确定答案的任务，但不应仅凭其文字宣告验收。

## 关键数据点

- 本地Raw[[深度解析LLM Wiki  Obsidian-Wiki  GBrain：Agent时代知识的“自组织”与“自进化”]]将分工概括为语义决定与工具执行。回核[GBrain原始设计文档](https://github.com/garrytan/gbrain/blob/master/docs/ethos/THIN_HARNESS_FAT_SKILLS.md) Definition 4、Architecture、Skill-or-Code相关段：原作者以相同输入输出、代码与SQL解释确定性，8/800人座位、90%价值、永久复利等是说明或主张，非测量结论。
- [GBrain现行检索文档](https://github.com/garrytan/gbrain/blob/master/docs/architecture/RETRIEVAL.md) Auto-link章节：可信本地put_page触发链接抽取，远端put_page在信任边界跳过；stdio与HTTP的后台抽取行为不同。无LLM调用的关系类型推断仍是启发式，不能保证真实关系。写入成功不证明索引及反链已更新。现行版本另包含embedding、模型rerank及不同证据返回单位，不能归为纯确定性查找或一律全页加载。
- 同文档Relational re-pin章节自报39道关系题中，开启reranker但不pin时hit@1由21/39降至3/39；加pin后在指定autocut配置下恢复21/39。该实验非一般排序优劣结论，未运行代码，错误关系候选亦可能被提升。
- [项目勘误](https://github.com/garrytan/gbrain-evals/blob/main/docs/corrections.md)确认49.1% P@5属于模板解析oracle而非产品评分，撤回旧增益归因。检索及程序检查的可信度需要独立评测，不是由“确定性”名称赋予。

## LLM Wiki应用（本库综合）

语义判断提出知识变更及证据定位；代码核路径、版本、字段、链接、授权与实际写入；语义复审判断证据是否支持新主张；独立验收核真实状态和使用价值。compile/audit/produce/explore均可按此分工。链接可解析不意味着来源内容真实；lint通过不证明推理可靠；Raw只读不证明来源无误。只在确定性检查有清晰契约时自动执行；对开放式质量保留评价、反馈和不确定性处理。无需为了分工增加新的运行时层或固定代码比例。

## 前提与局限性

2026-11-29回读本地Raw相关章节及既核Source，核GBrain设计文档Definition 4等L214–244、L314–339、检索文档L203–225、359–365、398–402、勘误L188–194。medium/mixed用于明确设计与文档陈述，经验收益仍待独立验证。未运行GBrain、核全部版本代码、复算指标或验证安全隔离；当前文档不倒写为五月历史实现。新增文档待正式来源晋升。无证据证明该分工对所有任务最优，维护成本、误拒漏检及下游质量需实测。

## 关联概念

- [[GBrain]]、[[Thin-Harness-Fat-Skills]]、[[Progressive-Disclosure]]
- [[Verifiability]]、[[Agent-Verification]]、[[Knowledge-Compilation]]
- [[Jagged-Intelligence]]、[[Evaluation-Integrity]]
