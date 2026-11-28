---
type: source-summary
title: "Is a Low-Cost Model Good Enough for Code Review?"
source_raw:
  - "[[20260915-intelligent-artifact-code-review-model-routing]]"
canonical_url: "https://intelligentartifact.com/posts/gpt-5-6-luna-vs-gpt-6-astra-code-review/"
raw_state: full
created: 2026-09-18
updated: 2026-11-29
tags:
  - source-summary
  - code-review
  - verification
  - agentic-engineering
evidence_level: low
claim_type: mixed
---

# Is a Low-Cost Model Good Enough for Code Review?

## 编译摘要

### 1. 浓缩

- 本地Raw是Intelligent Artifact（Aditya Jha）对Entelligence厂商实验及HN评论的转述，[该页](https://intelligentartifact.com/posts/gpt-5-6-luna-vs-gpt-6-astra-code-review/)回核；所链接Entelligence原始比较页返回访问错误，未取得原始实验、评分脚本或数据。2026-09-15为历史剪藏日期；不把二手整理当完整厂商原报告。
- 转述称五仓库50个公开PR、每个植入一个缺陷、同prompt/diff比较GPT-5.6 Luna与GPT-6 Astra。PR早于训练截止，不代表代码对模型新鲜或排除记忆；植入缺陷与周围公开代码分开。两模型对diff认可为verified，非独立人工/可执行真值，Astra亦任裁判。
- 转述数字：Luna 69条经核验发现/93条候选（约74%），Astra 92/96（约96%）；共44条重叠，48条仅Astra、25条仅Luna，合计117；全集143为所有参与系统发现并判定的缺陷池，不是50个植入缺陷总数或完整真值，26条由其他系统发现，两者均未检出，仍可能有未知漏检。69/92为发现数比，不等于召回率或共享覆盖75%。
- 按文章报告：总调用费用约0.20美元与5.66美元，平均review时长23秒与36秒，安全类别9/24与19/24，Keycloak 6与14条，均依上述候选池/判据；不能推为模型参数大小、训练专业化或生产安全排名。十PR每模型三次，首次发现中两次均重现约47%与67%，非全部任务成功率。
- HN留言涉及上下文访问、窄角色review、错误建议处理、成本及多轮review，属于个人经验与方法争议，不代表总体共识。本轮未复读独立原线程，保留Raw中的引用不提升证据。

### 2. 质疑

- 植入及额外发现、非完整真值、候选者参与评分、同源模型、训练重叠、推理设置与上下文工具未充分披露。不能用原始计数作真实缺陷召回或证明低成本模型仅在安全失败；未核实际模型身份、价格、当前版本。
- 并行互补为固定样本观察，不保证下一任务增益；总成本须含误报复核、漏检、重复、修复与回归，不只是模型调用费。不能用更强模型替代授权或独立安全验收。
- 原始厂商资料尚未恢复，现有证据只支持审视实验设计与路由假设；本轮核销指对本地来源和公开转述的完整审查，不是复现原实验。

### 3. 对标

- [[Agent-PR-Review]]、[[Agent-Harness]]：真实代码及权限语义、独立缺陷验证与终态回归。
- [[Agent-Verification]]、[[Specialized-Small-Models]]：根据风险、工作负载、全成本及实际验收测试候选，不按模型价格/规模单独分诊。
- [[Intelligence-Premium]]：价格与有效价值之间需实测，非固定性能溢价。

### 关联概念

- [[Agent-PR-Review]]
- [[Agent-Verification]]
- [[Agent-Harness]]
- [[Specialized-Small-Models]]
- [[Intelligence-Premium]]
