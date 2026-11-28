---
type: source-summary
title: "How Warp Builds Self-Improving Agents on Claude"
canonical_url: "https://claude.com/blog/how-warp-builds-self-improving-agents-on-claude"
raw_state: index
original_raw_file: "20260826-warp-self-improving-agents-on-claude.md"
original_body_sha256: "13d351d8fbeb81bb399811f06be48ac671a857cd6fc8b12d524001fe895d7c14"
indexed_at: "2026-08-27T11:56:37+08:00"
created: 2026-08-26
updated: 2026-11-28
tags:
  - source-summary
  - agent-skills
  - agentic-engineering
evidence_level: medium
claim_type: mixed
---

# How Warp Builds Self-Improving Agents on Claude

> 历史Raw为index，保留canonical及原记录哈希。2026-11-28复核[Anthropic官方文章](https://claude.com/resources/articles/how-warp-builds-self-improving-agents-on-claude)（2026-08-26）。

## 编译摘要

### 1. 浓缩

- Warp自述内部code review Agent有低质/噪声反馈，手改prompt和AGENTS.md部分改善。将反馈持久化可减少会话结束的信息丢失，但不是全部改进问题的唯一解。
- base skill保存领域知识与指导；定时improver读取历史人类反馈，对照Agent建议，提出小范围编辑，通过PR、人审批准合并，后续运行读取更新。区分提出变更与批准/实际使用。
- 反馈尽量在现有PR/issue中记录原因及适用条件，避免只有二元评分；反馈可能错误，需判断授权、来源、真实性、冲突与隐私。作者建议跨用例复用改进机制并按规模共享template，不要求每个Agent独立improver。
- 具体例子：issue triage遗漏ready to spec标签，维护者解释为何真实问题可在UI/UX尚未确定时进入spec；定时Agent聚合反馈并提最小修改PR，作者叙述经人review后继承规则。未给该规则前后精确率、召回率、重复验证或长期收益。

### 2. 质疑与前提

作者自报800K月开发者、56% Fortune500使用、10M Claude Code sessions、400K+/周、40M Warp Agent conversations为业务/使用规模，不是自改进样本数、质量或ROI。厂商称spec/review/triage在开源repo使用该机制，未独立复查全部PR或运行日志。反馈捕获不保证其可信或具代表性；人类review不是软门禁的同义词，也不是正确性充分条件。作者建议对可验证领域先建reference corpus和harness，非证明每个用例都已完成回归。未测跨域收益。

### 3. 与经验晋升的关系（本库综合）

与[[Lessons-MD-Self-Improvement]]同属反馈记录和规则变更，而非数学同构。公开oncall-kit将事故记录与技能/政策批准分开；Warp按计划从反馈提候选补丁，不等于无需晋升标准或自动写入生效。应记录可回查原任务、改动原因、实际版本、适用条件、受影响例外与独立回归；外部评论不能自动成为授权指令。与[[Meta-Harness-Optimization]]的代码优化相比，文件化skill有不同载体，测试与审批可以组合，不因载体区分硬/软门禁。改进效果需真实任务和维护成本验收，发现错误后可撤销。

本轮取得canonical正文、核双skill机制、issue例子和建议表；未核完整实现、独立测量或复跑。Raw、registry及哈希未改变，不新增实际improver。

## 关联概念

- [[Lessons-MD-Self-Improvement]]、[[Skills-as-Products]]、[[Skill-Internalization]]
- [[Meta-Harness-Optimization]]、[[Recursive-Self-Improvement]]、[[Agent-Loops]]
- [[Shared-Memory-Contamination]]、[[Validation-Pipeline]]
