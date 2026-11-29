---
type: source-summary
title: "Agents that can pay: building Restock with Stripe's Link and Managed Deep Agents"
canonical_url: "https://www.langchain.com/blog/agents-that-can-pay-with-stripe-link"
raw_state: index
original_raw_file: "20261008-langchain-stripe-link-agent-payments.md"
original_body_sha256: "6d032cdd19112242f20f14282fd2840b4991e5a03e93a1b12a3b849282ded0dc"
indexed_at: "2026-11-06T00:57:55.293Z"
created: 2026-11-06
updated: 2026-11-29
tags:
  - source-summary
  - agent-security
evidence_level: medium
claim_type: mixed
source_locator:
  - "Original article section: Key Takeaways"
  - "Original article section: Choosing how to pay"
  - "Original article section: How the pieces fit"
  - "Original article section: Search and cart"
  - "Original article section: Setting the upfront amount"
  - "Original article section: Keeping credentials out of the model"
  - "Original article section: Reviewing the purchase in Slack"
  - "Original article section: Paying with Link over MPP"
  - "Original article section: Confirming the order"
  - "Original article section: Get started"
---

# Agents that can pay: building Restock with Stripe's Link and Managed Deep Agents

> 证据来源：https://www.langchain.com/blog/agents-that-can-pay-with-stripe-link（2026-10-08，Srimanth Tangedipalli、Sydney Runkle、Nathan Drezner）。2026-11-06 读取官方网站公开正文并逐节核对。原文以 canonical URL 为权威；本 Wiki 保存自撰释义、章节定位和推理边界，不存储网页逐字全文；original_body_sha256 仅记录临时来源索引记录的哈希，**不是**网页全文校验值。**本文数据若未注明独立验证，均为该来源的报道/作者陈述。**

## 编译摘要

### 1. 浓缩

- **核心结论 1：Agent 可以搜索与准备交易，但财务授权不能由模型文本代替。**
  - **原文证据**：Restock 是运行于 Slack/Managed Deep Agents 的样例：Zinc 检索商品、准备购物车；Stripe Link 持有用户支付凭证；MPP 使用 HTTP 402 返回支付要求；先 Slack 确认购物车和金额，再由 Link 再次明确批准。

- **核心结论 2：预算、授权、凭证与订单状态是四类不同的控制对象。**
  - **原文证据**：样例上限 25 美元，用户批准 23 美元预付；工具验证商品、费用、审批时效；Link session 属用户 Connection，商家 API key/地址属 Agent Connection，支付 token 临时使用并不向模型暴露。商家订单已下单以Zinc返回order_placed确认，而非模型自述；不等于发货、签收或退款到账。

- **核心结论 3：HTTP 原生支付协议降低浏览器支付脆弱性，但覆盖性有限。**
  - **原文证据**：作者对照浏览器代填信用卡的易碎流程与 MPP-enabled API 的明确支付契约，提供 rehearsal、link-test、live 三阶段测试；样例实际完成一次托管部署的交易并收到退款。

### 2. 质疑与证据边界

- 示例价格被明确标注为演示数字，不得当作一般产品费用或标准计费。
- 样例仅支持美国、美元、单办公室部署，不是生产支付系统的独立安全认证。
- MPP 需要商家或聚合平台支持，human approvals、幂等、退款争议处理仍需要专门实现。

### 3. 对标与应用约束

- **跨域迁移（综合判断，非原文证实）**：与 [[Agent-Security]] 的确定性执行/授权/撤销链相连：把购物车签名、预算上限、审批身份、token 隔离与商家回执作为模型外不变量。
- **使用前提**：任何架构类比只能用于提出评测与工程变更候选；生产推广需真实权限、失败恢复、成本与回归实测。

## 回核补证（2026-11-29）

重取[原文](https://www.langchain.com/blog/agents-that-can-pay-with-stripe-link) L34–85、88–116及[示例仓库入口](https://github.com/langchain-samples/restock-agent)，未审完整源码。购物预算、实际批准预付款、商家费用、零售订单价和最终退款为不同量。示例25美元预算、23美元预付款、1美元基础费后零售额度22美元，订单21.18美元、含费实付22.18美元、差额0.82美元退回；仅为演示价格。真实托管测试另有一次order_placed及预期退款的作者报告，不将演示金额当该真实交易记录。检索使用预充值商家搜索账户，不经Link支付，购物预算不等于全任务总成本。

Slack review确认购物车/办公地点/费用/预付额，Link另外批准金额；共享payment token本身不绑定完整购物车，示例工具另核订单内容与审批新鲜度。凭证存私有sandbox文件、使用后删除、模型仅收摘要是设计陈述，未证明并发/日志/恢复路径不泄漏。连接钱包不等于支付批准，HTTP 402不是完成订单或资金结算。独立验收订单状态、支付、退款与履约，未知结果先对账，避免重复收费/下单；修改购物内容或金额需按实际授权合同重新批准。幂等、重复回执、取消/退款异常及跨存储崩溃窗口未获完整证据。

三模式rehearsal（虚构商品/模拟审批）、link-test（真实检索和Link批准，不下单）、live（真实资金及订单）不能混作同等验证。单办公室、美国配送/USD、请求者自己的钱包；非通用多租户付款产品。未调用支付API或进行真实交易、独立检查凭据、评测代码或退款记录；medium/mixed、保留历史index/hash。

## 重要判断（Claim / Evidence / Boundary）

- **判断**：Agent 可以搜索与准备交易，但财务授权不能由模型文本代替。
  - **证据**：一手来源 [Agents that can pay: building Restock with Stripe's Link and Managed Deep Agents](https://www.langchain.com/blog/agents-that-can-pay-with-stripe-link)，定位至「Key Takeaways / Choosing how to pay / How the pieces fit / Search and cart」及上方事实摘要。
  - **边界**：示例价格被明确标注为演示数字，不得当作一般产品费用或标准计费。

### 关联概念

- [[Agent-Security]]
- [[Agent-Verification]]
- [[Human-Governor-Agent-Operator]]
