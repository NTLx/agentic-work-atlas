---
type: source-summary
title: "Why DoorDash, Instacart, and Uber Eats Integrated LLMs Into Search Three Different Ways"
created: 2026-07-29
updated: 2026-11-29
tags:
  - source-summary
  - enterprise-ai
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://blog.bytebytego.com/p/why-doordash-instacart-and-uber-eats"
---

# Why DoorDash, Instacart, and Uber Eats Integrated LLMs Into Search Three Different Ways

## 编译摘要

### 1. 浓缩与一手回核

- ByteByteGo 2026-07-28二手综合，本地Raw全文回读。作者按LLM进入搜索运行时的位置比较三家公司；以下数据来自公司公开工程资料，架构光谱为二手作者解释，非共同实验。
- **DoorDash**：[2024-11-19工程博客](https://careersatdoordash.com/blog/how-doordash-leverages-llms-for-better-search-retrieval/) query understanding、evaluation及results段。图谱辅助分段、ANN为每个查询召回100个taxonomy候选再由LLM链接，后处理防幻觉及抽样人工审计；不能仅凭prompt保证输出空间。原文描述批处理查询，不足以断言所有在线查询均实时调用LLM。关键词检索对饮食等属性可设MUST条件，但不是过敏安全保证。公司报告热门菜品carousel触发率相对baseline约+30%、dish-intent WPR增逾2%、后续ranker WPR+1.6%；非全站转化率或LLM单因素效果。
- **Instacart**：[Intent Engine官方文章](https://company.instacart.com/tech-innovation/building-the-intent-engine-how-instacart-is-revamping-query-understanding-with-llms) query rewrites与SRL段。rewrite覆盖50%→95%+、precision 90%+为substitute/broader/synonym任务；SRL是另一任务，离线RAG教师生成经过catalog校验的标签，供cache与LoRA学生训练；cache miss用已训练Llama-3-8B，不是线上实时训练。Fig5 precision 96.4% vs 95.4%、recall 95% vs 96.2%、F1 95.7% vs 95.8%（学生vs基线）；A100约700ms降至H100加adapter merge约300ms，FP8再降10%但召回略降，生产选择未量化。作者报告底部2%查询SRL A/B平均scroll depth−6%、相关投诉−50%；2%指评估子集，非全cache miss流量。未披露完整A/B样本、区间或训练成本。
- **Uber Eats**：[2026-04-14工程博客](https://www.uber.com/us/en/blog/evolution-and-scale-of-ubers-delivery-search-platform/)及[arXiv:2603.06586v1](https://arxiv.org/html/2603.06586v1) §5–6。Qwen双塔在线编码query，离线按feature/entity计算document embedding，再join至多十亿候选并索引；并非每份重复文档独立在线推理。博客报告shard-level k 1200→约200使延迟−34%、CPU−17%，int7向量标量量化延迟减逾半、recall>0.95，256维MRL对英语/西语检索损失少于0.3%、存储成本近半；这些与论文表2不同口径，不叠加或等同总TCO。
- 论文Table1：两阶段适配的Qwen 1.5B在EN store R@20 .304 vs旧Mini-LM .162（约+88%相对）、R@200 .678 vs .521（约+31%）；Table2 1536 FP32→256 FP32→256 INT8，R@200 .678→.676→.668，索引size比例1→.16→.04，cost 1→.23→.15。原文称.002个百分点有单位错误，.002的比例差为0.2个百分点。博客int7与论文INT8是各自报告配置，不猜为同一实现。向量量化不同于模型权重量化。
- 论文§5.7/Table4线上A/B以旧Mini-LM为对照，INT8 256维报告Intentful CVR+0.44%、CoPSU+0.54%、zero-result rate−69.10%；retrieval p95 delta 0ms但端到端search延迟+18%（作者归因下游排序处理更多候选）。离线召回及局部延迟不能替代最终业务和全链路测量；论文未提供独立复现实验。
- Uber工程博客还描述模型/索引版本对应、blue/green双列、完整性与旧列等价检查、真实query replay及运行时兼容性检查/回滚。是部署一致性案例，不因蓝绿本身保证正确。

### 2. 质疑

- 三例是不同时间、市场、任务及指标的厂商案例，不能构成架构深度排行榜、同一时间窗口的对照或证明基础设施决定模型选择。各自模型能力、数据、组织、风险及既有系统相互作用。
- 未核DoorDash知识图谱独立篇、Instacart discovery独立篇、原始评估数据、A/B完整分母与区间；本轮回核三家主要工程文章及Uber论文指定章节，不将二手综合升级为独立证明。
- MRL召回、ANN性能、业务转化、缓存命中及工具治理分别测。受限候选及过滤也可能漏掉正确结果，仍须验证，不能把RAG称为必然无幻觉。

### 3. 对标

- [[Dual-Tier-LLM-Architecture]]、[[Model-Distillation]]：Instacart SRL是缓存与在线学生路径，不等同所有搜索任务或按风险路由。
- [[Deterministic-Retrieval]]、[[Context-Engineering]]：候选约束、业务上下文与后处理为不同机制；ANN和生成步骤未必确定性。
- [[Token-Supply-Chain]]、[[Agentic-Workflow-Token-Efficiency]]：服务指标与全链路业务价值并行评估。
- [[Automated-Criteria]]：索引与模型版本一致性、独立验收、回滚。

### 关联概念

- [[Dual-Tier-LLM-Architecture]]
- [[Model-Distillation]]
- [[Deterministic-Retrieval]]
- [[Context-Engineering]]
- [[Token-Supply-Chain]]
- [[Automated-Criteria]]
