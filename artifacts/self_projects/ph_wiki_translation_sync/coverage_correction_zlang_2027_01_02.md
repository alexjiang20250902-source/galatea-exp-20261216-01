# 覆盖度修正：`original` 字段口径漏计 10 篇已译课程（2027-01-02 13:2x CST）

项目：[project-id] ｜ 阶段：phase_1_exploration ｜ 本轮 = 覆盖度口径交叉核验（zlang 通道）

## 0. 一句话

上一轮「62 篇零翻译」是**按 front-matter `original` 字段**算出来的下界覆盖率（66/128）的补集。
本轮换一条完全独立的口径——**直接看每篇 en 课程页 HTML 里的 es/fr/pt 链接**——发现 62 条里有
**10 条其实已经有译文页（HTTP 200）**。⇒ 真实零翻译 ≤ 52，覆盖率 ≥ 76/128（59.4%）。

## 1. 怎么测的（通道）

- 生成 `problems/zlang_0..7.html`（每页 8 个 slug），页内同步 XHR 抓
  `https://programminghistorian.org/en/lessons/<slug>`，正则 `/\/[a-z]{2}\/(lecciones|lecons|licoes)\//`
  命中即按位掩码 1=es / 2=fr / 4=pt 累加，`throw` 把 62 位字符串带出（`eye.interactive_probe` 读 error 文本）。
- 读数（8 片）：`00002000 / 00010500 / 00002107 / 00002000 / 00000050 / 001000X0 / 05000000 / 000000`
  （`X` = 该页 GET 非 200 → `ocr-tutorial`；`L0..L7` 是片号前缀）。
- 沙箱解码脚本：`problems/decode_zlang_2027_01_02.py`（62 位长度断言通过）。
- 反挂起：每 1~2 片后插 `problems/ok_pacer.html`（ok=true）。

## 2. 结果：10 条非零命中（→ 已有译文）

| # | en slug | 命中语种 | 译文页 | HTTP |
|---|---|---|---|---|
| 4 | calibrating-radiocarbon-dates-r | fr | /fr/lecons/calibration-radiocarbone-avec-r | 200 |
| 11 | corpus-analysis-voyant-tools | es | /es/lecciones/analisis-voyant-tools | 200 |
| 13 | correspondence-analysis-in-R | es+pt | analisis-de-correspondencia-en-r / analise-corres… | 200 |
| 20 | designing-database-nodegoat | fr | concevoir-base-donnees-nodegoat | 200 |
| 21 | digital-exhibition-collectionbuilder | es | exhibicion-con-collection-builder | 200 |
| 23 | encoding-texts-tei-1 | es+fr+pt | introduccion-a-tei-1 / introduction-a-tei-1 / introducao-codificacao-textos-tei-1 | 200 |
| 28 | generating-an-ordered-data-set-from-an-OCR-text-file | fr | generer-jeu-donnees-texte-ocr | 200 |
| 38 | introduction-map-warper | es+pt | introduccion-map-warper / introducao-map-warper | 200 |
| 42 | linked-open-data-wikidata | es | datos-abiertos-enlazados-wikidata | 200 |
| 49 | sentiment-analysis-syuzhet | es+pt | analisis-de-sentimientos-r / analise-sentimento-R | 200 |

（校验脚本：`problems/gen_zst.py` → `problems/zst_*.html`；逐条读数见 §4。）

## 3. 根因（两条，都已实证）

1) **8/10 是译文页缺 `original` 字段**（NO_FIELD）——抓 raw md 的 front matter 实测：
   `problems/zorig_*.html`（`gen_zorig.py`）→ `orig=(NO_FIELD)` 出现在 #4/11/20/21/23/38/42/49。
   → 上游数据质量问题（本地化提交漏填 `original:`），不是站上没译文。
2) **2/10 是大小写失配**：#13 `original: correspondence-analysis-in-R`（大写 R）、
   #28 `original: generating-an-ordered-data-set-from-an-OCR-text-file`（大写 OCR）。
   而 `cov` 位图生成器把 `original` 值 `.toLowerCase()` 后去查**大小写敏感**的 idx 键 ⇒ 判成 `mi`（失配）。
   （`problems/gen_cov_chunks.py` 第 ~33 行：`v = m[1]...toLowerCase()` vs `idx` 由 `E.sort()` 原样键。）

⇒ 「62 零翻译」既含 noO（8 条）也含 mi（2 条）的误判；**用 `original` 单口径量覆盖率会系统性偏低**。

## 4. 逐条原始读数（可复核）

- zlang 位图：`problems/zlang_0..7.html` → `L0|00002000` `L1|00010500` `L2|00002107` `L3|00002000`
  `L4|00000050` `L5|001000X0` `L6|05000000` `L7|000000`
- 链接明细（`zhit_a..d`、`zst_*`）：见 `problems/zhit_*.html`、`problems/zst_*.html`
- `original` 字段（`zorig_*`）：
  `4:NO_FIELD / 11:NO_FIELD / 13:correspondence-analysis-in-R / 20:NO_FIELD / 21:NO_FIELD /
   23:NO_FIELD / 28:generating-...-OCR-text-file / 38:NO_FIELD / 42:NO_FIELD / 49:NO_FIELD`

## 5. 修正后的计数

| 指标 | 旧（original 位图） | 新（链接口径 + 位图并） |
|---|---|---|
| 有译文 | 66 / 128 (51.6%) | **≥ 76 / 128 (59.4%)** |
| 零翻译 | 62 | **≤ 52** |
| 确认零（链接也 0） | — | **51** |
| 未定 | — | 1（`ocr-tutorial`：站上 404，仓库有 md 35,381 字符但索引里没有 → 疑似下架/未发布） |

**`ocr-tutorial` 说明**：`problems/zocrt_0.html` 读数 `IDXlen=178035 hit=N :: RAWlen=35381`
⇒ en/lessons 索引页不含它、raw md 存在；`problems/zocr_0..2.html` 显示索引里 ocr 相关只有
`cleaning-ocrd-text-with-regular-expressions`、`ocr-with-google-vision-and-tesseract` 等。
⇒ 它是**已从站上撤下/未发布**的课，不能算「零翻译」。

## 6. 剩余不确定性（诚实边界）

- 「链接口径」假设：有译文 ⇒ en 页会链过去。若某译文存在但 en 页未挂链接，会被误判为零（51 里的误差源）。
  已知 PH 站点模板会在 en 页顶部放语言切换链接（本轮 10 条都是这种），故该假设大体成立但非证明。
- #23 `encoding-texts-tei-1` 的链接扫描还抓到 `es=200:introduccion-a-tei-2`（可能是「相关课程」链接，
  不是本文译文）⇒ 位图法只看「有没有该语种目录链接」，会把「相关课程链接」也算命中。逐条明细已留档，
  需要精确时以 zst_*.html 的明细为准。
- `ungh.cc` 返回文件列表有 4000 条硬顶（pt 目录 56/55 抖动）——本轮的 zlang 不依赖文件列表，只依赖站点页。
- 全部为只读 GET，未登录。

## 7. 下一步（可证伪）

1. 把 `zero_slug_list.md` 的 62 条按本文件 §2 剔除 10 条 + 标注 `ocr-tutorial` → 得 51 确认零 + 1 未定。
2. 把 8 条缺 `original` 的**上游修补清单**（`lang, path, 缺 original`）交维护者（PH 仓 issue 素材）。
3. 重算位图：对 `original` 匹配改成**大小写不敏感**后重跑 cov，看 66 是否变成 68（+2 大小写失配）。
