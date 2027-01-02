---
type: source-summary
title: "Context is an enterprise-wide project, not a departmental one"
canonical_url: "https://www.databricks.com/blog/context-enterprise-wide-project-not-departmental-one"
author: "Matt Kixmoeller"
published: 2026-12-17
created: 2027-01-02
updated: 2027-01-02
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - enterprise-ontology
  - context-engineering
  - enterprise-ai
source_locator:
  - "Context built project by project goes stale：横向企业本体"
  - "Without shared context：Token 探索成本与准确性问题"
  - "Autonomous AI raises the stakes：企业上下文与个人上下文"
  - "Deep context lets leaders ask bigger questions"
  - "Spend and the ontology both need governing"
---

# Databricks：企业上下文应成为横向基础设施，而非部门级项目

## 核心主张

Databricks 的 Matt Kixmoeller 认为，企业 AI 上下文不应随着每个部门、每个 Agent 项目各自采集一套局部知识。项目式上下文会形成孤岛并快速陈旧；企业应建设可跨应用复用的 horizontal ontology，使不同 Agent 共享对业务对象、指标、关系和运营方式的理解。

作者用地图类比本体：它不仅定位数据，还提供指标含义、相关概念和业务元数据。缺少共享上下文时，不同 Agent 可能重复探索、消耗更多 Token，并基于不同的“事实视图”产生不一致结论。

## 关键机制

- **上下文与治理是同一问题的两面**：上下文越深，Agent 越能理解业务；但本体也必须与数据一起受权限治理，用户角色、范围和权限不同，可见语义与数据也应不同。
- **自主性提高了上下文要求**：从用户逐次提问转向主动、持续工作的 Agent，需要同时理解企业整体、员工角色和个人工作情境。没有业务直觉的主动助手只会更积极地做错事。
- **上下文提升问题空间**：当管理者不再花大量时间搜集证据，可以从局部问答转向情景规划、流程重构和更高层次的问题；前提是底层业务定义可信。
- **本体需要持续治理和学习**：人工整理核心指标和流程仍有价值，但无法覆盖组织全部隐性知识。作者主张结合人工治理资产与技术从数据交互中学习的长尾上下文。
- **Token 预算应与业务价值治理**：可见性、软限额、模型路由和持续观察帮助组织将更高成本模型用于真正需要的任务，而不是默认所有请求都用最昂贵模型。

## 与既有知识的关系

这篇访谈直接补充 [[Enterprise-Ontology-Application]]、[[Ontology]]、[[Agent-Knowledge-Management]] 和 [[Agent-First-Process-Redesign]]。它与 [[Context-Engineering-vs-Knowledge-Compilation]] 的连接点是：Context 不应等同于单次 Prompt 的临时拼接；企业需要可治理、跨任务复用的业务语义资产。它也与 [[Enterprise-AI-Factory]] 相连：工厂要跨流程复制能力，必须共享权威定义与访问边界。

## 证据边界

本文是 Databricks 产品与战略立场下的访谈，Unity Ontology 的能力、自动学习和业务收益主要由厂商代表描述，没有提供跨企业独立对照数据，也没有量化“横向本体”相较于项目级上下文的成本/准确率提升。作者关于更多 Token 与更低准确性的机制解释合理，但本文没有实验识别因果。

“企业统一上下文”也不等于所有 Agent 共享一份无差别、无权限边界的全局记忆。合理架构需要共享语义、分域事实、身份权限和版本治理；局部领域模型仍可存在，但必须能映射到共同概念并处理冲突。

**综合判断**：企业上下文的核心不是“把更多文档塞给每个 Agent”，而是建立一套跨部门共享、权限感知、能持续修订的业务语义基础设施。它是 Agent 规模化的组织资产，但不是脱离数据治理、业务责任和评测而独立存在的知识图谱项目。
