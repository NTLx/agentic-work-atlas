---
title: "研究与持续完善"
type: schema-subdoc
---

# 研究与持续完善

Explore 发现值得研究的问题、反例、机制与证据缺口；Recompile 是研究已有问题的有界方式，不是独立知识层。使用现有 `wiki/research/research-agenda.md` 和日期日志，保持议程简洁，详情留日志。已解决的问题收敛，不为了自动化运行制造议题。证据与推理分离，成熟认识才进入稳定知识；新来源按正常收录/晋升流程。

无人值守 Recompile 保留现有 One Claim · One Gap · One Action · One Delta 以及 Retry 资格门、写入范围、日志和恢复条件。它约束后台任务的副作用，不限制正式收录文章的研究深度，也不限制用户发起的开放研究。没有合格问题直接退出；已检查而无变化允许 no_delta；不要重复尝试尚未满足恢复条件的问题。

现有队列、日志格式与确定性 guard 是兼容接口，见 [有界研究运行协议](../docs/recompile.md)。普通研究不受后台调度器的单轮数量限制。开放探索优先解决、收窄、合并已有问题；只有独立且确有研究价值的新缺口才新建编号。已有可执行的补证行动优先于反复生成解释。研究结果优先修正已有知识，不能靠术语增多或模型共识冒充实证。

## 现有研究数据格式

保留 `research-agenda.md` 的 Claim Recompile Queue、开放探索候选、Source 需求队列、最近思考结论摘要及思考日志索引。后台 guard 要求 agenda 不超过 300 行、60 KB、单行 600 字符、12 个活跃 Claim；最近摘要保留五条。这些是现有后台输入兼容约束，不是研究深度限制。日志按日期保存必要证据、推理及结果，不存 Skill transcript。

```markdown
### CR-001 · Claim 简称
- Status: ready | blocked | resolved
- Priority: P0 | P1 | P2
- Claim: 可检验的命题
- Gap: Evidence | Counterexample | Boundary | Mechanism
- Evidence: 原文或来源定位
- Evidence goal: 什么观察会改变认识
- Last checked: YYYY-MM-DD · delta
- Next: 下一步行动
- Retry: now | YYYY-MM-DD | new-source:<目标>
```

Agenda 的 frontmatter 保留 type: research-agenda、title、created、updated、tags；日期日志使用 type: research-log、title、date、tags。收敛条目移出活跃队列，保留结论、证据与恢复历史；长期阻塞写明 Retry，已迁移且无独特证据或引用的冗余日志才考虑退役。新来源待验证时只写 Research，不以研究推论直接建立稳定知识。
