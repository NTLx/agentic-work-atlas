---
type: source-summary
title: "Power Genie Agents with SNOMED CT and other industry ontologies"
canonical_url: "https://www.databricks.com/blog/power-genie-agents-snomed-ct-and-other-industry-ontologies"
author: "Databricks"
published: 2026-12-10
created: 2026-12-31
updated: 2026-12-31
raw_state: full
raw_storage: r2
evidence_level: medium
claim_type: mixed
tags:
  - ontology
  - enterprise-ai
  - scientific-discovery
source_locator:
  - "Hypothesis: Industry ontologies will improve Genie Agents：单个腹部肿瘤查询从 0→90"
  - "Results：Synthea 10,000 人、100 个 OHDSI 队列定义 × 每题 3 次、63%→86%、F1 0.82→0.93"
  - "Solution：RF2 relationship、IS-A typeId 116680003、recursive SQL 及 closure tables"
  - "What the Genie Agent reads：四表 concept_current / synonym / is_a / ancestor_closure"
  - "Build your first industry ontology-powered Genie Agent：许可证、数据标准局限与复用边界"
---

# Databricks：把 SNOMED CT 本体变成 Genie Agent 可查询的确定性语义层

## 研究问题与核心因果候选（Hypothesis）

[Databricks 官方研究文章](https://www.databricks.com/blog/power-genie-agents-snomed-ct-and-other-industry-ontologies)询问：Agent 即便能生成语法正确的 SQL，如果不知道**医疗诊断本体的 IS-A 关系**，还能正确判断一个患者是否属于某个病种队列吗？例如测试数据只含乳腺、结肠、前列腺、肺癌诊断编码，而用户问“有多少腹部恶性肿瘤患者”，无本体 Agent 可能完全不纳入**结肠恶性肿瘤**，返回 **0**；以 SNOMED CT 188366002 作为上位概念并展开子类后得到 **90**。这不是 SQL 语法失败、普通语义嵌入回忆失败或生成模型对某个病种知识的整体考试，而是**问句意图→标准概念→明确包含集合→SQL 查询→真实患者集合**的一条语义约束链路。

SNOMED CT 每个概念有标识符、描述及多父级 IS-A 关系，故是 **DAG / polyhierarchy（允许多父级）**而不只是传统单树。当多个祖先路径通向同一疾病时，必须去重；不同语义边（例如 finding site）也不能无条件视作 IS-A。关系类型 `typeId = 116680003` 表示 IS-A，且需 `active = 1`，避免过期/退役关系引入错误。**本体提供共享的权威概念集合，而非代替病历事实、测量结果或访问控制**。

## 真实评测设置和筛选偏差（Results）

作者基于 **Synthea 生成的 10,000 名合成患者**，其条件记录仅使用 SNOMED CT；有本体和无本体的两个 Genie Agents 指令相同、访问相同患者/疾病事实，有本体组额外获得四张 SNOMED 表。

100 个问题不是随意抽取的临床人群任务：来自 **OHDSI Phenotype Library 1,104 个队列定义**，先选 **530** 个纯 SNOMED diagnosis code 且不含时间窗、检验、用药等额外资格规则者；其中 **180** 个在数据中有匹配，去除重复患者集合后 **110** 个，最终取**患者数最多的 100 个**。每个问题仅给定义名称（不直接列编码），两个 Agent 各问三次、各自独立对话，故每个系统 **300 份输出**，按返回患者 ID 集合与 gold set **完全一致**才算正确。

| 指标 | 无 SNOMED CT | 加入 SNOMED CT | 指标含义 |
| --- | ---: | ---: | --- |
| 精确匹配次数 | **190/300 (63%)** | **257/300 (86%)** | 100 个 cohort × 3 次；每次要求无遗漏、无多收 |
| 平均 F1 | **0.82** | **0.93** | 同时惩罚 false negative 与 false positive；作者报告 `p=0.0002`，未在本轮复算 |
| 三次重复结果一致的定义数 | **81/100** | **94/100** | 复测相同结果，不代表全部结果正确 |
| 单代码队列无本体匹配率 | **82%** | — | 作者图示子组；不能代表整体 |
| ≥6 代码队列无本体匹配率 | **17%** | — | 复杂多子类队列尤其易遗漏 |

**增量为约 +23 个百分点，或 67/300 多次完全匹配**，不是模型通用智力提升 23%、所有医疗任务提升 23%，也不是 SNOMED CT 中每条关系都正确。尽管实验做了有/无本体对照，但未测混合医学编码、跨语种表达、真实医院数据质量、复杂时间规则/用药/检验约束、不同 Genie 模型版本、总体临床决策质量或患者结果。

作者展示两个具有实质不同方向的错误：**Headache** 漏掉更具体的 Migraine 子类（假阴性），以及**Acute myocardial infarction** 被错误扩展到未指定急性期的普通 Myocardial infarction（假阳性）。因此本体并非只提高 recall，也可抑制范围过宽的结果；要以有明确 ancestor/descendant 关系及条件的标准映射约束 Agent 的临时概念猜测。

## SQL 实现：不需要自动引入图数据库（Solution）

NLM US Edition 的 SNOMED CT RF2 relational file 包含三百多万行历史关系，文章称其所用文件 **3,647,177** 行，其中 active IS-A 为 **650,757**；其余包括非层级关系及已退役链接。若每次在查询时递归 `WITH RECURSIVE`：腹部恶性肿瘤节点下 **1,398 个独立概念**被多路径扩成 **6,812 行路径**；以更上位 Disease 类为起点可能扩到 **4,663,952 个路径行**，触发百万行默认递归上限。递归和循环复杂度、路径去重、语义过滤及停止条件都加大 Agent 生成 SQL 的难度。

解决方案是将传递闭包预计算为 `ancestor_closure(ancestor_id, descendant_id[, min_levels])`，每祖先/后代对只储一行，另外包含 self-pairs；后续 SQL **非递归 join** 即可将诊断概念展开，文章记述 NLM 发布的 US Edition closure 加 self-pairs 共 **7,903,413 行**。示例：

```sql
SELECT DISTINCT patient_id
FROM patient_conditions c
JOIN ancestor_closure a ON c.snomed_code = a.descendant_id
WHERE a.ancestor_id = '188366002';
```

实际落地除了 closure，还暴露 `concept_current`（有效 ID+preferred name）、`synonym`（近义/别称）、`is_a`（直接父子）和 `ancestor_closure`（全部后代），让 Agent 先**将用户自然语言对齐到概念**，再用共享、版本化的关系进行确定性展开和数据权限下查询。文章指出若使用 **OMOP CDM**，已有 `concept_ancestor` 作用接近 closure，但其 concept ID 是 OMOP 自身编码，须借 `concept` 中 `vocabulary_id='SNOMED'` 和 `concept_code` 映射 SNOMED 标识符，不能把两类整数 ID 直接混合。

**关键工程判断**：当需求只是稳定祖先/后代展开、SQL 与列级/行级权限时，关系数据库中的 closure table 足够；只有需要动态关系语义、复杂规则推理、多跳可变图遍历、跨库对齐、开放世界推理等超出固定闭包的需求，才评估本体推理机/图数据库。还应按许可和 SNOMED 版本合法获取与更新原始词表；NLM 提供的 US Edition 下载涉及 UMLS 许可，不能把数据默认视为可不受限制公开分发。

## 本体优点和残余风险

- **可信概念不等于可信患者事实**：Synthea 是合成数据，编码可能干净且一致；真实医疗混用 ICD-10、SNOMED、LOINC、RxNorm 或地方术语，必然引入数据映射、编码质量与时间版本风险。
- **模型选择概念仍非确定性**：四表约束了概念一旦选择后的下游展开，但**自然语言→目标 SNOMED concept ID** 仍由 Genie Agent 决定，可能误选模糊/近似名称，也可能忽略否定和排除条件。三轮一致性增加不等于每次临床正确。
- **权限治理是正交层**：作者强调 Unity Catalog 的 row filters/column masks 仍应用于 patient 表查询；但不说明所有派生结果、集合 ID、缓存、临时表/物化视图都自动不会泄露，仍需实际访问测试。
- **因果限定**：通过增加四表提高匹配率，支持“在这个基准场景中增强的 ontology 数据访问带来改善”，未测各表单独增益、模型选择能力与新 SQL join 的独立贡献。实验适合方法验证，尚不支持临床决策认证。
- **跨域复用**：药物 RxNorm、检验 LOINC 等与 SNOMED 的概念/编码角色不同，可能需要更丰富的关系或特定 version mapping，不能简单把所有编码当作 IS-A 树。

## 对本库及企业 Agent 架构的增量

- [[Enterprise-Ontology-Application]]、[[Ontology]]：从“本体是一张知识语义图”进入**可 SQL 查询、可检查的标准语义集合**。先采用现成权威标准、最小表集、可版本化 closure 和权限，而不是为一个 taxonomy 构建昂贵、持续迁移的图服务。
- [[Deterministic-Retrieval]]：某些错误不是 Agent 不会搜索，而是缺少**概念归属的确定性展开**。单纯向量召回难以同时避免漏掉 Migraine 和误包含不指定急性期的心梗；在概念识别后通过结构化 join 决定范围。
- [[20261211-databricks-instructed-retriever-2-enterprise-search]]：本体解决“哪些概念属于某个语义集合”，检索专模解决“哪些检索结果真正回答问题”；它们处在不同层次，可以组合，但并未在本次文章中进行端到端同一系统实验。
- [[20261231-latentspace-commure-healthcare-ai-agents]]：医疗的 payer/coding/EHR 数据主权和合规尤其强调对查询与具体人群选择进行逐层授权、保留原始真实患者证据，而不是只凭自然语言生成候选病人列表。

**结论**：这里最值得采纳的是**本体/规则可以以极简的关系表和标准 SQL 实现 Agent 所需的“领域约束”**。对稳定分类关系，先构建可测的闭包与版本治理、再评估是否需要更复杂的知识图谱服务。
