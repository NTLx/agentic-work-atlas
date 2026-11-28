---
type: source-summary
title: "An Organizational Second Brain: Building an AI That Learns From Experts"
canonical_url: "https://engineering.fb.com/2026/09/02/ml-applications/organizational-second-brain-ai-learns-from-experts/"
raw_state: index
original_raw_file: "20260902-meta-organizational-second-brain.md"
original_body_sha256: "a19011d04fdf8504ba840bdc1d139f96cdf81ab1ce088e1ee1653a950b82e3d3"
indexed_at: "2026-09-05T01:57:30+08:00"
created: 2026-09-05
updated: 2026-11-28
tags:
  - source-summary
  - knowledge-management
  - agentic-engineering
evidence_level: medium
claim_type: mixed
---

# An Organizational Second Brain: Building an AI That Learns From Experts

> Meta Engineering，2026-09-02，特定合规域Agent实例。原Raw为index，保持canonical及原hash。

## 编译摘要

### 知识与方法分离

作者离线提炼组织立场，200+文件包含position、taxonomy/vocabulary、routing indexes与gateway，YAML声明depends_on/referenced_by。高频高密度知识放wiki，情境化长尾证据用semantic/lexical RAG。recipes为可组合程序，引用知识而不重复领域事实，按阶段加载；checkpoint和歧义escalation保留专家判断。显式依赖有助影响分析，非依赖完整、路由语义正确、访问授权或所有失效都可唯一归因的证明。

### 反馈归因及晋升

原文四步diagnose→compile→validate→expert review。作者从会话反馈及knowledge manifest提取实质信号，再查真实知识文件，判断材料缺答案（知识）、材料含答案但仍错（recipe）、专家不一致（歧义）。该归因规则为局部启发式；还可能是检索未命中、陈旧冲突、权限、工具/环境、模型执行或验收错误，需结合真实证据，不能强制三类互斥完备。

子Agent并行检查影响，另一个fresh context Agent只看diff做对抗审查，lint检查引用、文件预算、ID及环。随后以原失败场景targeted replay、独立判分、Q&A等回归集，失败重试；专家批准落地后将原场景及验证答案加入回归。fresh context减少接收提案理由，不保证独立偏差，diff-only也可能缺失必要上下文；blind judge不消除共享错误、泄漏或确认偏差。确定性结构校验仅证明其规则，回归集内通过不等于未知场景无回归。历史政策合法变化可能需要经授权更新旧oracle，不能永远冻结旧答案或由待验对象自行削弱测试。

## 关键数据及证据边界

[Meta官方正文](https://engineering.fb.com/2026/09/02/ml-applications/organizational-second-brain-ai-learns-from-experts/) L18–131，重构自报每turn Token消耗约降80%，不是整个任务/TCO或同质量独立对照。六周三sprint后自报SME几乎总评有用、单次assessment days→minutes、zero regressions及自动化编辑收益；无完整测试集规模、定义、通过/重试分母、测量窗口或失败率、成本与独立对照。30秒review为作者概括，不是普适专家验收时限。无模型重训不等于无学习/维护成本；Git文本可回滚不自动撤销衍生结论或外部业务后果。

## 回核与本库综合（2026-11-28）

取得canonical正文、结构、归因、验证及结果段，未访问内部实现、样本、实际权限、架构图原图或独立复跑。不把作者“永久复利/无回归/领域无关”主张当已证保证。保留原index及hash，不以新网页内容覆盖历史版本。与[[Company-Brain]]、[[Knowledge-Compilation]]和[[Lessons-MD-Self-Improvement]]结合：来源、事实、组织立场、程序与候选纠正明确区分；实际访问权限、知识依赖、时效、撤销及证据完整性需独立验证。针对真实失败优先最小编辑，保护oracle，冻结留出案例并核正常效用、误判及版本，按实际风险专家审核。现有Wiki文件与测试可承载候选实践，不要求新增层、重构Schema或自动改规则。

## 关联概念

- [[Knowledge-Compilation]]、[[Company-Brain]]、[[Institutional-Knowledge]]
- [[Harness-Engineering]]、[[Progressive-Disclosure]]、[[RAG-vs-LLM-Wiki]]
- [[Validation-Pipeline]]、[[Lessons-MD-Self-Improvement]]
