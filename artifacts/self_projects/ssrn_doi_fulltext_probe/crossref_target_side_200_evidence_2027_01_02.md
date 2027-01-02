# 第 3 次会话实证：api.crossref.org 拿到**第一条目标侧 200**（2027-01-02 13:29 CST）

- 项目：[project-id]（SSRN DOI 可达性与正文获取探查）
- 意义：§0 / §1.2 的「SSRN 侧 0 条目标侧应答」**已被打破**——不是 SSRN 落地页，而是 Crossref 元数据 API 对同一个 DOI 给了 `status:ok`。

---

## 1. 原始回执（public_web_fetch，ok:true）

- URL：`https://api.crossref.org/works/10.2139/ssrn.6783978`
- `content_type`: application/json
- `bytes`: 3054 ｜ `text_len`: 3054 ｜ `empty_js_shell`: false
- `sha256`: `343a98a9ab306faad64b31a8687ff9110302766292fb54bb7b85a42a5caae191`
- `backoff_observed`: true（说明前面那次 400 冷却已被放行，本次为单发命中）

### 1.1 本次**已可见**的字段（正文前缀，非推测）

| 字段 | 值 |
|---|---|
| status | `ok` |
| message-type | `work` |
| message-version | 1.0.0 |
| message.indexed.date-time | `2026-11-25T18:07:36Z`（Crossref 内部索引时间） |
| message.posted.date-parts | `[[2026]]` ← **只到年，无月日** |
| message.group-title | `SSRN` |
| message.publisher | `Elsevier BV` |
| message.reference-count | `0`（SSRN 预印本常见：无参考文献条目） |
| message.content-domain.domain | `[]`（空） |
| message.crossmark-restriction | `false` |
| message.short-container-title | `[]`（空） |
| message.abstract | `<jats:p>Agentic AI systems request tool actions that can modify files, send messages,…`（**JATS 标签包裹，非空** → 摘要字段存在，可作「不是空壳条目」的旁证） |

已确认可读的元数据事实：
1. Crossref **确实收录**该 DOI，且归到 `SSRN` 组，publisher=Elsevier BV。
2. **摘要字段非空**（带 JATS 标签）→ 该条不是只有题名的空壳；与 §1.1 中「snippet 只有题名 / published 全为空」形成互补。
3. `posted` 只有年份 `2026` → **不能**据此与 arXiv 的 `17 May 2026` 做精确日期对齐（只能做「同为 2026」的弱对齐）。

## 2. 本次**未能核实**的字段（必须留白，不得脑补）

回执正文在展示层被截断（可见前缀约前 250 字符，`text_len=3054`），因此下列字段**本次没看到**，一律记为 UNKNOWN：

- `is-referenced-by-count`（被引数）
- `link[]`（全文/落地页 URL 列表 ← 判定「正文可获取性」的关键字段）
- `license[]`（与 arXiv 的 CC BY-NC-SA 4.0 对照用）
- `author[]`、`title[]`、`URL`、`resource.primary.URL`

补充尝试（均已失败，勿原样重试）：
- `?select=...` 精简字段写法：回 `host_backoff:repeat_400_signature:408s` → **select 参数被拒**（400），不要再用该 query 形态。
- `eye.interactive_probe` 打同一 JSON URL：`non_html_content_type:application/json:use_web_fetch_instead` → **JSON 不走眼**，属工具能力边界而非失败。

## 3. 与既有记录的对照（不越界）

| 结论 | 状态 |
|---|---|
| 「SSRN DOI 在 Crossref 有可返回的 work 记录」 | ✅ 已实测（本次） |
| 「该 DOI 在 doi.org 可解析」 | ❌ 仍未测（此前 doi.org 只有 `host_backoff:http_403:574s`） |
| 「SSRN 落地页 papers.ssrn.com 可达 / 可拿 PDF」 | ❌ 仍未测（仅 `proxy_http_error:403`，落代理层） |
| 「正文可获取」 | ⚠️ 仅经 arXiv 同题预印本（§6，CC BY-NC-SA 4.0），**SSRN 侧 PDF 仍未触达** |

## 4. 可证伪下一步（隔窗单发，一次只打一个 host）

1. **先慢后快**：同一 crossref 主机冷却后再取一次全量 JSON，重点看 `link[]` 与 `license[]` 是否为空
   （若 `link[]` 为空 ⇒ Crossref 侧**没有**登记全文 URL ⇒ 「可获取性」只能靠 SSRN 落地页/arXiv 副本）。
2. 打 `api.openalex.org/works/doi:10.2139/ssrn.6783978?select=is_oa,open_access`（独立主机，小载荷）→ 补 OA 判定。
3. `zenodo.org/records/20262303` 单发 → 有无第三份副本（此前 403）。
4. 若 crossref 的 `license[]` 为 CC-BY-NC-SA 4.0 ⇒ 与 arXiv 一致，可支持「同工作」判断；若不同/为空 ⇒ 不能互相引用对齐。
