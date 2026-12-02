---
type: source-summary
title: "Thousand Token Wood: shipping a multi-agent economy on a 3B model"
created: 2026-06-06
updated: 2026-11-29
tags:
  - source-summary
  - multi-agent
  - small-models
evidence_level: low
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://huggingface.co/blog/build-small-hackathon/thousand-token-wood-sim"
---

# Thousand Token Wood: shipping a multi-agent economy on a 3B model

## 编译摘要

### 1. 浓缩

- Lester Leong 2026-06-05 [hackathon复盘](https://huggingface.co/blog/build-small-hackathon/thousand-token-wood-sim)，本地Raw含原文摘录。5角色、5商品、Qwen2.5-3B，vLLM on Modal、Gradio，每轮将角色推理批处理。未说明模型经过目标域微调，不作为专门化训练实证。
- 作者报告初版自给自足少交易，后引入饮食多样、变质、燃料短缺机制，并按供需余量漂移参考价；情绪从累积改为均值回复。设计规则直接影响结果，不能把价格变化完全归因于模型推理。
- 作者观察模型有效JSON仍会做不合理决策，补充角色规则、程序计算短缺清单和示例；解析/修复失败可降级为no-op。语法通过与任务行为成功不同。无单因素对照或量化决策改进。
- 作者列15轮代表性运行（5×15=75次调用）：valid JSON 75/75，交易每轮3–9，蜂蜜价10→3、燃料4→7、Gini .14→.38。不是多运行发生率或真实经济模拟验证；原文另提bank-run传说及drought/winter rumor，不据此强行确定各结果来自同一冲击路径。

### 2. 质疑

- 仅开发者报告与选定运行，无更大模型对照、不同规则消融、实际成本或延迟数据。不能推断小模型在所有高并发任务中更优、涌现是市场规律或JSON格式可靠性达到100%生产水平。
- [公开轨迹](https://huggingface.co/datasets/build-small-hackathon/thousand-token-wood-traces)和[演示](https://huggingface.co/spaces/build-small-hackathon/thousand-token-wood-sim)为原文给出的复验入口；本轮未下载轨迹、运行演示或核内部状态及指标计算。

### 3. 对标

- [[Specialized-Small-Models]]：小模型加结构化环境的演示，不等同专业化训练或成本对照。
- [[Multi-Agent-Pathology-and-Governance]]、[[Emergence-World]]：环境及激励对结果的影响须通过独立对照验证。
- [[Verifiability]]、[[Automated-Criteria]]：格式、合法动作、任务效果与真实环境终态分层验收。

### 关联概念

- [[Specialized-Small-Models]]
- [[Multi-Agent-Pathology-and-Governance]]
- [[Verifiability]]
- [[Emergence-World]]
- [[Automated-Criteria]]
