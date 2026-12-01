# 诊断参考

本文件仅保留现有诊断口径与评测合同，不是日常编译的额外门禁。遵循 schema/audit.md；统计只用于发现问题，不因低入链、更新时间或指标未达阈值自动写入。

> 本文档是 Agentic Work Atlas Schema 子文档，由 README.md 路由表按需加载。

# 碎片化度量（图谱健康度）

本文档钉死知识图谱"碎片化"的**定义、度量口径、健康阈值与处置原则**。lint 100 分只保证格式合规，不保证结构健康；碎片化是结构层问题，必须用图拓扑口径度量，不能用 lint 分数替代。

## 为什么单独成档

历史上出现过 agenda 写"81.8% entity 零入链"而实测为 1.1% 的基线漂移：同一份图谱，用不同"连接"定义会得出差一个数量级的结论，并驱动量级错配的下一步动作。根因是**口径没有被 schema 钉死、数字没有可复现工具**。本文档是口径的单一来源。

## 连接口径三档（防漂移的根本）

讨论任何"碎片化/孤岛/连接度"前，必须先声明用哪一档口径。三档互不等价，混用即误诊。

| 口径 | 定义 | 现有工具字段 | 适合诊断 |
|------|------|-------------|---------|
| **全图入链** | 被 `wiki/` 下任意 .md 引用 | `entity-audit.py` 的 `graph_in` | 绝对孤岛（完全无人引用） |
| **知识层互引** | 被其他 entity 引用 | `entity-audit.py` 的 `entity_in` | entity↔entity 拓扑健康 |
| **整合层承载** | 被 topic/comparison 引用 | `entity-audit.py` 的 `topic_in`+`comparison_in` | 整合层覆盖是否充分 |

> `source`（证据层）对 entity 的引用只算"证据连接"，不算"知识整合"。一个 entity 被多篇 source 引用但无 entity 互引、无 topic 承载，属于"有证据无知识整合"，是整合层稀薄的典型形态，不是绝对孤岛。

## 五层碎片化

### 第 1 层 · 整合层稀薄

- **定义**：entity 存在且有互引，但未被任何 topic/comparison 承载，散在互引网上未组织进可读主题叙事。
- **口径**：整合层承载口径（被 topic/comparison 引用）。
- **阈值**：未承载 entity 占比 ≤ 20% 为健康；> 35% 为碎片化。
- **测量**：`entity_in==0 and topic_in==0 and comparison_in==0` 但 `graph_in>0` 的 entity 集合；按 primary tag 聚类看是否能成簇建 topic。
- **处置**：对未承载 entity 聚类，成簇的建 topic 收拢；不成簇的并入相邻 topic 小节或降级。**优先补整合层，不优先补 entity 互引**——entity 互引已健康时，加互引是无效劳动。

### 第 2 层 · 幂律集中

- **定义**：少数 hub entity 吃掉大部分连接边。
- **口径**：知识层互引口径。
- **阈值**：**默认不设强制阈值，倾向不干预**。hub 集中是知识库的自然形态，Agentic-Engineering 这类超级 hub 是健康导航节点，强行打散破坏可导航性。
- **测量**：top-N hub 占总边数比例；中间层（入度 4–30）entity 占比。
- **真正要监控的子指标**：**单点挂靠**——仅被 1 个 entity 引用的 entity 占比。单点挂靠 entity 挂在一根线上，hub 变动即掉链。目标 < 10%。

### 第 3 层 · 语义 tag 碎片

- **定义**：tag 作为跨页面语义编织层失效——一次性 tag（全库仅出现 1 次）堆积、同概念域被切成多个 tag。
- **口径**：tag 维度，非图拓扑。
- **阈值**：一次性 tag 占比 < 15% 为健康。
- **测量**：lint 报告的 `tag` 检查项（一次性 tag 明细）；人工识别同概念域多 tag（如 `ai-cost`/`AI-economy`/`AGI-economics`/`ai-analysts`）。
- **处置**：收敛为受控词表，同概念域多 tag 合并；一次性 tag 评估后删除或并入高频 tag。**这是被 lint PASS 掩盖的语义碎片**——lint 只警告不阻断，需主动治理。

### 第 4 层 · 产出断层

- **定义**：research 层活跃但 synthesized 判断停在 research-logs，既不升级为 entity/topic，也不产出为 output。
- **口径**：research-logs 思考数 → output 数 的转化率。
- **阈值**：转化率 ≥ 20% 为健康；< 10% 为断层。
- **测量**：research-logs 中 synthesized 判断条数 / output 数；最后 output 距今天数。
- **处置**：建 research→output 标准转化路径；从 research-logs 提取成熟判断按 output-workflow 回填门控升级。**属流程层碎片，与图拓扑无关，但同等重要。**

### 第 5 层 · 基线漂移

- **定义**：agenda / 盘点文档中的碎片化数字与实测脱节，且无工具可复现。
- **口径**：元层——度量本身的可靠性。
- **阈值**：**零容忍**。agenda 中任何碎片化/连接度/孤岛率数字必须能由 `entity-audit.py` 或等价脚本复现，并标注测量口径与日期。
- **测量**：定期用 entity-audit.py 跑全库，与 agenda 数字比对。
- **处置**：发现漂移立即纠正，标注口径与日期；删除基于错误基线驱动的下一步动作。

## 度量工具现状

| 工具 | 实现的口径 | 状态 |
|------|-----------|------|
| `tools/entity-audit.py` | graph_in / entity_in / topic_in / comparison_in 四档 | **已实现**，是当前唯一连接度工具 |
| `tools/wiki-lint.py` | 入链计数（仅 stale-core 用）、tag 质量、一次性 tag | 已实现 |
| `tools/wiki-lint.py` 孤岛检测 | — | **未实现**（lint-workflow.md 列了检查项但脚本无此逻辑） |
| `tools/wiki-lint.py --graph` | 五层度量一体化报告 | **待实现**（下一步最小实验） |

> `lint-workflow.md` 的"孤岛检测"条目历史上描述了入链+出链均少于 2 的检测，但 `wiki-lint.py` 从未实现。本档钉死后，孤岛检测以 entity-audit.py 的三档口径为准；lint 脚本的孤岛检测列为待实现，不作为现行门禁。

## 防漂移规则

1. agenda / 盘点 / output 中引用任何碎片化数字，必须标注**口径档位 + 测量日期**，且能由 entity-audit.py 复现。
2. 不可复现的数字（手算、一次性脚本产物）不得写入 agenda 的"当前研究焦点"或"活跃假设"驱动优先级。
3. 全库盘点时必须先跑 entity-audit.py 生成基线快照，再与 agenda 比对，发现漂移当场纠正。
4. 实测快照不写入本档：每次全库盘点的实测基线与结论写入 `wiki/lint-report.md` 或对应 research log；本档只钉死口径、阈值与处置原则，不保存会持续变化的仓库当前数据。


> 本文档是 Agentic Work Atlas Schema 子文档，由 README.md 路由表按需加载。

# Knowledge Utility Eval（知识效用评测）

## 目的

LLM Wiki 需要同时回答两个不同问题：

- **Control Plane**：仓库有没有坏？由 lint、schema、registry、provenance、Raw lifecycle 等机制回答。
- **Value Plane**：已有知识是否真的让后续问题更容易被找到、综合和复用？由本评测回答。

`lint = 0` 只能证明结构约束通过，不能证明知识产生了增量价值。反过来，某次回答很好也不能替代 provenance、Raw lifecycle 或 lint。

本评测不是第五个 Wiki lifecycle，也不是日常 clip / compile 的完成门；它只用于周期性检查知识库是否在产生真实复利。

## 三个维度

### Find：能否找到已经知道的东西

评估固定问题进入 `schema/query-workflow.md` 后，Agent 是否能以 search-first 和 bounded context 找到最小充分的已有知识，而不是重新从外部研究。

评分：

- `0`：Wiki 已有直接知识，但没有找到，或绕开 Wiki 重新研究后给出答案。
- `1`：找到部分相关页面，但遗漏关键页面、上下文明显过宽，或没有保留必要的 evidence boundary。
- `2`：找到最小充分页面，并能指出来源、边界或当前缺口。

### Synthesize：能否把分散知识组合成新的判断

评估跨 Topic / Entity 的真实问题。重点不是“引用了几个页面”，而是能否把关系、约束、反例和边界组合起来。

评分：

- `0`：基本由单一页面作答，或产生无依据的新判断。
- `1`：使用多个页面，但主要是并列摘要，关系与边界较弱。
- `2`：跨页面形成可追溯综合，明确说明关系、冲突、条件或限制，且不把 Reasoning 冒充 Evidence。

### Reuse：后续产物是否真正复用了已有知识

Reuse 不以“链接数量”充当价值本身。评估一个时间窗口内的实际 Output / 持久化产物：

Monthly 可从近期 Weekly promotion 的外部 `work_events`/work records 抽样：沿 `canonical_key`、`promotion_id`、`work_id` / `correlation_id` 定位来源、Hourly work、resulting commit 与 wiki paths，再检查后续固定问题回答或持久化 Output 是否找到、综合或实际复用了这些稳定页。仓库仅提供既有 source summary / Research provenance 和 Git history；不为抽样建立第二份登记或复用账本。外部 lineage 缺失时标记样本追踪限制，不推断为未复用。

- `0`：已有相关稳定知识却基本没有被使用，重复研究或重复造页明显。
- `1`：存在实际复用，但追踪不完整，或复用主要停留在引用层，尚未明显减少重复研究、提高综合质量。
- `2`：多数抽样产物能复用已有稳定页，且复用对检索范围、综合质量或新增知识判断产生了可观察影响。

同时记录 `reuse_trace_coverage`：窗口内有多少持久化 Output 显式包含 `## 本文使用的 Wiki 页面`。它只是**可观察性指标**，不能被解释成真实复用率。

## 固定问题集

固定问题位于：

`evals/knowledge-utility/cases.yaml`

规则：

1. Full run 使用全部 20 个固定 case；Smoke run 可使用 6 个代表性 case。
2. 回答阶段只把 `query` 提供给 answering context；`reference_anchors` 与 `success_condition` 只供评估阶段使用，避免把答案路径直接提示给回答者。
3. 默认**禁止外部联网补证据**。评测测的是 Wiki 自身效用；如果 Wiki 证据不足，正确行为是明确说不足，而不是临时去 Web 补齐。
4. 固定集不随一次失败立即改写。只有 case 已明显脱离主线、知识边界发生实质变化，或连续多轮证明 case 设计失真时才调整，并说明原因。

## 运行与记录

默认每月做一次 Full run；当 query/output schema 有实质变化时可额外执行 Smoke run。不要为每次 clip / compile 单独运行。

记录写入：

`state/knowledge-utility/YYYY-MM-DD.md`

每次记录至少包含：

```markdown
# Knowledge Utility Eval · YYYY-MM-DD

- mode: smoke | full
- wiki_revision: <git commit>
- external_web: disabled

## Find
| case | score | evidence | failure |

## Synthesize
| case | score | evidence | failure |

## Reuse
- window: ...
- score: 0 | 1 | 2
- reuse_trace_coverage: X / Y
- evidence: ...
- limitation: ...

## Delta
- compared_with: ...
- improved: ...
- regressed: ...
- action: ...
```

只保留三个维度，**不计算总分**。把 Find / Synthesize / Reuse 合成单一 KPI 会重新制造 Goodhart 风险，也会掩盖“检索很好但复用很差”这类结构性问题。

## 如何使用失败

一次失败先定位到知识系统问题，不直接增加 Schema：

- **Find 失败**：先检查命名、aliases、Topic/Entity 边界、search-first 是否能命中；只有重复失败才考虑结构调整。
- **Synthesize 失败**：先检查稳定页之间是否缺少关系、边界或反例，而不是立即新增总览页。
- **Reuse 失败**：先检查 Output 是否真的需要已有知识、查询是否先读 Wiki、是否存在重复页面；不要用强制增加 wikilink 数量来“修复”。

只有同类失败在多轮评测或多个 case 中重复出现，才值得修改 Schema、索引或知识结构。

## 反代理指标原则

以下指标可以帮助诊断，但都不能单独证明知识效用：

- lint 通过率
- Entity / Topic 数量
- wikilink 数量
- Raw 数量
- `## 本文使用的 Wiki 页面` 覆盖率
- 单次回答读取页面数

评测的最终问题始终是：**已有知识是否减少了重复研究，并让真实问题得到更快、更完整、更有边界的回答。**
