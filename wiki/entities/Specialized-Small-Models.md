---
type: entity
title: Specialized Small Models
aliases:
  - Specialized Small Models
  - 专门化小模型
  - 小型专门模型
  - 领域小模型
definition: "面向明确任务或领域优化的相对小参数模型；可能在目标工作负载上取得较好质量成本折衷，不等于任意小模型或本地模型。"
created: 2026-05-24
updated: 2026-12-29
tags:
  - enterprise-AI
  - model-selection
  - model-economics
evidence_level: medium
claim_type: mixed
related_entities:
  - "[[Distributional-Alignment]]"
  - "[[Specialization-Compounds]]"
  - "[[Layered-AI-Sourcing]]"
  - "[[Hardware-Sovereignty]]"
  - "[[Evaluation-Set]]"
  - "[[Verifiability]]"
  - "[[Enterprise-AI-Model-Sourcing]]"
  - "[[Lean-Stack]]"
  - "[[Token-Supply-Chain]]"
source_raw:
  - "[[Specialization Beats Scale A Strategic Variable Most AI Procurement Decisions Overlook]]"
  - "[[Improving token efficiency in GitHub Agentic Workflows]]"
  - "[[20260606-the-minimill-of-ai]]"
  - "[[20260606-thousand-token-wood]]"
  - "[[20260915-intelligent-artifact-code-review-model-routing]]"
  - "[[20261203-fireworks-specialized-intelligence-index-open-models]]"
---

# Specialized Small Models（专门化小模型）

> [!definition] 定义
> 面向明确任务或领域优化的相对小参数模型。参数规模、专业训练、部署位置和系统路由是不同属性；本地小模型不一定经过专业化训练。

## 关键数据点

- [[Specialization Beats Scale A Strategic Variable Most AI Procurement Decisions Overlook]]：回核[DharmaOCR原论文](https://arxiv.org/html/2604.14314v1) §5–7、Table 1。496个巴西葡语OCR样本（363 ESTER-Pt、83法律行政、50手写），分数为Levenshtein ratio与BLEU均值，不是字符准确率或完整业务通过率。量化Lite 3B分数0.911，Full 7B为0.925，未量化7B SFT为0.928；Lite超过测试中的商业API（Opus 4.6为0.833），但非全场最高分。
- Lite退化率0.20%，按达到输出上限且重复文本的条件识别；商业API未直接测此指标。52倍成本优势是作者按L40S推理时间和2026-03商业价格估算的百万页成本之比，不是完整TCO或当前报价。并非全场最低成本。实验及表格矛盾详见对应Source。
- [[20260606-the-minimill-of-ai]]：Tunguz 2026-06-05个人系统自报过去7天78%工作由本地处理、单日峰值88%；吞吐约+25%、平均任务时长47→19秒、queue age 73→4秒。官网导语称吞吐三倍，与正文冲突，采用正文并保留歧义。未给任务数、质量、硬件细节或对照；不能推出专业训练或本地部署单独因果。
- [[20260606-thousand-token-wood]]：Lester Leong hackathon的Qwen2.5-3B模拟，5角色、15轮代表性运行75/75有效JSON；作者指出语义决策仍弱，使用规则、示例、计算短缺清单及解析修复。未与其他模型对照，未证明模型经过专门微调或有实测成本优势。
- [[20260915-intelligent-artifact-code-review-model-routing]]（第81轮核本地Raw与公开二手整理，厂商原报告不可访问）：50 PR植入缺陷加额外发现、参赛模型参与核验、非完整真值；不是小参数或专业微调的直接对照，不引用具体倍率。[[Improving token efficiency in GitHub Agentic Workflows]] 已核编译只支持具体工作流降本观察，不证明专业化训练。

## Fireworks SII：专业小模型在窄任务上有实际竞争窗口（2026-12）

[[20261203-fireworks-specialized-intelligence-index-open-models]] 报告 Taktile 将 Qwen3.5-4B 微调用于银行流水标注，准确率 97.2%，高于 Gemini 4 Argon 的 95.6%，推理成本低约 96%；Cribl 4B 遥测决策模型在 4,806 题中达到 86.5%，距前代 27B 仅 0.7 分，延迟约为 1/7；Straiker 训练 Qwen 3.8 27B，使特定越权测试的比例从 54% 降至 8%。这些属于不同评测任务，不能拼成统一小模型胜率，也不表示自动获得可信权限边界。

**本库综合**：高频、界限清楚、可验收的任务适合探索专业化；训练、数据维护、分布漂移、推理服务和风险处理成本必须同等计入。商业平台与合作伙伴案例需要独立复现和真实企业任务对照。

## 前提与局限性

- 先定义目标任务分布、允许失败及质量底线，再比较通用API、现成专家、小模型加工具/检索、微调及人工方案。无需默认自行训练，也不按参数量直接路由。
- 计入完整训练、数据治理、推理、闲置、维护、升级、拒答、错误处理与人工复核成本；按成功验收任务而非单价比较。并发、延迟、内存和安全边界应实测。
- 本地部署可能减少外传，但不保证数据主权、权限、软件供应链或隐私；云端亦可能提供专业化模型。开放任务也可能由小模型完成，高风险任务须有独立约束，不能仅依赖更大模型。
- 保留medium：具体OCR实验支持局部优势，另两例为个人及演示，未独立复跑、未核采购账单；不建立跨任务模型排名或普遍复利结论。

## 关联概念

- [[Distributional-Alignment]]、[[Specialization-Compounds]]、[[Verifiability]]、[[Evaluation-Set]] — 任务匹配及证据。
- [[Layered-AI-Sourcing]]、[[Enterprise-AI-Model-Sourcing]]、[[Hardware-Sovereignty]] — 部署和采购。
- [[Lean-Stack]]、[[Token-Supply-Chain]]、[[Agentic-Workflow-Token-Efficiency]] — 路由及成本。
