---
type: source-summary
title: "20260420-build-first-business-ontology"
created: 2026-05-24
updated: 2026-11-28
tags:
  - source-summary
  - ontology
  - enterprise-AI
evidence_level: low
raw_state: full
raw_storage: r2
canonical_url: "https://mp.weixin.qq.com/s/zbBZJQ2MFBn-OcetV4fg5Q"
---

# 手把手带你构建第一个业务本体（Ontology）：为 Agent 绘制业务地图

> AI大模型应用实践，原Raw发布2026-03-02，剪藏2026-04-20。教学案例与方法观点，非企业生产对照。

## 编译摘要

TBox表达术语、公理和概念关系，ABox记录关于具体个体的断言；推理依据公理及断言计算蕴含和一致性。与数据库schema/data的类比有限，RDF可承载schema和事实，OWL亦可表达个体断言，不应把RDF与ABox、OWL与TBox等同。Protégé/HermiT/Owlready2是作者教学工具；三元组库、属性图及SPARQL支持范围按实现核验。

教程将Order、InventoryAllocation、Shipment、Customer/VIP及hasAllocation、hasCustomer等建模。ReadyToShipOrder按存在库存占用且该占用质检通过定义，ExpediteEligibleOrder进一步要求VIP。A1024关联普通客户且质检false，A1025关联VIP且true；作者称HermiT将后者分类。Python示例创建新订单、注入库存及客户事实，运行reasoner，再检查类成员；未展示实际完整OWL文件及全部发货条件。存在一个合格占用不保证库存总量、全部分配、当前状态或并发锁定充足。

## 形式语义与验证边界（2026-11-28）

[W3C OWL 2 Primer](https://www.w3.org/TR/owl2-primer/) §2–3：开放世界语义下未知道事实不等于事实为假，OWL不是强制必填字段的schema语言，domain/range可产生类型推断。类成员未被推出不等于其补类成员已被推出。逻辑一致性也不等于业务数据完整、真实、当前或获授权。对具体数据图的约束可用[SHACL](https://www.w3.org/TR/shacl/)验证，或沿用现有数据库、程序规则和实际业务事务；SHACL通过也不是现实事实或授权证明。

本地Raw L1–373回读；[原微信](https://mp.weixin.qq.com/s/zbBZJQ2MFBn-OcetV4fg5Q)不可达。[原作者仓库](https://github.com/pingcy/demo-ontology) README及[实际测试文件](https://raw.githubusercontent.com/pingcy/demo-ontology/main/test_reasoning.py)已读：固定订单负例检查not in instances()，只能证明该次结果未列入正类，非显式否定；新订单设availableQty=10/requiredQty=5，同时计算ready/expedite但末尾只断言expedite，不能从输入推出数量比较确实属于本体公理。OWX原文件直取失败，未核全部公理、安装Owlready2/HermiT或执行测试。README成功示例为作者结果，非本轮复现。原文Python片段也非可独立直接运行的完整脚本。

**本库综合**：业务资格、未知/否定、数据校验及执行授权分离；按实际任务验证库存不足、缺失/冲突、多占用、状态变更、负样本及并发。对发货等真实动作须依当前业务策略、明确授权和资源端状态，不能把未获正分类视为逻辑否定或把分类当执行权限。形式本体仅一种语义建模候选，既有schema/规则足够时不强制新增推理服务；其他同源文章未在本轮全部重核，不据此称五项独立实证。

## 关联概念

- [[Build-First-Business-Ontology]]、[[Ontology]]、[[Ontology-Agent]]
- [[Enterprise-Ontology-Application]]、[[Constraint-Infrastructure]]、[[Validation-Pipeline]]
