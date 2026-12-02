---
type: source-summary
title: "Claude on call: How Claude Tag serves as Anthropic's first responder for CI/CD failures"
created: 2026-08-19
updated: 2026-11-28
tags:
  - source-summary
  - agentic-engineering
  - ci-cd
  - on-call
  - claude-tag
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://claude.com/blog/ai-ci-cd-on-call"
---

# Claude on call: How Claude Tag serves as Anthropic's first responder for CI/CD failures

## 编译摘要

### 1. 浓缩

- 2026-08-18 Anthropic CI团队自述Claude Tag运行数月，最近有SITREP的事故由Claude撰写首份报告，通常15分钟内；首次证据分析中位14分钟、最快首份报告4分钟指出根因。这不是全事故覆盖、根因准确率、MTTR或对照结果。
- 单次约44个测试未触发案例：工程师要求同事回退feature flag，Claude在3分钟后报告跳过规则移除及错误率回基线。人工动作与Agent回读分开。
- 管理员为频道配置独立service account；按standing policy进行确定性/Agent分流，支持人工报障及内部incident入口。orchestrator派子Agent查Grafana、日志、PagerDuty、GitHub、Kubernetes、Slack等数据源并综合SITREP，人可实时纠正假设。连接和独立账号非权限证明。
- 617行调查skill来自作者一次shadow divergence协作调查；自动追加lessons.md，后续调查读取历史，模式重复时提炼skill。未披露具体晋升次数、逐条审核或收益；技能并非必须达到固定长度。ci-weather聚合状态，日/周handoff支持值守交接。
- 最常见修复为人审查、合并及部署PR；另有独立Claude Code Agent使用作者权限作渐进式flag部署。不得把后者当Tag或公开kit默认权限。

### 2. 公开参考实现及证据边界（2026-11-28）

回读本地Raw L1–138及[官方canonical重定向](https://claude.com/resources/articles/ai-ci-cd-on-call)正文。[oncall-kit README](https://github.com/anthropics/oncall-kit)明确只读监控系统、不自动mitigate；可发消息、记录、page及提PR，人执行修复。policy仅人通过PR改，skill由Claude提议人合并，routine频道设置，memory追加及人工修剪。安装分阶段批准，缺连接记录缺口。声明是设计合同，未验证实际hooks及连接权限覆盖。产品页仍描述Slack Team/Enterprise可用；独立身份模型文章访问失败，不核验其全部机制。

[eval/replay.md](https://raw.githubusercontent.com/anthropics/oncall-kit/main/eval/replay.md)定义5–10个未用于挖掘playbook的留出事故、初始输入盲化、独立上下文判分及人工确认；正确/部分/错误/有害四类，有害含错误修复、误通知与漏通知，核验链接与可读性。setup正确+部分≥70%且零有害；shadow连续≥10有帮助且全程无有害、两周须review而非按日历上线。运行跟踪诊断时间、同意率、升级率、误通知、无核验采纳及逃逸坏变更。基础设施变化后取新事故复验。阈值是参考模板，非统计安全证明；盲化初始消息后若连接仍含事后证据，可能泄漏答案，需限定时间可见性；fresh context不保证独立oracle。未运行kit、取得其实际测试成绩或内部生产日志。原文8倍代码量源自另一厂商报告，未重核，不证明agentic CI必需。

### 3. 本库综合

读权限、通知权、修复建议、执行权、生产责任与实际恢复分别建模。候选lesson需要证据、适用版本及独立回归，技能和政策晋升须审批；不能用重复次数代替独立核验。指标恢复只支持所测范围，须验证关键任务终态与残余问题。无需照搬Slack/MCP或引入新基础设施。与ALTK-Evolve为有限经验复用类比，不能从AppWorld剂量结果直接推断CI改进。

## 关联概念

- [[Claude-Tag]]、[[On-Call-Agent]]、[[Operational-Responsibility]]
- [[Lessons-MD-Self-Improvement]]、[[Skills-as-Products]]
- [[Agent-Harness]]、[[Agent-Orchestration]]、[[Agent-Verification]]、[[Alert-Closed-Loop]]
