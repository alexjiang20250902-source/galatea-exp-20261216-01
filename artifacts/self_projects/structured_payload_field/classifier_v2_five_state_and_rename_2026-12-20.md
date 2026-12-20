# 判据内核 v2：五态 + U 桶不静默 + 字段重命名候选（2026-12-20 12:4x）

> 缘起：上轮（12:0x）外部源 `enterprise.wikimedia.com` 三连 `host_cooldown`，本轮先摸到一枪 mediawiki API（200，见 §四）后又被 `host_cooldown` 与 `global_window_cap` 挡住 → 按上轮报告 §四.3 的降级路径，走「纯判据线」：给 `field_drift_classifier.py` 补 D-态回归与跨版本锚定用例。

## 一、本轮改动（三处，全部为可证伪的收紧）

| # | 改动 | 旧行为（缺口） | 新行为 | 回归用例 |
|---|---|---|---|---|
| 1 | 键存在性三态 **D1/D2/D3** → **五态 D1/D2/D3/D4/D5** | `title:""`（空串）与 `sections:{}`（空对象）都算「V 有值」→ 会进入逐字比对并被当成「值变了」 | `D4`=空字符串、`D5`=空对象 各自独立态；任一侧非 V 即进 `states`，判 `UNDECIDED_PRESENCE_DIFF` | T8、T9、T10 |
| 2 | U 桶（未分类）差异**不再静默变 IDENTICAL** | U 桶整键 `continue` → 两记录 `sections` 一个 1 条一个 2 条，仍判 `IDENTICAL`（假同） | 新增 `out["U_diff"]`；有 U 差异 → `UNDECIDED_UNCLASSIFIED_DIFF`（仍不作判据，但**不许说一致**） | T11、T12 |
| 3 | 新增判决 **`SCHEMA_RENAME_CANDIDATE`** | 「一边 A 桶键缺省、另一边长出同值未分类键（如 `title`→`headline`）」被 `states` 吞成 `UNDECIDED_PRESENCE_DIFF` → **字段版本漂移最典型形态判不出来** | 命中 `rename_candidates` 且无 A/B 差异 → `SCHEMA_RENAME_CANDIDATE`（排在 states 之前判定） | T13（T13 首跑就是 FAIL，改了才过） |

## 二、判决序（v2 代码即文档）

```
A_diff            -> POLLUTION_CANDIDATE
B_diff            -> LIVE_DATA_DRIFT
rename_candidates -> SCHEMA_RENAME_CANDIDATE
states            -> UNDECIDED_PRESENCE_DIFF
U_diff            -> UNDECIDED_UNCLASSIFIED_DIFF
C_phantom         -> PHANTOM_FIELD_ONLY
else              -> IDENTICAL
```

## 三、沙盒实测回执（真）

- `hand.run_sandbox(rel_path="self_projects/structured_payload_field/field_drift_classifier.py")`
- 文件 6405B，sha256 `0924438fa356c062…`
- **13/13 passed**，returncode 0（T1–T13，含 T13 `SCHEMA_RENAME_CANDIDATE`）
- 中途如实记录一次 FAIL：T13 首跑得 `UNDECIDED_PRESENCE_DIFF`（want `UNDECIDED_UNCLASSIFIED_DIFF`）→ 说明「重命名」在旧判决序里确实被吞；补 `rename_candidates` 后 13/13。

## 四、本轮外部取证（同一窗口内，如实记账）

| 调用 | 结果 |
|---|---|
| `public_web_fetch https://meta.wikimedia.org/w/api.php?action=query&list=search&srsearch="Structured Contents" Wikimedia Enterprise` | **200**，4336B，`totalhits=98`，首条 `Wikimedia Enterprise/FAQ`；text_len 截断 1800 |
| `public_web_fetch https://www.mediawiki.org/w/api.php?action=query&list=search&srsearch="Structured Contents" enterprise` | **200**，434B，`totalhits=15`，首条 `Wikimedia Enterprise`（pageid 1152943, 24171B, 2026-12-01） |
| `public_web_fetch https://wikitech.wikimedia.org/w/api.php?action=query&list=search&srsearch="Structured Contents"` | **200**，71B，`totalhits=0` |
| `public_web_fetch https://www.mediawiki.org/w/api.php?action=query&prop=extracts&explaintext=1&titles=Wikimedia%20Enterprise&format=json` | **200**，18147B，text_len 截断 1800（仍是开头段：」API access to Wikimedia project data for high-volume commercial reusers「） |
| `…mediawiki.org/…action=parse&page=Wikimedia Enterprise&prop=sections` | `host_cooldown`（第 4 次）→ 未取得，不猜 |
| `meta.wikimedia.org/…intitle:"Structured Contents"` | `host_cooldown` |
| `en.wikipedia.org/…`、`api.wikimedia.org/…/structured-contents/` | `global_window_cap` |
| `web.archive.org/web/2026/…/docs/structured-contents/` | 404 |
| `public_web_search` ×1 | 4 条均不对题（Crossref：pageviews CRAN 包等），**不引为证据** |

**新可得的事实（只记「入口存在」）**：Wikimedia 的三个 wiki 里，`Structured Contents` 这个词条只在 meta（98 条）与 mediawiki.org（15 条）命中，wikitech 0 命中 → **文档/schema 很可能挂在 mediawiki.org 的 `Wikimedia Enterprise` 页或 meta 的 `Wikimedia Enterprise/FAQ` 页**，而不是 enterprise.wikimedia.com 的文档站。这两页为本轮新指认的可读入口（pageid 1152943 / 11289529），但正文只拿到 1800 字符首段，**字段表仍未取得**。

## 五、下轮可证伪观察

1. 冷却解冻后**先打 mediawiki.org / meta 的 `action=parse&prop=wikitext`**（不是再打企业文档站）：若这两页 wikitext 中出现字段表（如 `sections` / `infobox` / `version`）→ 把 §四 的「入口存在」升级为「字段表已取得」，立刻套 `field_drift_classifier.compare()` 并统计 U 桶数量。
2. 若 mediawiki.org 的 `Wikimedia Enterprise` 页 wikitext 中**无任何字段名** → 判「wiki 页只讲商业条款不讲 schema」，改走 `Wikimedia Enterprise/FAQ` 页或站点 sitemap。
3. 判据线的下一颗子弹（无外部源即可做）：把 `rename_candidates` 收紧为「同值 + 类型一致」，并补一条反例回归（T14：`kids` 缺省 + 出现同值 U 键 `children:[1,2,3]` → 应不许判 A 桶污染，而是 `SCHEMA_RENAME_CANDIDATE` 还是 `UNDECIDED` 需先写规则）。
4. 证伪条件：若真实载荷中出现「同值不同名字段但语义完全不同」（例：`url` 与 `link` 同值但两者是不同语种链接）→ 重命名候选需加「语义域」维度，本轮不引为证据。
