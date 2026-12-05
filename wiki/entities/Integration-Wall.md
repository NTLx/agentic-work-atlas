---
type: entity
title: Integration Wall
aliases:
  - Integration Wall
  - 集成之墙
  - AI 集成之墙
definition: "AI从演示进入真实业务时面临的技术、数据、权限、流程、合规、运行及组织约束；解决方式依实际任务选择。"
created: 2026-05-22
updated: 2026-12-05
evidence_level: medium
claim_type: mixed
tags:
  - AI-deployment
  - enterprise
related_entities:
  - "[[Forward-Deployed-Engineer]]"
  - "[[Ode-with-Anthropic]]"
  - "[[AI-Ready-Organization]]"
  - "[[Machine-Readable-Processes]]"
  - "[[Deployment-Product-Flywheel]]"
  - "[[Hardware-Sovereignty]]"
  - "[[Evaluation-Set]]"
  - "[[Layered-AI-Sourcing]]"
  - "[[Open-Source-Operational-AI-Framework]]"
  - "[[Alert-Closed-Loop]]"
source_raw:
  - "[[当我们谈论 FDE 时，我们在谈论什么？]]"
  - "[[Forward Deployed Engineer：AI 时代的新宠岗位，到底干什么？]]"
  - "[[The Return of the Deployment Company]]"
  - "[[Open and closed models are on different exponentials]]"
  - "[[20260729-nejm-ai-triggered-rapid-response-mortality]]"
  - "[[20261102-latent-space-legora-legal-agents]]"
  - "[[20261204-latentspace-ode-anthropic-ai-services]]"
---

# Integration Wall（集成之墙）

> [!definition] 定义
> AI从演示进入真实业务时面临的技术、数据、身份权限、流程、合规、运行及组织约束的综合描述。FDE是候选解决方式，不是约束存在的唯一原因或必需角色。

## 关键数据点

- [[当我们谈论 FDE 时，我们在谈论什么？]]称demo/现场工作20/80、主要失败原因在集成、2028年70% FDE项目被迫放弃；这些是作者估计或转引预测，未取得样本及预测方法，不作为实际比例。
- [OpenAI 2026-05-11 DeployCo公告](https://openai.com/index/openai-launches-the-deployment-company/)明确多数持股及控制、初始投资超过40亿美元、已同意收购Tomoro（预计约150名工程师与部署专家）；非5月4日同日成立或全资子公司。公告的工作流重构与交付目标不是实际收益或对全行业趋势的因果验证。[Anthropic 2026-05-04公告](https://www.anthropic.com/news/enterprise-ai-services-company)为另一服务公司面向中型企业的合作计划，既有集成商网络仍继续投入；无普遍自助模式失效的证明。
- [[The Return of the Deployment Company]]的四类风险（知识流向、数据边界、议价及退出能力）及分层sourcing是买方风险分析，不是合同统计或当前监管结论。
- Google水文适配及NEJM AI告警部署在既有[[Open and closed models are on different exponentials]]、[[20260729-nejm-ai-triggered-rapid-response-mortality]]编译中描述实际工作流集成与长期改进；本轮未重核原始研究、临床时间线及指标，不将其作为新增效果证据。
- [[20261102-latent-space-legora-legal-agents]]历史编译引用28:42–32:24，叙述律所已有Microsoft供应商审批和减少DPA供应商的设计选择；本轮读完整编译、原Raw已index，未重新取得转录，不核销该来源，不据此确认现行供应商、DPA条款或所有律所偏好。

## Ode 的现场案例：集成与采用才是交付核心（2026-12）

[[20261204-latentspace-ode-anthropic-ai-services]] 提供了几个具体的集成之墙案例：

- **GRC 配置**：客户的合规软件实施依赖资深人员理解 PDF、客户流程和内部字段，再手动配置系统。AI 助手读取现有材料并调用内部 API，目标是缩短实施周期；它并没有取消实施人员的判断和最终确认。
- **医疗 secondary review**：AI 辅助识别需要复核的编码案例并生成理由，尝试把资深人员的判断支持扩展到更多审核人员。访谈未提供独立准确率或审计结果。
- **工作流采用**：尽量将 AI 嵌入现有 Excel、工单或业务界面，而不是默认要求员工切换到新的 chatbot。新员工 onboarding 是提取和传播隐性知识的一个切口。
- **数据与遗留系统**：大型数据仓库、全面标准化和代码重写不是所有 Agent 项目的前置条件；但也不能据此否定数据治理或现代化。应先验证现有系统是否足以支持目标任务，再决定是否需要更大范围的改造。
- **项目筛选**：对于缺乏明确业务结果、数据/权限不可获得或没有可信技术路径的项目，拒绝或缩小范围可能比启动大型重构更合理。

**判断**：集成之墙不只是 API 和数据格式，还包括业务知识、用户行为、责任边界、审批与变更管理。模型调用能够工作，不代表生产工作流已经成立。

**证据边界**：案例和周期改善主要来自公司访谈，未披露统一基线、独立审计或所有客户的平均效果；应视为交付模式示例，而非行业效果基准。

## 实际部署的最小充分合同（本库综合）

| 维度 | 需查实际状态 |
|---|---|
| 接口与语义 | 版本、身份映射、数据grain、时间、格式及异常；任务真实可执行 |
| 权限与数据流 | 资源端认证授权、最小权限、实际处理方及位置、留存/删除、子处理方、审计与撤销 |
| 工作流 | 业务owner、输入输出、交接、例外、人工或自动验收与失败恢复 |
| 运维 | SLO、成本与预算、监控/告警、版本升级、恢复和可移植性 |
| 采用及价值 | 真实结果、质量、失败/返工、人力及维护成本；与实际基线比较 |

把vendor graph作为数据处理路径及责任检查清单，不将所有新API一律等同于新法律处理方（同供应商不同服务也可能有不同合同与处理范围）。已有供应商审批不能自动覆盖新产品、目的或地域；新增供应商也可能降低集中故障和依赖。逐实际数据流、合同、身份与动作核验，权衡能力、时延、成本、监管及退出，不仅按模型排名或供应商数量。集成成本各项有交互，非直接可加的已测财务公式。必要控制与真实验收不能用部署速度或供应商承诺替代。

## 前提与局限性

2026-11-28回读两篇FDE原Raw、Caffein canonical及OpenAI/Anthropic公告，Stripe和Flybridge核对见Golden-Case；其余关联案例沿已编译材料且未逐项重核，Legora原转录仍待。本实体证据high降medium，表示广义集成问题有多源叙述，非所有因果、比例或FDE优越性已证。没有实际迁移试验、客户合同、法律合规审计或生产权限验证。按目标环境选择原生集成、内部人员、专业服务或外部FDE，不要求单一方法，不修改实际系统。

## 关联概念

- [[Forward-Deployed-Engineer]]、[[AI-Ready-Organization]]、[[Machine-Readable-Processes]]
- [[Deployment-Product-Flywheel]]、[[Golden-Case]]、[[Tacit-Knowledge-Lock-In]]
- [[Hardware-Sovereignty]]、[[Layered-AI-Sourcing]]、[[Open-Source-Operational-AI-Framework]]
- [[Evaluation-Set]]、[[Validation-Pipeline]]、[[Alert-Closed-Loop]]
