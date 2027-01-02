# 工具与仓库维护

本文件描述工程实现；知识规则见 README 和 schema/。遵循当前 Runtime 实际能力，不绑定单个产品。优先直接操作；本项目知识判断与写作由当前 ChatGPT 完成，宿主 Agent 未获用户授权不得调用。Skill 根据需要选择，实际加载并遵循其 instructions 才可声称使用；Skill output 属 Reasoning，不能越权写入。第三方 Skill 只读，skills-lock.json 用于溯源，保留 .agents/skills/ 与既有兼容软链接；更新后运行 skill-audit，不把它加入普通 compile 门禁。

## 原文及 Registry

现有 tools/compile_registry.py 是兼容 Registry 实现。新可公开 Raw 使用 Markdown，历史 PDF 仍可读。顶层 raw 文件用 ensure 登记 pending，完成同 stem Source Summary 后 mark-compiled；检查 registry status。hash 只表示实际捕获的 Markdown 正文（工具排除 frontmatter）或历史 PDF 字节，不能声称是网页 HTML 哈希。

Raw 采用 Git + 私有 R2 双存储，Registry 是唯一索引。旧 Git 记录无需迁移：raw_storage 缺省即 git。R2 存合法私有留存的 UTF-8 Markdown（完整原文为 full，历史不完整捕获为 index），不将私有内容写入 checkout（包括 raw/ 和 Git history）。Quartz 排除 Raw。index 仅用于历史或确实不能保存的例外；removed 保留历史退役记录。不得因已编译或 URL 可访问主动降级。

合法来源可以只保留 Source Summary 作为来源定位和证据导航，不要求原文进入归档管理。此类 Summary 省略 `raw_state`，记录真实 `canonical_url` 或 `source_identity`、`source_locator`，并在正文明确写明「原文未归档」；不创建 Registry 项，也不填写哈希、raw_storage 或其他归档声明。稳定页可通过 `source_raw` 引用该 Summary，但引用不表示 Raw 已留存。Wiki Lint 校验该说明和身份/定位，Registry 与 Raw 统计仍只计正式登记记录；证据等级独立于归档状态。Summary 若声明 `full`、`index` 或 `removed`，必须与唯一 Registry 记录的状态和存储方式一致。

### R2 原文存储操作协议

固定私有 Standard bucket：`llm-wiki-raw`。对象 key 为 `raw/YYYY/MM/<stem>/<object_sha256>.md`（stem 的前八位为有效日期且随后是连字符；否则 `raw/undated/...`）。object_sha256 是完整对象原始字节 SHA-256；body_sha256 延续 Registry 正文算法，UTF-8、通用换行、排除 frontmatter 和紧随其后的空行。不要用 ETag、临时登记文件、网页 HTML 或摘录哈希冒充。Registry 记录 raw_file、raw_state: full | index、raw_storage: r2、status: compiled、raw_object_key、object_sha256、object_size（字节）、body_sha256、canonical_url 或 source_identity、summary_path、archived_at、compiled_at、updated_at（含时区时间戳）。Summary 使用对应 raw_state、raw_storage: r2、canonical_url 或 source_identity、同 stem 和来源定位，不含 source_raw；full 不含 index 专用字段，index 另记录 original_raw_file、original_body_sha256 与 indexed_at。无单一真实 URL 时，Raw 的 source 保留真实来源标签或列表，同时 Raw、Summary 和 Registry 使用 `source_identity: capture:sha256:<body_sha256>`，不伪造网址。该标识指实际捕获版本，不代表外部作品的永久 ID。非 URL 捕获和 R2 index 必须在 Raw 明确 capture_scope，说明内容缺口；私有摘录不计入全文数。稳定页继续链接同 stem Summary。

所有本地/SSH/Coding Agent 共用 `tools/raw_archive.py`。在可信 checkout 中执行；从运行时 secret store 或私有配置注入三个环境变量 R2_ACCOUNT_ID、R2_ACCESS_KEY_ID、R2_SECRET_ACCESS_KEY。使用只授权此 bucket 的 R2 Object Read & Write S3 凭据（查询 Agent 可只读）；不使用 Cloudflare 管理 token 代替 S3 secret。禁止在 Git、提示词、日志、命令参数、公开知识页、签名 URL 中保存凭据。安装环境独立于 CI：uv run --with boto3 --frozen python tools/raw_archive.py --help。Boto3 为可选运行依赖，不改变现有 Wiki lock；首次运行可能需要下载依赖。需可信环境和网络，无法提供时报告阻塞。

操作顺序：

1. 获取合法完整原文，在 checkout 之外的用户私有目录（0700）保存 Raw Markdown（0600），含 type: raw、真实 source 与实际捕获范围；非 URL 来源另含 source_identity。核对完整性，阅读并编译。
2. 创建同 stem 的 R2 Source Summary，检查是否存在 Git raw 同名 Markdown/PDF 或不同版本 Registry 记录。所有写入者串行维护同一 checkout，先检查 Git 状态；不可与其他 Worker 并行修改 Registry。
3. 从仓库根运行 `uv run --with boto3 --frozen python tools/raw_archive.py archive /private/path/source.md YYYYMMDD-source.md --canonical-url https://example.com/article`（替换示例值）。无单一真实 URL 使用 `--source-identity capture:sha256:<body_sha256>` 替代 `--canonical-url`；私有历史摘录另加 `--index-capture`，提前填写 Summary 的 index 字段。CLI 在 PUT 前校验 Summary 与 Registry，使用 If-None-Match: * 条件创建；仅在 412 后验证已存在对象，不覆盖。认证 GET 回读精确字节及两类 SHA-256 通过后按完整性登记 full/compiled 或 index/compiled。网络异常不得宣称成功；相同内容可重试。
4. `uv run --with boto3 --frozen python tools/raw_archive.py verify YYYYMMDD-source.md` 校验既有对象；`uv run --with boto3 --frozen python tools/raw_archive.py fetch YYYYMMDD-source.md /private/path/retrieved.md` 下载到 checkout 外不存在的文件。无权限、对象缺失或校验失败均返回非零。
5. 同步 index（Raw 文章计数为 Git + R2 的 full 来源数），执行离线 Registry/Lint，审查 Git diff，确认仅公开 Summary、稳定页、Registry 与 index 等明确路径提交。认证回读与离线 lint 均通过才完成；离线 PASS 不代表云端仍可用。

仅通过 Cloudflare connector + ServerFS 操作的 Agent 可使用已授权的私有 R2 对象接口（不依赖 S3 密钥）；遵循相同 key 和字节协议。必须真实计算双哈希、确认对象创建不覆盖不同内容、认证回读精确字节，再以 revision-checked Registry 编辑添加等价记录，运行 lint；若接口不支持完整字节或并发安全创建，使用 CLI 或明确阻塞，不使用伪造的 Raw 登记文件。不要将公开访问打开，也不要生成公开分享 URL。

Cloudflare MCP `execute` 直连 R2 实测要点（2026-12-29 核验）：
- REST Upload Object 路径 `/accounts/{account_id}/r2/buckets/llm-wiki-raw/objects/{key}`（`object_key` 用原始斜杠拼接，不要整体 `encodeURIComponent`）**未强制执行 `If-None-Match: *`**：同字节第二次 PUT 仍返回 200 并生成新 version UUID。因此并发安全完全依赖内容寻址 key（SHA-256 决定不同内容不会落到同一 key）加上 PUT 前先 GET 确认 404，且只允许字节相同的内容重试；无法保证这一点时改用 `raw_archive.py` CLI（S3 `IfNoneMatch="*"`）。写前必须先在 `execute` 内用 `crypto.subtle` 核对完整字节 SHA-256 与长度，哈希不符直接中止、不发 PUT。
- `execute` 每次调用都在全新 isolate 运行，`globalThis` 不在调用间共享，不能跨调用暂存分片。长原文不要手工拼接超长单条 base64（易出现单字节偏差）：按章节切分成若干段 base64，各自附带本地算好的分段 SHA-256 和字节长度，在一次调用内逐段 `atob` 解码校验全部通过后再拼接成 `Uint8Array` 上传。2026-12-29 复测补充：约 4 KB/段的长 base64 仍会在 Agent 转写中发生字符漂移，改为约 700 字节（如 696 字节）一段、20–25 段一次传入最稳；校验失败时让 `execute` 原样回传失败段的 `gotB64` 供本地 diff 定位修正，全部段哈希通过后才 PUT。
- 认证回读 `GET` 在 `execute` 内返回解码后的字符串（`typeof === 'string'`），用 `new TextEncoder().encode(got)` 还原字节后算 SHA-256，再分块转 base64 带回本地与私有 Raw 文件做精确字节/双哈希核对；`execute` 返回大结果需显式 `truncate: false` 防截断。Registry 若用脚本修改，注意原文件 `items` 是插入顺序而 `compile_registry.save_registry` 会 `sort_keys=True` 重排全部键；最小改动应保留原文本顺序只插入新条目并更新顶层 `updated_at`，写前做 revision/字节哈希检查。

恢复旧 index 时先核对 Git 历史与历史哈希、来源身份和版本；登记哈希为摘录的要据真实原文重新研究，不冒充历史同一版本。先更新 Summary 为 R2 形式再 archive，完成后同步 index；现有 full Git 来源不自动迁移或重写历史。不同对象版本使用新的可识别 stem，原版本保留。失败时保留原文私有暂存，恢复或完成未提交 Summary；对象已写但 Registry 未登记可按同一内容重试，不自动删除孤立对象。已私有归档的 index 恢复出不同的完整版本时使用新的可识别 stem，保留旧捕获，不覆盖。已登记 R2 的删除/退役、历史公开 Git 去除、密钥轮换须单独授权。本工具不提供删除。存储私有不等于备份，后续按需做独立备份/抽查。

PDF 提取使用 uv run python tools/pdf-extract.py，按 --help 获取实际参数；保留页定位、表格、公式及提取缺口。新来源不将 PDF 二进制作为默认 Raw；现有 PDF 保留到经验证转换迁移完成。

## 验收命令

- uv run python tools/wiki-lint.py：只读 Blocking 检查。
- uv run python tools/wiki-lint.py --fix-index：仅计数变化时同步。
- uv run python tools/wiki-lint.py --fix-index --write-report：显式本地 audit；报告不提交。
- uv run python tools/entity-audit.py：语义/图谱复核候选。
- uv run python tools/compile_registry.py status：检查 Registry、来源漂移及摘要覆盖。
- uv run python tools/skill-audit.py：独立 Skill 供应链审计。
- tools/recompile-guard.py：后台任务专用写入范围与日志限制，默认不开放稳定页。
- CI 使用 git commit 日期作为 wiki-lint --as-of 参数。实际脚本和 .github/workflows/deploy.yml 是命令行为事实源。

结构阻断包括 YAML、日期、隐藏字符、非公式美元符号、失效链接、relations 白名单、source_raw、Entity 必填字段/章节、Comparison updated、index 统计、Registry 一致性。概念正确性、真实研究深度及发布权限需单独审查，不能以 lint 通过替代。tag、low-evidence、stale-core 是诊断。只修本轮引入的问题；既有阻塞另行说明。

## Git

操作完成后检查工作树和 diff，显式暂存本轮路径，禁止 git add -A；不提交无公开权限的材料、临时产物、无关改动或空 commit。使用 compile/clip/explore/output/fix/refactor/docs 等既有 type 与明确 scope，标题表达变更，复杂变更正文说明来源/影响；单行 Repo Ops 接口允许有信息量的单行标题，必要详情放本轮合法记录。推送已授权、适合公开的内容，回读实际 commit 和结果。push 失败报告，不伪造成功。

## Obsidian / Quartz

Obsidian 知识语法见 schema/knowledge.md。Markdown/Git 是知识源，Quartz v5 是独立的静态网站发布适配器。构建前执行 tools/quartz-stage.py 仅复制允许公开的 index.md 和 wiki/ 正式 Markdown；raw/、schema/、docs/、state/、research-logs 及其他运行数据不会复制到公开内容目录。内容授权由知识收录规则决定，构建通过不代替公开授权审查。

统一执行 bash tools/quartz-local.sh build（或 serve），Quartz v5.6.0 引擎使用 quartz.config.yaml 继承默认配置，Search、Graph、Backlinks、Explorer、TOC、Darkmode 使用原生插件；仅自托管字体保留 SCSS 与字体文件。PR 执行 lint、测试、构建及页面/资源/发布边界检查，只有 main 分支发布 GitHub Pages。应实际检查页面、兼容重定向、索引、字体和内容边界，不把派生网站文件写回仓库。

## 联网与排障

优先当前原生工具、权威原文；必要时使用已授权的网页提取、浏览器或 Vercel 临时沙箱。不得绕过访问控制、下载未经授权内容或把预览冒充全文。核对实际文本完整性、来源时间、URL 及正文定位。历史排障方法见 Git，不保留过时工具速率或绕过访问策略作为规则。文件编辑以实际内容与 revision 为准；遇冲突重新读取，不猜测编码。遵循现有 uv 项目环境。

## 项目级 Skill 维护

AIHOT 等 external-managed Skill 保持上游原样，优先官方安装/升级说明；项目级安装不修改用户全局环境。AIHOT 使用官方安装器的项目目录参数 `--dir "$PWD/.agents/skills/aihot"`，保留本地 actor 身份，不把 actor 文件提交。Claude compatibility 入口指向 canonical Skill 目录；更新 `skills-lock.json` 的来源、版本及按现有 skill-audit 算法计算的 hash 后运行 `uv run python tools/skill-audit.py`。不要用其他包管理器改写外部管理的 Skill。
