---
type: source-summary
title: "AGENTOPS01-BP02: Design multi-agent handoff procedures with human-in-the-loop escalation"
source_raw:
  - "[[20260610-aws-agentic-handoff-contract]]"
canonical_url: "https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentops01-bp02.html"
raw_state: full
source_locator:
  - "handoff as versioned data contract"
  - "task/completed-work/memory-artifacts/handoff-reason package schema"
  - "receiver capability/availability plus handoff latency/completeness/success telemetry"
created: 2026-09-19
updated: 2026-11-29
tags:
  - source-summary
  - governance
  - verification
evidence_level: high
claim_type: extracted
---

# AGENTOPS01-BP02: Design multi-agent handoff procedures with human-in-the-loop escalation

> 本地Raw为定位摘编；2026-11-29回核[AWS Agentic AI Lens正文及实施建议](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/agentops01-bp02.html)。规范性架构指南，而非生产效果研究。

## 编译摘要

### 1. 浓缩

- AWS将交接先定义为数据合同：任务描述、已完成工作、记忆artifact及交接原因，schema版本化使接收方可拒绝不合规包。建议runbook明确验收标准与预期结果。MCP/A2A为示例协议，不证明任意实现兼容或自动支持全部交接语义。
- 发现接收方能力、可用性及验收要求；AWS Registry/Gateway/CloudWatch为该供应商的建议组件，不是通用必需依赖。固定流程也可用已知责任方，关键是接收能力及责任明确、不可用时有处理路径。
- Agent间升级是能力路由；向人升级涉及风险、低置信及重试预算。按任务定义各自触发、权限和真实接收检查。置信阈值需验证，不由模型自报直接决定安全授权。
- 超时提示可能存在死锁而非已证死锁/失败；建议自动重分配或通知，实际有副作用的任务重分配前需确认在途状态、去重及旧执行者的写权限。
- 监测交接成功率、延迟、上下文完整性；这是观测建议而非已证预测最终正确率或节省token的实证。送出、接收、接受责任、继续执行及最终验收应分别记录（综合）。

### 2. 质疑与对标

- 指南未公开真实接手实验、随机packet消融、固定receiver/queue对照或延迟SLO证据。high/extracted仅支持AWS文档明确建议，不表示有效性高证据。本轮未部署产品、验证互操作、成本或真实接收。
- EX-003：明确receiver、packet、acceptance、telemetry；拒收、超时及责任转移测试，并记录重复调查、实际完成、质量及资源成本。
- [[Escalation-Based-Human-Oversight]]、[[Alert-Closed-Loop]]：升级不能止于sender发出；接手者需要信息、能力、权限及实际行动。
- [[Agent-Security]]、[[Three-State-Protocol]]：交接、业务终态、送达与权限独立，重试须避免重复副作用。

## 关联概念

- [[Escalation-Based-Human-Oversight]]
- [[Alert-Closed-Loop]]
- [[Agent-Security]]
- [[Three-State-Protocol]]
