---
type: source-summary
title: "一篇文章卖了20万，开源CC+Obsidian打造的LLM Wiki 内容创作3.0系统"
created: 2026-05-24
updated: 2026-11-29
evidence_level: low
claim_type: mixed
tags:
  - source-summary
  - llm-wiki
  - knowledge-compilation
raw_state: full
raw_storage: r2
canonical_url: "https://mp.weixin.qq.com/s/uSNIibUFNVnZg1JSoeqtHg"
---

# 一篇文章卖了20万，开源CC+Obsidian打造的LLM Wiki 内容创作3.0系统

## 编译摘要

饼干哥哥的内容创作实践文章（正文2026-04-13，Raw元数据04-14）。作者描述四个公众号、35个技能包及共享知识库，在原有自动创作流程上增加持久知识编译。主要是经验报告，销售额及效果未独立核验。

### 1. 浓缩

- 作者自报某篇文章2万阅读带来20万销售额，流程由Claude Code执行，但本人审稿并确认发布；非完全无监督。未提供交易底账、成本、利润、退款或归因对照，不能将销售额视为知识编译收益。叙述顺序也未证明该文章销售结果发生于3.0改造之后。
- 运行三个月后自报200余资料、37处定义冲突、4处事实矛盾、60余未引用，未披露检测规则、全部样本、误判或改造后对照。引用不足不等于无价值。由此提出先编译后复用的知识资产设计。
- 三步编译法：浓缩（至多三核心结论与证据）、质疑（前提、迁移、样本与反例）、对标（候选跨域机制与用途）。代码片段给出只读Raw、Wiki、CLAUDE.md规则及定期健康检查。此为作者对原模式的操作化，不是独立实验证明三个步骤最优。

### 2. 质疑

原[Karpathy Gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)已经包含新来源与已有结论矛盾标注、综合、交叉引用及lint；不能将原方案描述为只有摘要。其三层Raw/Wiki/Schema与本文章两个目录及规则文件相容，Schema非编译产物。RAG也可索引结构化知识，运行时查询和离线编译可互补。

原文选品转化率40%及五步Agent/四环节供应链是说明性例子，未取得被编译文章、数据或共同机制检验；链式可靠性若每环独立且成功率固定p才可简化为p的n次幂，不能凭类比断言指数下降或固定阈值。发现关联只是研究候选，不得自动升级为事实。作者所称七个Wiki文件与列出的摘要1+概念3+索引1+日志1合计6不完全一致，可能计入原始资料或其他文件，未核截图及目录，不强行解释。周检、入出链均少于2、三核心结论均自设启发式；不因低入链而直接删除来源，也不强行统一不同语境的概念。

### 3. 对标与应用

本库沿用浓缩、质疑、对标的功能，但将来源事实、作者主张、综合推导及迁移假设分别标识。保留Raw只读、证据定位和版本记录；结构检查与语义回核分开。与[[Knowledge-Compilation]]、[[LLM-Wiki]]及[[RAG-vs-LLM-Wiki]]相邻；内容生产、onboarding和行业知识产品是否获得净收益须按实际任务结果、复用率、质量、审查成本及权利约束评估。撤回维护成本接近零、自动不会忘记、冲突已消失及一个人必能经营知识公司的强断言。

## 回核

2026-11-29完整回读本地Raw两段（含正文01–07及示例提示），核Karpathy原Gist架构、操作及lint章节；保留原Raw及历史日期差异。仅依已保存文章，未恢复公众号网页、图像、开源项目地址或运行记录；未核销售、冲突统计或独立客户结果。low/mixed，案例经验与理论分离；完整本地Raw已回核，计入首次核销，不声称外部独立验证。

### 关联概念

- [[LLM-Wiki]]、[[Knowledge-Compilation]]、[[RAG-vs-LLM-Wiki]]
- [[Context-Engineering-vs-Knowledge-Compilation]]、[[Agent-Knowledge-Management]]
- [[Latent-Space-vs-Deterministic]]
