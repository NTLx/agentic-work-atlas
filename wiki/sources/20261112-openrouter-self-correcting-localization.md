---
type: source-summary
title: "How We Built a Self-Correcting Localization System for OpenRouter"
canonical_url: "https://openrouter.ai/blog/announcements/openrouter-in-8-languages/"
raw_state: index
original_raw_file: "20261112-openrouter-self-correcting-localization.md"
original_body_sha256: "251be8865dd37acf0c65ead0033cef0e8e0fed7ffe8692bc57ee6c21682a9836"
indexed_at: "2026-12-01T08:18:13Z"
created: 2026-12-01
updated: 2026-12-01
tags:
  - source-summary
  - engineering
  - verification
  - knowledge-management
evidence_level: medium
claim_type: mixed
source_locator:
  - "Translations live in Git next to the code"
  - "The pipeline"
  - "How we measure"
  - "What we tried and threw away"
  - "What the pipeline adds over the bare model"
  - "The feedback loop"
  - "What it costs"
---

# How We Built a Self-Correcting Localization System for OpenRouter

OpenRouter，Robert Sun，2026-11-12。官方内部工程案例及自报对照测试，原文、图表文字和请求示例可读，未独立执行。未确认公开 Git 全文转载许可，保留来源索引。

## 理解与提炼

机制是版本化派生数据而非请求时翻译：React 源文案、JSON catalog 和源内容 fingerprint 在 Git 共存，变更触发增量翻译，运行时无翻译服务依赖。提取 UI role，按批生成结构化结果，代码检查 ICU 占位符、plural、标签、术语等，再由模型比较语义；带问题反馈的有限重试、每日 PR 和人工合并。若检查最终失败或 verifier 不可用则保留英语；反复被语义审核拒绝的个别结果可选择评分较好的稿件并标记待人审（并非所有错误都 fail closed）。人类反馈区分语义、术语、语言风格和单条覆盖；已发生的遗漏进入回归集。见 The pipeline、The feedback loop。

## 对照结果与质疑

- 模型选择（254 cases）：Luna 首次通过 91.7%，Sol 99.2%；本轮调用费分别为 0.57、1.94 美元（What we tried and threw away）。更贵模型可能减少不收敛及人工返工，但没有完整总成本对照。额外 judge 造成大量误返工，移除后最终结果不变；不能据此推论独立评价普遍无用。
- 同一模型的工程流程对照（454 cases，bare 一次格式错误）：规则不合格 147/453 对 4/454；跨三个模型家族判定的 critical error 计数 203 对 109（重复标记同一文本分别计数），总体偏好 117 对 139；回译 90.8% 对 89.3%。这些不同指标不能等同：规则成功反映局部不变量，judge 是代理指标；同源 verifier 的首轮通过分母也不同（263/306 对 448/454），不直接做因果比较。无独立语言专家盲评、置信区间和完整数据。
- 16918 个英语字符串扩至七种额外语言，厂商估计完整翻译及验证约 460 美元，677 个变更字符串约 18 美元；最初估计 430 美元，其中约 228 为验证。该数字是调用费估算，不含构建、审核、反馈分流及人工合并成本，不是对供应商项目报价的等质比较。
- 单条单语言默认最坏约 20 次模型调用：最多四次翻译尝试，每次最多四次检查过程及一次语义验证。批次拆分、并发和配置变化会改变实际预算；必须以真实成本为准，不把重试上限当成精确费用上限。
- “最不差的稿件”仍可能有重大错误。是否准入取决于后果，特别是合规设置、定价、权限、删除或支付文案；风险高的内容不能依赖提醒人工合并而不设置明确阻断。单条 override 也应绑定源文版本并可撤回，防止原文更新后覆盖仍然固定。

## 关联与综合

**综合判断：自纠错不等于增加更多 Agent，而是将每类错误修复到最便宜且可长期复用的层。** 确定性不变量进入代码检查，语义歧义进入上下文/术语/审核，个别例外进入有来源的 override，真实逃逸错误进入独立回归；保持源与派生结果版本关联。新控制器只有证明净收益才保留，否则移除。对应 [[Verifiable-Agent-Engineering]]、[[Evaluation-Integrity]]、[[Agent-Workflow-Patterns]] 和 [[Agent-Knowledge-Management]]。与 [[20261110-openrouter-structured-output-llm]] 对照，JSON Schema 是必要接口而非结果质量；同厂商材料不是独立效果证据。

可迁移到生信报告模板、企业字段映射、知识编译和多语言产品：对源内容变更触发受影响派生物复核；保留证据定位、业务语义、合法默认降级与回滚；以实际任务对照评价修订是否减少错误且保留正常能力。对于 LLM Wiki，fingerprint 可作已有证据漂移的候选诊断工具，而非要求新增知识层、全量重编译或自动改写 Schema。原文的反馈样例 22 项只能防已知缺陷，还需要未见样例评估泛化和误拒绝。本轮未改产品代码、部署翻译服务或重跑测试。

编译：新版 Schema，direct execution；未调用宿主 Agent 或专用 Skill。Registry 哈希是临时来源登记正文，不是完整原文哈希；未保存或发布全文。
