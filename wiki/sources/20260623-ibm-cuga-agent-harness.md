---
type: source-summary
title: "Build real agentic apps using CUGA: IBM's lightweight agent harness"
created: 2026-07-05
updated: 2026-11-29
tags:
  - source-summary
  - agent-harness
  - agentic-engineering
  - enterprise-ai
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://huggingface.co/blog/ibm-research/cuga-apps"
---

# Build real agentic apps using CUGA: IBM's lightweight agent harness

> IBM Research团队，[Hugging Face社区文章](https://huggingface.co/blog/ibm-research/cuga-apps)，2026-06-23。厂商开发经验和示例，medium/mixed。

## 编译摘要

- CUGA（Configurable Generalist Agent）封装规划、CodeAct执行、状态跟踪、反思与重新规划；通过模型提供方、Fast/Balanced/Accurate模式和local/Docker/Podman/E2B执行环境配置权衡。约24个单文件FastAPI示例说明API使用方式，不等于全部示例生产就绪；原文区分showcase与additional apps。
- 策略运行时的六类，按官网L161–168：Intent Guard、Tool Approval、Tool Guide、Playbook、Output Formatter、CustomPolicy。旧Raw/摘要将Playbook误写成Rate Limiter，本轮纠正；不据此断言其他版本没有限流能力。意图检查在选工具前，工具审批在生成代码后检查工具使用，输出格式约束在最终消息时。sqlite-vec语义匹配、状态/工具触发及.cuga文件为所述机制，不是安全保证。
- CugaSupervisor可委派独立上下文的专长Agent，也可接入A2A外部Agent。Ouroboros展示一个supervisor加七个specialists及三类policy；上下文隔离不等于凭据、网络、外部状态或故障全面隔离。Agent Skills按需加载；ALTK-Evolve从运行中更新skill为设计主张，更新质量仍需独立测试及回退。
- Sovereign Core的Boundary Isolation案例声称模型、数据及控制/执行均在租户边界内，临时容器、默认gpt-oss-120b离线、私网工具审批和租户内OpenTelemetry/Grafana Tempo。该合同依具体部署、网络和配置成立，不是任意CUGA默认配置，也非已经通过独立安全审计。

## 质疑与对标

AppWorld/WebArena领先为作者自述，未查排行榜的具体版本、任务、模型、预算或消融，不把收益归因harness本身。模型无关接口不保证任意模型行为/工具能力相同。语义触发可能漏检或误判，工具执行仍需确定性权限和隔离；版本化策略、审批及trace存在不证明安全或合规。[[Constraint-Infrastructure]]、[[Agent-Harness]]、[[Context-Engineering]]、[[Skill-Chains]]、[[Agent-Orchestration]]：治理与执行结合的候选设计；[[HaaS-Harness-as-a-Service]]：开源runtime可自部署，非天然托管服务。

## 回核边界（2026-11-29）

完整回读本地Raw摘编及官网L85–95、147–188。未安装、阅读完整代码、审许可证、复现benchmarks或实测Sovereign Core。原始Raw保留，按发布文修正六类策略和部署口径。
