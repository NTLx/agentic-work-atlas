---
type: source-summary
title: "How Anthropic enables self-service data analytics with Claude"
created: 2026-06-05
updated: 2026-11-28
tags:
  - source-summary
  - data-analytics
  - context-engineering
  - enterprise-ai
evidence_level: medium
raw_state: full
raw_storage: r2
canonical_url: "https://claude.com/blog/how-anthropic-enables-self-service-data-analytics-with-claude"
---

# How Anthropic enables self-service data analytics with Claude

> Anthropic数据科学与工程团队，2026-06-03。内部系统案例和离线实验自报，未公布可独立复算的完整数据。

## 编译摘要

### 业务语义与技能

直接接入仓库仍可能选错实体/指标、使用陈旧定义或找不到材料。作者区分数据基础（模型、测试、canonical datasets）与语义来源（指标、lineage、历史SQL、组织业务上下文）、按需加载的knowledge skill及runbook skill。自动生成的语义定义在其eval中不如较小的人审语义层；建议AI起草文档、人负责定义。语义层优先是skill instruction要求，不等同不可绕过的查询权限门禁。表grain、范围、排除条件、默认过滤、join及例外须可核验。SQL执行仍可能错，不是所有分析问题只有一个正确答案。

### 原文数据与不同分母

- 95%业务分析查询由Claude自动化、aggregate约95%准确，为厂商概括；完整查询分母、采样与在线判分方法未披露。
- 内部离线eval无skill时≤21%、加入后aggregate>95%、部分域约99%。未给完整样本、重复次数、模型/任务匹配与置信区间，非通用增益。
- 固定离线集的历史SQL消融：开放数千份SQL、trace确认读取，准确率变化任一方向<1个百分点；错误题约80%的答案存在于corpus，存在答案不预测改对。不是证明所有RAG无效或所有错误只因结构；原文建议提炼领域参考与分析模式。三轮继续细化文档净负；较便宜reviewer损失大部分收益且无实质提速。
- 离线准确率上线约95%→一个月约65%，属该历史维护漂移。约90% data-model PR含skill改动；review hook flags reporting-model改动未触及skill，非所有PR均须改Skill或已证明硬阻断。merge后同步不同运行入口，不等于各入口已实测答案完全相同。
- 对抗审查在eval中准确率增加6%（原文未说明相对百分比还是百分点），Token+32%、延迟+72%；不是匹配任务TCO或保证高风险正确。

### 评估、反馈与沉默失败

Dashboard-based问题自动生成后人验证，长尾题从业务上下文生成，用户纠正为候选题。按日期/稳定事实或查询判据锚定真值，记录skill版本、Git SHA、model ID、逐断言结果及成本/耗时，变更按依赖复跑。初始约90%域发布门槛、几打题目、离线接近100%是作者经验/目标，不是统一生产安全标准。线上监测语义层命中及纠正措辞，定时Agent提文档PR给owner，候选纠正也进eval；需防错误反馈、答案泄漏和过拟合，独立留出题。provenance footer展示来源层级、时效和owner，原文明确不提高答案正确性本身。领导层使用前人签核、每日KPI与认可dashboard核对仍不能完全解决沉默失败；共享错误基准会漏报。

## 回核与本库综合（2026-11-28）

本地Raw L1–33是短摘编，不是全文；重新取得[canonical全文](https://claude.com/resources/articles/how-anthropic-enables-self-service-data-analytics-with-claude)，核正文Data foundations/Sources of truth/Skills/Validation/Ablation/Online及附录起始的角色/查询边界。未取内部数据、完整eval、生产日志或复跑。先小范围可靠数据集、知识skill与验收问题，再按失败模式、风险和净收益改进；业务语义、资源授权、查询正确、实际结果、版本与人工复核分别验收。现有可靠接口优先，不把数据仓库迁移、固定层级或全量对抗审查作为必要条件。

## 关联概念

- [[Agentic-Analytics]]、[[Context-Engineering]]、[[Company-Brain]]
- [[Knowledge-Compilation]]、[[Enterprise-AI-Learning-Gap]]、[[Thin-Harness-Fat-Skills]]
- [[Validation-Pipeline]]、[[Agent-Verification]]
