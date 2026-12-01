---
type: source-summary
title: "Towards Autonomous Software Development (Position Paper, 完整版)"
canonical_url: "https://rdi.berkeley.edu/assets/position-auto-sd.pdf"
raw_state: full
source_raw:
  - "[[20260708-towards-autonomous-software-dev]]"
created: 2026-07-28
updated: 2026-11-29
tags:
  - source-summary
  - agentic-engineering
  - verification
  - security
evidence_level: medium
claim_type: mixed
---

# Towards Autonomous Software Development（完整 position paper）

> Wang等，[原始PDF](https://rdi.berkeley.edu/assets/position-auto-sd.pdf)，38页；第93轮核§2.2–2.3、§3.4–3.6、§4.1及§5、附录连续演化相关段和引用定位。截图核PDF第4页（零起始页3）。保留历史索引、hash和日期，未恢复原字节或逐条审查所有参考文献。与[[20260726-berkeley-auto-software-dev]]同研究线。

## 编译摘要

### 1. 完整版增量

- §2.2–2.3针对长期维护软件；一次性脚本/分析/胶水代码较少涉及持续演化，但错误意图、幻觉及副作用仍有风险。I设计实现、II增加测试审计部署、III再增加需求；阶段存在反馈与协商，部署后也可canary/压力测试。横切规格、时长、监督不同，级别不是能力或可靠性标量。
- §3.4讨论实现与测试共同错误、独立verifier与generator可能互不理解或共同适应至错误一致，故建议同时审查产物和生成过程。是失败机制分析，不是独立验证无效定理；需要独立规格、真实oracle、争议处理及覆盖证据，不依赖代码阅读或跨模型身份单独保证正确。
- §4.1转引[21] Vericoding（arXiv:2509.22908）：相同算法任务中Dafny约>80%、Lean27%，附录另列Verus44%、Dafny82%；自然语言描述改善较小，论文据此推测形式推理瓶颈。未回核原研究模型/任务/配置或显著性，故仅保留为待核引用，不断言上下文无用或各语言固有难度固定。
- §3.5及研究议程转引MAST，讨论沟通不一致、规格漂移、slopsquatting及toxic-skill传播；结构化协议可辅助约束与审计，不证明自然语言通信不可用或架构优化必然是唯一瓶颈。未回核各原研究。
- §5明确两种替代观点：长期人机专业化合作，或能力扩展逐步缓解限制。作者不赞成将其视为主要路径，但属观点之争；组织缩小、实现劳动吸收、生态审计行业扩张仍为预测。规范及法律的引述属于当时讨论，不作为现行监管期限或责任定论，实际法律需另核法域、事实和最新条文。撤回旧编译对作者隐秘动机及Cursor自引C编译器的错误归因；[22]实际为Nicholas Carlini的Anthropic Engineering文章。

### 2. 补核连续演化的实证来源

- [EvoClaw v1](https://arxiv.org/html/2603.13428v1)，2026-03-13，§4–5、Table2。98个依赖里程碑来自真实仓库；外部DAG规划器分发需求，开发工作区累积变化，每次提交快照独立评估；独立设置重置至canonical snapshot。非Agent自主制定需求。
- Recall为F2P所需测试修复比例，Precision为(修复数+1)/(修复数+回归数+1)；Score为每里程碑两者调和均值再平均，Resolve须全部F2P/P2P通过。Table2共15个模型/Harness配置，连续设置最佳Score为Opus4.6+OpenHands 38.03%，其Resolve 8.46%；最高Resolve为Gemini3Pro+Gemini CLI 13.37%，Score 24.25%。论文所报独立设置>80%为Score，不可解释为同模型解决率80→38%。不同框架、预算及测试合同影响结果。
- 连续评估暴露累积依赖与回归风险，而不是仅延长运行时间；不能据此得出时间视野与质量的普遍衰减曲线、当前所有模型上限或实际生产缺陷率。未重跑、核全部轨迹及测试构造或版本后续结果。

### 3. 对标与局限

- [[Software-Development-Autonomy-Levels]]、[[Task-Horizon]]：任务难度、持续状态、生命周期职责及最终结果不同，按实际风险设置授权。
- [[Agent-Verification]]、[[Shared-Memory-Contamination]]：独立验收、工具权限、状态及跨Agent资产治理；形式证明仍相对形式规格及假设，须另核人类意图。
- [[Context-Engineering]]：项目知识可移植及规格漂移为待解决问题，不能以持久化推断实际遵循。
- Position paper的分类/研究议程保留medium/mixed，引用与本论文原创实证区分。新原论文仅补证，未晋升Raw。

### 关联概念

- [[Software-Development-Autonomy-Levels]]
- [[Agent-Verification]]
- [[Task-Horizon]]
- [[Shared-Memory-Contamination]]
- [[Context-Engineering]]

## 原文恢复（2026-12-01）

历史 PDF（`20260708-towards-autonomous-software-dev.pdf`，Git `1960ec68c4c1c72ffab9ea5af0ce945ba97971b3`）原字节 SHA-256 已核对一致：`d046c88d7eeb5f22b145e6bbca0df31e68b64d4f9a035d66a9df6ce1c43a7a31`。从全部 38 个物理页的 PDF 文本层生成同 stem Markdown，保留原提取文本和页定位；当前 Raw 正文 SHA-256 为 `814b2e332d6ec64105d5caf7dcbb400c7c1b9e1eba4a4e6ae1620a5eab4aa695`。图像内文字、仅图形表达的数据、公式与表格的空间布局不保证由文本层完整复现，核对视觉证据时仍使用该历史 PDF。此前索引说明是当时状态；本次不改变既有编译判断。
