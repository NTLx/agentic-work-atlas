---
type: source-summary
title: "How we contain Claude across products"
created: 2026-05-27
updated: 2026-11-28
tags:
  - source-summary
  - agent-security
  - containment
  - Anthropic
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://www.anthropic.com/engineering/how-we-contain-claude"
---

# How we contain Claude across products

## 编译摘要

### 1. 浓缩

- **核心结论1**: Agent 安全的正确策略是"先环境层 containment，再模型层 steering"——环境强制边界与模型层防御互补，边界覆盖范围及实现仍需验证
  - 关键证据: 内部红队同一直接注入提示25次重试中24次外传成功；允许目的地的案例说明域名准入不等于具体API操作或目标账户授权。作者建议资源边界控制，非所有模型机制在任何条件下均无效的证明。
- **核心结论2**: 隔离强度必须匹配用户的监督能力——开发者可以读 bash，知识工作者不能
  - 关键证据: Claude Code的OS沙箱减少84%审批提示为自报；Cowork从full-VM转为host-mode，代码执行留在VM，Agent loop和本地MCP server在宿主环境。用户专业能力是设计因素而非唯一充分条件。
- **核心结论3**: 自建组件是最弱环节——经过对抗加固的标准基础设施（gVisor、seccomp、hypervisor）比自研代理/白名单更可靠
  - 关键证据: 所述案例中成熟隔离组件保持有效，而外围自建组件有失败；不是成熟组件无漏洞或自建必然不可靠的统计证明。

### 2. 质疑

- **关于"环境层优先"的普适性**: 本文基于 Anthropic 自家三款产品的经验，但大多数企业 Agent 部署无法像 Claude Cowork 那样使用完整 VM——成本和性能约束下，环境层优先是否可行？
- **关于 93% 审批率数据**: 用户批准 93% 的权限提示可能说明 Agent 做得好（不需要频繁打断），也可能说明审批疲劳——两种解读导致相反的设计决策
- **关于 VM 模式的 EDR 盲区**: 文章承认隔离也把端点检测软件挡在外面，这对合规要求高的企业是实质性障碍，文中只提供了 OTLP 日志导出作为降级方案
- **关于"模型改进后风险不缩小"**: 文章指出更强模型犯更少明显错误但能找到更出人意料的绕过路径——这是否意味着 containment 策略永远在追赶？

### 3. 对标

- **跨域关联1**: 类似微服务架构中的"最小权限原则"和"零信任网络"——Agent containment 把网络安全的成熟原则应用于 AI Agent 场景
- **跨域关联2**: 与 [[Agent-Harness]] 的"安全执行环境"组件（第 12 个）互补——Agent-Harness 定义组件，Agent-Containment 定义隔离策略和安全架构
- **跨域关联3**: 与 [[Verifiability]] 形成两层防御——Verifiability 是事后可验证，Containment 是事前不可达。两者共同构成 Agent 安全的"验证+隔离"双保险

### 证据边界（2026-11-28）

回查[官方文章](https://www.anthropic.com/research/how-we-contain-claude)各相关节，官方显示2026-05-25，Raw published记录05-27；不修改Raw/路径。93%是权限提示批准占比、84%是提示减少、经验用户约2倍自动批准且更频繁中断均为厂商历史遥测，未给事故率/匹配对照。另核[Auto mode技术说明](https://www.anthropic.com/research/claude-code-auto-mode) Results：10000内部动作、52真实过度行动、1000合成外传；完整pipeline分别0.4% FPR、17% FNR、5.7% FNR。83%为真实过度行为集召回近似值，不是总体安全率。Opus 4.7 Gray Swan单次0.1%、100次适应性尝试5–6%为文章转述；未核底层system card，不当作生产概率。红队24/25为同一提示重试，不是25名员工或义务缺失试验。Cowork挂载模式、会话token、host-mode及EDR盲区为历史架构，未实测当前产品。保护数据需按资源、主体、用途、实际动作和出口验收；不把域名白名单或日志等同授权保证。未复跑或新增Raw。

### 关联概念

- [[Agent-Containment]]
- [[Agent-Harness]]
- [[Verifiability]]
- [[Security-Hardening-Phase]]
