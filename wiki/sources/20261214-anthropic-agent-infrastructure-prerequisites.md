---
type: source-summary
title: "Don't let infrastructure slow down your agent build"
canonical_url: "https://claude.com/resources/articles/dont-let-infrastructure-slow-down-your-agent-build"
author: "Alexander Bricken (Anthropic Applied AI and Forward Deployed Engineering)"
published: 2026-12-14
created: 2026-12-31
updated: 2026-12-31
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - ai-deployment
  - agent-infra
  - FDE
source_locator:
  - "开头：15 名 FDE 其中 14 人反映基础设施准备不足，另有 5 个月/2 个月延迟"
  - "Sample project / The production-ready stack：假设应付账款发票异常示例、七项基础设施"
  - "What each component does 1–2：API 容量、业务 SME 测试 Schema、冻结历史数据"
  - "What each component does 3–4：MCP gateway 环境路由与真实评测 runtime"
  - "What each component does 5–6：全链路 transcript、expert review、holdout、eval harness"
  - "What to request in week one / When you don't need all of this：责任人、前期依赖与豁免场景"
---

# Anthropic：企业 Agent 阻塞往往在系统接入、数据与评测基础设施

## 作者身份、证据等级与核心问题

[Anthropic 文章](https://claude.com/resources/articles/dont-let-infrastructure-slow-down-your-agent-build)发表于 **2026-12-14**，作者 Alexander Bricken，归属该公司的 Applied AI / Forward Deployed Engineering 团队。作者称询问了 **15 位 FDE** 最近的项目，其中 **14 位**在工作启动时所需基础设施尚未到位；一项数据访问等待约 **5 个月**，另一项生产 MCP servers 等待约 **2 个月**。这是**供应商团队内 15 人的小规模回顾性访谈**，不构成随机抽样、企业代理市场失败率、归因比较或基础设施改造后真实工期改善。文中制造业 AP（Accounts Payable）Agent 是**假设性教学案例**，并非公开的真实客户工单数/ROI。

主张不是“Agent 必须部署一个统一大平台才能生产”，而是**涉及真实外部动作、多系统接入和领域评测的企业 Agent 若没有接口、代表性样本、可隔离运行时与可观测验证，就会把瓶颈延后暴露到生产阶段**。其示例中 Agent 对比发票、订单、收货单和供应商合同，判定重复开票/运费等异常并提出处理办法；其中“提出解决”不等同实际付款或有权修改总账。

## Seven-piece production-ready stack：真正的能力/依赖/验收关系

| 基础设施 | 若缺失，将导致什么 | 最小可检查的能力和责任 |
| --- | --- | --- |
| **1. Backend access + capacity** | 不可调用生产系统，人工 API 额度不足以支撑多 Agent 并发；常在演示后才暴露 | System owner 批准特定读/写接口；测突发、并发、速率/重试与限流；与敏感权限审查分开 |
| **2. Test-case schema + data intake** | 专家无法把多年隐性判断一次写成 Prompt；测试需要真实异常与明确期望结果 | 与 SME 制定同一 case schema，早期可由 5 条专家案例起步，混合冻结的已关闭真实案例、明确人工判断和排除未来信息 |
| **3. MCP gateway** | 多系统逐一连身份/审批/日志，评测环境容易误碰生产 | 统一经治理 tool 调用路径，按 eval/prod **不同身份和路由**访问冻结副本或生产；密钥放 vault，网关查 identity、授权、审计，外部系统仍核验自己的权限 |
| **4. Agent runtime** | 同一 Agent 本地 Demo 通过，生产的容器/网络/工具版本不同；数百 trial 无法可靠重放 | pin harness 版本、容器与网络策略、资源限制、同构 eval/prod runtime、拒绝无授权外部 egress |
| **5. Observability + expert review** | 只有最终分数，看不出 API 传错/格式不匹配/决策偏差，业务专家无法审核原始结构日志 | 按 run 保存工具输入/输出与版本信息、步骤关联、业务可用评审 UI；敏感 transcript 保留期、访问权限、SSO 与隐私审计 |
| **6. Evaluation harness** | 人工临时重放难比较，变更后质量无回归证据 | 一条命令按固定案例运行真实代理、记录 candidate action **但不修改真实系统**、独立 grader、业务 owner 复核、holdout 集与回归 |
| **7. Release CI/CD** | 测过旧模型/工具配置，却把未经验证的新版本发布上线 | 新版本在 release 前运行固定回归并按设定门槛 gate；跨版本变化含模型、Prompt、Tool、权限/路由与数据快照 |

其中 **七项清单**中的第 7 项在 "production-ready stack" 中明确列出，但正文深入逐项讨论采用六个小节；不应误以为“只有六项”而漏掉 **release CI/CD**。概念上可共用已有 API Gateway、数据复制/测试框架、容器运行时、日志平台和 CI，而不是每项必须造新微服务。Anthropic 提供 Claude Managed Agents 作为一种托管选项，不是不可替代的唯一产品。

## 核心实践：历史已关闭案例的冻结快照比一次性手写标签更易扩展

原文 Figure 4 讨论将真实业务已经处理完毕的异常记录构造为**冻结快照**：提取事件发生时可知的采购单、收据、invoice 与供应商合同，排除实际结案以后才写入的原因、备注和结果，作为 Agent 可读输入；真实处理结果保留为另一个隔离字段供 grading。否则 Agent 会在输入中直接检索到正确答案，得到**泄漏的虚假高分**。

这并不保证历史人工判断必然正确。模型或 Agent 验证需要审核旧 case 的时效、偏差、现行政策、数据完整性和异议；对复杂异常，应记录证据位置与决策理由，而非仅凭最后的“付款通过/拒绝”二分类。历史数据中的患者/客户/供应商敏感信息还需合法测试授权与最小保留。SME 可从可审查的具体实例补充规则，但不能直接让模型自发将反馈写入生产全局规则。

作者举一个真实 FDE 调试个案：某个数据工具调用持续失败，摘要只称部分数据不可用，trace 显示输入 key 需 trim；**一行代码修复**。此例验证 trace 可有诊断价值，不证明所有错误均能一行修复。作者建议第二 Agent从 transcripts 中提炼常见失败并提出新的 eval/代理改进，同时**留出 holdout**以防过拟合；但未公布跨客户回归 uplift 或对 agent 自我改进的全部自动授权政策。

## MCP 网关的强制条件与信任边界

文章举采购、发票、供应商主数据三个不同 MCP servers；通过统一已认证网关接入，按 eval/prod 环境身份选路由，记录全部 tool calls/response。**网关的“统一入口”不等于网关替代所有资源系统做数据授权、也不等于转发后的写操作天然可回滚**。生产 route 需保留调用者身份、任务目的、细粒度权限、速率限制、审计、幂等/重试与外部资源终态回读；eval route 应确保快照只读或写入模拟日志，不得误接生产。

当 Agent 运行为并发异步、可重试任务时，只有日志/trace 无法确认外部副作用成功，须把 **start → authorized action → tool receipt → downstream state → human owner** 区分为多阶段状态。eval 的同构运行时和生产隔离并不冲突：行为路径相同，环境凭据、数据及资源写入路径应分开。需要对所有 connector 的直接/旁路路径做权限审计，不是安全“只需一个 URL”的口号。

## 第一周就提出的基础设施请求，与不必搭全套架构的边界

原文 "What to request in week one" 清单按**角色与依赖**给出：生产数据只读访问（业务 IT、数据 Owner）、API/并发容量和限流压测（系统所有者）、专家同意的 case schema 与初始案例（SME/业务 Sponsor）、MCP gateway eval/prod 双凭据（IT/Security）、统一 runtime（平台组）、transcript/评审 UI（安全/合规/业务）、eval harness（技术+业务），并发提出而不是先完成 Agent 才逐个排队。文章主张**先有可测流程、权限与真实业务代表样本，再进行生产建设**。

但作者明确列出豁免：
- 还在判断用例价值：用 mock data 快速做可撤销原型；
- 单次 model call 且无工具：输入/预期输出表与简短脚本足够；
- 只读静态文档：复用成熟 Agent 工具，不必搞复杂网关；
- 低风险想先达成初期结果：预设任务、轻工作流足够，不应为尚未证实的任务先建宏大平台。

这正是和 [[Agent-Infra]]、[[Forward-Deployed-AI-Enablement]]、[[AI-Deployment-Valley-of-Death]] 的衔接：**生产依赖早申请、实际规模和风险决定基础设施厚度**，避免把工具平台采购变成 AI 价值落地的先行 blocker。

## 对 LLM WiKi 和企业平台工程的可迁移启示（本库推论）

- API Gateway/MCP/ServerFS/自有 n8n 可以复用现有接入和工作流控制，但务必保持**运行时认证主体、测试/生产分流、真正写回/回执与业务数据权属**。本轮没有改造现有服务，也没有证明本库运行设施满足所有七项。
- 自进化 Wiki 候选机制与 Agent Eval 所需的“已结案样本、专用案例 schema、冻结数据、专家裁决、独立 holdout、跟踪版本与实际终态”原则兼容；但内容的语义评价和自动化运行结果不能未经授权自动晋升为业务规范。
- 测试环境隔离、日志与批量 case API 是阶段性能力，而不是所有 Wiki 阅读任务的必需基础设施。先通过真实失败/延迟/权限证据判断哪层最值得补。
- 可复用最小接口：`case_id, input_snapshot_id, expected_outcome, evidence_at_t0, policy_version, authorized_tools, grader, agent/harness_version, trial_result, trace_ref`。该形式为**本库建议**而非 Anthropic 文中强制 Schema。

**边界**：15 人访谈代表供应商视角；流程和数据是否获得审批、真实权限、Shadow 成功到生产价值等都需要在具体系统验证。统一技术栈不是产品成功的充分条件，关键在清晰的业务 Owner、输入/输出合同、授权与终态检查。
