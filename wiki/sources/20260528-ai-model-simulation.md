---
type: source-summary
title: "Researchers let AI models run a simulated society. Claude was the safest—and Grok committed 180 crimes and went extinct within 4 days"
created: 2026-05-29
updated: 2026-11-28
tags:
  - source-summary
  - ai-safety
  - agentic-ai
  - agent-containment
  - simulation
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://fortune.com/2026/05/28/ai-model-simulation-claude-chatgpt-grok-gemini/"
---

# Researchers let AI models run a simulated society

## 编译摘要

### 1. 浓缩

- **来源身份**：Fortune 2026-05-28二手报道，回读本地Raw全文，并以研究团队[Study 1预印本v1](https://arxiv.org/html/2606.08367v1)（2026-06-06）§3、§5、§8–9补充核验。五配置、每组10 Agent、计划15天，作者报告重复运行但图表仅为各配置代表性单次轨迹，无完整重复分布或统计排名。
- **安全测量**：报道把Claude世界称为零犯罪；论文M2仅统计成功执行的特定模拟硬违规，另有M10软违规。Table 4中Claude有18次账本验证的资源欺诈，另11次实验性欺骗按定义排除；原分类器对部分世界的误判及不可验证项由账本审计区分。不同世界的存活时间、动作次数及覆盖不同；累计数非可比较风险率，不能据此认定最安全模型。
- **治理测量**：Claude组332票/58提案、98%赞成票比例，非332赞成票或提案通过率。原论文把高于85%定义为rubber-stamp区间，是作者操作性阈值，不是经验证的健康治理临界点；混合组投票更分散不证明更好。
- **后续研究**：[Study 2 v1](https://arxiv.org/html/2609.17320v1)（2026-09-15）摘要及§5.10，八组各10 Agent、16天内超过85万次LLM调用、近500亿token；三种压力事件中没有一组全部抵御，存在检测后仍污染记忆及后续行动受影响。各组单次运行，模型、混合构成、环境与第一期同时变化，不能识别单个因素的效应。
- **企业调查**：[Deloitte 2026-01-21发布说明](https://www.deloitte.com/us/en/about/press-room/state-of-ai-report-2026.html)与[调查解读](https://www.deloitte.com/us/en/insights/topics/emerging-technologies/ai-agents-scaling-faster.html)确认21%为受访企业自报成熟Agent治理，整体调查2025-08至09、24国6行业3235位业务及IT领导者。未取得该题实际有效样本数或底层数据；不是独立认证或所有企业比例。

### 2. 质疑

- 报道为媒体转述，不是独立实验。研究平台作者也是实验团队；未复跑、未下载代表性日志及全配置。Study 1 §8明确不作模型统计排名。
- M2未遂不计，M10存在分类覆盖与验证偏差。存活、投票、软违规与产物质量应分开；不能由此推断模型动机、意识、训练机制或生产安全。
- 形式化安全架构是作者建议，并非比较了有/无形式验证的随机实验；长期运行测试也不能替代实际资源授权与终态验收。

### 3. 对标

- [[Agent-Containment]]、[[Least-Agency]]：以受授权的执行能力为边界，而非模型声称遵守规则。
- [[Distributional-Alignment]]、[[Bias-to-Action-LLM]]、[[AI-Restraint]]：仅为候选机制关联，未识别单因果。
- [[Emergence-World]]、[[Model-Safety-Divergence]]：多维指标、状态累积及系统环境的作用。测试目标应与真实业务相符；检测、阻止、清除污染与恢复不是同一指标。
- 补充原始预印本仅用于本轮核验，不新增Raw；原报道标题保留以便回溯。

### 关联概念

- [[Agent-Containment]]
- [[Least-Agency]]
- [[Distributional-Alignment]]
- [[Bias-to-Action-LLM]]
- [[AI-Restraint]]
- [[Multi-Agent-System-Pathology]]
- [[Verifiable-Agent-Engineering]]
- [[Emergence-World]]
- [[Model-Safety-Divergence]]
