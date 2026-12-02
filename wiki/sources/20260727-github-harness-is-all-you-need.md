---
type: source-summary
title: "The harness is all you need (mostly)"
created: 2026-07-28
updated: 2026-11-29
tags:
  - source-summary
  - agentic-engineering
  - coding-agents
  - agent-harness
evidence_level: low
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://github.blog/ai-and-ml/github-copilot/the-harness-is-all-you-need-mostly/"
---

# The harness is all you need (mostly)

## 编译摘要

Burke Holland（GitHub）2026-07-27发布、07-28更新的个人工作流示例，以Copilot app开发日期选择器，建议先掌握现有Harness再增加工具。正文新增免责声明明确复杂团队流程仍可能需要skills、MCP、instructions及custom agents。不是Harness优先于模型的受控实验，也不是所有项目的最优流程。

### 1. 八步工作法

选择工具→设定权限与隔离→低成本原型→人工参与计划→Autopilot实现→人工迭代→Rubber Duck审查→验收及提交。20个日期选择器mock与5个API方案是作者示例提示，不是最优样本数。原型发现年/月/日导航需求；实现仍出现对比度、动画、Today跳转等缺陷，作者使用自有Postrboard CSS及skill调整。不能把原型或计划完成视为验收。中档模型、保持模型及推理档位以利用缓存为作者建议，缓存命中与价格仍依具体提供方、输入前缀及生命周期；跨模型审查另有成本。

### 2. 与当前官方文档区分

- [Autopilot文档](https://docs.github.com/en/copilot/how-tos/copilot-cli/use-copilot-cli/use-autopilot-mode) L74–142：Autopilot负责跨模型交互的持续执行；allow-all/yolo负责广泛审批权限，no-ask-user负责抑制澄清，三者不等价。现有权限模式包括assisted/manual/all（受策略约束）；Autopilot下需要批准但未获授权的请求可能被拒绝。部分Allow All选项还会关闭本地sandbox，不能将广泛权限与隔离等同。继续次数可设上限，AI credits限制是soft limit。中断、退出持续模式、审查diff及运行测试分别操作。模式默认可跨任务保留。不是已验证每项计划均完成的保证。
- [Rubber Duck文档](https://docs.github.com/en/copilot/concepts/agent-capabilities/choosing-and-delegating-agent-work/getting-a-second-opinion) L41–65：存在合适模型时选择不同模型提供只读、按严重性分类的批评；主Agent决定是否修改。不同模型不等于训练数据、目标、证据及错误独立，双方同意也不是停止的充分条件。结合[[Agent-Verification]]，采用独立规格、实际测试、权限检查和有限迭代预算；不以模型自评代替验收。

### 3. 对标与局限

原文承认示例人为构造，无生产率对照、完整成本、安全或跨模型新增缺陷统计。审批疲劳提示应按风险和任务设授权范围，而非默认开放全部权限；sandbox须验证网络、挂载、凭证、数据外传及外部副作用。共享Harness不保证不同客户端功能、策略及版本完全一致。主题变化时另开会话是经验建议，保留必要上下文、已验收状态及失败记录。与[[Ralph-Loops]]、[[Orchestrators-Tax]]互补，避免无界循环与无关上下文，而非永久禁止工具或轮询。供应商有产品推广背景。

## 回核

2026-11-29完整回读本地Raw两段（L1–末尾），核[官网正文](https://github.blog/ai-and-ml/github-copilot/the-harness-is-all-you-need-mostly/) L429–605各步骤关键段及当前上述两份官方文档。日期、历史案例与现行产品描述分开；未运行Copilot、核示例代码/图像、权限配置、缓存账单或复现实验。low/mixed，原Raw不改，补充文档待正式晋升。

### 关联概念

- [[Harness-Engineering]]、[[Agent-Harness]]、[[Agent-Verification]]
- [[Auto-Mode]]、[[Ralph-Loops]]、[[Orchestrators-Tax]]
