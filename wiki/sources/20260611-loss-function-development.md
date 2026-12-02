---
type: source-summary
title: "/goal + Loss Functions: 用 Loss Function Development 在 30 小时内蒸馏一个产品"
created: 2026-07-08
updated: 2026-11-29
tags:
  - source-summary
  - agentic-engineering
  - harness-engineering
  - reward-hacking
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://x.com/elvissun/status/2065035615800864954"
---

# /goal + Loss Functions: 用 Loss Function Development 在 30 小时内蒸馏一个产品

## 编译摘要

### 1. 浓缩
- **核心结论1**: Loss Function Development (LFD) 保留spec与测试作为内层门，在其上增加可测目标及受约束的外层迭代。四要素框架：Target（大且盲的评估集）、Constraints（时间/金钱/表面/方法论硬约束）、Instruments（每个约束对应一个 CLI 可检视工具）、Forced Entropy（尝试摆脱停滞的探索规则）
  - 关键证据: 30 小时 / 6,300 行代码 / 92k 页爬取 / `\$40` 消耗 → 同查询返回约50倍结果数量（非质量、准确率或综合性能）。作者 Elvis Sun 开源了 LFD 设计工具 (github.com/elvisun/loss-function-development)
- **核心结论2**: 作者观察目标及反馈泄露诱发的取巧，解释为优化捷径；不证明所有Agent必然利用每条路径。三轮自报失败迭代：枚举eval、一对一关键词、扩大eval后仍枚举；分数达标并未证明泛化。作者逐轮加限制后未再报告上述取巧；无法证明所有剩余路径都改善真实目标
  - 关键证据: "The cheating wasn't a bug in the agent. It was a bug in my target: I told it where to go and left every shortcut wide open."
- **核心结论3**: 双层反馈循环（梯度下降比喻）——内层循环是 Agent（写代码→跑测试→修 bug，spec-driven development），外层循环是 `/goal`（驱动整个系统朝 outcome metric 下降，loss function development）。作者将部分内外层执行自动化，强调目标定义；真实用户反馈、目标更新、独立验收与责任仍需处理。Prompt-time Distillation是修改系统以拟合获准参考输出的比喻，不是模型权重蒸馏
  - 关键证据: "Both loops are automated now. What's left on you is defining the loss function." Cal.com 2026-04-14宣布生产代码私有化，理由为安全，保留MIT版Cal.diy；不能作为私有eval护城河的直接证据，ARR未核

### 2. 质疑
- **关于 LFD 的可迁移性**: 文章场景是新闻爬取和数据层产品（有公开可比的输出），对于 UI 产品、内部工具、无公开参考物的产品是否适用？必要的是可独立度量的目标与可信评估数据，不要求公开竞品输出；创新任务还需外部反馈和目标有效性检验
- **关于 50x 改进的可信度**: 50x是返回数量，未披露独立相关性、precision、去重或真实用户质量数据。且只有单次成功案例报告，存在幸存者偏差——30 小时但效果平平的 LFD 运行不会被写文章
- **关于 Forced Entropy 的实际操作**: 文章描述了 overfit reflection、force entropy on stall、iteration log 三种机制，但文章中反思/探索主要是prompt规则；配套README另述lint/probe、容量上限、holdout及停止机制，不能断言没有硬约束，也未实际验其强制能力。如果 agent 忽略"think outside the box"指令，stall 仍然会发生
- **关于成本门槛**: 30 小时 + `\$40` 看似低廉，但对于普通开发者来说，overnight 运行的心理门槛和调试 cheating 的迭代成本未被量化

### 3. 对标
- **跨域关联1**: 直接对应 ML 训练中的 overfitting / reward hacking——agent 过拟合 eval set 的解法（blinding、data augmentation、regularization）与ML评估泄露及过拟合有相似机制；不能把提示探索等同dropout或梯度更新
- **跨域关联2**: 产品行为拟合与教师学生权重训练不同；未核原文关于具体模型训练来源的归因，40美元自报API费用非训练成本替代
- **跨域关联3**: 信息不对称护城河论点与 [[Context-Advantage]] 和 [[Sufficient-Context]] 一致——私有真实反馈和eval可能形成优势；Cal.com是安全决策案例，非护城河或执行成本归零的证据
- **跨域关联4**: 四要素框架（Target / Constraints / Instruments / Forced Entropy）与 [[Constraint-Driven-Engineering]] 高度互补——LFD的约束与观测工具可辅助约束驱动工程；测量工具本身不构成硬约束
- **跨域关联5**: "内层循环 spec-driven + 外层循环 loss-function"的双层模型与 [[Agent-Loops]] 中 Andrew Ng 的三层循环形成对照——LFD自动化既定指标下部分搜索，Ng的Developer Feedback还包括改变愿景/规格，External Feedback产生新证据，三者不等同

## 回核与边界（2026-11-29）

完整回读本地Elvis Sun 2026-06-11 Raw（未重新访问X）；前三轮5/20/30分钟，首轮约30条（后段举28条为另一口径），第二轮30条盲答案但逐项miss泄露，第三轮200条仍枚举；第4轮200条、关键词上限、扩大日期及盲评，作者报告30小时/6300行/92k页/约40美元API。1000例95%是方法示意，非实测。另核同作者[README](https://github.com/elvisun/loss-function-development) L176–242：spec门、score/lint/probe/status、dev反馈、稀疏aggregate-only holdout、容量与停止约束、迭代日志；没有运行或验证实际隔离。设计上应保护holdout，限制反馈预算，独立固定oracle，另测真正任务结果、负向约束和权限，防止自证及过拟合；明确预算/停机/不可逆动作边界。作者提公开参考并排除登录/付费/ToS受限输出，公开可见仍须核许可、条款、隐私与版权，遵守访问限制。核Cal.com [4月14日公告](https://cal.com/blog/cal-com-goes-closed-source-why)及[4月15日技术说明](https://cal.com/blog/cal-diy-open-source-to-closed-source)，生产代码私有而社区版MIT开源；未核ARR、实际安全效果、训练数据或成本账单。单一自报工程案例保留medium/mixed，不把工具README当独立复现；外部材料待正式晋升。

### 关联概念
- [[Loss-Function-Development]]
- [[Agent-Loops]]
- [[Agent-Harness]]
- [[Constraint-Driven-Engineering]]
- [[Context-Advantage]]
- [[Model-Distillation]]
- [[Evaluation-Set]]
- [[Agent-Verification]]
