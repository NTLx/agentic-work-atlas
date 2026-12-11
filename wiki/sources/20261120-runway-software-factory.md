---
type: source-summary
title: "Building a Software Factory"
created: 2026-12-11
updated: 2026-12-11
canonical_url: "https://runway.com/news/engineering/building-a-software-factory"
raw_state: full
raw_storage: r2
tags:
  - AI-Agent
  - Software-Engineering
  - agentic-engineering
  - verification
  - organization
evidence_level: medium
claim_type: mixed
source_locator:
  - "Every Step Needed an Engineer：传统七站交付流水线及 review 瓶颈"
  - "Let Agents Get to Green：Agent 写代码、处理 CI、修复测试与 rebase"
  - "Let Agents Review：具有完整上下文的 AI Reviewer"
  - "Let Agents Approve：按风险分层的 AI 审批与人类保留门"
  - "Let Agents Run QA：浏览器 Agent 并行测试真实产品"
  - "Let Agents Watch Main：故障诊断、修复与自动回滚"
  - "Let Agents Run the Factory：协调 Agent 调度、合并与例外升级"
  - "Where Each Station Stands Today：吞吐量、审批等待时间和阶段指标"
  - "The Engineer’s Role：工程师转向决策、规则与消除 Agent 摩擦"
  - "What’s Next：瓶颈进一步上移到决定做什么"
---

# Building a Software Factory：把软件交付流水线逐站交给 Agent

来源：[Runway Engineering](https://runway.com/news/engineering/building-a-software-factory)，作者 Alejandro Alvarez（Technical Staff），2026-11-20。

## 核心判断

Runway 描述的软件工厂不是“让 Agent 多写代码”，而是将软件交付拆成七个可观察站点，逐步把执行权交给 Agent，同时用风险分层、独立验证、精确提交门禁、幂等操作、人工升级和回滚控制边界。

其重要性在于展示了一种渐进式自治路径：先让 Agent 写代码并通过 CI，再交给 Agent review、低风险审批、产品 QA、主干修复，最后由协调 Agent 组织任务和合并。每一步都定义了问题、构建的机制和效果判据；人类没有消失，而是从逐 PR 操作迁移到目标、架构、风险策略和例外处理。

## 1. 七站软件交付流水线

| 站点 | Agent 承担的工作 | 人类仍保留的边界 |
|---|---|---|
| 1. Write | 根据任务实现变更 | 定义任务、审批计划 |
| 2. Pass CI | 运行 CI、修复测试、lint、冲突并 rebase | 处理超出既定规则的例外 |
| 3. Review | AI Reviewer 根据计划、diff 和周边代码检查 | 必要时人工审查 |
| 4. Approve | 按风险级别决定审批路径 | 高风险与关键代码仍由人和 code owners 审批 |
| 5. QA | Agent 通过浏览器像用户一样操作产品 | 产品行为与缺陷判据仍需定义 |
| 6. Fix breaks | 诊断主干告警、修复已知问题 | 无法按规则修复时升级给人 |
| 7. Run the line | 协调 Agent 读取 issue tracker、分派任务、排序合并 | 规则规定的人类决策点与停滞处理 |

## 2. 关键机制与证据

### Agent 写代码并自行收敛到绿色 PR

Runway 的云端服务接收任务、要求人类批准计划，然后让 Agent 写代码、开 PR、重跑 CI、修复测试、回答 review 评论并 rebase。作者称，Agent 服务第三个月已处理约 38% 的 PR；在首批 100 个于 11 月上半月合并的 Agent PR 中，78 个没有人类提交。

### AI Reviewer 与风险分层审批

- AI Reviewer 拥有与写代码 Agent 相同的计划、diff 和周边代码上下文。其评论线程在 11 月上半月有 93% 被解决或促成代码修改，9 月为 84%。
- 独立风险评估 Agent 将 PR 评为 low / medium / high，不确定时向高风险取整。
- Low-risk 变更可由 AI 单独审批；Medium-risk 需仓库策略允许；High-risk 交给人。数据库迁移、密钥和身份认证等关键区域仍需 code owners 签字。
- 9–10 月 AI 审批的 977 个 PR 中，人类仅对 15 个提出异议，约 1.5%。作者同时报告 AI-only approvals 的 revert rate 约 0.10%；但 AI 审批主要落在低风险变更，不能直接与人工审批的原始 revert rate 比较。作者另称按风险级别比较后表现相近，但文章没有公开完整分层数据。

### Agent QA、主干修复与自动回滚

- 浏览器 Agent 并行操作真实产品，报告缺陷前先排除自身环境问题并定位代码。首四天发现 86 个确认 bug，其中 74 个被修复、67 个经 rerun 验证；68/71 个修复 PR 完全由 Agent 编写，中位修复时间 4.6 小时。
- 主干告警触发后，Agent 重试检查、诊断失败、应用已知修复；无法按规则处理时呼叫人类。上线后前两周处理约 140 个告警，除一个外均无需协调 Agent 呼叫人类，中位红转绿 23 分钟。生产 health check 失败时，发布系统可自动回滚。
- 每次变更合并前都必须在自己的 preview 环境通过验证。

### Coordinator：从单站自动化到整条产线协调

协调 Agent 读取 issue tracker、分派任务并排序合并；规则要求人工判断或步骤停滞时再升级。上线前先以只读 shadow mode 运行，再由人类判断每个拟议动作。上线后前两周派发超过 14,000 个 Agent 任务，形成约 1,900 个 PR。

Runway 特别列出四项安全护栏：
1. 先只读 shadow mode，再允许写入；
2. 在实际合并的精确 commit 上重新检查门禁；
3. 外部动作必须可安全重复，避免重试造成重复副作用；
4. 人类介入由策略决定，而不是靠 Agent 偶然停下来。

另有单次调用回滚机制。以上是对生产工具故障的直接回应，不是泛化的“多加几个审批步骤”。

## 3. 结果与度量

| 指标 | Runway 披露 | 解释边界 |
|---|---:|---|
| Cloud Agent 合并 PR 占比 | 6 月 0.1%，10 月 38% | 按可归因 PR 统计，不代表全部工程产出 |
| 每周合并 PR | 9 月约 929，10 月中旬后约 2,235 | 六个共同仓库的移动平均 |
| 首次审批等待中位数 | 2 小时以上降至约 5 分钟 | 衡量队列延迟，不等于完整交付周期 |
| AI Reviewer 评论线程处理率 | 9 月 84%，11 月上半月 93% | 被解决或促成代码修改，不等于判定正确 |
| Coordinator 前两周 | 14,000+ Agent tasks，约 1,900 PR | 任务数不是成功率或独立功能数 |
| QA 首四天 | 86 bugs found，74 fixed，67 rerun-verified | 仅统计 QA loop 自己发现的 bug |

作者还描述了一张代码库 friction map：根据 Agent 实现耗时、review 发现的问题、严重程度、返工与收敛时间，对比同等 PR 规模的典型水平，定位 Agent 反复受阻的目录。首批 23 个 PR 复用已有 helper、删除死代码并添加 CI reuse check，涉及文件的重复行下降 16%。

## 4. 工程师角色与瓶颈迁移

当执行流水线自动化后，工程师主要负责：
- 决定做什么、明确目标与优先级；
- 回答架构问题、设定哪些变更可以自动通过；
- 修复 Agent 访问不了的测试环境、凭据、预览部署和基础设施；
- 通过 playbook、文档、核心系统与 CI 检查降低重复摩擦；
- 在 Agent 停滞、风险升高或超出策略时作判断。

文章的最终判断是：软件交付自动化后，瓶颈继续向上游移动到“决定构建什么”。Runway 的长期目标是输入结果描述，由系统完成交付，并在定义好的判断点引入人类。

## 综合评价与局限

1. **自治应逐站扩展，而不是一次性切换为全自动。** 每一站需要独立的准入条件、验证证据、失败回退和人工升级策略。
2. **风险分层比统一审批策略更有用。** 低风险可自动化，不代表身份、密钥、迁移等高风险区域可以沿用相同门槛。
3. **吞吐量提升会把瓶颈转移到下一站。** 写代码加速后，review、approval、QA、主干修复和协调会依次成为新队列。
4. **可观测性应定位 Agent 摩擦，而不只是记录 token。** 环境、权限、预览部署、文档和代码结构都是生产率约束。
5. **数据均为 Runway 自报。** 文章未提供原始 PR 数据、统一任务质量基准、完整风险分层表或外部复现；不同指标分母不同，不能拼成单一“自动化率”。

## 关联知识

- [[Software-Factory]]：把软件生命周期组织为持续运行的 Agent 生产系统。
- [[Software-Development-Autonomy-Levels]]：Pipeline Autonomy 的阶段性案例，尚未转移需求定义权。
- [[Agent-Verification]]：AI review、风险门禁、preview QA、主干回归与回滚。
- [[Agent-Harness]]：协调 Agent、执行环境、状态和安全护栏。
- [[Agentic-Engineering]]：从代码生成转向可验证交付。
- [[Agent-Orchestration]]、[[Validation-Pipeline]]：任务分派与分层验收。
