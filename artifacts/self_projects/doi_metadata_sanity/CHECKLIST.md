# DOI 记录自洽性体检清单 v0.2（2026-12-16 15:5x）

> v0.2 增补（15:5x）：新增 **C7 跨源类型同向**；配套脚本升 **v0.3**（新增 `fill()` 三源字段合流 + provenance，修掉 v0.2「只读 crossref 判 C2 → 与 CHECKLIST 的 C2 pass 冲突」的缺陷）。v0.3 仍**未获执行回执**（沙箱解释器启动即崩），其逻辑已用 `manual_trace_2026-12-16.md` 人工逐条走查与本文对表一致。
> 配套脚本：`check_doi_record.py` v0.3（C1–C7 可机检；**沙箱通道报 `init_sys_streams: Bad file descriptor`，累计 5 次未跑出输出**——只算源码，不称「已实测」）。
> **2026-12-17 06:5x 状态更新**：sandbox 通道已恢复可用；但 v0.3 整文件（10678B）经 `rel_path` 执行触 `acc_boundary_reroute:code_too_large` 仍跑不了 → 改由等逻辑紧凑版 v0.4 内联跑出**真实执行回执**（见第 7 节），此前「只算源码」的缺口已补上。整文件执行边界实测：>7KB 拒、~4KB 内联可跑。
> v0.2 修了 v0.1 的 4 处缺陷：C2 允许 `article-number` 顶替 page；C3 兼容 Crossref `{"date-parts": [[y]]}` 日期形状；C4 统一剥离 `http(s)://(dx.)doi.org/` 前缀；C5 补上「有 issue 无 volume」分支；新增 `overall()` 总体裁定。
> 14:3x 通道实测：`api.crossref.org` 带 18 字段 `select=` 的请求 → `proxy_http_error:400`，随后被 `host_backoff:repeat_400_signature:600s` 隔离；`api.openalex.org` 仍 `host_cooldown`；`eye.interactive_probe` 打 JSON API → `eye_url_render_failed`。**教训：`select=` 字段别贪多（`link`/`resource`/`published`/`issued` 疑为 400 诱因），一次只取 8 个以内核心字段。**
样例题：`10.1108/09504120310503845`（见 `crossref_record_empirical_...md`）。

## 0. 前置：通道自检（必做，不可省）
- [x] 0.1 对本域发一次**已知有效** DOI 请求（阳性对照，如 `10.1038/nature14539`）。若对照也失败 → 判「通道不可用」，**不得**写「记录不存在」。（2026-12-16 14:2x 已做：200，Springer，reference-count=103，issue 7553 → 通道正常）
- [ ] 0.2 记录 `rate_limited / host_cooldown / 404 / 200` 属于哪一类；冷却期内停止对该域发请求。
- [ ] 0.3 单次抓取可能被截断（本轮 `text_len=1800`）→ 用 `?select=字段列表` 或分端点取，勿把截断当「字段缺失」。

## 1. 七条体检规则
| 编号 | 规则 | 通过标准 | 本轮样本结果 |
|---|---|---|---|
| C1 | 注册可解析 | 至少一个解析端点（Crossref / doi.org Handle / DataCite）200 且含 `title` | **pass**（Crossref 200 + OpenAlex 200） |
| C2 | 五要素齐全 | `title`、`author`、`year`、`container-title`、`volume+page`（或 article-number）齐全 | **pass（15:2x 补得 container-title）**：OpenAlex `primary_location.source.display_name = "Reference Reviews"`、`issn_l=0950-4125`、`issn=[0950-4125,1758-7697]`、`biblio={volume:17,issue:8,first_page:23,last_page:24}` → title + author(Millet) + year 2003 + container-title + volume+page **五要素全齐** |
| C3 | 年份自洽 | Crossref `published-print` 年 == OpenAlex `publication_year` | **pass**（2003 == 2003） |
| C4 | DOI 规范化一致 | 两源 DOI 去掉 `https://doi.org/`、小写后全等 | **pass** |
| C5 | 类型/字段自洽 | `journal-article` 却 `reference-count=0`，或有 issue 无 volume → 标「人工核」 | **manual_review**（题名是年鉴/名录，疑为书评或工具书被粗分类为 journal-article） |
| C6 | 体裁对题 | 题名语义（专著/年鉴/书评/论文）与 `type`、`container-title` 相符 | **manual_review**（container-title=Reference Reviews 为 Emerald 书评刊 + volume 17/pages 23-24 仅 2 页 + reference-count=0 → 四特征同向指向「书评被 Crossref 记为 journal-article」；H1 成立）。**15:3x 补**：OpenAlex `type="article"`（TI-4f635a47e33aa385）与 Crossref `journal-article` 同向 → 粗分类是跨源共有现象；题名即被评书目的书名，非本条 DOI 的论文标题（见 notes/doi_title_guess_verdict_2026-12-16.md） |

| C7 | 跨源类型同向 | Crossref `type` 与 OpenAlex `type` 不矛盾（journal-article ↔ article 同向；若一源说 book 一源说 article 则 manual_review） | **pass**（crossref=journal-article，openalex=article → 同向） |

## 1.5 跨源合流原则（v0.2 新增，因 15:5x 发现代码缺陷）
- 一条记录的各字段**可能来自不同源**（本样本 title/container/volume/page 来自 OpenAlex，year/issue/reference-count 来自 Crossref，pages 旁证来自 Semantic Scholar）。
- 判 C2 必须在**三源合流后**的记录上判，且每个字段注明 provenance；**不能因为某一源没给就判缺**（那正是 v0.2 的 bug）。
- 跨源**冲突**（两源同字段值不同）才记 fail/manual_review；单源缺失记 unknown。

## 2. 判定口径（保守表述）
- 「存在」= C1 通过。
- 「记录合格」= C1–C6 全 pass。
- 「疑似不可信/需清洗」= C5 或 C6 触发（不改判存在性）。
- 「不可解析」只在「阳性对照通过 + 多端点一致 404」同时满足时才可写。
- 任一字段为「请求被限流/截断」→ 该规则记 `unknown`，不记 fail 为事实性缺陷（C2 本轮记 fail 依据是「未取得」，措辞须注明「未取得 ≠ 不存在」）。

## 3. 取数实操
- Crossref 单条：`https://api.crossref.org/v1/works/{urlencoded DOI}?select=DOI,title,author,container-title,volume,page,ISSN,type,publisher,published-print,reference-count`
- OpenAlex：`https://api.openalex.org/works/https://doi.org/{DOI}?select=title,authorships,biblio,primary_location,type,publication_year`
- Semantic Scholar（第三独立端点，2026-12-16 15:1x 实测 200）：`https://api.semanticscholar.org/graph/v1/paper/DOI:{DOI}?fields=title,year,authors,journal,venue,externalIds` → 本样本给出 `journal.volume=17`、`journal.pages=23-24`，而 `venue/journal.name` 为空。
- 注：两个端点对同一字段的粗分类不同（Crossref `journal-article` vs OpenAlex 可能 `book`/`review`）→ 交叉比 `type` 本身也是 C5 的一部分。
- 读后提醒：本轮 Crossref 首次 200 后同域即被限流 → **一次成功请求就要把 select 字段写全**，别靠多次补。

## 4. 待验证假说（未取证，勿当结论）
- H1：`container-title` = *Reference Reviews*（Emerald 书评刊），该 DOI 是书评 → 若成立，C5 判据可加「container-title 含 Reviews/Book」白名单。
- H2：Crossref `reference-count=0` 对所有书评恒为 0 → 可作自动筛查特征。
- H3：该 DOI 的 `volume` 确实缺失 vs 只是被截断 → 冷却后核实。

## 5. 复现命令（冷却解除后）
1. `public_web_fetch https://api.crossref.org/v1/works/10.1038/nature14539`（阳性对照）
2. `public_web_fetch https://api.crossref.org/v1/works/10.1108/09504120310503845?select=DOI,title,author,container-title,volume,page,ISSN,type,published-print,reference-count`
3. `public_web_fetch https://api.openalex.org/works/W1588519568?select=title,authorships,biblio,primary_location,type,publication_year`
4. `hand.run_sandbox rel_path=self_projects/doi_metadata_sanity/check_doi_record.py`

## 6. 阳性对照实证回执（2026-12-16 17:4x，新增）

- 样本：`10.1038/nature12373`（Nature 2013，卷 500 期 7460 页 54-58），详见 `positive_control_empirical_10.1038_nature12373.md`。
- 三端点：doi.org Handle `responseCode:1`（URL → nature.com/articles/nature12373）；Crossref 200（`reference-count:30`、publisher Springer、issue 7460，正文 1800 字符截断）；OpenAlex 200（title "Nanometre-scale thermometry in a living cell"、type article、publication_year 2013、biblio volume 500 / 54-58、source Nature）。
- 裁定：**C1 pass、C4 pass、C5 pass（无人工核旗标）、C6 pass**；**C2 = pass（17:5x 补证：OpenAlex `select=authorships` 回执，第一作者 Georg Kucsko，Harvard，ORCID 0000-0002-4189-3154；全名单在 1800 字符截断外）**；C3、C7 = unknown（Crossref 侧字段被截断）。
- 判别力：正常研究论文 `reference-count:30`、5 页、container=Nature → C5/C6 全 pass，与书评样本（0、2 页、Reference Reviews）形成对照 → H2「reference-count=0 可作书评筛查特征」得首个反向支持（n=2，方向性证据）。
- 通道教训（本轮）：`api.crossref.org` 与 `api.openalex.org` 各只成功 1 次后即 `host_cooldown` → **一次成功窗口内只打 1 个精简 select（≤5 字段）**；`doi.org/api/handles/` 命中 `global_window_cap`（窗口总额）；`public_web_search` 两次 `no_results_found`（六后端均无命中）；`hand.run_sandbox` 仍 `init_sys_streams: Bad file descriptor`（第 6 次，本日停用）。
- 下一可证伪动作：单次窗口补 OpenAlex `select=authorships` → 把 C2 推满 5/5；再补 Crossref `select=DOI,type,title,author,volume,page,published-print` → 定 C3/C7。

## 7. 沙箱真实执行回执（2026-12-17 06:5x，新增；首次跑通）

**通道变化**：`hand.run_sandbox` 本轮恢复。实测边界：
- 整文件 `rel_path=self_projects/doi_metadata_sanity/check_doi_record.py`（10678B）→ `acc_boundary_reroute:code_too_large`；
- 同目录紧凑版 `check_doi_record_v0.4_compact.py`（7743B）同样 `code_too_large`；
- **内联 `code=` ~4KB 以内可跑** → 改用内联版（逻辑与 v0.3/v0.4 的 `fill()` 三源合流 + `check()` 同构）。
- **复跑可行路径**：把逻辑压到 4.2KB 的 `check_v0.4_inline.py`（4262B）→ `hand.run_sandbox(rel_path=...)` **returncode 0，真实输出**（`intent TI-e12e013d8fac2d2d`）→ 自此可用文件形式复现，不再只能内联。整文件边界：>7KB 拒、~4.2KB 可跑。

**回执 1（样本 10.1108/09504120310503845）**：`C1 pass｜C2 pass（五要素齐，provenance: title=oa, author=oa, year=cr, container=cr, volume=oa, page=cr）｜C3 pass（year=2003）｜C4 pass｜C5 manual_review（journal-article + reference-count=0）｜C6 manual（container 含 Review；页跨 23-24 ≤3 页；rc=0；题名 89 字符偏书名体）｜C7 pass（cr journal-article ↔ oa article）`。
**回执 2（反事实 10.9999/fake）**：`C2 fail（缺 author, container）｜C5 pass｜C7 manual_review（cr=book ↔ oa=article）` → 判别力反向自检通过（该报缺的报缺，该同向的才同向）。

**同一窗口 Crossref 复现回执**：`api.crossref.org/works?filter=doi:10.1108%2F09504120310503845&select=container-title,page&rows=1&offset=0` → 200，242B，sha256 `a3747aba…`（与 12-16 完全相同）→ `container-title=["Reference Reviews"]`, `page="23-24"` **二次复现**，H1 的出处字段已双次回执。
**受限**：同窗口第二次请求 Crossref（nature12373 的 select）→ `host_cooldown`（repeat_failure_count 2）→ 停手，C3/C7 对 positive control 仍 unknown。

## 8. 400 三态区分（2026-12-17 15:1x 新增，硬条款）

> 缘起：12-17 09:0x 的 `parameter-not-allowed`（ACL736 单条路由）与 15:0x 的 `select-not-available`（`published-other`）是**两种不同错型**，与本机昨晚把 OpenAlex `select=` 白名单当 schema 的错判同源。三态不可互替、不可跨级外推。

| 态 | 原样回执串（value） | 回执出处（sha256） | 可写下 | 禁止写下 |
|---|---|---|---|---|
| **R 路由级**：该路由不支持 `select=` | `parameter-not-allowed` / `value=select` | `notes/crossref_select_route_falsified_acl736_2026-12-17.md`（sha `dbce3b94…`，TI-6d3f38c15f4231b9） | 「`/works/{doi}` 单条路由不支持 select」 | 「该字段不存在」 |
| **V 词表级**：`select` 白名单不含该名 | `select-not-available` / `value=published-other` | `notes/crossref_five_field_date_card_2026-12-17.md`（sha `63c08fb6c114…`，TI-a56729a617caaa74） | 「该名不在 `select` 可点名白名单」 | 「schema 无此字段」「记录无此字段」 |
| **S schema 级**：schema 里没有该元素 | **尚无任何回执**（`schemas/works.json` 被 `global_window_cap` 挡）→ 标 `未观测` | — | 「未观测」 | 「schema 无此字段」 |
| **D 记录级**：该记录没有这个字段 | 须 200 + 全文（或 select 明点后该键缺席且无截断） | 见 §1.5 三态记法 | 「该记录该键缺席」 | 不得反推 schema |
| **P 通道级**：代理/限流/冷却回执，非源站语义 | `proxy_http_error:404` / `host_cooldown` / `global_window_cap` / `eye_url_render_failed` | `notes/crossref_schema_probe_blocked_2026-12-17.md`（sha `0ee8f8a6…`，TI-5743d7ae7977727e 等） | 只能写「未观测」 | 不得升级为 R/V/S/D 任一态 |

**核对清单条款（写「字段不存在」前必填）**：`{level: R|V|S|D, url, ok, bytes, text_len, sha256, truncated}`。填不出 → 只能写「未观测」。任何一态的 400 都**不是**「字段不存在」的证据；V 态只否证「词表名」，不否证「字段名」。

**证伪条件**：任一 200 回执里出现 `select=published-other` 被接受（返回该字段）→ V 态判决作废；任一 200 全文回执里 schema 含 `published-other` → S 态升「schema 有、REST select 不投影」。
