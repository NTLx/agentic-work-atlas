---
type: entity
title: Tacit Knowledge Lock-In
aliases:
  - Tacit Knowledge Lock-In
  - 隐性知识锁定
  - 默会知识锁定
definition: "客户关键业务知识、评测、流程或运行资产难以独立获取、解释、运行或迁移时形成的潜在切换成本；依实际权利及接管能力判断。"
created: 2026-05-23
updated: 2026-12-05
tags:
  - AI-deployment
  - enterprise
  - vendor-lock-in
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Evaluation-Set]]"
  - "[[Forward-Deployed-Engineer]]"
  - "[[Ode-with-Anthropic]]"
  - "[[Integration-Wall]]"
  - "[[Deployment-Product-Flywheel]]"
  - "[[Layered-AI-Sourcing]]"
  - "[[Golden-Case]]"
  - "[[Specialization-Compounds]]"
source_raw:
  - "[[The Return of the Deployment Company]]"
  - "[[Forward deployed engineering at OpenAI]]"
  - "[[20260811-vasuman-ai-adoption-is-a-myth]]"
  - "[[20261204-latentspace-ode-anthropic-ai-services]]"
---

# Tacit Knowledge Lock-In（隐性知识锁定）

> [!definition] 定义
> 客户关键业务知识与评测、流程或运行资产积累后，因难以独立获取、解释、运行或迁移而产生的潜在切换成本。传统软件也存在类似依赖，不要求知识一定储存在供应商侧或供应商有意锁定。

## 关键数据点

- [[The Return of the Deployment Company]] §3.3 Month 1/3/6/12/18是作者设想的累积路径，30%竞品折扣也是情景，不是企业实测、固定期限、真实报价或证明不可逆。缺合同样本、切换频次、费用及恢复质量。
- 原文主张默认供应商拥有eval IP、默认退出只剩空壳；未提供代表性合同调查。实际权属、许可、保留、再利用、转移及删除需按具体合同和适用法律核查，不把作者建议当普遍法定义务。
- [[Forward-Deployed-Engineer]]沿56轮案例：共用harness降低某些定制代码及再次部署耗时，证明不了客户拥有这些资产或可独立迁移。供应商复用与客户能力建设可以同时发生，非必然零和。
- [[20260811-vasuman-ai-adoption-is-a-myth]]沿60轮low证据，内部共享Skill库为候选经验机制，未证明可迁移性或固定人群上限；[[20261102-latent-space-legora-legal-agents]]历史编译提供限制生产trace的反例，本轮未重新取得原转录，不新增核销或确认真实合同。

## 供应商人力资本复利不等于客户隐性知识锁定（2026-12）

[[20261204-latentspace-ode-anthropic-ai-services]] 补充了一个需要区分的机制：Ode 希望把跨项目经验积累在工程师、内部 playbook、skills 和工具中，而不是必然建设通用软件平台。这种供应商侧的人力资本复利本身不等于客户被锁定。

客户锁定风险出现在另一层：客户特定的业务规则、例外处理、evals、提示与流程配置、数据连接、运行依赖和接管知识，如果只存在于服务商人员或不可导出的系统中，客户就无法独立维护或替换供应商。

因此应分别验收两种结果：

- **供应商复用**：服务商能否在合法范围内复用通用工程经验、非客户专有工具和方法。
- **客户能力留存**：客户能否取得并理解自身业务规则、评测、配置、文档、运行手册及必要权限，并在替代环境中完成代表性任务。

二者可以同时成立。合同和交付验收应明确客户专有资产、通用工具、跨客户复用许可、导出格式、版本、交接责任和退出演练；不能仅因服务商声称“经验在团队里”就推断客户资产安全，也不能将供应商通用经验一概视为客户专有知识。

## 退出合同与验收（本库综合）

| 事项 | 合同约定与实际验证 |
|---|---|
| 资产范围 | 明确数据、业务规则、eval输入/期望/评分器、提示及流程、配置、依赖、接口、许可与版本；检查是否完整且实际可读 |
| 权利 | 区分所有权、使用权、导出/迁移许可、跨客户复用限制、保留和删除；不能仅以评测集产权替代运行权 |
| 可移植性 | 用获授权导出的版本在隔离目标环境执行代表性任务、关键边界与回归；验证替代模型/工具兼容，评测oracle不随意弱化 |
| 运行接管 | 权限、密钥再签发、值守、部署、恢复、监控、文档和人员实际演练；导出成功不等于可运行 |
| 退出 | 交接范围、期限、费用、价格保护、旧凭据撤销、数据/缓存/衍生资产处理与业务连续性；必要时核验删除证据及合法保留例外 |

作者建议评测集导出权、续约价格保护、退出交接及内部接管计划；合同条款是候选风险控制，不保证供应商同意或技术上实现。内部备份也须有合法许可及数据保护，不绕过合同。迁移演练可在受控范围先验证代表性工作，不必为每一项目建设第二套完整系统；按真实重要性与退出风险选择。自托管、多供应商及外部服务均可能产生新依赖及维护负担，按实际可替代性和净成本权衡。不能把本地运行等同完全数据主权或无锁定。

## 前提与局限性

2026-11-28回读Caffein Raw L1–701与canonical关键章、yan5xu Raw及官方公告；其他关联材料沿已核内容。作者成本/时间情景非财务模型，不以12–18个月为通用接管期限。未取得客户合同、评测资产、迁移或退出实测。保留medium作为风险机制与治理候选，撤回核心工作流必然最强锁定、评测集产权单独决定复利归属或固定治理动作必然降风险的判断。未实施实际迁移或采购政策。

## 关联概念

- [[Evaluation-Set]]、[[Integration-Wall]]、[[Golden-Case]]
- [[Forward-Deployed-Engineer]]、[[Deployment-Product-Flywheel]]、[[Specialization-Compounds]]
- [[Layered-AI-Sourcing]]、[[Hardware-Sovereignty]]、[[Skills-as-Products]]
- [[Validation-Pipeline]]、[[Company-Brain]]
