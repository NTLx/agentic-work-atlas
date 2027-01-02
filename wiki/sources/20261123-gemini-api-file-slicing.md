---
type: source-summary
title: "Introducing file slicing controls in the Gemini API"
canonical_url: "https://blog.google/innovation-and-ai/technology/developers-tools/file-slicing-controls/"
created: 2026-12-05
updated: 2027-01-02
tags:
  - source-summary
  - context-engineering
  - token-efficiency
  - multimodal
  - gemini-api
evidence_level: medium
claim_type: mixed
source_locator:
  - "Google Blog 官方发布文（2026-11-23）：Rohan Doshi & Ben Caine"
  - "Inspect only what you need：Files API URI 跨轮复用与 function_result 切片"
  - "Make your harness multimodal without local bloat：服务端切片替代本地 LibreOffice/PDF/ffmpeg"
  - "How it works：PDF/Office/OpenDocument、Spreadsheets、Video、Audio 切片参数与默认行为"
  - "Early adoption across agent frameworks：Gateway/SDK 伙伴引述（文本 skimming 14x fewer tokens 等）"
---

# Introducing file slicing controls in the Gemini API

> **原始来源**：[Introducing file slicing controls in the Gemini API](https://blog.google/innovation-and-ai/technology/developers-tools/file-slicing-controls/)（Google Blog，2026-11-23，作者 Rohan Doshi、Ben Caine，Google DeepMind）。
> **证据层级**：Google 官方产品发布公告（一手接口说明 + 合作方早期试用引述）。可核验 Gemini API 当期支持的文件格式与切片参数设计，**不是独立第三方评测或跨平台通用基准**；合作方 token 降幅引述未附完整样本与复现细节。

## 核心内容与机制

### 1. 一次上传、跨轮复用 URI 与先粗筛后放大
- **Files API URI 复用**：通过 Files API 上传一次文件后，可在多轮对话及工具调用的 `function_result` 中直接复用同一 URI，按需仅对模型实际检查的切片计费，而不必预先把整份文件展平为纯文本或整包送入上下文。
- **Coarse-to-fine（先粗筛再局部读取）**：首轮先以提取文本（`page_text`）、低分辨率预览或转录（`transcript`）低成本定位目标区域，第二轮再针对少量关键图表、密集排版或视频帧以高分辨率读取。
- **减轻客户端 Harness 负担**：此前若模型 API 只接收整文件，Agent 往往需在客户端沙箱运行 LibreOffice、PDF 渲染器或 ffmpeg 切帧，导致内存膨胀与本地磁盘残留；服务端切片把切片、渲染与 tokenization 留在 API 侧。

### 2. 支持的媒体类别与参数（Gemini 4 模型）
原文说明该能力适用于所有 Gemini 4 模型，仍受既有文件大小与页数上限约束：
- **文档与幻灯片（PDF、Microsoft Office、OpenDocument）**：支持页码范围（`start_page`、`end_page`）、分辨率（`low`、`medium`、`high`）与内容层（`page_text` 或 `page_image`）。
- **电子表格（`.xlsx`、`.xls`、`.ods`）**：支持工作表标签（`sheet_index`）、单元格范围（`visible_cells`）、分辨率（`low`、`medium`、`high`）与内容层（`data`、`formulas`、`visuals`）。
- **视频与音频**：视频支持时间区间（`start_offset`、`end_offset`）、帧率（`fps`）、分辨率（`low`、`high`）与内容层（`transcript`、`frames`、`audio`）；音频支持时间区间裁剪（`start_offset`、`end_offset`）。
- **省略参数时的默认行为**：文档与幻灯片默认使用保留版式的页面图像；电子表格默认包含全部工作表的求值结果、公式与表名。

### 3. 早期采用与证据边界
- 博文引述网关与 SDK 伙伴反馈，例如某段引述称对文档页面做文本抽取 skimming 相比渲染整页少用 `14x` token；另有 LiteLLM 相关引述指出多数用户只需读取 PDF/幻灯片/表格中的少数区域。
- **边界**：合作方引述属于首发公告中的早期反馈，未披露任务分布、召回率、答案准确率或端到端总账单；“省 token”不自动等于“不漏读关键信息”，实际落地仍须结合全文件或人工标注 golden set 共同验收覆盖率、召回与正确性。此外，该接口目前为 Gemini API 特定能力，其他模型平台的等价能力须单独验证。

## 原文留存与核验说明

- **原文未归档。** 来源是 Google Blog 2026-11-23 官方发布文，作者 Rohan Doshi 与 Ben Caine（Google DeepMind）。2027-01-02 检查未发现对应 Git Raw、Registry 记录或 Cloudflare R2 对象；目前没有找到允许本项目私有归档的明确许可或授权。此 Summary 仅提供官方来源 URL、作者、发布日期及章节定位，不表示原文或摘录已留存。

## 关联实体
- [[Context-Engineering]]
- [[Agentic-Workflow-Token-Efficiency]]
