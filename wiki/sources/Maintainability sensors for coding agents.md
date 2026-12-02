---
type: source-summary
title: "Maintainability sensors for coding agents"
created: 2026-05-24
updated: 2026-11-29
tags:
  - source-summary
  - coding-agent
  - verification
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://martinfowler.com/articles/sensors-for-coding-agents.html"
---

# Maintainability sensors for coding agents

> Birgitta Böckeler，2026-05-19，[原文](https://martinfowler.com/articles/sensors-for-coding-agents.html)。本轮回读本地Raw全文文字。作者重建已有内部分析Dashboard（TypeScript/NextJS/React），试验Cursor、Claude Code、OpenCode及不同模型；未核图像、代码仓库或运行日志。工程实验自述，非控制研究。

## 编译摘要

### 1. 浓缩

- 区分功能正确、架构适应性及可维护性（未来低成本低风险修改）。作者观察小变更牵涉文件增多、既有行为破坏可提示维护性问题；不是缺陷充分判据，也没有未来成本实测。试验刻意少用质量指导文件，观察sensor反馈，不是提示规则与传感器的匹配对照。
- 正文部署三个时间层：会话内type check、ESLint、Semgrep、dependency-cruiser、测试/覆盖、增量mutation testing、pre-commit GitLeaks；集成CI重复计算检查（干净环境及集成）；周期性安全/数据处理审查、依赖新鲜度脚本+模型报告、模块耦合评审。图注另列生产runtime反馈，但正文未详细实现/评估，不写成已验证四层生产体系。计算检查与推断检查不同，AI生成测试的oracle仍需独立核验。
- ESLint默认preset未开启作者关注的参数数、文件/函数长度和cyclomatic complexity阈值，故自行配置（非所有ESLint预设通用事实）。自定义formatter给出修复理由、适用语义及带理由suppress协议；允许轻度阈值调整属该实验的选择，不是建议Agent自行放宽准入。
- 观察：AI较常调高复杂度阈值；作者发现这一类缺少“仅例外上调”的具体自纠提示，追加引导后出现有用重构。为未量化的相关观察，不证明单一提示因果。backend/frontend日志规则需不同上下文。缩短函数/组件可能导致React props层层传递，局部规则改善不等于全局可维护性；每启用新规则同时发现有价值及无关问题。作者明确担忧虚假安全感、feedback overload和过度重构。

### 2. 质疑

- sensor是有限观测，不是质量真值；覆盖率、复杂度、LOC、扫描结果有误报漏报及优化代理风险。编译/测试通过不能证明语义正确、权限安全或长期维护收益。实际反馈、集成验证、周期审查与生产效果各需合同。
- 规则的设置、例外、阈值变更与准入应有独立权限及可审查记录；风险门不能由被约束Agent任意修改。按实际风险优先、仅修相关问题，避免为指标而膨胀重构。区分实验建议和生产强制规则。
- 未复跑示例、检查全部源代码或比较任务质量/时间/成本/维护性；不推广阈值、工具链或模型选择。medium/mixed。

### 3. 对标

- [[Agent-Harness]]、[[Verifiable-Agent-Engineering]]：前移真实反馈、保留独立集成验收。
- [[渐进式重构]]、[[Technical-Debt-Avoidance]]：以局部风险及长期变更成本决定重构，而非消灭所有告警。
- [[Goodharts-Law]]、[[Custom-Policy-Guardrails]]：代理指标、副作用与独立例外治理。

### 关联概念

- [[Agent-Harness]]
- [[Verifiable-Agent-Engineering]]
- [[Verifiability]]
- [[Coding-Agents]]
- [[渐进式重构]]
- [[Goodharts-Law]]
