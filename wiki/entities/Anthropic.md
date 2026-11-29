---
type: entity
title: Anthropic
aliases:
  - Anthropic
  - Anthropic Inc
definition: "2021年成立的Claude模型与产品开发公司；本库关联其AI研发自动化、Agent工程、治理研究及产品发布，区分历史自报、政策倡议与独立证据。"
created: 2026-06-06
updated: 2026-11-29
evidence_level: medium
claim_type: mixed
tags:
  - organization
  - AI-frontier-lab
  - agentic-engineering
  - AI-policy
related_entities:
  - "[[Claude-Code-CLI]]"
  - "[[Coding-Agents]]"
  - "[[Anthropic-Institute]]"
  - "[[Recursive-Self-Improvement]]"
  - "[[Task-Horizon]]"
  - "[[Agentic-Engineering]]"
  - "[[Frontier-Developer-Obligations]]"
  - "[[Societal-Resilience]]"
  - "[[AI-Policy-Framework]]"
  - "[[Claude-Text-Watermark]]"
  - "[[N-Hour]]"
source_raw:
  - "[[20260604-anthropic-recursive-self-improvement]]"
  - "[[20260610-ai-exponential-policy]]"
  - "[[20260610-anthropic-ai-exploits-security-patches]]"
  - "[[20260613-anthropic-public-record]]"
  - "[[20260715-why-i-left-google-deepmind]]"
  - "[[20260730-lenny-anthropic-first-technical-pm-dianne-penn]]"
  - "[[20260816-anthropic-claude-text-watermark]]"
validated_source: "https://www.anthropic.com/about"
validated_at: "2026-06-06"
---

# Anthropic

> [!definition] 定义
> 2021年成立的Claude系列模型与产品开发公司。本页用于导航公开研究、产品与政策材料，不从单项指标或公司声明推断整体能力、治理效果或隐藏动机。

## 关键数据点

### 研发自动化：不同测量合同

[[20260604-anthropic-recursive-self-improvement]]（2026-06-04，[原文](https://www.anthropic.com/institute/recursive-self-improvement)及脚注先前已核）：

| 历史指标 | 实际口径与限制 |
|---|---|
| >80% | 2026-05归因Claude的合并行数，归因管线有缺口；非全部研发工作占比 |
| 约8× | 典型工程师每日合并行数相对2024年；作者认为可能高估真实生产率 |
| 76% | 最开放式Claude Code会话的模型judge成功率；非独立生产验收 |
| 52× | 特定优化任务Mythos Preview相对原始代码加速；人类也有约4×优化，非AI比人快52倍 |
| 51%/64% | Opus 4.5/Mythos Preview在129个选定研究决策节点被判更佳的比例；另一127节点子集约20%，非一般研究胜率 |
| 约4× | 2026-03员工调查中位自估既有项目产出，非独立实测 |

代码可维护性相当为部分员工评价，任务视野为不同模型的人类参考时长而非真实执行耗时。文章讨论停滞、复合效率与完整RSI三种情景，明确完整RSI尚未成立且非必然；可验证暂停为政策倡议。参见[[Recursive-Self-Improvement]]、[[Task-Horizon]]。不从叙事结构推断机构动机。

## 产品与工程

- [[20260730-lenny-anthropic-first-technical-pm-dianne-penn]]：2026-07访谈（索引、此前关键段已核）讨论产品团队分工、Labs孵化及evals；历史人员数量口径不同，不能直接比较5名工程师与30–40 PMs。PRD与eval互补，团队经验和模型产品互放大为受访者观点，不是经独立验证的因果链。未重核全部访谈。
- [[Claude-Code-CLI]]、[[Claude-Cowork]] 为产品实例；能力及访问随版本与部署变化。
- [[20260610-anthropic-ai-exploits-security-patches]]：先前回核受控研究，强调补丁后风险与防御更新；不外推全部漏洞或普适修复时限。[[N-Hour]]。
- [[20260816-anthropic-claude-text-watermark]]：官方描述文本统计水印与文件来源凭证；发布声明非全部现行覆盖，检测信号非事实真实性、用户身份或法律责任证明。

## 政策与公众证据

- [[20260610-ai-exponential-policy]]：2026-06-10 Advanced AI Framework及Dario个人长文为政策提案、非现行法律。建议门槛为模型训练>10²⁵ FLOP且（企业年AI收入>5亿美元或年AI研发支出>10亿美元），并讨论独立评估、透明度、执法和社会韧性。见[[Frontier-Developer-Obligations]]、[[Societal-Resilience]]。
- [[20260613-anthropic-public-record]]：2025-11-01至12-11 YouGov线上样本51,993名美国16岁以上受访者、人口加权，2026-06发布；64%担心就业流失、56%认知依赖、52%错误信息，15%信任AI公司作开发及使用决策，71%支持政府参与。问题口径与态度非实际风险或政策有效性，不代表当前全球公众。

## 军方合同争议：时间与证据层次

- [[20260715-why-i-left-google-deepmind]]：Alex Turner的个人离职叙事，包含本人行动、媒体转述、无法独立核对的私人沟通及伦理判断。作者2026-10-31更新正文并补记Jeff Dean 8月离职；不能把7月状态写成当前状态，也不能据此证明其他公司的全部合同条款或个人动机。
- Anthropic的[2026-02-27声明](https://www.anthropic.com/news/statement-comments-secretary-war)及[SEC公开提交的公司披露](https://www.sec.gov/Archives/edgar/data/2130357/000213035726000014/filename1.htm)记录公司公开反对大规模国内监控及完全自主武器，政府指令、3月4日两项供应链风险通知及诉讼。DPA为曾被提议的手段，不等于已实际强制供货；未确认旧页2亿美元合同实际取消损失。
- 上述公司披露分别记载加州北区法院2026-08-27大体支持公司主张、D.C.巡回法院2026-09-25以2:1驳回Section 4713风险认定复核请求。不同法定依据与程序，不能概括为公司完全胜诉或败诉。未核所有后续案卷与最终合同状态；不作法律意见。
- 承诺、具有约束力的条款、执行/监督记录、实际后果和可观察成本是不同证据。付出成本可能提供可信信号，却不是承诺可信度的充分量表，也不证明未公开付出成本即无承诺。

## 前提与局限性

第138轮复读七项历史关联Source，补核Public Record完整本地Raw及官方方法、Turner当前原文关键段和SEC披露。未独立核全部公司历史、内部日志、原始调查微数据、保密合同或完整司法卷宗；Turner source尚需余下段落与外引审查，单独保留待核销。实体仅以有证据的限定性描述闭合，不声称关联来源均已全量验证；新增披露待正式晋升。

## 关联概念

- [[Anthropic-Institute]]、[[Recursive-Self-Improvement]]、[[Task-Horizon]]
- [[Agentic-Engineering]]、[[Evals-as-PRD]]、[[Verifiability]]
- [[AI-Policy-Framework]]、[[Frontier-Developer-Obligations]]、[[Societal-Resilience]]
- [[Claude-Text-Watermark]]、[[N-Hour]]
