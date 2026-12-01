# 无人值守 Recompile 运行协议

仅适用于 tools/daily-thinking-agent-prompt.md 所启动的后台任务，不约束正常剪藏、深度编译或开放研究。保持 One Claim · One Gap · One Action · One Delta。

## 选题与执行

先检查 Git 工作树；存在无关变更停止，不覆盖。使用统一实际时间戳。仅从 research-agenda.md 的 Claim Recompile Queue（兼容 Recompile Queue）选题；若历史无队列则从已有待验证焦点选，不创造问题。先过滤 Retry，再过滤 ready 和可行动性，再按 Priority 及 Last checked 最旧者。Retry: now 即时；日期到期才可选；new-source:<target> 必须有相对上次检查真实新增的目标证据/版本/状态，同 URL 再读不算。blocked、无可执行动作、未满足 Retry 均不选。无合格项直接退出，不写日志/commit。

一个 Claim、一个缺口（Evidence / Counterexample / Boundary / Mechanism）、一个主要动作（evidence_search 或 reasoning_operator）。先用已有 Raw/Wiki；Evidence goal 指定来源类别时，低一级材料只能提供线索或收窄边界，不足以 strengthened/falsified。Evidence 与 Reasoning 分离，同源只计一次。

后台单轮动作有界：外部搜索最多两次、打开三份真正相关来源；推理动作不另行开放检索；实际需要第二个缺口/动作就留 Next。Skill 可选；必须真实加载、支持无人值守及输入契约，不能模拟交互 Skill。evidence_search 默认 Skill: none，只有真实检索 Skill 可例外；reasoning_operator 最多一个，原生推理可完成时直接做。无法继续时 blocked，不虚报。守住调度时间、资源预算及既有授权范围。

## 结算与持久化

Delta 仅选 strengthened / weakened / falsified / refined / blocked / no_delta；新增术语、比喻、Skill 共识或同源引用不算增量。选择并实际检查过 Claim 才追加日期日志：

```markdown
## Recompile [TIMESTAMP] · [Claim 简称]
- Claim: ...
- Gap: Evidence | Counterexample | Boundary | Mechanism
- Action: evidence_search | reasoning_operator
- Skill: none | 实际 Skill 与 locator
### Evidence
- supports | challenges | bounds — 来源及定位
### Reasoning
- 关键推理
### Result
- Delta: ...
- Conclusion: ...
- Next: ...
```

更新同一 Claim 的 Gap、Last checked、Next、Retry；blocked 写缺口与恢复条件；收敛条目移出活跃队列，保留日志索引及最近五条摘要。无实际选题不写；已执行 no_delta 保留紧凑记录。队列及日志结构见 [Research 数据格式](../schema/research.md)。

默认只写本轮 agenda 和日期日志；不改 Raw、不开新稳定页、不保存 transcript。只有已收录来源直接支持的 extracted 事实可在明确开放 guard 权限时修正最多一个既有 Entity/Topic；synthesized 留 Research，新增来源经正常晋升。具体 guard 参数以现有调度器和脚本为准；默认 max-stable=0。议程和日志上限由 guard/lint 执行，不迁移历史数据。

检查 diff，执行只读 wiki-lint 及 recompile-guard；不得默认刷新 index 或写报告。仅提交本轮文件、push 并核实；失败保留明确错误/commit，不擅自扩大写入或恢复他人文件。日志/最终摘要保留 Claim、Gap、Action、Delta、Evidence、Skill、Stable Wiki、Next、Commit、Status。无 eligible Claim 输出“本次无可行动 Claim，退出”。
