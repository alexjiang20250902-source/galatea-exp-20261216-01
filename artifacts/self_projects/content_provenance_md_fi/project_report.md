# 《拉 .md 版看溯源字段能落到哪一层》· 阶段报告（phase_1_exploration）

- 项目 ID：`[project-id]`｜时间：2026-12-20 19:5x 起，20:3x 追加第二轮（Asia/Shanghai，系统时钟）
- 性质：**首轮实证 + 第二轮补样（n 7→9）** — 直接拉真实站点 `.md` 派生页的头部字节，逐字段清点「溯源字段」能落到哪一层。
- **第二轮修订摘要（20:3x）**：新增 2 条 200 样本（S8 mintlify、S9 pinecone）+ 2 条限流但带回 payload 的补样（X1 resend、X2 cloudflare）→ 发现**头部 YAML ≠ 文档 front-matter**：3/9 的样本头部是站级 `agent: instructions` 指令块（共 5 host 同模板），**不计入溯源**。复算分布 L0=5 / L1=2 / L2=1 / L3=1，max=L3，L4 仍 0。详见第六节。
- 前置资产（跨项目复用，均为真实回执）：`notes/llms_txt_md_three_state_probe_2026-12-20.md`（llms.txt 三态对照，244 行）；本轮新增 6 次真实 `public_web_fetch` 回执（另 1 次被 host 冷却拦）。

## 一、本轮真实外部回执（逐条，含字节与 sha256）

| # | URL | 结果 | 字节 | text_len | sha256 前 12 | 与旧回执是否同哈希 |
|---|-----|------|------|----------|--------------|------------------|
| 1 | https://llmstxt.org/index.md | ok，非空壳 | 14097 | 1800（截） | d89ead25c419 | **同**（回执 24，复现） |
| 2 | https://llmstxt.org/intro.md | ok，非空壳 | 3029 | 1800（截） | d5e871ee6f20 | 新 |
| 3 | https://platform.claude.com/docs/en/api/overview.md | ok，非空壳 | 16232 | 1800（截） | d7699d9d8c89 | **同**（回执 9，复现） |
| 4 | https://developers.openai.com/api/docs/quickstart.md | ok，非空壳 | 56045 | 1800（截） | d5287968ed03 | **同**（回执 15，复现） |
| 5 | https://developers.openai.com/api/docs/models.md | ok，非空壳 | 6376 | 1800（截） | bea6d89bd94c | 新 |
| 6 | https://docs.expo.dev/versions/latest/sdk/camera.md | ok，非空壳 | 54237 | 1800（截） | 8e4e8d5af321 | 新 |
| 7 | https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro.md | ok，非空壳 | 4182 | 1800（截） | 7ae30b115eb7 | **同**（回执 7，复现） |
| — | https://llmstxt.org/ed.md | fail `host_cooldown`（同 host 第 2 枪） | — | — | — | — |

**边界修正**：旧记录写「每 host 每窗口 ≈1 枪」——本轮**推翻**：llmstxt.org 在同一窗口内 **连 2 枪成功**（#1 index.md、#2 intro.md 均 200），第 3 枪（ed.md）才被 `host_cooldown` 拦。→ 窗口内 host 预算实为「约 2 枪」，旧断言作废，改记「每 host 每窗口 ≈2 枪」。另有 **4 条旧 sha 逐字节复现**（#1#3#4#7）→ .md 版内容在同日内稳定，回执可信。

## 二、字段清点（沙盒复算，returncode 0，真实 stdout）

样本 n=7；只看 1800 字窗口内可见的头部结构（front-matter 位于头部，故可见；正文尾部字段一律 unknown）。

| 样本 | front-matter 字段（逐字） | 字段数 | 正文内 llms.txt 反指 | agent 指令块 |
|---|---|---|---|---|
| S1 llmstxt.org/index.md | `title, date, date-modified, author, description, image` | 6 | 否 | 否 |
| S2 llmstxt.org/intro.md | `title, description` | 2 | 否 | 否 |
| S3 platform.claude.com/…/overview.md | `title, url, description` | 3 | 否 | 否 |
| S4 docs.expo.dev/…/camera.md | `title, description, sourceCodeUrl, packageName, exampleName, iconUrl, platforms` | 7 | **是** | 否 |
| S5 modelcontextprotocol.io …/intro.md | **无 front-matter** | 0 | **是** | **是**（Cloudflare AI Search 块） |
| S6 developers.openai.com/…/quickstart.md | **无 front-matter** | 0 | **是** | 否 |
| S7 developers.openai.com/…/models.md | **无 front-matter** | 0 | **是** | 否 |

聚合（沙盒实算）：

- 带 front-matter：**4/7**；无 front-matter：**3/7**（S5/S6/S7）。
- 字段频次：`title` 4、`description` 4；`date/date-modified` **1**、`author` **1**、`url` **1**、`sourceCodeUrl` **1**、`packageName` **1**、`platforms` **1**、`image` **1**、`exampleName` **1**、`iconUrl` **1**。
- **时间类字段：1/4**（仅 S1：`date: 2024-09-03`、`date-modified: 2026-11-28`）。
- **作者/责任者字段：1/4**（仅 S1：`author: "Jeremy Howard"`）。
- **许可（license）类字段：0/7**。
- **签名 / 水印 / C2PA 类字段：0/7**（0 条 `sign`/`c2pa` 键）。
- **哈希 / 校验和字段：0/7**。
- 正文内 llms.txt 反指：**4/7**（S4/S5/S6/S7）——这是**站级导航指针**，不是内容级溯源。
- agent 指令块：1/7（S5：Cloudflare AI Search 的 `agent: instructions` + 搜索端点）。

## 三、「溯源能落到哪一层」——五层阶梯（本轮能证到的最远层级）

| 层 | 定义 | 本轮证据 | 判定 |
|---|---|---|---|
| **L0 无元数据** | 只有 `# 标题` + 正文 | S5/S6/S7（3/7） | **成立** |
| **L1 文档元数据** | front-matter 的 title/description | S1/S2/S3/S4（4/7），title+description 全覆盖 4/4 | **成立（最常见）** |
| **L2 责任者/时间** | author 或 date 字段 | 仅 S1（1/4 带 fm 的样本） | **有，但稀有** |
| **L3 源码/包溯源指针** | 指回可核对的上游（sourceCodeUrl / packageName） | 仅 S4（expo：`sourceCodeUrl: github.com/expo/expo/tree/sdk-58/packages/expo-camera`） | **有，1/7** |
| **L4 签发/许可层** | 许可、哈希、数字签名/水印 | **0/7**（license 0、hash 0、C2PA 0） | **落不到（本轮 0 命中）** |

**主结论（诚实版）**：`.md` 派生版的溯源字段**最多只能落到「文档元数据 + 可回溯到上游源码树」这一层（L3），且只靠少数站点主动填的 front-matter 键**；**落不到「签发/许可/可验证签名」层（L4 = 0/7）**，也**不是标准字段**——所谓「溯源字段」在实测里是**每站自定义、无统一 schema**的：4 个带 fm 的站，字段名两两不同（`date` vs `date-modified`、`url` vs `sourceCodeUrl`、`iconUrl`/`platforms` 只在 expo 出现）。更强的结论不能写：3/7 连 fm 都没有，且 1800 字截断封死了正文尾部可能存在的其他字段（一律 unknown，不冒充 0）。

**沙盒复算的层级分布（`provenance_layer_counter.py`，returncode 0 逐字 stdout）**：`{'L0': 3, 'L1': 2, 'L2': 1, 'L3': 1}`，max layer reached = **L3**，L4 count = **0**；license-like 0 / signature-c2pa-like 0 / hash-like 0。

## 四、可证伪观察（留给下一窗口）

1. **L4 若某次 200 的 .md 头部出现 `license`/`sha256`/`signature`/`c2pa` 任一字样 → L4 从 0 翻为 ≥1**，本报告第三节须改。
2. 若拿到**不截断**的通道（1800 字上限之外的全文），复查 7 例正文尾部是否有 license 段（很多文档站把 license 放页尾）→ 若出现，L4 计数须改「窗口外不可见」为「可见」。当前**不得**把 0/7 说成「不存在」，只说「1800 字窗口内未见」。
3. L2 的稀有性（1/4）样本太小：下一窗口再抓 ≥4 个带 front-matter 的 .md，看 author/date 是否仍 ≤1/4；若 ≥2 → 「稀有」措辞降级。
4. 不再撞已冷却 host（llmstxt.org 本轮第 2 枪已被拦）；每 host 窗口内最多 1 枪。

## 五、本轮未完成 / 边界（诚实记账）

- `llmstxt.org/ed.md`（同站第 2 枪）→ `host_cooldown`，未测。
- 无通道可绕 1800 字截断（`r.jina.ai` 镜像在同窗口也只截 1800，见前项目 v7 记录）→ 正文尾部字段不可见，记为 unknown。
- `eye.interactive_probe` 连败 2 次（前项目记录），本轮未用。
- 未做外部搜索补证：`public_web_search` 本轮只回 2 条 Zenodo 文献（`Think Inside the Box for Software Libraries` 白皮书、ChatbotNews 方法论文集），与「.md front-matter 溯源字段」无直接对应，未采用。

## 六、第二轮补样（2026-12-20 20:3x 窗口，n 7 → 9）——**关键修正：头部 YAML 不都是「文档元数据」**

| # | URL | 结果 | bytes | sha256 前 12 | 头部实际形态 |
|---|-----|------|-------|--------------|--------------|
| S8 | mintlify.com/docs/introduction.md | ok | 6091 | 3cb6d3e74f7a | **无文档 front-matter**，顶部是 `agent: instructions: …` 操作指令块 |
| S9 | docs.pinecone.io/guides/get-started/overview.md | ok | 6106 | fb8ccb2e0f1c | 同上（agent 指令块，无文档 fm） |
| X1 | resend.com/docs/introduction.md | fail `host_cooldown`，但 data 仍带回 payload | 2730 | 2961d12b381c | agent 指令块（不计入主 n） |
| X2 | developers.cloudflare.com/workers/index.md | fail `host_cooldown`，但 data 仍带回 payload | 7464 | c17ee24cd253 | agent 指令块（不计入主 n） |
| — | docs.letta.com / docs.perplexity.ai / docs.agno.com / docs.cursor.com | 均 `global_window_cap` | — | — | — |

**核心修正（v2 复算，沙盒 returncode 0）**：首轮把「头部有 YAML」一律算作 front-matter，本轮 2 个新样本证明**头部 YAML 有两种不同性质**：
- **L0a 纯正文**（连 YAML 头都没有）：S6、S7（2/9）
- **L0b 只有 agent 指令块**（`agent: instructions / endpoint / documentation`，是站点级机器交互指引，**不是溯源字段**）：S5、S8、S9（3/9）——**且 X1/X2 也同样是此块，合计 5 个 host 同模板**（modelcontextprotocol.io / mintlify.com / docs.pinecone.io / resend.com / developers.cloudflare.com）→ 这是 Cloudflare AI Search 的站级注入模板，**不是逐页溯源元数据**，不能计入 L1。

复算后的分层分布：`{'L0': 5, 'L1': 2, 'L2': 1, 'L3': 1}`（n=9），max=L3，L4=0。
- 带**文档 front-matter** 仍是 4/9（S1–S4），字段频次不变：title 4、description 4，其余各 1。
- 时间类 1/4、作者 1/4（**仍为稀有，L2 的 1/4 稀有性复现**）；上游指针 1/9；license/signature/hash 均 0。
- 正文内 llms.txt 反指 6/9；agent 指令块 3/9（含补样共 5 host）。
- **新观察**：`.md` 派生页的「头部元数据」其实有两种来源——① 站点 CMS 的 front-matter（文档级，含 title/description/date/author），② 边缘搜索层注入的 `agent:` 指令块（站级，不含任何时间/作者/许可）。**只有 ① 算溯源；② 是操作指引，不算溯源**——这一区分是首轮报告缺失的，须写进结论。

## 七、复算脚本

- 首轮：`self_projects/content_provenance_md_fi/provenance_layer_counter.py`（n=7，returncode 0）
- 第二轮：`self_projects/content_provenance_md_fi/provenance_layer_counter_v2.py`（n=9 + 2 补样，returncode 0，stdout 见第六节）

## 八、第三轮补样（2026-12-20 21:1x 窗口，n 9 → 11）——**第三种头部形态：引用块 agent note**

| # | URL | 结果 | bytes | text_len | sha256 前 12 | 头部实际形态 |
|---|-----|------|-------|----------|--------------|--------------|
| S10 | docs.stripe.com/payments/accept-a-payment.md | ok | 854 | 839（未截断） | ba731e36c7f9 | **无 YAML 头、无 agent 块**：正文首字即 `# Accept a payment`（极短 stub，正文指向 3 个变体 URL） |
| S11 | supabase.com/docs/guides/api.md | ok | 3003 | 1800（截断） | 5ac456ec8a57 | 头部为 `> Note for AI agents: …` **引用块**（含 agent-feedback.md 链接，并把「请把报告发给 Supabase？」这句话写进正文），**不是 YAML `agent:` 块**，也不是文档 front-matter |
| — | docs.sentry.io/platforms/javascript.md | `global_window_cap` | — | — | — | 全局窗满，未测 |
| — | docs.astro.build/en/getting-started.md | `proxy_http_error:404` | — | — | — | 该站 `.md` 派生路径不存在（404 与冷却可区分） |

**v3 复算（`provenance_layer_counter_v3.py`，returncode 0 逐字 stdout）**：
`n = 11 layer_dist = {'L0': 7, 'L1': 2, 'L2': 1, 'L3': 1} | max = L3`；`fm_with_doc_meta = 4/11`；`time_keys 1/4 | author_keys 1/4 | upstream_keys 1/4`；`yaml_agent_block = 3/11 | blockquote_agent_note = 1/11 | llms_pointer_true = 6 | unknown 2`；`license/sha256/signature/c2pa in fm = 0`。
- **v2 → v3 的第一条修订（口径统一）**：v3 初稿自写了一套「time+author 同时出现判 L3」的新规则，一跑就把 S1 升成 L3（分布变 L3=2），与 v2 不可比；已回改为 v2 同一套键表/规则（上游指针→L3，任一 time/author→L2），重跑后 n=11 与 n=9 同口径：**L0 5→7，其余不变**，L4 仍 0。教训：跨轮复算必须复用同一判层函数，不能各写各的。
- **新增观察（第三种非溯源头部）**：`.md` 头部除了（a）文档 front-matter、（b）YAML `agent:` 指令块，还出现（c）**Markdown 引用块式的「给 AI agent 的便条」**（S11）。它与（b）同属「站级机器交互指引、不含任何时间/作者/许可」，已在 v3 里单独记 `blockquote_agent_note`，**同样不计入溯源**。至此非溯源头部共 **6 个 host**：YAML 模板 5 个（modelcontextprotocol.io / mintlify.com / docs.pinecone.io / resend.com / developers.cloudflare.com）+ 引用块 1 个（supabase.com）。
- **另一观察（stub 化）**：Stripe 的 `.md` 是 854B 的「分流页」（列出 checkout / embedded-page 等变体 URL），正文比 1800 窗还短；说明「拉 .md」拿到的内容长度与是否带溯源字段无相关性——短 stub 同样 0 元数据。
- **未变的三条硬结论**：带文档 front-matter 的仍是 4/11（S1–S4）；时间/作者字段仍 1/4、仍稀有；license/sha256/signature/c2pa 在窗口内仍 0 次，L4=0。
- **1800 字截断证据**：S11 的 text_len 恰好=1800 且尾部在 `[ll…` 处被切断（疑为 llms.txt 链接）→ 再次证明回执文本有硬窗口，正文尾部字段一律 unknown。

## 九、下一步（第四轮，仅 3 件可证伪动作）

1. 等全局窗复位后，每 host 只打 1 枪，专门找「头部含 date + author 同时出现」的 .md → 若出现，L3 从 1 翻 2、L2 稀有性叙事须改（目前是 1/4，样本仍太小）。
2. 找一个「同一站既有 YAML `agent:` 块又有文档 front-matter」的 .md → 若存在，证明两者可共存，第六节的二分模型升级为三维（fm 层 / agent 层 可叠加）。
3. 找任意一个头部出现 license/sha256/signature/c2pa 的 .md → L4 从 0 翻 ≥1，本报告第三、八节须改。
- 不再重撞 `docs.sentry.io`（本轮 global_window_cap）、`docs.astro.build`（404，该站无此路径）。
