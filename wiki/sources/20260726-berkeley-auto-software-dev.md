---
type: source-summary
title: "When Coding Stops Being the Bottleneck: Towards Autonomous Software Development"
canonical_url: "https://rdi.berkeley.edu/blog/auto-software-dev/"
raw_state: full
source_raw:
  - "[[20260726-berkeley-auto-software-dev]]"
source_locator: "Berkeley RDI 原文：## A Shared Vocabulary for Software Autonomy、## Autonomy Has More Than One Dimension、## The Unifying Problem: Preserving Human Intent、## The Mispractice Already Emerging: Level-Skipping、## Six Structural Shifts、## Ten Predictions About the Future of Software Development。"
created: 2026-07-28
updated: 2026-11-29
tags:
  - source-summary
  - agentic-engineering
  - verification
  - organization
evidence_level: medium
claim_type: mixed
---

# When Coding Stops Being the Bottleneck

> Berkeley RDI等12位作者，2026-07-26，[博客原文](https://rdi.berkeley.edu/blog/auto-software-dev/)；第93轮回核三级分类、横切维度、level gating、预测及研究议程。完整position paper另见[[20260708-towards-autonomous-software-dev]]。历史索引及hash保留，未恢复旧Raw字节。

## 编译摘要

### 1. 浓缩

- 以SDLC阶段责任分类：Level I由AI负责设计与实现，人保留需求、PR审查、测试安全监督及部署门；Level II由AI设计至部署，人提出高层需求及验收行为，不检查中间代码；Level III再由AI识别需求，仍受人定义的初始使命约束。不是认证标准、自动驾驶等级直接等价或能力分数。作者认为Level II所需充分规格及可信自动验证尚未在规模化条件下满足；这是研究判断，非对全部行业系统的抽样证明。
- 三横切维度为规格粒度、时间自治、监督方式；同级别可具有不同持续时长、约束、风险及人工介入。开放式目标不等于已取得高级别权限。Level-skipping指实际委托超过已有保障和问责：名义PR人审但实质无人检查；建议按证据逐级授权，不以模型代际、代码量或benchmark分数直接授予级别。
- 同一Agent编写实现及测试可能二者一致却共同错误（原文用may），不是所有自编测试无效。保障需同时审规格、skills、记忆、决策溯源、通信和轨迹；不能用过程审计代替真实产物验证。
- 16 Claude并行、低于2万美元C编译器为转引Anthropic演示，非Cursor实验或全成本、独立长期维护证据。持续演化benchmark与单任务评测不可混成一条统一能力曲线；第93轮补核EvoClaw原始论文，详见完整版Source。
- 六项结构转变及十个预测为议程：规格成为持久资产、抽象边界变得灵活、动态/临时软件、保障延伸到Agent、Agent-native协调、团队及审计生态变化。原文明确预测非必然；再生成是否比重构经济取决于可重建性与历史隐性知识，规格提炼及可移植项目context仍需实际验证。

### 2. 质疑与对标

- [[Software-Development-Autonomy-Levels]]：区分职责归属、实际能力、权限与验收；按任务风险定义最小必要保障，不要求逐级达到III。SAE类比帮助描述角色，不证明两个领域安全机制等价。
- [[Agent-Verification]]、[[Reward-Hacking]]：独立oracle、验证覆盖及目标冲突处理；异构审查者非天然独立，也可能有不同有效反馈。
- [[Task-Horizon]]：参考人类任务时长、持续软件演化与跨周期责任是三个不同指标。
- [[Knowledge-Compilation]]、[[Context-Engineering]]：规格提炼与知识持续可移植为候选设计，不以文档数量证明意图被保存。
- 博客与PDF同作者同研究线，不是两组独立证据。未复现实验、核全部引用及法律政策或验证预测，不推断作者隐秘激励；medium/mixed。

### 关联概念

- [[Software-Development-Autonomy-Levels]]
- [[Agent-Verification]]
- [[AI-Autonomy]]
- [[Knowledge-Compilation]]
- [[Task-Horizon]]

## 原文恢复（2026-12-01）

从历史 Git 提交 `8d175cf80497f2f8d42c56d180e4e93ee0141cd9` 的父提交恢复既有 Raw 文件；正文 SHA-256 与历史 Registry 完全一致：`afa7f4e8ce14ca419667bde38e3b88d1a33dc827fdb46a93bda081708be22bad`。此前关于未恢复旧 Raw 的记录为当时状态。本次仅恢复原有证据副本，不改变编译结论与证据等级。
