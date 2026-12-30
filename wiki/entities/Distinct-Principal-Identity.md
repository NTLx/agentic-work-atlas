---
type: entity
title: Distinct Principal Identity
aliases:
  - Distinct Principal Identity
  - 独立主体身份
  - Agent Identity
  - Agent Principal
definition: "AI Agent 使用独立身份而非继承用户凭证，实现清晰归因、受限权限和组织级审计追踪。从技术安全模式（service account）到企业组织集成（目录条目、角色分配、邮箱）的完整光谱。"
created: 2026-07-13
updated: 2026-12-30
evidence_level: high
claim_type: mixed
tags:
  - agentic-engineering
  - security
  - enterprise
  - governance
related_entities:
  - "[[Agent-Containment]]"
  - "[[Agent-Harness]]"
  - "[[Plan-is-the-Permission]]"
  - "[[Policy-as-Code-for-Agent-Governance]]"
  - "[[Forward-Deployed-AI-Enablement]]"
source_raw:
  - "[[20261208-claude-workload-authorization-grant-agent-access]]"
  - "[[20260713-microsoft-ships-ai-agents-enterprise-scale]]"
  - "[[20260708-vercel-agent.md]]"
---

# Distinct Principal Identity

## WAG：稳定发行人＋工作负载身份，而非共享 Service Account（2026-12）

[[20261208-claude-workload-authorization-grant-agent-access]] 补强独立 Agent Principal 的**跨系统可实现协议**：IETF [WAG v02](https://datatracker.ietf.org/doc/html/draft-carleton-workload-authz-grant) 将工作负载标识为受信 **WIdP issuer + opaque `sub`**，`sub` 在同一 issuer 下唯一、不可重新赋给其他 Agent；`nickname` 仅用于界面，**不得用于身份或授权**。WIdP 可以向目标 AS 声明角色/可选 scope，但 AS 必须执行自己的 scope/tenant policy，并由资源服务器验证派生的 access token。这个信任关系允许新 Agent 在无需逐个 OAuth client registration 的情况下申请权限，但**Agent 的可追踪身份不等于已批准的用户意图或越权动作**。

Anthropic 公告称 Claude Tag 有 public beta、Managed Agents 有 private beta，Datadog/PostHog MCP 支持、Defakto 支持而 Okta 建设中，属于**公告所述时间点的厂商状态**，没有本库的跨系统实测。草案只处理 Agent **acting on their own behalf**；替用户执行需另设计 delegated principal/actor、approval 和审计链，不可把短期 Agent 令牌误当用户同意。详见 [[Workload-Identity-Federation]]、[[Policy-as-Code-for-Agent-Governance]]。


> [!definition] 定义
> **Distinct Principal Identity** 是 AI Agent 使用独立身份而非继承用户凭证来访问系统资源的架构模式。从技术安全层（service account、权限隔离）到企业组织集成层（目录条目、角色分配、邮箱、经理汇报线），形成完整光谱。

## 技术安全层：核心机制

- **归因基础**：独立身份允许区分主体；需验证每次调用及其委托、审批、实际效果均可关联，不能由身份名称保证审计完整
- **权限隔离**：必须在真实资源侧执行最小权限和授权交集；身份独立不自动排除过宽授权、委托绕过或凭证复用
- **凭证独立管理**: Agent 的凭证可独立吊销、轮换，不影响用户凭证

## 企业组织集成层：Microsoft 实现

Microsoft 访谈描述将 Agent 纳入既有企业身份与组织系统的一种实现路径，不能单凭厂商材料判定行业共识或所有部署的能力：

- Agent 拥有命名的目录条目
- 在组织架构中向经理汇报
- 拥有自己的邮箱
- 有独立的角色分配和审计追踪

> "A misbehaving agent gets bounded by the same access controls that bound a misbehaving employee."（Marco Casalaina, Microsoft）

### Action Surface：身份的意义在于行动

身份定义了 Agent **被允许触达什么**。Agent 还需要**行动面**来完成实际工作——读取收件箱、发送消息、安排会议、编辑共享文档。Microsoft 通过 Work IQ 提供行动面。

### Guardrails at Tool Boundary

Agent 比聊天机器人有更多防御面：不仅读取用户 prompt 和模型回复，还读取工具输出和检索文档。**间接 prompt 注入**攻击面更大。候选防护：在工具调用和响应边界实施策略检查与分类器。共享工具治理可复用，但继承范围依实际路由、配置及绕过路径，分类器不能替代确定性授权。

## 实践案例

| 实现 | 范围 | 身份系统 |
|------|------|---------|
| **Vercel Agent** | 平台资源访问 | 独立 service account，权限由平台显式授予 |
| **Microsoft Foundry** | 企业组织集成 | Entra 扩展（目录条目、角色、邮箱、行动面） |

## 跨域类比

- **CI/CD deploy bot**: 使用独立 service account（如 GitHub Actions 的 `GITHUB_TOKEN`）而非开发者个人 PAT
- **Virtual employee**: Agent-as-employee 与 FDE 的对照——FDE 是嵌入客户的人类工程师，Agent 是嵌入组织的数字员工

## 关键数据点

- Vercel Agent 使用独立 principal identity，不继承用户凭证（2026-07-08）
- Microsoft Foundry 通过 Entra 扩展，使 Agent 拥有目录条目、经理汇报线和邮箱（2026-07-13）
- Microsoft 访谈提出在工具调用和响应边界集中配置 guardrails（2026-07-13）；覆盖率及有效性未独立验证

## 前提与局限性

- 企业身份集成依赖成熟的 IAM 系统（如 Entra/Active Directory）——初创公司可能缺乏
- Agent-as-employee 隐喻可能过度简化 Agent 的组织角色
- 工具边界 guardrails 增加每次工具调用的延迟
- 独立身份的实际安全收益取决于平台的权限隔离实现质量

## 关联概念

- [[Agent-Containment]] — Identity 是 containment 的访问控制层实现
- [[Agent-Harness]] — Identity 是生产 harness 五层架构的第四层
- [[Plan-is-the-Permission]] — 短期动态授权与独立身份互补；仍需执行层检查、真实可达面、审计、撤销和终态验证
- [[Policy-as-Code-for-Agent-Governance]] — Identity 与 policy 结合形成治理体系
- [[Forward-Deployed-AI-Enablement]] — Agent-as-employee 与 FDE 的对照

## 治理三层模型中的位置（07-17 深度思考）

Distinct Principal Identity 处于 Agent 委派治理**三层保证模型**的 L1（表达保证层）。它回答了"谁在行动"——但单独的身份层不能构成治理。完整治理需要：

- **L0（机制保证/独立执行层）**：独立裁决者 + 不可篡改日志 + 独立撤销通道。身份只是 L1——如果撤销通道不独立于 agent runtime，身份再清晰也无法强制收回权限。
- **L+（意图保证/管理者委派决策）**：管理者声明委派范围和承担风险。身份让"谁的 agent 做了什么"可追溯——但追溯到的归因要有人负责，这个人就是 L+ 的管理者。

产业验证（07-17 联网）：Riptides 明确指出"SPIFFE by itself only solves issuance, not policy, posture, or credential lifecycle"——身份（L1）≠ 控制（L0）。Agat Software 正在商业化 agent 执行层 runtime enforcement——这是 L0 在产业中的形态。Stacklok 指出企业架构评审核心问题已从"用哪个 LLM"变成"如何知道 agent 被允许做什么 + 运行时证明 + 事后审计"。

详见：07-17 深度思考（roundtable 4人3轮+think 7层到底）→ 三层保证模型 + 数字主权不可外包残差历史假说（不视为定理）
