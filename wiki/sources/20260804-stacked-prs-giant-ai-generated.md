---
type: source-summary
title: "Turn one giant AI-generated pull request to a reviewable stack"
created: 2026-08-13
updated: 2026-11-28
tags:
  - source-summary
  - agent-generated-prs
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://github.blog/engineering/turn-one-giant-ai-generated-pull-request-to-a-reviewable-stack/"
---

# Turn one giant AI-generated pull request to a reviewable stack

> Julia Muiruri，GitHub官方工程博客，2026-08-04。历史教程/演示，证据medium；未提供匹配团队生产率、审查时间或实际合并对照。

## 编译摘要

### 1. 分层交付

购物助手产品搜索演示将1721行大diff按data、API、wiring、UX四个关注点拆成线性依赖栈。建议自顶向下理解完整意图、自底向上审查依赖；各层可分配适用的专业reviewer与Agent，不要求不同人员或模型。手工验证API、浏览器测试、各层检查与底层反馈传播为示例步骤。不是证明所有大PR必然搁置或stack必然减少总审查开销；Gartner 2028年50%生产率为转引预测，未重核。

### 2. 当前官方合同及历史差异

2026-11-28回读本地Raw L1–192（摘编）、[原文](https://github.blog/engineering/turn-one-giant-ai-generated-pull-request-to-a-reviewable-stack/)及下列现行文档。

- [合并](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/merging-stacked-pull-requests)：最低未合并层向上，可合并连续组，不允许孤立中间层；下层审批/检查、线性历史及栈基保护须满足。当前专用Rebase stack生成签名提交并在diff未变时保留审批，含dismiss stale approvals规则；与8月教程Web rebase未签名警告存在口径/时间差异，未核实际变更日期和账户实测，不能推广到所有rebase路径或签名策略。
- [CI](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/optimizing-ci-for-stacked-pull-requests)：各层PR按最终栈基触发工作流，stack元数据可选择最低未合并层、顶层等执行昂贵检查。不能由触发基线推断实际checkout、artifact或完整覆盖；削减冗余需保留必要门禁。
- [CLI仓库README](https://github.com/github/gh-stack)：当前初始化为gh stack init（旧教程写gh init stack），add/rebase/push/submit/sync按版本合同执行。sync协调remote及trunk、按条件级联rebase、push、同步PR/stack；文档明示非交互真分歧可能exit success而未更新任何分支/PR。冲突时恢复原分支并提示交互处理。push默认原子及force-with-lease，显式非原子模式存在；submit的PR和stack API不在Git push原子范围。sync不新开PR。共享Git common-dir存放栈元数据/恢复日志，worktrees共享；锁只协调gh-stack，不协调任意Git操作。CLI reference页超时，未安装或实跑。旧命令仅作历史记录。

## 质疑与本库综合

栈使局部diff较易理解，不解决所有耦合、部署兼容、签名、权限及冲突。每层检查、累计集成、真实发布、回退以及审查对实际SHA的绑定各自验证。底层更新、栈基漂移或重写后需验受影响层的实际版本、签名与检查结果；不能仅凭exit code、旧通过证据或PR存在判断整栈完成。总CI/审查/冲突成本及返工未量化，不断言小PR链必然更贵或更便宜。不同关注点不必机械拆成四层；小变更可单PR，独立任务可并行PR，不必引入专用工具或新层级。

## 关联概念

- [[Stacked-PRs]]、[[Git-Fluent-Agents]]、[[Agent-Unit-of-Work]]
- [[Agent-PR-Review]]、[[Agent-Generated-PRs]]、[[Human-Owns-Output]]
- [[Validation-Pipeline]]、[[History-Rewriting]]、[[Generation-Verification-Asymmetry]]
