---
type: source-summary
title: "Frontier Models with Our Harness Achieve ~99% on ARC-AGI-3 Public — Schema"
created: 2026-07-27
updated: 2026-11-29
tags:
  - source-summary
  - agent-harness
  - benchmark
  - AGI
  - agentic-engineering
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://schema-harness.github.io/"
---

# Frontier Models with Our Harness Achieve ~99% on ARC-AGI-3 Public — Schema

## 编译摘要

### 1. 历史结果与比较口径

- 本地Raw为摘编；[项目原页](https://schema-harness.github.io/)标2026-07-15（Raw 07-17），09-30补充正式论文与代码入口。Schema将观察与状态表示、转移规则写为可编辑程序，保留不可修改的历史，回测后在模型内搜索，真实执行发现预测偏差即丢弃剩余计划。State Grounding与Mechanism Discovery联合修订是设计，不证明所有任务中两者不可独立解决。
- 七月公开集25游戏：Claude Opus 4.8/Fable 5逐游戏取较高成绩98.98%，Sol xhigh/max同样择优95.35%；Claude 14局取Opus、11局取Fable，Sol 15局取xhigh、10局取max。均自报非ARC Prize独立验证。Sol max官方13.33% Public vs 7.78% Semi-private为不同测试集校准点，不能将98.98%与7.78%作约14倍同条件提升。原页亦明确不主张冻结Harness或留出集效果；Claude Code同配对对照与Sol单变体参考不同。
- [ARC官方评分方法](https://docs.arcprize.org/methodology)：每关完成后人类首次接触动作数upper median与AI动作数之比平方，上限1.15；关卡按序号加权，游戏总分受已完成关卡权重比例限制，跨游戏平均。RHAE不是成功率、时间、token或成本；内部推理、程序搜索及不改变环境的工具操作不计动作。100%意味着全部完成且聚合效率达到要求，不宜理解为逐关每次均超人。

### 2. 后续同条件实验

- [Schema: Discovering Unknown Environments via Agentic Program Induction](https://arxiv.org/html/2609.39140v1)，2026-09-30，§3、§4、Table1、Appendix E.1。比较同基础模型的basic harness、原生coding harness及Schema，25个公开游戏。九月结果为单模型单effort，不与七月择优混算。

| 模型 | Coding harness RHAE | Schema RHAE |
|---|---:|---:|
| Fable 5 | 58.7% | 99.2% |
| GPT-5.6 Sol max | 62.3% | 96.7% |
| GPT-5.6 Sol xhigh | 57.4% | 91.8% |
| Opus 4.8 | 45.4% | 86.1% |

- Fable与Sol max均完成25/25游戏，coding baseline分别14/25与15/25；Fable 9835动作 vs 人类17135（183关）。不是同耗时、token或美元成本对照。§4.1消融选人类动作最多的10游戏75关、Opus 4.8、每游戏2000动作；full72.9%、prose58.8%、无certification62.3%、无planning59.2%、无执行verification52.4%，不是全25局成绩或独立可加效应。
- §4.2 DiG-bench公开21游戏，GPT-6 Astra medium/high/max通过19/20/21 vs basic11/16/19；三effort汇总估计API token成本每完成关3.40美元 vs 4.00美元，包含失败成本的汇总单位口径，非全生命周期费用、ARC成本或现行价格。§4.3 MazeBench单条36小时轨迹27819动作、33宝石、139房间；同20673动作30/133 vs Codex 23/113，作者称相近token成本。人类top50中位29宝石、53.5%房间；非所有人类或同时间随机对照。约20000动作程序2012非注释行 vs prose6133行，行数不等于信息量或token。Appendix E.2 DiG每配置3次，medium平均19.3±0.6 vs basic8.7±2.5游戏（SD非CI），上述19/11为单次展示，不是均值。Appendix D.3同一MazeBench轨迹在学得滑冰规则后24852动作、至少35次compaction再次复用，原58个顶层函数及类不变、补入新房间几何，38动作均匹配预测并取宝石；这是一个外部程序知识持久复用实例，不等于跨任务能力或参数学习。

### 3. 质疑与对标

- 公开集上的方案开发/调试可能过拟合；未获独立隐藏集结果、重跑代码或审计全部日志。历史回测一致只验证已见轨迹，不保证未来预测、真实因果或安全；模型内搜索节省环境动作但仍消耗计算。
- [[World-Model]]、[[Agent-Harness]]：以可执行状态模型、不可改观测、预测验证与实际执行构成反馈闭环；不要求每个Agent实现独立模拟器。[[Continual-Learning]]：程序与笔记更新是外部状态适配，不是模型权重学习。
- [[Agent-Verification]]、[[Automated-Criteria]]：测试历史一致性、预测失败与停止行为；按完整任务、风险及全成本验收。新增论文仅作核验，不晋升Raw。medium/mixed。

### 关联概念

- [[Agent-Harness]]
- [[Harness-Engineering]]
- [[World-Model]]
- [[Agent-Loops]]
- [[Continual-Learning]]
- [[Agent-Verification]]
