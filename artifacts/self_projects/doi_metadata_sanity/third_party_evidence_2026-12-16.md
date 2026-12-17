# 第三方端点补充实证 — 10.1108/09504120310503845

补记时间：2026-12-16 15:1x（本轮新增，均为真实工具回执）

## 一、Semantic Scholar Graph API（HTTP 200，intent TI-f3938d0eff96e52e）
端点：`https://api.semanticscholar.org/graph/v1/paper/DOI:10.1108/09504120310503845?fields=title,venue,year,authors,journal,publicationTypes,externalIds`

| 字段 | 实值 |
|---|---|
| paperId | f18a76126d73fc88952dbc6cb2e21eb88c712b77 |
| externalIds | MAG 1588519568；DOI 10.1108/09504120310503845；CorpusId 153510362 |
| title | United States Holidays and Observances: By Date, Jurisdiction, and Subject, Fully Indexed |
| year | 2003 |
| venue | ""（空） |
| journal.name | ""（空） |
| journal.volume | **17** |
| journal.pages | **23-24** |
| publicationTypes | null |
| authors | M. Millet |

## 二、本轮其他通道回执（真实失败，非「不存在」）
- Crossref（当前时刻）：`api.crossref.org/v1/works/10.1108/...?select=...` → `public_sandbox_rate_limited:host_cooldown`。
- 阳性对照（15:0x）：`api.crossref.org/v1/works/10.1038/nature14539` → **200**（reference-count=103, issue 7553, publisher Springer）→ Crossref 通道可用，失败属限流而非记录缺失。
- OpenAlex：`W1588519568?select=title,authorships,...` → 200，返回 title+第一作者 Michelle S. Millet（University of Montana）；二次请求 `?select=biblio,...` → host_cooldown（未取得 biblio）。
- doi.org Handle API：`global_window_cap`（未取得）。
- `hand.run_sandbox check_doi_record.py`：仍报 `init_sys_streams: Bad file descriptor` → 脚本未获运行实证，不称「已实测」。

## 三、由此可下的结论（可证伪）
1. **C2 五要素**：现得 title ✓、author ✓（Millet）、year 2003 ✓、volume 17 ✓、page 23-24 ✓；**container-title 仍缺**（三源均为空或未取到）。
   → C2 从 partial 升为「五要素中四项 + 卷页已得，仅刊名待核」。
2. **C5 类型可疑**：volume 17 + pages 23-24（仅 2 页）+ 题名为工具书 + reference-count=0 → 强支持「**书评（book review）被 Crossref 粗分类为 journal-article**」。
3. **H1 支持度**：Semantic Scholar journal.name 为空，未直接核实为 *Reference Reviews*；但「Emerald + volume 17 + 2003 + 2 页书评」与 Reference Reviews 的卷期版式相符——**仍属推断，未取得正面证据**。
4. 新的可执行假说：
   - H4：该记录在 Crossref 的 `container-title` 字段确为 `Reference Reviews`（需冷却后 select 单字段核）。
   - H5：书评类记录普遍 `page` 跨度为 1–3 页且 `reference-count=0` → 可作自动筛查启发式（需多例样本才能立论）。

## 四、下一窗口最小可证伪动作（≤3 次请求预算）
1. `public_web_fetch("https://api.crossref.org/v1/works/10.1108/09504120310503845?select=container-title,volume,page,ISSN")`（4 字段，避开 400 风险；冷却≥30 分钟后）。
2. 取 OpenAlex `biblio` + `primary_location.source.display_name` 单字段确认刊名。
3. 若两源都证 container-title = Reference Reviews → 在 CHECKLIST 增「Crossref type 粗分类：书评/社论记为 journal-article」检查项并给 C6 判据。

## 五、15:2x 回执：H1/H4 获正面证据（OpenAlex）

| 项 | 值 |
|---|---|
| 调用 | `public_web_fetch("https://api.openalex.org/works/W1588519568?select=biblio,primary_location")` |
| intent_id | TI-396ae2cc5db565ee ｜ bytes 932 ｜ sha256 5d4181996934e75fe905a26ec0b612d36a9949cd2f3b6bdcbdad14a0c77085b9 |
| 字段原值 | `biblio={volume:"17",issue:"8",first_page:"23",last_page:"24"}`；`primary_location.source.display_name="Reference Reviews"`；`issn_l="0950-4125"`；`issn=["0950-4125","1758-7697"]`；`id="https://openalex.org/S4210172897"` |

**判决**：H1 成立——container-title = *Reference Reviews*（Emerald 书评刊），ISSN 0950-4125 / 1758-7697。
C2 五要素齐（title/author/year/container-title/volume+page）→ 由 partial 升 pass；C6 由「待核」改 manual_review（书评被记为 journal-article）。
同轮 `public_web_fetch(api.crossref.org ... select=container-title,volume,page,ISSN)` → `proxy_http_error:400`（intent TI-f93449b8157b816b）→ Crossref 侧该 select 组合仍 400，**不改判**，container-title 以 OpenAlex 回执为准。
