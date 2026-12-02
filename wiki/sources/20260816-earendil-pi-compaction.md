---
type: source-summary
title: "How Compaction Works in Pi"
created: 2026-08-16
updated: 2026-11-29
tags:
  - source-summary
  - context-engineering
  - compaction
  - coding-agent
evidence_level: high
claim_type: extracted
authors:
  - "Earendil Engineering"
venue: "Earendil Engineering Blog, 2026-08"
raw_state: full
raw_storage: r2
canonical_url: "https://earendil.com/posts/compaction-in-pi/"
---

# How Compaction Works in Pi

> Earendil Engineering原文[How Compaction Works in Pi](https://earendil.com/posts/compaction-in-pi/)现标2026-08-13，历史Raw标08-15、剪藏08-16；保留Raw。本轮回读全文及[Pi latest Compaction Reference](https://docs.pi.dev/latest/compaction)（2026-11-29访问）。历史文章与滚动文档分别记录，未核本地安装版本或运行。

## 编译摘要

### 1. 浓缩

- 08月文章：以独立LLM摘要替换活动上下文中较早消息，最近消息按可配置20K估算token预算保留，约5–20轮仅经验。turn结束检查、手动compact与overflow恢复；摘要请求使用不同角色和提示，序列化待总结历史，允许不同模型。不能将“standalone”理解成无需输入历史或免费。摘要作为session entry追加，纯文本便于跨模型读取，不保证语义、工具或任务状态等效。
- 当前latest文档明确自动触发为contextTokens > contextWindow - reserveTokens，默认reserveTokens=16384、keepRecentTokens=20000；reserve是触发保留量，不是摘要输出上限。工具批次结束且将继续响应时检查，也可在新用户提示前检查，overflow或特定length终止可选一次compact-and-retry。与历史turn结束表述有演进，勿以旧文章当当前实现合同。
- 当前文档描述CompactionEntry保存summary、firstKeptEntryId；重建context用摘要及保留边界之后消息。重复压缩纳入此前保留、现需总结的消息及前次摘要；原始被省略entry仍存储但不参与当前投影/摘要/估算。branch summarization是切换分支的另一机制。保留历史不等于自动召回、删除或真实工作区恢复。
- 当前设置可按provider/modelId覆盖两个token预算，启用开关全局；配置及扩展接口以目标版本核验。session_compact_failed提供失败/取消及重试相关字段。摘要调用禁用cache writes；不等于主请求缓存全部失效或一定无读取。
- 08月文章缓存示意：改变历史前缀使后续retained tokens无法复用原缓存，兼容的system/tools前缀可能仍可复用，后续请求重新形成缓存。具体provider cache协议、TTL、计费、路由及成本需实测，非每次全部冷启动。

### 2. 质疑

- 20K/16384是版本化实现默认值，不是任务最优值；实际可用上下文、输出、模型及任务差异影响压缩频率、质量和成本。没有压缩成本、恢复质量、跨模型等效或任务成功对照。
- 需区分对话投影、持久session记录、代码/工作区快照、授权及外部副作用。摘要可能遗漏事实、约束、未完成操作；恢复前核目标、版本、实际终态及必要原始证据。文件跟踪非版本控制或真实执行证明。
- 未读全部固定commit源码、运行Pi/扩展或验证当前安装版本；high/extracted仅对应官方文档描述，实际效果未验证。保留旧Raw日期，新增文档仅作补证。

### 3. 对标

- [[Compaction]]、[[Context-Engineering]]：活动上下文、历史与真实状态分别治理。
- [[Plan-as-Agent-Checkpoint]]、[[Coding-Agents]]：摘要补充可恢复计划，不能替代进度及验收证据。
- [[Inference-Engineering]]：压缩与缓存的代价按实际任务质量、恢复、延迟和总成本测量。

### 关联概念

- [[Compaction]]
- [[Context-Engineering]]
- [[Context-Rot]]
- [[Coding-Agents]]
- [[Plan-as-Agent-Checkpoint]]
- [[Agent-Harness]]
- [[Inference-Engineering]]
