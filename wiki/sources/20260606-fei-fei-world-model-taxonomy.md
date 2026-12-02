---
type: source-summary
title: "A Functional Taxonomy of World Models"
created: 2026-06-06
updated: 2026-11-29
tags:
  - source-summary
  - world-model
  - simulation
evidence_level: low
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://x.com/drfeifei/status/2062247238143996275"
---

# A Functional Taxonomy of World Models

## 编译摘要

### 1. 浓缩

- Fei-Fei Li与World Labs团队的观点文章，[作者Substack全文](https://drfeifei.substack.com/p/a-functional-taxonomy-of-world-models)标2026-06-03；本地Raw为X长文部分摘录及剪藏判断，并非完整原文。本轮回核作者全文（不含评论），不修改历史Raw。
- 以POMDP交互回路区分环境state、部分可见observation和action，按系统输出职责提出renderer、simulator、planner。Renderer着重观测/视觉，simulator着重可计算几何与状态动力学，planner给定目标及观测产生动作；类别可以重叠，并非每系统只能属于一类。
- 作者认为simulator桥接视觉与规划、目前获得关注不足；Marble输出Gaussian splats与collision meshes为World Labs自身产品说明，不等于完成物理动力学验证。生成几何可能有尺度或自交错误，数据供给、sim-to-real及多物理成本是作者指出的挑战。
- 统一基础模型同时支持三类输出是研究方向；视觉目标与精确控制可能冲突。文章中具体产品市场、数据数量级、机器人演示范围及商业前景属于作者判断或转述，未提供独立对照，不提升为实测。

### 2. 质疑

- 功能合同是消歧工具，不是完备分类或架构定理。传统模型式RL的环境预测与广义世界模型称谓不同；策略可以不显式预测下一状态，隐式表示不由视觉效果直接证明。
- 作者自身经营相关产品；simulator最关键、统一模型为终点是战略观点。必须分别实测观测质量、几何、状态转移、干预、控制、现实迁移及安全。未核引用历史论文、产品实现、机器人部署或市场数据，证据low。

### 3. 对标

- [[World-Model]]：明确预测对象、输出与验证合同。
- [[Tool-Use-Architecture]]、[[Scientific-Discovery-AI]]：模拟及规划是不同职责，真实执行和实验仍需独立证据。
- [[Continual-Learning]]：表示、预测与更新机制分开，不强制耦合。

### 关联概念

- [[World-Model]]
- [[Tool-Use-Architecture]]
- [[Scientific-Discovery-AI]]
- [[Continual-Learning]]
