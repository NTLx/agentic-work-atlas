---
type: source-summary
title: "MCP vs A2A vs ACP: How AI Agents Actually Talk to Each Other"
created: 2026-07-27
updated: 2026-11-29
tags:
  - source-summary
  - infrastructure
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://blog.bytebytego.com/p/mcp-vs-a2a-vs-acp-how-ai-agents-actually"
---

# MCP vs A2A vs ACP: How AI Agents Actually Talk to Each Other

> [ByteByteGo 2026-07-18 Newsletter](https://blog.bytebytego.com/p/mcp-vs-a2a-vs-acp-how-ai-agents-actually)中的协议小节，非完整规范或性能研究；medium/mixed。

## 编译摘要

- MCP：Host内client与server交互以获取工具、数据等能力；模型产生意图、Host决定是否执行并处理结果。原文简化为工具调用，不能覆盖全部resources、prompts和扩展。
- A2A：Agent Card描述发现信息与能力，消息及任务接口支持跨Agent交互；任务可能进入input-required等待输入。发现不是认证，等待不是授权，结构化结果不是业务成功证明；以协商版本和真实终态验收。
- IBM Agent Communication Protocol (ACP)：历史REST-first通信协议，支持同步或流式交互。[2025-08-29 LF AI & Data公告](https://lfaidata.foundation/communityblog/2025/08/29/acp-joins-forces-with-a2a-under-the-linux-foundations-lf-ai-data/)确认逐步并入A2A，迁移涉及BeeAI适配器。合并不是所有原有接口原样兼容，更不能证明REST必然低延迟。
- 此ACP不同于OpenAI/Stripe的Agentic Commerce Protocol及编辑器/Agent的Agent Client Protocol，详见[[2026-ai-agent-protocol-ecosystem-map-mcp-a2a-acp-ucp]]（已勘误）。

## 版本及设计边界

原文发表于2026-07-18，早于[2026-07-28 MCP规范发布](https://blog.modelcontextprotocol.io/posts/2026-07-28/)。后者引入无状态核心、MRTR与扩展机制；不要用旧会话/流模式概括所有MCP。当前[A2A规范](https://a2a-protocol.org/latest/specification/)含消息、任务查询/取消/订阅及push配置等操作，不能假定每个实现都支持全部可选能力。HTTP/RPC、发现、编排的类比用于理解，不意味着A2A等于service mesh或MCP等于gRPC。

## 质疑与对标

协议组合是作者建议，非排他层次或生产对照；不以一次项目合并证明标准战争结束。对于跨Agent委派，需独立核身份、权限、数据披露、幂等、取消/重试和实际业务完成。[[Model-Context-Protocol-MCP]]、[[Agent-Orchestration]]、[[Three-State-Protocol]]、[[Agent-Containment]]：input-required可与等待外部输入的流程比较，不等同人类审批或物理隔离。

第140轮全文回读本地Raw摘编及原Newsletter L40–52；其他栏目及评论非本条主题证据。核LF合并公告L41–54、MCP发布及A2A规范操作目录；未审完整协议、迁移实现、实际网络延迟或兼容性测试。HTTP类比保留为历史评论，非证据。
