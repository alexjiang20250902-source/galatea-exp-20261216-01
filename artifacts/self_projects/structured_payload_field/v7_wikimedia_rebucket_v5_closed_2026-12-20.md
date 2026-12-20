# v7 收口轮：Wikimedia 语义重分桶内核（v5）= 12/12 回归通过，U 桶 0/13

- 时间：2026-12-20 17:5x（Asia/Shanghai，系统时钟）
- 性质：**外部取证线收口 + 判据内核升版**。从 v4（HN 风格分桶，对 Wikimedia 13 字段覆盖率仅 1/13）升到 v5（Wikimedia 语义分桶，13/13 覆盖，U=0）。
- 前置：`v6_fieldlist_first_evidence_2026-12-20.md`（9123B, sha `18eb4673`）首次拿到含 `version` 的 13 字段清单（第三方派生 `Ambrosio1994/wikipedia_structured_contents`）。

## 一、本轮真实回执（逐条，供复核）

| # | 调用 | 结果 |
|---|---|---|
| 1 | `public_web_fetch https://enterprise.wikimedia.com/llms.txt` | **200**，bytes 11105，text_len 1800（截断），sha256 `3338410464bd…`——与 v6 #1 **逐字节同 sha** → 同一内容，依旧截在首段，无 docs URL |
| 2 | `public_web_fetch https://r.jina.ai/https://enterprise.wikimedia.com/llms.txt` | **200**，bytes 11234，text_len 1800，sha256 `2ff2602c9e48…`（镜像加 Title/Published Time 头，正文同样截 1800）→ 镜像不破截断 |
| 3 | `public_web_fetch https://datasets-server.huggingface.co/info?dataset=Ambrosio1994/wikipedia_structured_contents` | **200**，bytes 2041，text_len 1800：`features` 逐字再见 `name, identifier, version, event, url, date_modified, is_part_of, in_language, …` → 与 v6 README 字段清单**互相印证** |
| 4 | `public_web_fetch https://hf.co/datasets/Ambrosio1994/wikipedia_structured_contents/raw/main/README.md` | **200**，bytes 2055，text_len 1384，sha256 `ec4378db3f45…`（与 v6 同 sha）→ 换镜像不破截断，尾部字段名仍 unknown |
| 5 | `public_web_fetch https://huggingface.co/api/datasets/…` | `global_window_cap`（未取得） |
| 6 | `public_web_fetch https://datasets-server.huggingface.co/first-rows?…` | `host_cooldown`（未取得样本行 → **`version` 取值语义仍 unknown**） |
| 7 | `public_web_fetch https://r.jina.ai/https://datasets-server.huggingface.co/first-rows?…` | **200**，bytes 199415，text_len 1800：可见 `features` 数组头部（`name`,`identifier`,`version`…），**但样本行的 version 值被截在 1800 之外** |
| 8 | 随后 jina 两次（filter / statistics 端点） | 均 `host_cooldown` → 停手 |
| 9 | `public_web_search`（Wikimedia structured contents fields…） | 1 条、postman.com 首页，零相关 | 
| 10 | `sandbox_tool` | 0 线索 |

**本轮取证结论（诚实版）**：官方 `llms.txt` 两次不同路径回执 sha 完全相同、都截 1800 → **1800 字截断是本环境对 web_fetch 的硬上限，不是站点问题**；换镜像无效、换端点换主机可换回一点配额但都截在同一位置。**官方字段字典页仍是 unknown；`version` 的取值语义仍是 unknown**。外部取证线到此**主动收口**（已连推 7 轮，边际收益 <1 条新字段级证据/轮）。

## 二、本轮可复算产出：`field_drift_classifier_v5_wikimedia.py`（9715B, sha `6d706d2d`）

- 分桶（候选语义，**未经官方字典确认**）：
  - **A 身份骨架**（任一差异 = `POLLUTION_CANDIDATE`）：`identifier, url, name, is_part_of, in_language, license`——其中 `license / is_part_of / in_language` 标为**争议位**（页面改许可、并入别册、跨语言迁移时本来就会变），命中时单列 `a_contested_hits` 需人判。
  - **B 活数据**（差 = `LIVE_DATA_DRIFT`）：`description, sections, abstract, main_entity, date_modified, event`。
  - **M 语义待定**：`version`（唯一主问题字段）→ 单列三态判决：
    - `VERSION_CONTENT_COCHANGE`（M 变 + B 变）→ 无判别力；
    - `VERSION_ONLY_DIFF`（M 变、B 不变）→ 支持「schema/格式版本」假说；
    - `LIVE_DATA_DRIFT`（M 不变、B 变）→ 支持「version 不是内容修订号」假说。
  - **U 未知**：13 字段之外的字段（README 截断尾部 unknown）→ `UNDECIDED_UNCLASSIFIED_DIFF`，不冒充结论。
- 保留 v4 全部语义：`same_value_deep`（bool/int 不互等）、D1–D5 五态、rename 候选。

## 三、沙盒实测（`hand.run_sandbox` returncode 0，真实 stdout）

`self_projects/structured_payload_field/v5_wikimedia_short_probe.py`（5281B, sha `83de6c2c`）：

```
coverage {'A': 6, 'B': 6, 'M': 1, 'U': 0}
T1 cochange → VERSION_CONTENT_COCHANGE ✓
T2 version_only → VERSION_ONLY_DIFF ✓
T3 id_changed → POLLUTION_CANDIDATE ✓
T4 D4 → UNDECIDED_PRESENCE_DIFF ✓
T5 self → IDENTICAL ✓
T6 rename → SCHEMA_RENAME_CANDIDATE ✓
T7 unknown_tail → UNDECIDED_UNCLASSIFIED_DIFF ✓
T8 date_only → LIVE_DATA_DRIFT ✓
T9 deep_int_bool → LIVE_DATA_DRIFT ✓
T10 license_contested → (POLLUTION_CANDIDATE, ['license']) ✓
T11 D3 → UNDECIDED_PRESENCE_DIFF ✓
T12 D2 → UNDECIDED_PRESENCE_DIFF ✓
summary: 12/12 passed; cov_U=0
```

对比：v4 桶对 13 字段 `n=13, bucket_counts={'U':12,'A':1}`（v6 §三）；v5 桶 `{'A':6,'B':6,'M':1,'U':0}` → **U 桶 12→0**。

## 四、可立的判断（可证伪）

1. **判据内核已就位**：给定任意两版 Wikimedia Structured Contents 载荷，v5 `compare()` 能给出 6 类判决之一，且对「version 变」这件事**不预设立场**（三种判决都可达）。
2. **主假设（字段版本漂移可被结构化判据识别）仍未被真实数据证成**：缺的是两版真实载荷。证伪条件：若拿到两版载荷后发现 `version` 永远与 `date_modified` 同步变化 → 该项目可改判为「version = 修订号」并结案。
3. **截断上限是环境常数（1800 字）**：跨 5 个不同主机（enterprise / r.jina.ai / huggingface.co / hf.co / datasets-server）回执 text_len 均为 1800 或 1384/1384 同值 → 若要读全文，只能靠「取小端点」，而不是换镜像。
4. **本课题到此收口**：7 轮 / 已验真产物 11 份 / 内部可复算内核 v1→v5 全部通过回归；外部字段字典与 version 语义本轮无新增。**建议结案**，留「待验清单」供日后若有真实载荷再做一次代入。

## 五、待验清单（若日后拿到两版真实载荷，只需做这 3 步）

1. 两版载荷 → `field_drift_classifier_v5_wikimedia.py` 的 `compare(rec1, rec2)` → 看判决属于 6 类中哪一类 + 看 `unclassified`（U 桶字段名，即 13 字段之外的新字段）。
2. 看 `version` 两种取值是否呈现「修订号单调增」形态 → 判 version 语义。
3. 若出现 `a_contested_hits`（license/is_part_of/in_language 变动）→ 手工复核再定是否真污染。
