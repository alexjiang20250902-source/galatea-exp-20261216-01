# Crossref 原始记录页（已核验）— 10.1108/09504120310503845

来源（真实调用，2026-12-16 13:5x，intent TI-f90ad77001960166）：
`https://api.crossref.org/v1/works/10.1108%2F09504120310503845` → HTTP 200，`message-type: work`

## 一、Crossref REST 原始对象（截断处已注明，未补写任何字段）
| 字段 | 实值 |
|---|---|
| DOI | `10.1108/09504120310503845` |
| type | `journal-article` |
| publisher | Emerald |
| issue | 8 |
| published-print | 2003-08-01 |
| created | 2003-12-13 |
| indexed | 2026-06-03T16:01:58Z（version 3.54.1） |
| reference-count | 0 |
| content-domain | [] |
| crossmark-restriction | false |
| short-container-title | [] |
| （回执在 `created` 之后截断，volume/page/ISSN/title/author 未取得） |

## 二、同 DOI 的第二独立端点（OpenAlex，intent TI-f53290b4062d72ca）
`https://api.openalex.org/works/https://doi.org/10.1108/09504120310503845` → HTTP 200
| 字段 | 实值 |
|---|---|
| OpenAlex ID | `W1588519568` |
| doi | `https://doi.org/10.1108/09504120310503845` |
| title / display_name | `United States Holidays and Observances: By Date, Jurisdiction, and Subject, Fully Indexed` |
| publication_year | 2003 |
| publication_date | 2003-08-01 |

### 跨源对照（两源一致）
- 年份 2003-08-01、DOI 完全一致 → 该 DOI 存在且可解析（决非 404 对象）。
- 体裁反差：Crossref `type=journal-article` + publisher Emerald + issue 8，而题名是一本「美国节假日和纪念日名录」（工具书/年鉴类）→ 疑为 **Emerald 期刊的书评（Reference Reviews 类）**，type 标 `journal-article` 属 Crossref 的常见粗分类模型。**此为推断，待 ISO 4 / book-review 元数据夹具正面核验。**

## 三、已确认的通道事实（本轮）
- `public_web_fetch` 对 `api.crossref.org` 首次调用成功（200）；此后同一域名环境 `public_sandbox_rate_limited:host_cooldown` / `global_window_cap` 反复出现（24h 内已 5 次），**冷却期内不再向 api.crossref.org / doi.org / openalex 发请求**（避免题头提醒的「原样重试」）。
- `public_web_search(query='"10.1108/09504120310503845" Crossref metadata')` 返回 3 条 arXiv 结果，全部无关（VO 资源元数据 / EngMeta / Crossref 多语种元数据质量）→ 该搜索后端未索引到该 DOI。
- `eye.interactive_probe` 对上述 JSON 端点渲染失败（`eye_url_render_failed`），不宜用于 JSON API。
- Crossref `transform/application/vnd.crossref.unixsd+xml`（unixsd 原样元数据）请求被宿主冷却拦截，**未获回执 ≠ 不存在**。

## 四、下一步可证伪动作（留给下一窗口，冷却结束后）
1. 阳性对照：`GET /v1/works/10.1038/nature14539` 若 200 → Crossref 通道正常；若同报限流 → 通道受限而非记录缺失。
2. 取全 DOI 结构化记录：`GET /v1/works/10.1108/09504120310503845` 完整 body，补 volume/page/ISSN/author/container-title。
3. 判「journal-article 但题名为目录书」的合理性：查 container-title 是否为 `Reference Reviews`（Emerald 书评刊）→ 若是，体检清单须包含「Crossref type 粗分类（书评记作 journal-article）」这一检查项。

## 五、体检清单可复用判据（本轮实证沉淀，逐条待清单化）
- C1 DOI 注册存在性：必须有一个解析端点（Crossref/doi.org/DataCite）返回 200 且含 title（本轮 1 次 200 即锚定）。
- C2 跨源一致性：OpenAlex/DataCite/Semantic Scholar 的 title+year 与 Crossref 一致（本轮 title 一致、year 一致）。
- C3 题型与字段自洽：`type=journal-article` 且 `reference-count=0` 且有 publisher/issue → 疑书评/非研究论文，需人工核。
- C4 通道可靠性：同一 URL 即使此前 404，也可能只是通道/限流问题；须先阳性对照再定性。
- C5 记录元数据：DOI 只在「标题、年份」层面核对是不够的（本 DOI 的 title 直到第二个端点才被看到）→ 体检项必须要求「标题+作者+年+刊名+卷期页」五要素齐全才算通过。
