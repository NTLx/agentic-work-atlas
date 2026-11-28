---
type: entity
title: Build First Business Ontology
aliases:
  - Build First Business Ontology
  - Business Ontology
  - 业务本体
definition: "先理解业务概念、关系与事实，再按任务选用本体或其他语义模型表达、推理及验证的候选方法；形式推理不替代数据校验及实际授权。"
created: "2026-08-17"
updated: 2026-11-28
evidence_level: low
claim_type: synthesized
tags:
  - entity
  - ontology
  - enterprise-AI
  - method
related_entities:
  - "[[Ontology-Agent]]"
  - "[[Harness-Engineering]]"
source_raw:
  - "[[20260420-build-first-business-ontology]]"
  - "[[20260420-ontology-enterprise-ai-agent]]"
  - "[[20260420-ontology-meets-agent-case-study]]"
  - "[[20260613-ontology-for-agent-optimization]]"
  - "[[20260613-ontology-tokenmaxxing]]"
---

# Build First Business Ontology（先建业务本体）

> [!definition] 定义
> 本库对两组同源文章的综合命名：先理解业务对象、关系、概念与事实，再按任务选择本体或其他语义模型表达、推理及验证。形式本体是候选工程方式，不要求所有Agent先建设OWL系统。

## 概念与事实的分离

| 概念 | 含义及边界 |
|---|---|
| TBox | 术语、公理、类别及概念关系；不是普通数据库DDL或可执行审批条件 |
| ABox | 关于个体、关系和属性的断言；断言不自动成为真实、最新且获授权的数据 |
| RDF/RDFS/OWL | RDF图可表达事实和schema；OWL可表达术语与个体断言，RDFS也有语义；不能以语言划分TBox/ABox |
| Reasoner | 根据采用的形式语义及公理计算蕴含/一致性等；不独立核验现实事实、业务完整性或授权 |
| 数据校验 | 对具体数据及约束检查，例如关系库约束或RDF的SHACL；区别于逻辑蕴含 |
| 业务动作 | 适用策略、实时库存/质检、资源端授权、并发及状态回读；不是由类成员关系自动执行 |

[W3C OWL 2 Primer](https://www.w3.org/TR/owl2-primer/) §2–3：开放世界下缺少断言不等于否定；OWL不是用于规定所有必填事实的schema校验语言。属性domain/range可用于推断类型，而非一律拒绝不符合预期的数据。存在性限制可以被未显式命名的对象满足，不证明实际库存记录完整。用[SHACL](https://www.w3.org/TR/shacl/)或适用数据验证检查指定图/约束的符合性，仍不证明现实正确或实际授权。

## 教学实例与具体测试盲点

[[20260420-build-first-business-ontology]]：订单、库存占用、发货、客户与VIP，ReadyToShipOrder按存在质检通过的库存占用定义，ExpediteEligibleOrder按可发货且VIP分类。作者使用Protégé/HermiT和Owlready2演示；原Raw中的可发货条件没有明确数量充分、全部分配质检通过、时间或状态原子性等业务门槛，不得将其当生产发货规则。

[原作者demo-ontology仓库](https://github.com/pingcy/demo-ontology)及[test_reasoning.py](https://raw.githubusercontent.com/pingcy/demo-ontology/main/test_reasoning.py)：固定A1024负样本以不在instances()判定，代表该次实现未列入正类，而非逻辑已蕴含否定或所有不满足条件的订单均被拒。新增订单设置availableQty=10/requiredQty=5并计算ready与expedite，末尾只对expedite断言；数量对比是否进入实际公理不能从测试输入推知。原OWX直取失败，未验证实际全部公理或执行测试。对生产应分别验证肯定资格、显式否定/未知、缺失或冲突、库存不足、多占用、变更及权限；未知不能自动视为已授权。

## 关键数据点

- 五个source_raw实为两个同源系列（2026-04三篇、2026-06两篇），日期前缀为剪藏组织方式，不代表五个独立试验。原教程发布2026-03-02、剪藏04-20，Raw L1–373。本轮原微信不可达，基于完整本地材料与W3C、公开仓库测试文件核验；其他4篇沿已有编译/此前核验，不另核销。
- 教程固定订单两例及新增一例，不是跨企业准确率、成本、吞吐或安全研究。仓库README的成功示例非本轮实际运行结果。
- [[20260901-databricks-genie-ontology-data-stack]]的核心人工建模+长尾推断是厂商语义资产及检索机制，非OWL推理机证明；可按域、实际风险及已有能力渐进建设，不用此案例证明全面形式本体必需。

## 前提与局限性

业务事实需要来源、时效、授权、身份消歧、适用范围及变更控制；逻辑一致不表示信息完整或流程可安全执行。RDF库、属性图、关系schema、指标层、普通规则与检索可互补，按实际能力及测试选择；不能由存储类型推断必然支持完整OWL、推理性能或许可。简单场景可用已有关系约束和明确规则，不强制完整本体工程。2026-11-28未实际安装reasoner、取得OWX文件或重放推理；未全面重核其他四篇原始材料，不声称已验证教学结果或生产部署。保留low证据等级，形式语义引用规范与方法实际收益证据分开。

## 关联概念

- [[Ontology]]、[[Ontology-Agent]]、[[Harness-Engineering]] — 语义与运行接口。
- [[Agentic-Analytics]]、[[Machine-Readable-Processes]] — 指标及业务契约。
- [[Constraint-Infrastructure]]、[[Validation-Pipeline]] — 实际约束和验收。
