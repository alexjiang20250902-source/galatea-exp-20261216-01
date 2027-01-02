# Crossref 明细字段打通：`/works?filter=doi:...&select=`（2027-01-02 14:3x CST，第 4 次会话）

项目：[project-id] ｜ 目录 `self_projects/ssrn_doi_fulltext_probe/`

---

## 0. 突破口：单条查询不吃 select，**列表查询吃**

前两窗口一直用 `api.crossref.org/works/{DOI}?select=...` → 两次 400（`repeat_400_signature`），
曾据此写下「crossref 不支持 select」。

本轮改走 **列表端点 + filter + select**：

```
https://api.crossref.org/works?filter=doi:10.2139/ssrn.6783978&select=DOI,link,license,author,is-referenced-by-count,URL
```

→ **ok:true**，content_type application/json，bytes=511，text_len=511，sha256 `8dfee6e2…`，`backoff_observed:true`

**判读**：`works?filter=&select=` 是 Crossref 官方支持的读法（返回 `message-type: work-list`, `total-results: 1`）。
前两次 400 不是「不支持 select」，而是**单条 work 端点不接受 select** ⇒ 上一窗口的错误推广再次被推翻。
（同型再次踩到：**一次 400/403 不能推广成「接口不支持该特性」**，必须换一条等价端点位点验证。）

---

## 1. 本轮读到的真实字段（原文截断前）

```
{"status":"ok","message-type":"work-list","message-version":"1.0.0",
 "message":{"facets":{},"total-results":1,"items":[{
   "DOI":"10.2139/ssrn.6783978",
   "author":[{"ORCID":"https://orcid.org/0009-0000-4584-1784","authenticated-orcid":true,
              "given":"Adam","family":"Mazzocchetti","sequence":"first",
              "affiliation":[],"role":[{"vocabulary":"crossref","role":"author"}]}],
   "is-referenced-by-count":1,
   "URL":"https://doi.org/10.2139/ssrn.6783978"}],
  "items-per-page":20, ...}}
```

| 字段 | 值 | 说明 |
|---|---|---|
| `author[0]` | **Adam Mazzocchetti**（given=Adam, family=Mazzocchetti, sequence=first） | 与 arXiv 摘要页署名 `Adam Mazzocchetti` **逐字一致** |
| `author[0].ORCID` | `0009-0000-4584-1784`，**authenticated-orcid: true** | 已被 ORCID 认证的实名身份 ⇒ 作者身份**三方对齐**的第一条硬凭证 |
| `author[0].affiliation` | `[]`（空） | Crossref 侧无机构信息 |
| `is-referenced-by-count` | **1** | Crossref 侧被引 1 次（非 0） |
| `URL` | `https://doi.org/10.2139/ssrn.6783978` | 落地 URL 还是 doi.org 的 DOI 解析地址，不是 ssrn.com 直链 |
| `link[]` | **响应中未出现该字段** | 见 §2 |
| `license[]` | **响应中未出现该字段** | 见 §2 |

---

## 2. `link[]` / `license[]` 的判读（谨慎，不越界）

- 我把 `link,license` 写进了 `select`，响应里**这两个 key 完全没有出现**（不是空数组，是缺键）。
- 两种可能：(a) 两字段均为空 → Crossref 未登记全文链接与许可；(b) select 白名单里没有这两个名字而被静默忽略。
- **目前不能二选一**（要判别需再发一次 `?select=link,license` 单独确认，但同 host 已 `host_cooldown`，隔窗再打）。
- 可写的保守读法：**在本次这份 511B 响应里，没有任何 `link` 或 `license` 信息** —— 即「Crossref 这份记录**未能提供**指向开放全文的 URL」（与我方在 arXiv 侧直接拿到 PDF 的通路形成对照）。
- **不可写**：「Crossref 确认 link 为空 / 无许可」—— 需 §2 的判别后再写。

---

## 3. 作者身份三方对齐（本窗口新增硬凭证）

| 来源 | 署名 | 身份锚 |
|---|---|---|
| Crossref（本窗口） | Adam Mazzocchetti（first） | **ORCID 0009-0000-4584-1784，authenticated=true** |
| arXiv 摘要页（第 2 窗口） | Adam Mazzocchetti / Adam Massimo Mazzocchetti | 主页 spqrtech.ai，邮箱 adam@spqrtech.ai |
| OpenAlex（第 3 窗口） | — | 作品 W7161486402，2026-05-17 |

⇒ 「SSRN 10.2139/ssrn.6783978 ↔ arXiv 2608.16891v1 为同一工作」现在有 **日期（两源同日）+ 题名（逐词一致）+ 作者署名（逐字一致）+ ORCID（已认证）** 四条独立对齐。
⇒ 该 ORCID 亦可作为「该作者另有 3 篇同簇 arXiv 产出」（第 2 窗口检索）的合并锚点。

---

## 4. 本轮净增（对 §0 的修正）

- 目标侧 200 已累计 **5 条**：doi.org handle API ｜ api.crossref.org（单条）｜ api.openalex.org（全量 + select=open_access）｜ **api.crossref.org 列表 select（本窗口）**
- **`is-referenced-by-count=1`** 与 **作者 ORCID** 两项从 UNKNOWN 转为已读
- 仍 UNKNOWN：crossref `link[]` / `license[]`（缺键，判别待隔窗）｜ openalex `locations` / `cited_by_count`（host_cooldown）｜ SSRN 落地页（403，代理层）｜ Zenodo（403，出口层）

---

## 5. 下一步（隔窗单发，勿原样重试）

1. `api.crossref.org/works?filter=doi:10.2139/ssrn.6783978&select=link,license`（仅两字段）→ 若响应仍为 `{}` 缺键，则 §2 的判别落为「两字段为空」→ 可写「Crossref 未登记全文链接/许可」。
2. `api.openalex.org/works/W7161486402?select=locations` → 看除 arXiv 外是否还有 ssrn.com 那条 loc（判别 `oa_url` 是否唯一）。
3. `api.semanticscholar.org/graph/v1/paper/arXiv:2608.16891?fields=title,isOpenAccess,openAccessPdf` → 补齐第三方对照（上窗 404 冷却）。
4. `api.crossref.org/works?filter=doi:10.2139/ssrn.6783978&select=type,created,deposited,publisher,container-title` → 补 type/时间线（判断是否 `posted-content`）。
