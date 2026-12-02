---
type: source-summary
title: "How to Evaluate LLM Provider Performance Across Latency, Throughput, and Uptime"
created: 2026-07-29
updated: 2026-11-29
tags:
  - source-summary
  - token-economics
  - evaluation
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://openrouter.ai/blog/insights/evaluate-llm-provider-performance/"
---

# How to Evaluate LLM Provider Performance Across Latency, Throughput, and Uptime

## 编译摘要

### 1. 浓缩

- [OpenRouter 2026-07-28](https://openrouter.ai/blog/insights/evaluate-llm-provider-performance/)，本地Raw全文及2026-11-29官网关键章节回核。按工作负载分别评价TTFT、输出速度、可用性、量化/服务配置与质量。相同model slug不证明后端等价。
- 版本差异：旧Raw的throughput为生成开始后的tokens/sec；现官网定义为输出token数除以向provider发请求至末token的总时间（含TTFT）。短响应尤其受TTFT影响。独立纯生成速度、端到端时间与此指标不能混用。2026-06-24双端点尾延迟案例未给数值；5分钟滚动分位数为产品口径，低流量尾部估计不稳。
- 延迟p90表示约90%观测不高于该值；通常升序定义的吞吐p90是高端速度分位，不能据此声称90%请求达到此速度。原文阈值是偏好，不合偏好端点仍可能回退；不可作为硬SLO或权限限制。按实际接口文档及测量方向核对。
- 量化标签不包含完整算法、校准数据、权重/激活/KV精度、硬件及运行参数；旧通用精度风险梯度仅厂商启发，撤回作为已验证排序。真实任务质量需独立评估。
- 原文建议基准短名单后按实际prompts测试、再定路由。区分provider fallback与model fallback、偏好与允许集合；不得以价格/性能偏好绕过数据驻留、工具权限或质量必要条件。参数版本及语义需实测。

### 2. 后续版本与实证

- [OpenRouter 2026-10-28路由更新](https://openrouter.ai/blog/announcements/how-we-rebuilt-provider-routing/)：默认从价格主导变为有效价格、等待、失败/限流与质量代理的组合。显式sort/order绕开默认；会话保留provider以复用缓存、不可用时可回退。七月文章仍留旧默认算法描述，不能当现行状态。
- 厂商一周switchback实验，配对3小时块切换、丢弃1小时burn-in；超过2400万请求、1030亿输入token，选定开放模型。报告TTFT p50 1007→837ms（−16.9%）、p95 4601→3733ms（−18.9%）、throughput p50 62.4→72.6（+16.3%）、每千请求费用+6.0%、每百万token费用+7.3%、至少一次429的请求7.1%→3.8%、需重试10.4%→6.9%。厂商报告95%区间，未独立复算；不是任务正确性或总成本全面改善。格式合规是质量代理之一，未给真实业务验收。
- 该新增官方入口仅作校准历史来源，未正式晋升Raw。实验未复现，未核全部模型/流量组成及实际用户账单。

### 3. 质疑与对标

- 中介层是厂商产品方向；路由可改善部分可用性，也增加路径、故障相关性、缓存失效、重试、权限及费用风险。规模小或合同固定时直连可能更合适。
- [[Token-Supply-Chain]]、[[Layered-AI-Sourcing]]：按质量底线、真实有效成本、性能、端点约束及退出要求决定路由，不将单项排名当整体结果。
- [[Mechanical-Sympathy-for-LLMs]]：在归因模型前核实serving、请求与测量口径。
- 未调用API实测路由、百分位参数及故障回退，未确认生产系统配置。

### 关联概念

- [[Token-Supply-Chain]]
- [[Mechanical-Sympathy-for-LLMs]]
- [[Layered-AI-Sourcing]]
