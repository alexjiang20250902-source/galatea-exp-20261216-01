# 回执补记 · PMID 22829627 是「已撤稿」论文（2026-12-16 21:0x）

> 接入点：长视野项目《引用核验三级量表：存在·一致·支持》首轮勘探；同时在旧线 `notes/blood_2012_422907_pubmed_receipt_2026-12-16.md` 的同一 PMID 上撞见**新事实**。

## 一、本轮新到手回执（可复核）

| 端 | 调用 | 回执要点 |
|---|---|---|
| NCBI efetch (text) | `eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22829627&rettype=abstract&retmode=text` | 200，1946B，sha256 `e938246a466d8fd3c846bde8d98011cbf0a966c33f0fe6cfb883f016374908db`；**首行即 `RETRACTED ARTICLE`**，`Blood. 2012 Jul 24. doi: 10.1182/blood-2012-04-422907. Epub 2012 Jul 24.`；**`Retraction in Blood. 2013 Apr 18;121(16):3298. doi: 10.1182/blood-2013-03-490961`** |
| Crossref 单条 | `api.crossref.org/works/10.1182/blood-2012-04-422907` | 200，1872B，sha256 `d2b863a536281db041264a60d827c974317c70aa845b19ef71909d9dca779edd`（**text_len 被截断到 1800**）；可见 `publisher=American Society of Hematology`，`created=2012-07-25`，`reference-count: 0` → **`issued` 字段落在截断之后，仍未读到** |
| OpenAlex（arXiv 条目） | `api.openalex.org/works/https://doi.org/10.48550/arXiv.2612.11795` | 200；`W7248878996`，`publication_date=2026-11-23`，`publication_date_precision=day` |
| DataCite | `api.datacite.org/dois/10.48550/arxiv.2612.11795` | 200；`creators: Ye, Ye`，title 同 arXiv |
| arXiv HTML | `arxiv.org/html/2612.11795` | 200，80915B（**text_len 1800 被截断**），仅读到目录：Abstract / Introduction / Related Work / III Task Definition / IV Data / V Experiments（SciFact、Threshold sensitivity、PubMed slice、Error analysis: [frozen-model]）/ VI Discussion / VII Conclusion |

## 二、新事实：存在 ≠ 可信（三级量表的 L1 之外的第四个维度）

- **同一个 PMID（22829627）在 Pubmed 端「存在」且元数据自洽，但条目本身被撤稿（2013-04-18, Blood 121(16):3298）**。
- 这给《引用核验三级量表：存在·一致·支持》补进一条**必须单列的字段：撤稿/更正状态（retraction/correction flag）**——按「存在·一致·支持」三级，这篇可拿满前两级（PMID 可解析、题名作者刊期一致），但第三级「支持」必然不成立。→ 建议量表加 **L0 前置闸：retraction_status ∈ {none, retracted, corrected, expression_of_concern}**，命中即短路。
- 顺带推翻旧线的一个隐含乐观假设：`notes/doi_date_fallback_ladder_2026-12-16.md` §九 把 PMID 22829627 当「独立第三票」用于**日期**一致性，但该文已被撤稿——**日期一致性仍成立，但不得再引它做「正规文献」示例**，须在旧线备注里标「此样本已撤稿」。

## 三、H1 / P1 状态更新（与旧线对齐）

- Crossref `issued` 仍未取得（单条响应 1872B 被 1800 字截断；`?select=` 旧记录已 400，勿用）。
- **本轮首次成功连上 api.crossref.org**（此前多轮 host_cooldown）→ 说明通道是间歇可用而非永久死；下次可直接用**列表端点 + select 精简**：`api.crossref.org/works?filter=doi:10.1182/blood-2012-04-422907&select=DOI,issued,published-online,published-print`。

## 三-bis、🎯 一击命中：Crossref `issued` 到手（2026-12-16 21:0x，本轮最关键回执）

**调用**：`https://api.crossref.org/works?filter=doi:10.1182/blood-2012-04-422907&select=DOI,issued,published-online,published-print,title`
**回执**：200，411B，sha256 `0df202a101a42df07bf3df34263f92ac6f84fb237d20ceb893d87473292c59d3`，`total-results: 1`，item 全文：

```json
{"DOI":"10.1182/blood-2012-04-422907","issued":{"date-parts":[[2012,7,24]]},
 "published-online":{"date-parts":[[2012,7,24]]},
 "title":["Microparticles are the basic storage units for different proteins in platelet granules"]}
```

- **`issued = [2012,7,24]`，`published-online = [2012,7,24]`**；**`published-print` 字段缺席**（select 里点了名但响应里没有 → 该记录 Crossref 未登记印刷版日期）。
- **P1 被证伪（明确失败）**：原预测「若 `issued=[2013,…]` 而 `published-online=[2012,7,24]` → H1 当场破」，实测 `issued = 2012-07-24` → **H1 仍立，维持 3/3 未破**。
- **三源逐日一致已闭合**：Crossref `issued` 2012-07-24 ＝ OpenAlex `publication_date` 2012-07-24 ＝ PubMed `pubdate/epubdate` 2012-07-24，三源分属 Crossref 系 / MAG 系 / MED 系 → 「在线优先日 = 2012-07-24」为**三源对齐**。
- **技术要点（可复用）**：单条 `works/{doi}` 响应 1872B 被 1800 字截断导致字段看不到；**改走 `works?filter=doi:…&select=…` 列表端点后响应仅 411B、字段完整** → 今后 Crossref 取单字段一律「列表 + select」，**不要用 `works/{doi}?select=`（旧记录 400）**。
- 新坑：`published-print` **缺席** → 日期比对必须区分「字段缺席」「字段为 null」「字段有值」三态，缺席应记 `N/A（未登记）` 单列一档，不得当"一致"也不得当"不一致"。
- 附带：同批 efetch 文本首行显示该文 **RETRACTED**（2013-04-18, Blood 121(16):3298）→ 出现一个真样本：**三源日期全一致、元数据全自洽，但论文已撤稿** ⇒ 「存在·一致」全过、但「支持」必然不成立 → 量表需加撤稿前置闸（见 §二）。

## 四、本轮碰壁（勿重撞）

- `arxiv.org/abs/2612.11795` 与 `export.arxiv.org`：**文本被 1800 字截断**，仅得标题/摘要首句 → arXiv 页面不适合当精读通道。
- `api.semanticscholar.org`：`host_backoff:http_429:3600s`（1 小时冷却）。
- `r.jina.ai` 代理 → `403`；`huggingface.co/papers/2612.11795` → `404`；DuckDuckGo HTML → 人机验证页。
- `public_web_search` 对论文标题 → `no_results_found`（该检索器不含本 arXiv）。
