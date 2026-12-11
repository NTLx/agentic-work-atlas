---
type: entity
title: "Token 供应链"
aliases:
  - Token Supply Chain
  - token 供应链管理
definition: "模型推理资源从物理容量、模型服务、请求路由到应用消费的组织与治理体系；关注有效交付成本、可用性、权限、来源和预算，不要求独立中间层。"
created: 2026-05-29
updated: 2026-12-11
evidence_level: medium
claim_type: mixed
tags:
  - agentic-ai
  - token-economics
related_entities:
  - "[[Agent-Infra]]"
  - "[[Agentic-Workflow-Token-Efficiency]]"
  - "[[Specialized-Small-Models]]"
  - "[[Dual-Tier-LLM-Architecture]]"
  - "[[Token-Maxing]]"
  - "[[Enterprise-AI-Rationing]]"
  - "[[Model-Distillation]]"
  - "[[Cybersecurity-Proof-of-Work]]"
source_raw:
  - "[[20261120-arstechnica-ai-supply-chain-canary-leaks]]"
  - "[[20260528-agentic-ai-2026-landscape]]"
  - "[[20260528-corporate-america-ai-rationing]]"
  - "[[20260606-the-minimill-of-ai]]"
  - "[[20260727-vectoral-token-relay-market]]"
  - "[[20260728-openrouter-evaluate-llm-provider-performance]]"
  - "[[20260926-latentspace-openrouter]]"
  - "[[20261022-latentspace-modal-d]]"
---

# Token 供应链

> [!definition] 定义
> 模型推理资源从物理容量、模型服务、请求路由到应用消费的组织与治理体系。Token是计量单位之一，不是跨模型同质商品或业务价值单位。

## 关键数据点

### 供给与分工

- [[20260528-agentic-ai-2026-landscape]]（已核编译回读）：vLLM/SGLang推理、llama.cpp端侧、Dynamo/Ray Serve调度、LiteLLM/OpenRouter网关是代表性分工，功能可能重叠，不要求四个独立服务。历史SGLang #21846、Dynamo #5506路线图及SGLang #20252级联故障为研发意图/问题报告，非当前能力或总体可靠性测量。2026-05-22 LiteLLM关键词23/18/37/76共154次命中，非去重issue数。
- [RouteLLM](https://arxiv.org/abs/2406.18665)、[IPR](https://aclanthology.org/2025.emnlp-industry.170/)沿用此前摘要核验：特定基准及质量工作点的成本路由结果（IPR作者报告43.9%），未复跑全文实验，不作普遍收益承诺。
- [[20261022-latentspace-modal-d]] 已核访谈编译：31:30–33:00、1:09:00–1:10:30、1:18:00–1:24:00，CEO描述长期容量承诺、预付、全球资源池、模型需求迁移与按需售卖。为厂商商业模式观察，不是全部合同或行业利用率证据。区分物理容量分配和请求路由；成本还受闲置、融资、迁移和故障影响。
- [[20260606-the-minimill-of-ai]] 第80轮核：本地/云双队列个人案例，正文吞吐约+25%而导语三倍，缺独立质量和成本，非端侧替代的产业定律。

### 推理供应链同时是数据供应链（2026-11）

[[20261120-arstechnica-ai-supply-chain-canary-leaks]]（The Wild West in the age of AI）与 [Dragos 原研究](https://www.dragos.com/blog/ai-supply-chain-security-canary-tokens) 揭示同模型经不同 reseller 时后续数据访问可能不同，ZDR/地域标签也不等于实际链路安全。至少三家托管/服务方出现入侵证据，部分请求在模型执行前即被窃；约两百万是合成测试请求总数，不是泄露数量。研究者对特定链路的归因及比例不可扩展为全行业结论。

**综合判断**：Token 采购、转售、路由和推理同时传递用户数据；质量、成本及容量比较必须以合法授权的数据路径为前置条件。对实际 endpoint、上游 processor、fallback 和日志/留存策略做版本化准入与必要审计；未知处理链不参与敏感请求的动态调度。不能以最低价、相同 model slug、TLS 或 ZDR 标签替代独立核验。参见 [[Enterprise-AI-Model-Sourcing]]、[[Agent-Data-Minimization]]。

### Provider评估与路由

- [[20260728-openrouter-evaluate-llm-provider-performance]]：2026-07-28厂商方法论。旧Raw将吞吐定义为开始生成后的速度；2026-11-29官网改为输出token除以向provider发请求至末token的总时间（含TTFT）。两者不可混用，短输出尤其受TTFT影响。滚动5分钟百分位为厂商窗口，样本量未披露；延迟高分位与吞吐低分位分别反映慢端，不能将p90吞吐最低阈值自动理解为90%请求达到该速度。
- 同一model slug不保证权重/量化、上下文、工具调用、默认参数与服务路径一致。量化精度是候选配置因素，不构成通用质量风险排序。TTFT、纯生成速度、端到端耗时、错误/拒绝/限流率、实际验收及账单分别测。
- [OpenRouter 2026-10-28路由更新](https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/)：默认算法由主要按价格变为估计实际价格（含缓存）、等待及失败代价，质量代理主要为工具调用格式等；显式sort/order另有行为，会话按原provider保留缓存并在不可用时fallback。厂商一周switchback、3小时区块、1小时burn-in、逾2400万请求/1030亿input token、选定开放模型。报告TTFT p50 1007→837ms（−16.9%）、p95 4601→3733ms（−18.9%）、throughput p50 62.4→72.6 tok/s（+16.3%）、每千请求成本+6.0%、每百万token成本+7.3%、遇到至少一次429的请求7.1%→3.8%、需重试10.4%→6.9%。不是质量恒定或费用下降的证明，未核实际业务验收、样本模型清单或独立复现。七月默认路由叙述仅作历史。
- [[20260926-latentspace-openrouter]] 已核编译回读：供给竞争、可观测、distribution及反滥用是网关候选职责，访谈所称市场规模/中立性/安全优势为供应商自述。跨链路可见性受日志设置、数据处理权和实际协议限制，不假定可读取全部内容。

### 来源与预算治理

- [[20260727-vectoral-token-relay-market]]：Vectoral官网注明2026-06-28初发、10-01更新（本地Raw标07-27）。作者根据论坛与49家样本梳理转售与欺诈风险；宣传折扣、访问量和匿名蒸馏叙述不是成交、真实成本、普遍违法或损失统计。旧Raw汇率单位有误；修订版为人民币单位，不是美元费率，详见Source。one-api/new-api为双用工具，是否授权取决于具体凭据、合同、数据处理和部署，不因软件或低价直接定性。
- 风险分开：未授权访问/盗刷、违反合同的转售、合法凭据的意外循环及预算失控。建立来源许可核验、密钥与数据权限、可归因用量、并发及在途预算预留、告警/停止、账单对账与申诉；不能以IP/设备或支付方式单独定性，也不能把隐蔽限流当默认合规要求。防御建议尚无对照效果。
- [[20260528-corporate-america-ai-rationing]]：媒体报道部分企业调整预算及工具标准；不是全行业支出趋势或因果。[[Enterprise-AI-Rationing]]、[[Token-Maxing]]分别记录治理和活动量风险。

## 前提与局限性

| 决策层 | 必要核验 |
|---|---|
| 采购与容量 | 合同、来源授权、可用区、数据边界、闲置及退出成本 |
| 模型/端点 | 真实任务质量、版本、上下文、工具、量化、尾部失败 |
| 调度与缓存 | 请求形状、并发、TTFT、总延迟、实际缓存读写及复用 |
| 路由与回退 | 区分模型和provider切换；限定允许集合，核重试、副作用和合规 |
| FinOps | 实际费用、每成功任务成本、质量底线、失败、审核及维护 |

- [FinOps Unit Economics](https://www.finops.org/framework/capabilities/unit-economics/)沿用既核定义；单位成本须与验收率同时报告，零成功时不定义比率。Tokenizer、缓存和输出形态不同使单价不可直接跨模型比较。
- 偏好阈值并非硬SLO或权限门禁；使用明确限制并核实际请求路径。多供应商不保证独立故障域或正确答案。小规模工作负载可直连，不强制自建网关及复杂调度。
- 本轮未实际访问API或测自有网关，未复跑厂商实验、核全部历史issue或访问账单；历史圆桌、融资及行业时间表不升级为事实。

## 关联概念

- [[Agent-Infra]]、[[Agentic-Workflow-Token-Efficiency]]、[[Dual-Tier-LLM-Architecture]] — 推理资源与任务。
- [[Specialized-Small-Models]]、[[Layered-AI-Sourcing]]、[[Enterprise-AI-Model-Sourcing]] — 采购与部署。
- [[Enterprise-AI-Rationing]]、[[Token-Maxing]]、[[Model-Distillation]]、[[Cybersecurity-Proof-of-Work]] — 预算及风险。
