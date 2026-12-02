---
type: source-summary
title: "Introducing computer use in Gemini 3.5 Flash"
created: 2026-07-05
updated: 2026-11-29
tags:
  - source-summary
  - AI-Agent
  - enterprise-ai
  - automation
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://deepmind.google/blog/introducing-computer-use-in-gemini-3-5-flash"
---

# Introducing computer use in Gemini 3.5 Flash

> Mateo Quiros，2026-06-24，[Google原始发布](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-computer-use-gemini-3-5-flash/)。原DeepMind URL重定向带跟踪参数失败，直接访问无参数canonical成功。第149轮全文回读本地Raw摘编及官网L214–261；medium/mixed。

## 编译摘要

Google将此前独立的Gemini 2.5 Computer Use能力纳入3.5 Flash模型，面向浏览器、移动及桌面环境，通过Gemini API和Enterprise Agent Platform供开发者构建UI自动化。模型根据屏幕观察提出动作，应用仍需实现执行环境并反馈结果；内置工具不意味着不需要UI适配、权限边界或运行时。软件测试与专业应用工作是目标场景，客户引述和展示非大规模可靠性研究。原发布benchmark主要为插图，本轮未提取数值或复现实验。

6月安全设计包含针对性对抗训练、可选的敏感动作确认和间接注入检测，并建议沙箱、人工复核及访问控制。检测不是对全部注入或错误动作的保证，且不等于业务授权。

## 当前开发文档补证（2026-11-29）

[Computer use](https://aistudio.google.com/docs/computer-use) L6–18、1498–1519、1638–1645、2121–2149：当前文档涵盖Gemini 4及3.x，旧摘要仅3.5 Flash可用已过时。截图输入、模型生成动作及客户端实际执行是不同阶段。内置分类包括财务、敏感数据修改、通信、账号、数据修改、用户同意及法律协议；即使配置了安全偏好，客户端仍须处理返回的确认要求。截图注入检测为opt-in、默认false，阻断被识别的内容不等于没有漏报。独立授权策略与隔离边界、动作目标、可信回执及人工接管需由应用实现；审计日志也需要按敏感性管理。没有运行UI agent或验证各模型/地区资格，当前接口合同不反向投射至6月发布。

## 质疑与对标

[[ACI-Agent-Computer-Interface]]、[[Constraint-Infrastructure]]、[[Agent-Ergonomics]]、[[Agent-Containment]]、[[Prompt-Injection-Risk]]：UI行动的灵活性不能替代接口级权限、确定性检查及真实业务终态。能直接通过稳定API完成的任务可先比较API与GUI的正确性、恢复及成本；不把模型原生工具称为自动消除适配层或证明全行业标准收敛。high/extracted→medium/mixed，原Raw不动，文档待正式晋升；未实测性能、安全或客户采用规模。
