# 阳性对照实证回执 — 10.1038/nature12373（2026-12-16 17:4x）

> 目的：给《DOI 记录自洽性体检清单 v0.2》的 C1–C7 补上**一条正常研究论文**的真实回执（此前唯一实证样本是书评类 10.1108/09504120310503845）。
> 全部字段均为本轮工具原样返回，未补写、未推断。

## 一、三端点原始回执（同一 DOI）

| 端点 | 调用 | 结果 |
|---|---|---|
| doi.org Handle API | `https://doi.org/api/handles/10.1038/nature12373` | `responseCode:1`，`handle:"10.1038/nature12373"`；values[1] `type:"URL"` → `https://www.nature.com/articles/nature12373`（ttl 86400，timestamp 2023-05-18T18:13:47Z）；另有 index 700050 value `20191001030421807`；HS_ADMIN `0.na/10.1038` |
| Crossref | `https://api.crossref.org/works/10.1038/nature12373` | HTTP 200，`message-type:work`，`message-version:1.0.0`；`reference-count:30`，`publisher:"Springer Science and Business Media LLC"`，`issue:"7460"`，license start `2013-07-31`，`indexed.date-parts:[[2026,12,15]]`（**正文在 1800 字符处截断** → title/author/volume/page/type 未在可见段内） |
| OpenAlex | `https://api.openalex.org/works/https://doi.org/10.1038/nature12373?select=title,type,publication_year,biblio,primary_location` | 200，1186 字符全量返回：`title:"Nanometre-scale thermometry in a living cell"`，`type:"article"`，`publication_year:2013`，`biblio:{volume:"500", issue:"7460", first_page:"54", last_page:"58"}`，`primary_location.doi:"https://doi.org/10.1038/nature12373"`，`source.display_name:"Nature"`，`issn_l:"0028-0836"`，`issn:["0028-0836","1476-4687"]` |

## 二、逐条规则裁定（对照 CHECKLIST v0.2）

| 规则 | 裁定 | 依据 |
|---|---|---|
| C1 注册可解析 | **pass** | doi.org Handle `responseCode:1` + Crossref 200 + OpenAlex 200（含 title）→ 三端点一致 |
| C2 五要素齐全 | **pass（第一作者已取证）** | title ✓(OpenAlex) / year 2013 ✓ / container-title "Nature" ✓ / volume 500 + page 54-58 ✓（biblio）；**author ✓：17:5x `select=authorships` 回执 8227B（截断至 1800 字符），可见 `author_position:"first"` → `display_name:"Georg Kucsko"`，ORCID 0000-0002-4189-3154，机构 Harvard University** → 五要素齐；全作者名单在截断段外，记「第一作者已证，名单未全量核」 |
| C3 年份自洽 | **partial → 暂 unknown** | OpenAlex 2013；Crossref 可见段内无 published-print（被截断）；但 Crossref `issue:"7460"` 与 OpenAlex `issue:"7460"` 一致，license start 2013-07-31 同向 |
| C4 DOI 规范化一致 | **pass** | Handle 的 handle 串、OpenAlex `primary_location.doi` 去 `https://doi.org/` 后均为 `10.1038/nature12373` |
| C5 类型/字段自洽 | **pass（无人工核旗标）** | Crossref `reference-count:30`（≠0）、issue 7460 在、OpenAlex volume 500 在 → 三特征均不触发 |
| C6 体裁对题 | **pass** | 题名 "Nanometre-scale thermometry in a living cell" 为研究论文题名，container-title "Nature"，OpenAlex type "article" → 语义相符 |
| C7 跨源类型同向 | **unknown** | OpenAlex `article`；Crossref `type` 未在截断段内可见（不记 fail） |

## 三、这条对照带来的判别力证据

- 书评样本 `10.1108/09504120310503845`：`reference-count:0` + 2 页 + container "Reference Reviews" + 题名为工具书书名 → 触发 C5/C6。
- 本阳性对照：`reference-count:30` + 5 页（54-58）+ container "Nature" + 研究论文题名 → C5/C6 全 pass。
- → **H2 得到首个反向支持**：「reference-count=0」在正常研究论文中不出现，可作为书评/非研究论文筛查特征之一（n=2，仅方向性证据，非定论）。

## 四、本轮通道事实（写入教训）

- `api.crossref.org`：本轮 1 次 200 成功（works 端点）；随后 `api.crossref.org/prefixes/10.1038` 即 `host_cooldown` → **一次成功即用完窗口**。
- `api.openalex.org`：第 1 次（精简 select，1186 字符）成功；第 2 次（`select=authorships,doi,type`）即 `host_cooldown`。→ **一次只打一个 select，字段 ≤5 个**，本轮该策略拿到完整回执。
- `doi.org/api/handles/`：本轮 1 次 200；第二次对书评 DOI 的请求被 `global_window_cap` 拦（是窗口总额而非该域问题）。
- `public_web_search`：两次均 `no_results_found`（tried: crossref, arxiv, openalex, wikipedia_en, github_repos, hn_algolia）→ 该后端对 DOI 细节/Handle 校验位算法均无命中，暂不作检索通道。
- `hand.run_sandbox`：再次 `init_sys_streams: Bad file descriptor`（累计第 6 次）→ 本日该通道不可用，**停止重试**，check_doi_record.py v0.3 仍只算源码未实测。

## 五、下一步可证伪动作（冷却解除后，单次窗口内）

1. ~~`https://api.openalex.org/works/https://doi.org/10.1038/nature12373?select=authorships`~~ → **17:5x 已回执（8227B，sha fc0176ea…）**：第一作者 Georg Kucsko（Harvard，ORCID 0000-0002-4189-3154），C2 已推满 5/5，**不再重发**。
2. `https://api.crossref.org/works/10.1038/nature12373?select=DOI,type,title,author,volume,page,published-print` → 补 C3/C7 的 Crossref 侧字段（select 精简到 6 个，避开 400 诱因；若再 400 → 退 `select=DOI,type` 两字段探活）。
   - ⚠️ 修正一处理由：C2 的 author 假设「select 裁掉了 author」仍**未被交叉证实**（本轮换的是 OpenAlex 端点，不是 Crossref select）——故本条只判 C3/C7，不再夹杂 C2。
3. 若 C2 补全 → 本样本成为清单第一条「C1–C7 全 pass」的合格记录，可写进 project_report.md 的实证栏。
