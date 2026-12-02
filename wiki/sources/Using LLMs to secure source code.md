---
type: source-summary
title: "Using LLMs to Secure Source Code"
created: 2026-05-28
updated: 2026-11-28
tags:
  - source-summary
  - security
  - agentic-engineering
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://claude.com/blog/using-llms-to-secure-source-code"
---

# Using LLMs to Secure Source Code

## 编译摘要

### 1. 浓缩

- **证据身份**：Anthropic Eugene Yan、Henna Dattani 2026-05-27[官方文章](https://claude.com/resources/articles/using-llms-to-secure-source-code)，回读本地完整Raw，回核官方正文及[Glasswing 2026-05-22更新](https://www.anthropic.com/news/glasswing-initial-update)。作者认为发现易并行而核实、分级和修补更耗资源。1596个披露与97个已知修补是截至05-22的厂商自报快照，约6.1%不是最终修复率。Glasswing另报告530个估计高危/严重披露、75已知修补，其中披露过程包含未经进一步评估的报告；1,129为所有严重度直接披露的未审报告。披露窗口尚未结束、无公开公告的修补可能漏计，不将全部披露等同已证实漏洞。
- **流程**：先建立版本化威胁模型及与部署匹配的隔离环境；再迭代发现、独立验证、去重分级、修补回归。威胁模型、依赖、权限及环境变化后重验，不因初次设置而永久有效。发现关注召回，验证关注精度，但需同时监控漏报。
- **验证**：区分候选、可复现、实际可达、风险级别、修补确认及部署完成。独立上下文和对抗性审查可提供互补证据；隔离环境中复现支持特定配置的可利用性，无法复现不证明误报。文章允许无运行环境时先静态分析，并保留未证实项；不应在未授权真实系统执行验证。
- **修补**：最小根因修复、旧版本能触发的回归检查、修复后验证、合法行为回归与独立检查。测试通过不是补丁完全安全或已上线的证明；按实际部署版本及授权边界验收。

### 2. 质疑

- 厂商和合作方报告的90%可利用、40%误报、对抗verifier约减半及PoC后近零误报等，是不同团队经验及不同分母；缺少完整样本、选择规则、匹配对照及漏报估计。不能当作通用精确率或独立因果效应。
- 并行扩大可能产生重复候选和审查积压。原文的短提示、多个verifier及多数票是可选经验，并非独立性或正确性保证。以实际任务与边界匹配验证，按风险和成本决定流程粒度。
- 原文分级阈值是启发式，不能代替具体威胁模型、影响评估或适用标准。补丁过严可能破坏合法业务；未运行配套harness，未评估当前产品API或版本。
- 不把发现数、修补比例或CI绿灯单独视为安全收益；追踪验证积压、去重、修复部署和回归。不能从历史一次快照推断当前修补状态。

### 3. 对标

- [[Verifiable-Agent-Engineering]]、[[Agent-Verification]]：保护验收基线，分离候选发现与确认，明确无法验证的范围。
- [[Agent-Containment]]、[[Code-Execution]]：实际资源与出口限制；真实授权、测试环境和生产一致性需要独立检查。
- [[Coding-Agent-Security-Audit]]：风险声明、实际运行证据与服务端保证互补；不将单一PoC推广为全局安全证明。
- 配套参考仓库 [defending-code-reference-harness](https://github.com/anthropics/defending-code-reference-harness) 为文章提供的案例实现；未审当前代码或实测，不直接采用其中配置。

### 关联概念

- [[Agentic-Engineering]]
- [[Agent-Containment]]
- [[Verifiable-Agent-Engineering]]
- [[Verifiability]]
- [[Code-Execution]]
- [[Agent-Verification]]
- [[Coding-Agent-Security-Audit]]
