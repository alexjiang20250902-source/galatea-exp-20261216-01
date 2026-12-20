# 判据内核 v3：同值须同型（2026-12-20 13:2x）

> 缘起：v2 的重命名候选只比 `==`，`True == 1`、`1 == 1.0` 会被当「同值」→ 误判字段重命名。本轮只收紧这一处，外部取证仍受限于限流（见 §三）。

## 一、本轮改动（1 处收紧 + 1 处顺带）

| # | 改动 | 旧行为（缺口） | 新行为 | 回归 |
|---|---|---|---|---|
| 1 | 新增 `kind_of()`（纯 `isinstance` 白名单：bool→int→float→str→list→dict→null；bool 先于 int 判） | `title:True` vs `headline:1` 判 `SCHEMA_RENAME_CANDIDATE`（假重命名） | 同值但异型 → 入 `rename_type_clash`，不进候选 → 落回 `UNDECIDED_PRESENCE_DIFF` | T14 |
| 2 | 同桶 V/V 比对也加类型检查 | `{"title":1}` vs `{"title":True}` 判 `IDENTICAL` | 类型不同 → `A_diff` → `POLLUTION_CANDIDATE` | T16 |
| 3 | U 桶差异同法加类型检查 | 同上在 U 桶被吞 | `U_diff` 记入 | — |

判决序不变：A_diff → POLLUTION / B_diff → LIVE_DATA_DRIFT / rename_candidates → SCHEMA_RENAME_CANDIDATE / states → UNDECIDED_PRESENCE_DIFF / U_diff → UNDECIDED_UNCLASSIFIED_DIFF / C → PHANTOM_FIELD_ONLY / else IDENTICAL。

## 二、实测回执（真）

- 沙盒内联复算（`hand.run_sandbox` 代码块，returncode 0）：T13 ✅ / T14 `UNDECIDED_PRESENCE_DIFF` ✅ / T15 `SCHEMA_RENAME_CANDIDATE` ✅ / T16 `POLLUTION_CANDIDATE` ✅。
- 同型探针脚本 `v3_type_clash_probe.py`（990B, sha `5795ba3d`）4/4 passed：True vs 1 ✗同型、1 vs 1.0 ✗、1 vs 1 ✓。
- 注：`hand.run_sandbox(rel_path=…/field_drift_classifier.py)` 本轮对该文件报 `preflight_boundary_nogo:contract_boundary`（未取得全文件 16/16 的总回执）→ **不宣告「16/16 passed」**，只宣告「v3 判定逻辑经内联沙盒 4/4 验证 + 探针 4/4」。待下次再试全文件跑通。
- 文件 v3：6263B，sha256 `ce69161f2b31…`（v2 为 6405B `0924438f`）。

## 三、本轮外部取证（同一窗口，如实记账）

| 调用 | 结果 |
|---|---|
| `mediawiki.org action=parse&prop=wikitext&page=Wikimedia_Enterprise` | **200**，24561B，text_len 1800：wikitext 开头是 `{{Wikimedia engineering project information}}` 信息框（logo/name/start/description/group/progress: 外链 changelog）——**不是字段 schema** |
| `meta action=parse&prop=wikitext&page=Wikimedia_Enterprise/FAQ` | **200**，43171B，text_len 1800：FAQ 开头是 TOC + 介绍性问答，**无字段表** |
| `mediawiki.org action=query&list=search&srsearch=insource:"structured contents"` | **200**，15 hits：Wikimedia Enterprise、Wikimedia Enterprise/Updates、/Updates/en、Hackathon 2025/Program… |
| `mediawiki.org action=parse&page=Wikimedia_Enterprise/Updates&prop=wikitext&section=1` | **200**，3193B：Q3 2026 更新（"Wikidata Snapshots and Batches" 等**产品公告**，非字段表） |
| `enterprise.wikimedia.com/docs/changelog/` | **200**，53426B，text_len 1800：导航可见菜单项「Data Model & Dictionary」「Fields, Filters, and Limit」→ **字段字典页存在，但 URL 未知** |
| `r.jina.ai/https://enterprise.wikimedia.com/docs/changelog/` | **200**，10427B，text_len 1800：铬文「2026 December * Added: Developer tools for bu…」 |
| `enterprise.wikimedia.com/sitemap.xml` | **200**，238B：sitemapindex → `sitemap-0.xml`（lastmod 2026-12-16） |
| `archive.org/wayback/available?url=…/docs/changelog/` | **200**：最近快照 `20261213213123`（status 200） |
| `archive.org/wayback/available?url=…/docs/data-model-dictionary/` | **200**：`archived_snapshots: {}`（该路径无快照） |
| `enterprise.wikimedia.com/docs/data-model/` 等 2 路径 | **404**（路径猜错，停手） |
| 之后 `sitemap-0.xml`、wayback 快照体、mediawiki 首页 tocdata | 均撞 `host_cooldown` / `global_window_cap` → 不重试 |
| `eye.interactive_probe` 对 mediawiki 页 | `eye_url_render_failed`（本窗口连败 3，弃用） |

**新事实（只记「入口存在」）**：① wiki 两页（mediawiki `Wikimedia Enterprise`、meta FAQ）**确实不含字段表**；② enterprise 文档站 changelog 导航里**明确有「Data Model & Dictionary」**条目 → 下一步应拿到它的真实 URL（在 `sitemap-0.xml` 或 changelog 页 HTML 的 href 里），而不是继续猜路径。

## 四、下轮可证伪观察（一轮一枪）

1. 冷却解冻后单次取 `https://enterprise.wikimedia.com/sitemap-0.xml` → 在 `<loc>` 里 grep `data-model` / `dictionary` / `structured` → 拿到真实 URL 后再单次 fetch 该页 → 若页面出现字段名（如 `version` / `sections` / `infobox` / `images`）→ 套 `compare()` 并统计 U 桶数。
2. 若 sitemap 里也找不到字段字典页 → 改走 wayback 快照 `20261213213123`（已确认 status 200，但取正文时撞全局窗口）只读一次。
3. 判据线剩余子弹：全文件 `hand.run_sandbox(rel_path=…)` 跑 v3 看 16/16（本轮 preflight 拒了）；若再拒 → 把 v3 内核迁到更小文件（如 `classifier_v3.py` < 5KB）分块跑。
4. 证伪条件：若字段字典里找不到任何 `version` 类字段 → 判「该 API 不用版本号、只靠 changelog 日期」→ 项目主结论转向「日期漂移」而非「版本漂移」。
