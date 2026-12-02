---
type: source-summary
title: "Behind the scenes: how we build, test, and scale Google Agent Skills"
created: 2026-08-13
updated: 2026-11-28
tags:
  - source-summary
  - agent-skills
  - eval
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://dev.to/googleai/behind-the-scenes-how-we-build-test-and-scale-google-agent-skills-1am5"
---

# Behind the scenes: how we build, test, and scale Google Agent Skills

> Remigiusz Samborski（Google Agent Skills团队），2026-08-03。企业内部实践叙述，证据medium；公开规范、示例CI和仓库可查看，内部评测未公开完整数据。

## 编译摘要

### 1. 内部治理与公开格式

作者描述内部目录包括必需SKILL.md、OWNERS、EVAL.yaml，可选reference/、scripts/、assets/、_internal/；内部评测、维护者和测试资产在公开导出中剥离。repo maintainers负责库健康及CI，skill owner维护依赖、质量和版本。区别于通用[Agent Skills规范](https://agentskills.io/specification)：最低目录SKILL.md，name与description必需；scripts/、references/、assets/为可选约定；允许其他文件，allowed-tools为实验性字段且实现支持有差异。Google内部OWNERS/EVAL.yaml不是通用格式要求，reference/与通用推荐references/拼写不同。

作者优先remote MCP、必要时CLI/API，是Google产品集成选择；认证/IAM能力不自动证明最小授权、正确动作、安全或比原生接口更高效。运行时实际权限、资源端强制及终态分别验收。

### 2. 提交检查与连续评测

原文描述lint、链接检查、AI checklist；作者提供评测prompt/rubric，on-submit内部评估及每周全库回归，比较有/无skill的准确性（响应/完成率）与效率（token/时间），多框架、多次评测并以二维矩阵展示。没有公开内部实际样本数、统计检验、置信区间、失败率或成本；不能因重复执行或2x2图推断统计显著。链接可达不是内容正确；静态检查及LLM判分不替代真实业务结果。

作者给出的GitHub Actions示例采用固定action SHA，但pip安装skills-ref未固定版本；shopt nullglob后若skills/*/无匹配项，for循环可无实际校验而正常退出。后者是阅读示例代码得到的边界，不是证明Google内部CI发生该缺陷。未运行示例。应确认目标集合非空且覆盖预期资产，验证实际依赖和环境。

### 3. 产品与作者支持

内部authoring skill、ADK多Agent自批判、公开导出及DevRel Skills（内容转换、报告等）为团队设计。15K+ stars为启动时自报热度，不是技能质量或降低幻觉的实测。由同一作者写skill和eval可能有选择偏差；人审或多Agent不自动独立。未取得完整内部仓库、导出规则及评测成绩。

## 回核与本库综合（2026-11-28）

本地Raw L1–203、[作者原文](https://dev.to/googleai/behind-the-scenes-how-we-build-test-and-scale-google-agent-skills-1am5)、[公开仓库](https://github.com/google/skills)README与通用规范回核；未逐项检查全部公开Skill、CI或内部实现。[[20260819-google-ai-evals-inspect-skill]]已有11-28修订，教学实验的分数聚合、2 epochs及五类诊断不能替代Google内部评测证据，本轮回读编译页不重复核销。技能质量需按真实任务/风险决定必要检查：匹配有无Skill的总体效果、实际激活及失败原因、成本/延迟、关键错误与权限，守住独立oracle和必要审批；维护周期按风险和变化选择，不把每周评测/固定目录/remote MCP作为通用硬约束。现有可靠能力优先复用，验证发布版本及后续收益；退化时可修正、撤销和退役。本轮不建立新Skill或基础设施。

## 关联概念

- [[Skills-as-Products]]、[[Skill-Chains]]、[[Skill-Internalization]]
- [[Validation-Pipeline]]、[[Agent-Verification]]、[[Evals-as-PRD]]、[[Minimal-Pair-Evaluation]]
- [[Model-Context-Protocol-MCP]]、[[Progressive-Disclosure]]、[[Context-Rot]]
