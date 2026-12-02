---
type: source-summary
title: "Building Reliable Agentic AI Systems (PRINCE)"
created: 2026-06-17
updated: 2026-11-29
tags:
  - source-summary
  - agentic-engineering
  - RAG
  - multi-agent
  - context-engineering
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://martinfowler.com/articles/reliable-llm-bayer.html"
---

# Building Reliable Agentic AI Systems (PRINCE)

> Sarang Sanjay Kulkarni（Thoughtworks），[2026-06-16原文](https://martinfowler.com/articles/reliable-llm-bayer.html)，发表于martinfowler.com，Martin Fowler非署名作者。第139轮全文回读本地Raw（摘编）与官网关键段；medium/mixed，项目经验报告而非独立效果研究。

## 编译摘要

Bayer与Thoughtworks合作的临床前信息平台PRINCE，由统一检索、问答逐步扩展至复杂任务助手；作者称2024年初向用户开放，同年加入agentic功能。LangGraph负责控制流程，FastAPI提供服务；结构化研究元数据与文档证据分别由Text-to-SQL、混合检索读取。Search→Ask→Do是该项目历史，不是通用成熟度阶梯。

### 上下文与三类反思

| 阶段 | 输入及检查对象 |
|---|---|
| Think & Plan | 规划上下文；步骤、工具选择及进度 |
| Researcher | 领域检索工具及相关schema |
| Reflection | 原始问题与已收集证据；充分性/相关性，不足则返回规划 |
| Writer | 筛选后的证据及引用要求；复杂输出可扩展草稿复核 |

原文将草稿反思描述为可扩展设计，不是所有请求都运行独立Writer reviewer。三个检查合同互补，均不保证事实正确；法规草稿供专家审核，最终提交由合格人员编写和批准。

### 数据、检索与验收

- PDF抽取、元数据关联与混合检索将文档定位到研究、章节及页；以5个扩展查询并行混合检索（语义/关键词权重0.7/0.3），汇总约20个候选后cross-encoder重排取7个。这些是该语料的实现参数，不作通用最优值。Text-to-SQL只允许SELECT、结果每次最多50条，最多尝试3次（不是初次加3次重试）；还需数据库独立权限、结果截断告知、预算及数据完整性验证。成功执行不保证回答正确。作者称曾引入的LLM SQL复核因误判有效查询、未带来相称准确性增益而移除；说明额外judge需验证净收益，不应替代确定性操作限制。
- 引用包含研究ID、页码、证据定位，支持专家复核；引用存在不等于证据蕴含、覆盖充分或临床结论正确。
- 数据集评测在重要变化后使用专家参考答案及正确性/忠实性等指标；日常流量评测无参考答案，仅可测部分指标，不能当ground truth准确率。Langfuse监测、Postgres工作流状态/DynamoDB应用状态、重试与模型回退是工程机制，非已证可靠性SLO。
- 元数据历史缺失与错误促使团队构建NER工具；自动纠正入库与置信度驱动的隔离/人工复核在原文为正在集成/开发的能力，不称全面生产落地。

## 质疑与对标

[[Context-Engineering]]、[[Corrective-RAG]]、[[Agent-Orchestration]]、[[Agent-Harness]]：先定义阶段输入、证据充分性及外部验收，再决定单Agent、确定性流程或多Agent；增加组件本身不证明更可靠。模型判分、来源定位、专家复核、真正科研结果是不同层次。作者明确不声称监管决策或产品性能；未披露完整评测样本、错误率、uptime、成本对照或实际科学成果。

## 回核边界（2026-11-29）

官方L83–94、209–248、249–266、273–292、297–333；核署名、三反思的适用范围、查询重试、NER进度及专家审批。未访问Bayer系统、源数据、代码或重跑评测。保留现有Raw与来源定位；Raw作者元数据把Fowler列入作者，本轮仅在编译层勘误，不修改历史Raw。
