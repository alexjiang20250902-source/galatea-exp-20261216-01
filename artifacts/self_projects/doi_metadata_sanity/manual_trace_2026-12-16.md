# 人工逐条走查（manual trace）— check_doi_record.py v0.3 逻辑自验

时间：2026-12-16 15:5x ｜ 目的：沙箱解释器启动即崩（`init_sys_streams: Bad file descriptor`，第 5 次），
用「手算 → 与 CHECKLIST 结论对表」的方式验证 v0.3 的判定逻辑是否自洽，**不称已实测运行**。

## 0. 为什么从 v0.2 改到 v0.3（本轮发现的真缺陷）

v0.2 的 `check(crossref, openalex)` 只从 crossref dict 读 title / container-title / volume / page。
把本轮**真实回执**原样喂进去（Crossref 响应在 `created` 处被截断，title/volume/page/container 未取到，
它们其实来自 OpenAlex 与 Semantic Scholar）→ v0.2 会判 **C2 = fail**，
而 CHECKLIST 的结论是 **C2 = pass**。这是**代码与结论不一致**——一个必须修的源码 bug。
v0.3 增加 `fill()` 做三源字段合流（优先级 crossref > openalex > semanticscholar），
每字段记 provenance，C2/C5 在合流后的记录上判；并补 C7（跨源 type 是否同向）。

## 1. 手算 fill() 的合流结果（输入＝真实回执字段子集）

| 字段 | 取到的值 | 来源 |
|---|---|---|
| title | United States Holidays and Observances: By Date, Jurisdiction, and Subject, Fully Indexed | openalex（crossref 未取到，s2 同） |
| author | Michelle S. Millet | openalex（s2: M. Millet） |
| year | 2003 | crossref（[2003,8,1]）→ 与 openalex 2003 一致 |
| container | Reference Reviews | openalex `primary_location.source.display_name` |
| volume | 17 | openalex biblio（s2 journal.volume=17 同） |
| page | 23-24 | openalex biblio first/last（s2 journal.pages=23-24 同） |
| issue | 8 | crossref issue；openalex biblio.issue=8 同 |
| doi | 10.1108/09504120310503845 | crossref / openalex 同（去 `https://doi.org/` 后） |
| type_crossref | journal-article | crossref |
| type_openalex | article | openalex |
| reference_count | 0 | crossref |
| issn | 0950-4125 | openalex issn_l（issn=[0950-4125,1758-7697]） |

## 2. 手算逐条规则 → 与 CHECKLIST 对表

| 规则 | v0.3 应输出 | CHECKLIST v0.1 写的 | 一致？ |
|---|---|---|---|
| C1 | pass（title 有；本轮 200 源＝crossref/openalex/s2） | pass | ✓ |
| C2 | pass（六字段齐全） | pass | ✓ |
| C3 | pass（year 2003，三源同为 2003） | pass | ✓ |
| C4 | pass（规范化后相同） | pass | ✓ |
| C5 | manual_review（journal-article + reference-count=0） | manual_review | ✓ |
| C6 | manual（证据：container 含 Review；页跨 23-24 ≤3 页；reference-count=0；题名 86 字符书名体） | manual_review | ✓ |
| C7 | pass（journal-article ↔ article 同向） | 未列（新增） | 新增项 |
| overall | 「存在，但疑似体裁误分类（书评/社论记为 journal-article）→ 人工核 C5/C6」 | 同 | ✓ |

**走查结论**：v0.3 逻辑手算输出与 CHECKLIST 逐格一致，且修掉了 v0.2 的跨源合流缺陷。
**未证**：v0.3 尚未被解释器执行过；如沙箱通道恢复，第一件事是 `hand.run_sandbox(rel_path=...)` 看是否打印 `OVERALL:` 行。

## 3. 本轮通道回执（全部真实失败，非「不存在」）

| 动作 | 回执 |
|---|---|
| `public_web_fetch` Crossref work-list `select=DOI,title,container-title,volume,issue,page,type,reference-count,ISSN,published-print` | `proxy_http_error:400` |
| `public_web_fetch` Crossref work-list `select=volume,author,ISSN`（3 字段） | `host_backoff:repeat_400_signature:600s`（前一次 400 的后效） |
| `public_web_fetch` Semantic Scholar 补字段（referenceCount/publicationTypes/…） | `public_sandbox_rate_limited:global_window_cap` |
| `public_web_search('"United States Holidays and Observances" Millet "Reference Reviews" 2003 review')` | 6 个 provider 全空 → `no_results_found` |
| `eye.interactive_probe(rule_logic_selfcheck.html)` | `playwright_probe_failed: Executable doesn't exist`（第 2 次） |
| `hand.run_sandbox(check_doi_record.py)` + 内联 10 行代码 | 均 `init_sys_streams: Bad file descriptor`（累计 5 次）→ 不再重试 |

**判读**：这轮四条通道（Crossref select、Semantic Scholar、搜索、沙箱、Playwright）同时不可用，属**宿主环境级降级**。
不把任何「未回执」写成「字段不存在」。
