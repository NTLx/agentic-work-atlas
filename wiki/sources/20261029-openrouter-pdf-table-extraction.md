---
type: source-summary
title: "How to Extract Tables from a PDF with an LLM"
canonical_url: "https://openrouter.ai/blog/tutorials/extract-tables-from-pdf-llm/"
raw_state: index
original_raw_file: "20261029-openrouter-pdf-table-extraction.md"
original_body_sha256: "067a7aea0ed94436261a2de98ff0dfe4bf5cead608d3287c027d4f5cba7e554e"
indexed_at: "2026-11-30T09:33:30Z"
created: 2026-11-30
updated: 2026-11-30
tags:
  - source-summary
  - verification
  - model-selection
evidence_level: medium
claim_type: mixed
source_locator:
  - "Step 1: How do I send a PDF and get rows back?"
  - "Step 2: How do I handle merged cells, parentheses and footnotes?"
  - "Step 3: Which parser route should I use?"
  - "Step 4: Why did my long table come back cut off?"
  - "Which model should you use?"
  - "When is a PDF library enough?"
---

# OpenRouter：PDF 表格抽取的结构化契约与静默失败

> OpenRouter，2026-10-29。[官方教程](https://openrouter.ai/blog/tutorials/extract-tables-from-pdf-llm/)，2026-11-30 读取正文、代码片段与评测图说明；未调用 API、下载测试 PDF 或独立复跑。

**原文保留边界**：官方教程可回查；Registry 哈希对应临时来源登记正文，而非网页全文哈希。

## 编译摘要

### 1. 浓缩

- **抽取质量由输入解析、模型和输出约束共同决定。** 教程将 PDF 作为文件输入，通过 strict JSON Schema 定义行结构、字段类型、必填项和数字/脚注/合并单元格语义；原生 PDF 输入与前置 OCR 是不同解析链路。简单数字化文档可先使用 pdfplumber，复杂表头、跨页和扫描文档再考虑模型与 OCR。
- **合法 JSON 与 HTTP 成功不保证内容完整。** 文本解析器处理扫描件可能输出空行集且 HTTP 200、finish_reason 为 stop；输出 token 上限可能造成截断，Response Healing 可修复 JSON 语法却不能补回遗漏行。教程建议拒绝空行集及截断结果，并按文档行数或小计核验；实际工程需区分合法空表和解析失败。
- **小样本路由对照提供选型线索，而非普遍性能证明。** 五份合成 PDF（含两份扫描件）、六页、644 个单元格，每条路由运行一次。厂商自报原生输入 GPT-6 Luna、Claude Haiku 5.5、Gemini 3.8 Flash 均 644/644；DeepSeek V4.1 Flash + mistral-ocr 为 642/644，两个差异为脚注标记；同模型 + cloudflare-ai 为 434/644，两个扫描件均未抽出有效行。该测试的每千页费用为六页实际用量的外推，非规模实测或当前报价。

### 2. 质疑

- 测试集小且为已知数据生成的合成文件，未覆盖真实文档的长尾版式、低清晰度、多语言、复杂数学符号、重复行、页间表头与领域术语组合；每路由仅一次运行，未估计方差或重试成本。100% 单元格匹配不代表生产零错误。
- strict schema 约束输出形态和类型，不能确保正确字段映射、单位、符号、行数或来源真实性。空集与截断检查只覆盖部分失败模式，非完整性证明；非空、stop、可解析仍可能遗漏或凭空生成行。
- Python 示例拒绝 length，但 TypeScript 示例要求 stop；不能默认所有其他完成状态均成功。业务上应定义允许的终止状态及失败处理，不因 SDK 返回成功而跳过验收。
- 费用、延迟与 OCR 路由依赖供应商、模型版本、数据密度、价格和部署环境；应在目标分布建立 golden set 并比较端到端成本，包括失败重试、人工复核和隐私约束。教程中的原始费用不作为长期价格表。
- 数据敏感性是另一个约束：生信、医学、财务等 PDF 上传到第三方之前需核查权限、保留和处理链；解析准确率不代表安全或合规。

### 3. 对标

- **输出完整性（综合）**：把传输成功、解析状态、结构合规、来源覆盖、业务语义、最终落盘拆为分层门禁。可按页/表保留来源标识、检查预计行数、重复、字段单位与总计，失败或不确定时进入隔离及复核；没有独立参考时明确残余风险，避免把 JSON repair 当业务恢复。关联 [[Verifiable-Agent-Engineering]]、[[Evaluation-Integrity]]。
- **模型选择（综合）**：先判定源文件是否具备可靠文本层、任务是否需要复杂结构理解；简单数字化表格优先确定性工具，必要时使用原生多模态输入或 OCR。根据目标数据集、实际质量、失败类型、时间和全成本选路由，而非单纯比较模型排行榜。关联 [[Enterprise-AI-Model-Sourcing]]。
- **企业落地（综合）**：同一原则可迁移到报告抽取、发票、实验数据与跨系统导入：只有可追溯的记录覆盖、字段意义正确及下游验收通过才算完成，不能以 API 成功率或生成条数代替数据质量。

### 关联概念

- [[Verifiable-Agent-Engineering]]
- [[Evaluation-Integrity]]
- [[Enterprise-AI-Model-Sourcing]]
- [[Agent-Verification]]

编译方式：三步编译法；Skill: none；direct execution。medium 表示厂商一手教程与有明确小样本分母的内部测试，不构成独立复现。
