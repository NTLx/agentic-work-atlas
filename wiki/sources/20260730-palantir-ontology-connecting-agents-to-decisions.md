---
type: source-summary
title: "Connecting Agents to Decisions"
canonical_url: "https://blog.palantir.com/connecting-agents-to-decisions-277dee8ddb40"
raw_state: full
source_raw:
  - "[[20260730-palantir-ontology-connecting-agents-to-decisions]]"
source_locator: "Palantir 官方博客：## Data、## Logic、## Action、## Security、## An Operational Example、## Onward with the Ontology、## Real-World Examples。"
created: 2026-07-30
updated: 2026-11-28
tags:
  - source-summary
  - palantir
  - ontology
  - enterprise-ai
evidence_level: low
claim_type: mixed
---

# Connecting Agents to Decisions — Palantir 决策中心架构

> Palantir，2026-04-28。厂商架构说明；Onyx为假想业务案例，文末客户链接未独立复核。保留low作为效果证据等级，官方文档可补充具体接口合同。

## 编译摘要

作者提出以决策而非仅数据为中心，四类职责为data（事实、上下文、选项及影响）、logic（业务规则、预测、优化与模拟）、action（决策执行和写回）、security（操作策略）。Ontology用对象、属性、关系及动作表达业务，logic binding连接不同运行环境，按任务提供tools。不是传统数据库/RAG不能承载任何Agent的证明，也不要求统一物理系统或OWL本体。

决策lineage设计记录时间、数据版本、应用和所用资产；原文提出可用于组织学习、提示原则及训练。可记录不等于完整真实记录、因果真值或获准二次使用。实际须验证来源、权限、版本、覆盖、保留、撤销、复用目的及结果。不能把记录或fine-tuning候选路径直接描述为供应商泄露事实。

Onyx示例以模拟探索、scenario暂存、人工审查、commit与多系统写回展示流程；部分系统异步接收文件。该示例中Agent默认只能stage，可信流程可按配置扩大权限，不是所有Palantir Agent的全局强制默认。marking/purpose/role、行列限制、运行时提交条件、显式授权及日志访问是厂商安全设计。读权限不自动授予动作权限；扩大授权须明确批准、范围、回归与撤销。

## 当前产品合同与具体边界（2026-11-28）

- [Consistency and isolation](https://www.palantir.com/docs/foundry/action-types/consistency-guarantees)：单次Action对Ontology内部编辑有ACID，原子性不包括通知、webhook和backing function外部调用。并发隔离及读写合同依配置；瞬态错误最多5次尝试，默认仅无外部调用的Action自动重试，外部调用可配置重试但须实际可重复安全。外部已成功、内部失败是需要处理的状态，不应无条件重试。
- [Branching action types](https://www.palantir.com/docs/foundry/action-types/branching-action-types)：分支测试编辑不会合回main；默认禁用webhook/通知，含外部调用的函数Action默认失败；允许配置例外，启用后会调用原外部目标（可能为生产环境）。Global Branching与业务scenario不是同一机制，不从分支隔离推导全部scenario外部安全。
- [Test run](https://www.palantir.com/docs/foundry/action-types/test-run)：跳过提交后的side effect webhooks、通知、build，但为计算结果所需的writeback webhook及外部函数仍可能在明确确认后执行。测试成功非无副作用、生产写回成功或跨系统回滚证明。

**本库综合**：explore/stage/review/commit、外部写回、终态验证和恢复分别处理；生产动作须按实际身份、当前状态、版本、业务校验及资源端权限核验。多系统需要识别部分成功、重复、超时、冲突、异步最终状态及补偿；普通Git rollback不等同业务恢复。先用已有可靠接口和策略，不要求新本体层或单一厂商架构。

## 前提与局限性

重新取得[原文](https://blog.palantir.com/connecting-agents-to-decisions-277dee8ddb40) Data/Logic/Action/Security、Onyx示例及结果/后续段；当前官方合同作为补充，不倒推历史实现。未部署或实测权限、scenario、事务、外部系统、日志覆盖及学习结果；没有匹配成本/质量或独立生产对照。不声称所有案例或全部决策已完整记录，也未修改实际系统或原Raw索引。

## 关联概念

- [[Decision-Centric-Architecture]]、[[Ontology]]、[[Ontology-Agent]]
- [[Forward-Deployed-Engineer]]、[[Deployment-Product-Flywheel]]
- [[Organization-as-Agent-Harness]]、[[Reverse-Information-Paradox]]、[[Alpha-Transfer]]
- [[Validation-Pipeline]]、[[Operational-Responsibility]]

## 原文恢复（2026-12-01）

由历史 Git 提交 `8d175cf80497f2f8d42c56d180e4e93ee0141cd9^` 恢复既有 Raw；正文 SHA-256 与原 Registry 一致（`a827259db31f61fa10d79b631d52fae4b5a6ad763981f1061e96c37fa652c1a0`）。历史未恢复说明保留为当时状态；本次不改变编译判断。
