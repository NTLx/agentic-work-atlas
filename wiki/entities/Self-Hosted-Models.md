---
type: entity
title: Self-Hosted Models
aliases:
  - self-hosted models
  - 自托管模型
  - local models
definition: "组织在自己控制的计算和服务边界内运行模型权重及推理服务；控制程度、部署位置、许可证、数据处理、模型训练和运营责任是独立变量。"
created: 2026-07-14
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - infrastructure
related_entities:
  - "[[Agent-Harness]]"
  - "[[Enterprise-AI-Model-Sourcing]]"
  - "[[Closed-Frontier-Models-vs-Open-Model-Economy]]"
source_raw:
  - "[[20260713-martin-fowler-fragments-july-2026]]"
---

# Self-Hosted Models（自托管模型）

> [!definition] 定义
> 组织在自己控制的计算和服务边界内运行模型权重及推理服务。可能使用本地设备、私有数据中心或租用计算资源；自托管与开放许可证、物理隔离、数据所有权及参数更新并非同义。

## 关键数据点

- [[20260713-martin-fowler-fragments-july-2026]] 第71轮已核，本轮重读Self-Hosted Models及Local Models for Coding段。作者记录Thoughtworks retreat部分参与者接触自托管达两年、成本/独立性/信息安全驱动、GPU技能及电力约束，均为观察或建议，无代表性行业样本或TCO。追赶加快、政府限制及外部模型学习归属是作者判断，未核相关RedMonk统计或具体政策，不作普遍事实。
- 补核Birgitta Böckeler [Viability of local models for coding](https://martinfowler.com/articles/exploring-gen-ai/local-models-for-coding-factors.html)及[Experiences](https://martinfowler.com/articles/exploring-gen-ai/local-models-for-coding-experiences.html)：M3 Max 48GB/M5 Pro 64GB、Qwen3.6-35B-A3B Q4_KM GGUF、LM Studio、OpenCode/Pi。作者在其尝试中偏好Qwen3.6 35B MoE，48GB已需关闭其他高内存应用；复杂游戏逻辑退化，小而明确、较强模型预规划任务更适合，64GB与48GB同设置质量差异原因未明。不能推出额外内存启用更多专家，常规全GPU/全内存驻留的MoE仍需容纳总权重（不同offload实现另论）；激活参数不是总存储。32K/64K及关闭thinking是其历史选择，不是普遍最低配置。另一同事更广泛使用并强调review，非代表性对照或当前最优排名；未复跑。
- [[20260606-the-minimill-of-ai]] 第80轮个人本地/云路由自报：7日本地78%任务，正文吞吐+25%与导语三倍有冲突；非token比例、账单节省或因果结论。
- [[20260803-latent-space-inference-engineering-baseten]] 第88轮核：共享按token与专属按时计费取舍取决于利用率、流量形状、服务定制与SLO；专属托管也不等于组织自己运营或物理本地。[[Specialized-Small-Models]]、[[Dual-Tier-LLM-Architecture]] 的特定任务适配结果不证明所有自托管小模型质量/成本更优。

## 前提与局限性

| 决策变量 | 应核验的合同 |
|---|---|
| 数据与权限 | 权重/数据许可、实际处理路径、日志、第三方访问、遥测、缓存隔离与删除 |
| 资源与运营 | 总权重及KV、并发、互联、热/冷启动、显存、升级、备份、值守及故障恢复 |
| 能力与质量 | 代表性任务、工具语义、长上下文、失败回退及独立验收 |
| 经济性 | 全部硬件折旧/租赁、电力、空闲、运维、网络、培训、失败和fallback；按验收任务与API同口径比较 |
| 演进 | 模型版本可替换、必要适配与回归、数据授权和训练产物归属 |

- 外部API是否训练、保留或共享数据取决于真实合同及配置；自托管模型也不会因为收到请求自动更新权重。外部知识、日志、adapter及参数更新须明确谁可读写、是否训练以及如何验证。
- 低利用率、突发需求或高能力任务可能更适合共享服务；稳定且权限严格的任务可以评估自托管，必要时混合路由，不将模型选型等同永久供应商承诺。
- Fowler私有云类比为设计问题而非必然失败；不固定GPU人才短缺期限、开源追赶规律或fine-tune必然少token。未核现行报价、实际客户部署或执行性能测试，维持medium/mixed。

## 关联概念

- [[Inference-Engineering]]、[[Token-Supply-Chain]]、[[Hardware-Sovereignty]]
- [[Enterprise-AI-Model-Sourcing]]、[[Closed-Frontier-Models-vs-Open-Model-Economy]]
- [[Agent-Harness]]、[[Harness-Engineering]]、[[AI-Deployment-Invisible-Costs]]
- [[Continual-Learning]]、[[Dual-Tier-LLM-Architecture]]
