---
type: source-summary
title: "Agent-Assisted SGLang Development: An Initial Exploration"
created: 2026-07-03
updated: 2026-11-29
tags:
  - source-summary
  - agentic-engineering
  - skill-engineering
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://www.lmsys.org/blog/2026-07-02-agent-assisted-sglang-development"
---

# Agent-Assisted SGLang Development: An Initial Exploration

> SGLang Team，2026-07-02，[原文](https://www.lmsys.org/blog/2026-07-02-agent-assisted-sglang-development)。第142轮完整回读本地Raw摘编及官网关键段。项目团队经验与性能案例，medium/mixed，不是Agent相对人工开发的受控效率实验。

## 编译摘要

- 将开发经验写成可执行流程：预检、固定工作负载、失败门禁、证据产物、复现命令、决策规则。原文skill表有12类代表性工作流，来自SGLang及相关项目，并非SGLang仓库内全部skill数量。开发者仍定义目标、判断证据和审查变更。
- SOTA Performance Loop先固定硬件、模型、精度及工作负载，公平比较后判断差距，依据profile修改，再在相同条件下重验证。Humanize/RLCR用结构化计划、Claude Code执行、Codex Review复核状态及证据；Codex Goal可在较低协调开销下执行同类循环。没有独立成本/成功率对照，不证明双角色必优或单角色必省。

### 六个已合并PR的项目方报告

| 案例 | 具体测量 |
|---|---|
| #28744 router | DeepSeek-V4-Flash；空闲60k/125k prompt TTFT降29%/41%，60k负载降34%–49% |
| #22664 allreduce | H100 TP=4；5.49→9.41 req/s（+71.4%），平均TTFT 456.24→167.54ms |
| #27401 fused MoE | 单B300；chat请求吞吐+26%、summarization+21%（相对旧默认路径） |
| #27488 Kimi prefill | B200特定Delta Attention prefill相对Triton 1.08–1.52× |
| #27524 diffusion | RTX A6000五模型去噪阶段1.6–2.32×，非整次生成 |
| #27431 VAE | LTX-2解码5.41→3.84s；峰值预留显存71.81→62.12GiB |

这些是不同硬件、模型、阶段及基线的结果，不应合成一个通用性能提升区间，更不等于Agent自身贡献或人力节省。

### KDA-Pilot：内核证据与实际模型路径

以固定真实工作负载、同ABI及构建路径、交错A/B测量、数值正确性与profile归因约束候选优化。作者报告截至6月27日三个集成PR已合入：

| PR | 内核或内核组加速 | 真实模型路径 |
|---|---:|---:|
| #27392 Qwen-Image | 1.279× | 完整请求1.125×（单B200、每侧5次交错） |
| #29281 Cosmos3 | 2.03× | E2E 1.021×（compile开启） |
| #29361 LTX-2.3 | 1.108–1.130× | E2E 1.032× |

10个B200任务表多数使用wall-geomean（包含调度、wrapper、同步等开销），范围约1.13–2.75×；另residual_gate_add的1.11×来自上游PR重新测量的不同基线，不能当作同一口径的全表几何均值。避免事后删除不利shape、不同ABI或fast-math等评测漂移；真实模型精度、fallback、内存及延迟均须验收。

## 质疑与对标

[[Agentic-Engineering]]、[[Agent-Harness]]、[[Agent-Verification]]：把专业经验编译为有前置条件、稳定输入和可检查终态的流程。复用固定证据合同，不以Agent数量代替质量。性能局部指标不能替代全路径效益；生成更多试验也可能增加审查负担。未验证功能开发等不同领域的迁移结果。

## 回核边界（2026-11-29）

官网L52–65、90–116、131–144、245–286；本地Raw为摘编。PR状态及数值按项目文章所报历史口径，未逐一检查GitHub PR、原始benchmark ledger、源码或重跑硬件测试。high/extracted→medium/mixed。撤回机械新增Skill/Loop/KDA实体的建议，候选方法使用现有概念。
