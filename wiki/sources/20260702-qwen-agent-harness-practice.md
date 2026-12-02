---
type: source-summary
title: "千问 C 端 Agent Harness 思考与实践"
created: 2026-07-03
updated: 2026-11-29
tags:
  - source-summary
  - agent-harness
evidence_level: medium
claim_type: mixed
raw_state: full
raw_storage: r2
canonical_url: "https://mp.weixin.qq.com/s/l70iUM0bIpG9EdV9Px7QPQ"
---

# 千问 C 端 Agent Harness 思考与实践

> 本地Raw为朱达2026-06-07 CCF YOCSEF杭州论坛演讲整理，2026-07-03剪藏；[公众号](https://mp.weixin.qq.com/s/l70iUM0bIpG9EdV9Px7QPQ)本轮无法打开。CCF 2026-06-12[官方活动报道](https://www.ccf.org.cn/YOCSEF/xwdt/lt/2026-06-12/902890.shtml)检索摘要支持报告题目与多快好省；正文请求405，未取得独立完整讲稿或音频。medium/mixed。

## 编译摘要

- “多快好省”是演讲者的产品框架：覆盖任务类型、匹配质量与耗时、定义评价标准、降低推理成本。通用规划与垂直能力组合、并行执行、选择模型、缓存和链路固化是候选工程手段。
- 本地整理报告称2026年1月上线任务助理、执行时间约为初始1/3、Token约为未指名海外产品1/10；没有任务集、时间窗口、同质量基准、模型及缓存口径，非可复算比较，也非净成本减至1/10。旧Summary的3亿MAU及半年打磨未见本地Raw明确指标，撤回。钱币覆盖例子说明完整性要求，不把数量估计当作已核历史事实。
- 链路固化：重复路径在探索后可以复用或改写为确定性代码。适用于稳定接口、明确不变量和可验收结果；分布变化、异常处理及回退仍需测试。原文未给自动晋升规则或对照，不能声称已实现自动编译全部经验。
- 主动服务提出User Memory、Environment、Task System、Assistant四组件，事件触发减少持续高成本推理。隐私利用、打扰时机、通知与行动权限是不同合同；“情商可能需基模解决”为演讲者假设，不排斥规则、交互设计、用户设置或后训练。
- O/E/T/C/L/V/G七维框架及AIWare Engineering为本地演讲整理所述分类和组织愿景；未核Karpathy原始归因。软件危机、人类进化类比非历史/生物学证据。模型升级可能降低部分脚手架需求，但权限、终态验收与责任仍需检验；不证明harness收益永远大于模型优化。

## 质疑与对标

[[Agent-Harness]]、[[Harness-Engineering]]、[[Context-Engineering]]：按任务级质量、延迟、全成本和失败恢复评价模型/工程组合；主动服务按用户同意、事件证据、触达与退出控制验收。保留链路固化作为可测试方法，不机械新增AIWare等实体。

## 回核边界（2026-11-29）

全文回读本地Raw（包含演讲整理全文），核CCF官方索引摘要而非全文；未重新获取公众号、核原始演讲、测量数据或当前产品状态。定量指标仅作历史自述，重要无法溯源的MAU删除。high/extracted→medium/mixed。
