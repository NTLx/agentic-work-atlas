---
type: source-summary
title: "Why AI Compute Comes in Rectangles — Erik Bernhardsson, Modal CEO"
canonical_url: "https://www.latent.space/p/modal-d"
raw_state: index
original_raw_file: "20261022-latentspace-modal-d.md"
original_body_sha256: "73131d31855fcf6138f5f510ca67ee28ebffc251f9c19853aee8f32d9576c4f7"
indexed_at: "2026-10-23T11:12:57+08:00"
created: 2026-10-23
updated: 2026-11-28
tags:
  - source-summary
  - agent-infra
  - gpu-compute
  - sandboxes
  - inference
  - forward-deployed-engineering
  - ai-native-organization
evidence_level: medium
claim_type: mixed
source_locator:
  - "Transcript 0:00–13:30：Modal 产品定位、Functions 起源、从旧云组件重建 filesystem/snapshot/autoscaler/scheduler、全球容量池"
  - "Transcript 31:30–39:00：非矩形需求、capacity aggregation、sandboxes 成为约三分之一收入、training / building-block 产品战略"
  - "Transcript 40:30–48:00：sandbox ephemerality、snapshot/fork、agent-harness 与 sandbox 解耦、极端并行 CI/test workload"
  - "Transcript 54:00–57:00：Agent-first SDK/API、旧语法进入模型训练数据导致 deprecation 变难、Agent recommendation benchmark"
  - "Transcript 57:00–61:30：FDE 从约 4 人扩至约 24 人、LLM/GPU performance tuning、现场工作产品化"
  - "Transcript 61:30–66:00：manager/IC、人人写代码、code review 与 CI/CD accountability 的组织观点"
  - "Transcript 1:09:00–1:24:00：capacity prepayment、BYOC、三年矩形 GPU 合同与 bursty demand mismatch、独立 inference provider 的结构性理由"
---

# Why AI Compute Comes in Rectangles — Erik Bernhardsson, Modal CEO

> Latent.Space 于 2026-10-22 发布的 Erik Bernhardsson（Modal CEO）长访谈，完整 revised transcript 从 0:00 到 1:24:00。访谈覆盖 Modal 的基础设施演化、GPU 容量采购、serverless Functions、Agent sandboxes、training、FDE、Agent-first API 与工程组织。公司规模、收入结构、可靠性和团队人数等数字主要来自 CEO 自述，因此适合支持产品架构和经营机制判断，不应作为独立市场份额或性能审计。

## 编译摘要

### 1. AI workload 的核心供需错配不是“有没有 GPU”，而是 **capacity shape mismatch**

主持人1:18:31转述Bernhardsson此前关于未来3–6个月起租、三年期固定容量的说法；CEO认同聚合需求的商业价值。这是特定时点的市场观察，不是采购合同统计或普遍规律。实际workload的时间形状取决于客户、任务与调度。推理、Agent、batch 和训练任务会随日内流量、产品增长和突发事件上下波动。

Modal 的答案是把跨云、跨地域容量视为一个全球 pool，试图通过客户需求聚合与资源调度平滑总需求；收益取决于需求相关性、资源可替换性、网络、数据位置和长期合同义务。由此，基础设施提供商创造的价值不只是“拥有 GPU”，而是把上游固定、长期、粗粒度的容量合同重新包装为下游即时、弹性、细粒度的计算供给。

更准确的抽象是：

```text
upstream supply
long-lived rectangular GPU commitments
        ↓ capacity aggregation / scheduling
shared global pool
        ↓ temporal multiplexing
bursty customer workloads
(inference / agent / batch / training)
```

**判断**：AI compute provider 的一项核心经济功能是 **capacity-shape transformation**。它类似云计算早期把服务器资本支出变成按需实例，但 Agent workload 又进一步把需求推向更短寿命、更高 burst、更大并行度。

### 2. Agent sandbox 正从“隔离环境”变成一种可编排 compute primitive

CEO在34:43–36:02描述Functions之后的sandbox增长及vibe-coding、后台Agent、RL客户，并自报访谈时sandbox约占收入三分之一；training、batch亦是当时产品探索方向，不由访谈确认所有功能已发布。

41:34–46:47包含已开展的snapshot工作、当前VM支持，以及对未来更细粒度执行的设想；不应将下列各项都理解为已经部署的生产能力：

- agent / harness 不必与一个长期 sandbox 一一绑定；
- 一个 Agent 可以控制多个 sandbox；
- snapshot、fork、快速恢复和live migration属于受访者讨论的演进方向；其中已开展snapshot工作，具体可用能力需按SDK核验；
- 每条command一个短命sandbox、约100ms启动再运行并快照为设想，非实测启动SLA；
- 将测试setup快照后分发到上千sandbox是说明低并行开销价值的例子，非访谈报告已完成的千并发CI测试。

因此 sandbox 不只是一层安全 containment。对 Agent workload 来说，它同时是 **stateful-but-disposable execution unit**：状态可复制，执行环境可销毁，并行度可以快速扩张。

### 3. Snapshot 的价值是降低 parallelism overhead，而不只是加快启动

传统 CI 即使可以分 shard，每个 shard 仍要重复 dependency install、test setup 和环境构建，导致 Amdahl-style overhead。Modal 的构想是：

```text
prepare environment once
      ↓ snapshot
clone N identical execution states
      ↓
run each test / branch / agent action independently
      ↓
discard or preserve selected states
```

这把 snapshot 从“恢复机器”转成了**并行执行的复制原语**。降低clone/start/stop开销可能扩大经济可行并行范围；实际收益受串行依赖、排队、资源限制、共享存储、快照大小与结果汇聚影响，不证明并行越多越好。

### 4. Agent 成为软件消费者后，API 的兼容性约束发生变化

54:53–57:08区分两类内部测试：让Agent构建并运行Modal应用，以及自由选择服务、推荐/排序供应商等测试。后者测推荐偏好，不自动测实际部署成功或系统优越性；未公开样本与成功率。CEO还观察到Agent经常使用旧语法，并将其归因于历史训练数据和线上示例，导致废弃接口更困难；本轮未核具体训练语料或隔离检索、缓存等其他原因。

**判断**：当 Agent 变成主要 API consumer，`docs + examples + public code` 不再只是文档资产，而成为未来模型行为的间接训练接口。本库提出model-memory compatibility作为API演进风险视角；更新文档不能保证既有模型立即停止产生旧调用，仍需以版本化接口、迁移文档和实际测试治理。

这也解释了为什么 Agent-first developer experience 需要同时管理：

- machine-readable SDK/API；
- examples / skills / docs 的一致性；
- legacy syntax 的兼容期；
- 用真实 Agent 做 tool-selection / task-success benchmark，而不只做人类 DX 测试。

### 5. FDE的产品化目标：将反复出现的现场问题转为可复用产品能力

Modal 称其 FDE 团队从年初约 4 人扩到约 24 人。工作包括与客户一起优化 LLM serving、训练 draft model、调 vLLM / SGLang 参数、处理性能问题，并与 research / platform 团队协作。

但 Bernhardsson 同时明确说，这不能长期变成“每个客户优化一次都要人工陪跑”；FDE 与 research 早期需要深入客户，随后必须把重复模式转成 internal tooling 和 self-serve products。

因此该案例强化了 [[Deployment-Product-Flywheel]] 的判据：

```text
customer-specific pain
   → FDE diagnosis / tuning
   → recurring pattern
   → reusable platform primitive
   → self-serve product
```

应分别评估售前、支持、产品学习与自助化的实际价值，不能仅凭是否形成自助产品判定团队无效。

### 6. AI-native 工程组织的另一个版本：减少协调 gate，增加自动化正确性基础设施

Bernhardsson 描述 Modal 内部 manager / IC prestige 尽量对等，很多前 manager 回到 IC；包括 CEO 在内的技术团队成员持续写代码，一些非技术成员也开始提交代码。他对 code review 的观点较激进：review 在很多场景可能被用来分散 merge accountability，因此与其把所有变更都堆给人工 reviewer，不如把更多投资放到 CI / CD 和自动验证。

这与 [[AI-Native-Engineering-Org]] 中“生成变便宜后 verification 成为瓶颈”的主线一致，但给出了不同组织选择：不是单纯增加 reviewer，而是尝试让 owner 对 merge 负责，并把低层正确性更多交给自动化系统。

**边界**：CEO在1:02:01也明确不确定GenAI是否导致组织结构变化，认为其可能加速IC回归；1:03:32–1:05:18描述review可选及对CI/CD、韧性与测试的要求，不是无审查制度的安全或效率对照。架构变更、安全边界、高风险基础设施与跨团队接口仍需要独立审查；自动 CI 也无法证明 specification 本身正确。

### 7. 独立 inference provider 的结构性理由来自模型 churn + workload pooling

访谈末尾提出：model builder 与 inference provider 长期可能保持分工。模型排名和需求会快速切换，但跨很多模型和客户聚合后的总推理需求相对平滑；独立 provider 可以在模型之间重新分配底层资源，而单一模型实验室容易把容量与自己的模型需求绑定。

这不是已经证明的产业终局，但给 [[Token-Supply-Chain]] 增加了一个 supply-side 解释：网关/路由解决“请求去哪”，而 compute provider 解决“物理容量怎样在模型与时间之间重新分配”。

## 关键事实与自报数据

- Modal 提供 compute + storage，workload 包括 inference、sandboxes、training/fine-tuning、batch 等。
- Bernhardsson 称公司相比约两年前 revenue/users 至少增长约 50×；这是 CEO 粗略自述。
- 2023 年初一个 Stable Diffusion 客户一度贡献约 80–90% revenue，随后客户结构多元化。
- Modal 称近期达到约 four/five nines；没有独立 SLA 数据在本来源中核验。
- Sandboxes 当前约占收入三分之一；属于公司自报业务结构。
- FDE 团队从年初约 4 人扩至约 24 人。
- 公司约 200 employees，约 150 engineers；均为访谈时点自报。

## 前提与局限性

- 自动 Transcript 明确提示 names / wording may contain errors；数字与术语应优先按语义使用，不把疑似转写词当精确专名。
- 访谈主体是 Modal CEO，关于 Modal 性能、可靠性、收入、产品增长和市场结构的判断具有供应商激励。
- “三年 rectangle”描述的是当前 GPU procurement 市场常见结构，不意味着所有云/算力合同都如此。
- Sandbox 约三分之一收入说明需求强，但不能直接证明 Agent sandbox 已成为全行业独立品类。
- Agent benchmark / agent optimization 主要是 Modal 内部实践，没有公开成功率曲线。
- “code review optional”是组织文化选择，不是一般安全建议。
- “独立 inference provider 与 model builder 分离”属于结构性行业判断，未来可能因垂直整合、芯片绑定或资本结构而变化。

## 跨来源综合

- 与 [[Agent-Infra]]：补充 Agent workload 的物理计算层——global capacity pool、ephemeral sandbox、snapshot/fork 和 massively parallel execution。
- 与 [[Agent-Ergonomics]]：Agent-first 工具设计从输出格式扩展到 API lifecycle；训练数据中的旧 syntax 会形成长期 model-memory debt。
- 与 [[Forward-Deployed-Engineer]] / [[Deployment-Product-Flywheel]]：Modal CEO表达了FDE→self-serve的明确目标及内部工具建设，尚未给出已实现的重复问题转化率或净收益。
- 与 [[AI-Native-Engineering-Org]]：生成成本下降可能增加审查负担，具体规模效应需测量；一种组织响应是把更多 correctness 约束编码进 CI/CD，同时保持明确 owner。
- 与 [[Token-Supply-Chain]]：从 token 路由进一步下沉到 compute capacity pooling；模型 churn 越快，资源重分配能力越有价值。

## 原始证据与当前文档回核（2026-11-28）

Latent.Space canonical transcript本轮无法访问；通过[ulisten完整访谈转录](https://ulisten.ai/channels/latent-space/why-ai-compute-comes-in-rectangles-erik-bernhardsson-modal_IiZ9yd2Do8I/transcript)定向核对34:43–36:02、41:34–46:47、54:53–57:08、57:54–1:05:18、1:15:17及1:18:31–1:22:39，不声称重新逐字校对整段音频。原索引、canonical与哈希不变。供给聚合、FDE、推荐测试与组织观点依上述时间定位；其他公司规模、增长、可用性等数字保留为历史CEO自报，未逐项重新核对财务/SLA或原音频。

[Modal Sandbox官方指南](https://modal.com/docs/guide/sandboxes)和[Python SDK](https://modal.com/docs/sdk/py/latest/Sandbox)确认gVisor/VM两类runtime、生命周期/ready probe、5分钟默认及24小时可配置上限，文档中的ready probe失败不自动终止sandbox。文件系统快照与目录快照产生可恢复Image，不等同恢复运行进程或外部系统状态；两者当前SDK默认TTL为30天，支持显式无限保留，与[早期Directory Snapshots文章](https://modal.com/blog/directory-snapshots-resumable-project-state-for-sandboxes)所述filesystem长期保存口径有变化，应查实际版本及参数。Memory snapshot属于另一类状态能力，需按对应版本和runtime支持边界核验，不把普通filesystem snapshot当完整checkpoint。未实际创建sandbox、验证恢复耗时、千并发或权限隔离。

**本库综合**：持久任务状态与短命执行实例可分离；快照须明确版本、状态范围、秘密与授权、TTL和恢复测试；外部副作用与共享数据不能靠恢复快照自动撤销。并行执行还需预算、限流、独立授权及真实终态验收。不因访谈观点更改现有Wiki、ServerFS或自动化系统。

## 编译决策

不新增 `Modal`、`Agent Cloud` 或 `Elastic Agent Compute` Entity。本文的稳定价值已可由 [[Agent-Infra]]、[[Agent-Ergonomics]]、[[Forward-Deployed-Engineer]]、[[AI-Native-Engineering-Org]] 与 [[Token-Supply-Chain]] 承载；单独造新实体会与既有基础设施主线高度重叠。