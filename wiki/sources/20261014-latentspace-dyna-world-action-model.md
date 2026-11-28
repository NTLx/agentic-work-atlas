---
type: source-summary
title: "Dyna-2: General Purpose Physical Agents with Hour-Long Autonomy — Jason Ma, Dyna Robotics"
canonical_url: "https://www.latent.space/p/dyna"
source_raw:
  - "[[20261014-latentspace-dyna-world-action-model]]"
raw_state: index
original_raw_file: "20261014-latentspace-dyna-world-action-model.md"
original_body_sha256: "1dc6608bf8a47ed998cf12e8565f5f9aa6edde500874568b72e4b6dbc35551c4"
indexed_at: "2026-10-14T08:53:42+08:00"
created: 2026-10-14
updated: 2026-11-29
tags:
  - source-summary
  - robotics
  - physical-ai
  - world-model
  - agent-harness
  - embodied-ai
  - multimodal-learning
evidence_level: medium
claim_type: mixed
source_locator:
  - "Transcript L18-L38：World Action Model 定义、输入/输出，以及未来视频作为动作中间表示"
  - "Transcript L46-L78：diffusion transformer / flow matching，以及 general base model + 少量任务微调"
  - "Transcript L80-L120：human egocentric data、robot data、数据质量随模型阶段变化"
  - "Transcript L130-L144：synthetic environments、frontier models、World Action Model 自生成训练数据"
  - "Transcript L152-L170：机器人实时推理、本地部署、大模型训练后蒸馏、专用 inference stack"
  - "Transcript L178-L188、L224-L258：硬件/执行器/形态与模型可建模性、人类数据迁移的耦合"
  - "Transcript L260-L316：任务适配、真实硬件 eval、失败驱动补数据，以及硬件/数据作为瓶颈"
  - "Transcript L330-L390：真实客户部署、跨站点一致性、general-purpose platform 与迭代式硬件路线"
  - "Transcript L400-L440：高维连续动作、历史 context，以及低层 World Action Model + 高层 Agent Harness 的层级系统"
  - "Transcript L484-L516：World Action Model vs VLA、原始观测预测，以及 vision-only world model 的多模态边界"
  - "Transcript L552-L578、L622-L628：从 self-graded lab eval 转向真实部署反馈、产品驱动研究文化"
---

# Dyna-2: General Purpose Physical Agents with Hour-Long Autonomy

> Jason Ma，Latent Space访谈；现canonical标Oct 13（本地10-14）。本轮核[公开Transcript](https://latent.space/p/dyna/)重点段及[Dyna-2技术报告](https://www.dyna.co/dyna-2)（2026-08）§3–4；未重听、恢复历史Raw或校验hash。保留旧source_locator以便复查历史版本。

## 编译摘要

### 1. 访谈：模型与系统职责

- 00:00:22–00:07:14：WAM输入近期图像、关节/执行器状态及语言指令，可同时输出动作与未来视频/表示；未来预测可引导动作。所谓visual CoT是类比，不证显式可解释推理链。作者采用diffusion transformer与flow matching，具体生产训练配方与研究配置需区分。
- 00:08:19–00:16:51：人类egocentric数据提供预训练先验，robot/task demonstrations用于适配，真实失败反馈及合成数据为候选扩展；百万小时不是百万小时机器人实操或独立有效样本。合成数据自循环可能扩大偏差，需真实检验。
- 00:16:51–00:19:45、00:29:35–00:35:06：控制时延、传感器及硬件可靠性是系统约束，受访者主张本地推理与模型蒸馏；不是所有控制必须同一模型或本地必然更快。触觉、音频等可能补足视觉缺失信息；隐藏状态若不可识别会限制预测，但不能以简单乘法给出模型能力上界。
- 00:44:50–00:49:07：约百维动作空间及50维以上向量、10–20次/秒为受访者描述，非实测端到端闭环延迟。洗衣等流程由高层harness组合技能、安排等待及转移，与低层连续控制分开。小时级自治是系统目标与演示，不是任意任务独立运行保证。
- 00:36:06–00:41:07、01:04:20后：客户部署及产品驱动研究为创始人自报；餐巾折叠多地点、每日数千条和新任务合同意向，不等于全部客户运营、实际净ROI、切配已经投产或普遍人类效率。演示不证明安全认证。

### 2. 技术报告补证

- 2026-08报告明确1000/1万/10万/100万小时人类视频预训练尺度；离线zero-shot robot预测不等于无机器人数据的真实控制。Fig8四个预训练规模分别以相同任务数据post-train，14个内部任务各至多10小时机器人数据，不做human-robot alignment或co-training。归一化平均任务分20%→28%→45%→53%，百万小时9/14任务最佳；分母为各任务可达最大分，混合成功率/对象计数等，不是53%总成功率。约10分钟机器人示范的瓶盖任务最高约50%成功，非一次训练解决任意任务。
- §3同时比较action-only、joint action+video及额外video-only数据配置，支持作者特定设置的迁移收益，不证明唯一路线或数据增加无限单调。
- §4 Fig13存在旧编译遗漏的WAM/VLA对照：早期Dyna-2 vs Dyna-1，匹配数据及超参，7任务×3预训练checkpoint=21 cells，汇总成功率比1.55、grade比1.12，配对65%胜/29%负/6%平，报告cell级bootstrap CI。早期WAM未用百万小时预训练且action-only监督全模型、超参继承VLA；该对照非最终Dyna-2或对所有VLA普遍结论。不同架构及训练初始化细节仍需考虑。

### 3. 质疑与对标

- 公司报告提供局部实验而非独立审计；未核完整数据去重、授权、训练预算、每任务试验数、统计复算或真实部署记录。访谈自身未给对照不等于公司没有公开对照。撤回无依据的研究速度不等式及传感器能力乘法公式。
- [[World-Model]]、[[Sample-Efficiency]]：分别验证离线预测、少样本适配、真实控制、稀有失败和跨身体迁移。[[Agent-Harness]]、[[Tool-Use-Architecture]]：高低层时间尺度分工是候选设计；物理安全、动作权限和最终反馈独立验收。
- [[Agent-Verification]]、[[Model-Distillation]]：测试端到端延迟、恢复、质量及部署资源；蒸馏未被此访谈独立量化。high降medium；新技术报告仅作补证，未晋升Raw。

## 关联概念

- [[World-Model]]
- [[Agent-Harness]]
- [[Agent-Verification]]
- [[Model-Distillation]]
- [[Sample-Efficiency]]
- [[Tool-Use-Architecture]]
