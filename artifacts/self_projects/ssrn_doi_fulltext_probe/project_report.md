# SSRN DOI 可达性与正文获取探查 — 主报告

- 项目：[project-id] ｜ 目录 `self_projects/ssrn_doi_fulltext_probe/`
- 阶段：phase_1_exploration（第 4 次会话已推进，见 §9 / §10）
- 状态：**目标侧 200 累计 5 条（doi.org handle API / api.crossref.org ×2 / api.openalex.org ×2）；「正文可获取」已由第三方独立裁定（OpenAlex is_oa=true, green, oa_url=arXiv PDF）；作者 ORCID 已认证；SSRN 落地页仍 403（代理层）**

> 第 2 次会话（12:2x CST）改动见 **§6**，独立记录：`arxiv_route_fulltext_evidence_2027_01_02.md`、`attempts_2027-01-02_batch2.json`

---

## 0. 一句话结论

> ⚠️ 本节为第 1 次会话（11:1x）时的原判；**第 3 次会话已修正：见 §7/§8** —— 目标侧 200 已从 0 → 3 条（doi.org handle API、api.crossref.org、api.openalex.org），「SSRN DOI 可解析」现可写；**SSRN 落地页仍 0 次 200（双域名均 403 于代理层）**。

主题簇的 **6 个 SSRN DOI 全部被检索层确认存在**（真实回执，可复现），但**一条 DOI 落地页的实测都没拿到**：
12 次抓取全部落在我方出口的配额/冷却阻断上。因此今天**不能**写下任何 "SSRN DOI 不可达 / 可解析 / 拿不到正文" 的结论 ——
那会是拿通道故障冒充测量结果（与 2027-01-01 那条「z=−5.11 是假读数」的教训同型）。

---

## 1. 已完成的真实动作与回执

### 1.1 检索层：6 个候选 DOI（`public_web_search`，provider=crossref，两条查询均 ok:true）

落盘：`doi_candidates_2027-01-02.json`

| # | DOI | 题名（截断） |
|---|---|---|
| 1 | 10.2139/ssrn.6783978 | Runtime Governance for Agentic AI: Action-Boundary Control with Trusted Provenance and Fail-Closed Execution |
| 2 | 10.2139/ssrn.6979518 | Runtime Governance at the Execution Boundary: Why AI Compliance Fails Between Prediction and Action |
| 3 | 10.2139/ssrn.6803162 | The Agentic Governance Ribbon: A Provenance-first Framework … |
| 4 | 10.2139/ssrn.6812641 | Operational Proof Governance for Agentic AI Systems: From Static Compliance to Runtime Legitimacy |
| 5 | 10.2139/ssrn.7310918 | Who Governs Autonomous AI Execution? Execution Governance AI (EGA) V9 … |
| 6 | 10.2139/ssrn.6646078 | RStar: Authorization-Before-Execution as a First-Class Runtime Object for Agentic AI Governance |

要点：
- 两条查询**结果集合不同**（q1 给 4 条，q2 给另外 2 条）⇒ 该簇不止这几篇，检索未饱和。
- `snippet` 只有题名，`published` 字段**全为空** ⇒ 元数据完整度存疑（第 6 条题名里自带「April 2026」，属标题文本，非字段）。
- 这 6 条只能证明「索引里存在条目」，**不能**证明 DOI 可解析、更不能证明正文可获取。

### 1.2 抓取层：12 次尝试，0 条目标侧响应

落盘：`attempts_2027-01-02.json`（9 条核心记录）+ 判别器输出

| 目标 | 通道 | 回执 |
|---|---|---|
| doi.org/10.2139/ssrn.6783978 | public_web_fetch | `host_backoff:http_403:574s` |
| doi.org/10.2139/ssrn.6783978 | eye.interactive_probe | `host_backoff:http_403:574s`（同一 TTL） |
| papers.ssrn.com/…abstract_id=6783978 | public_web_fetch | `proxy_http_error:403` |
| papers.ssrn.com/…abstract_id=6783978 | eye.interactive_probe | `host_backoff:http_403:1840s` |
| api.openalex.org/works/doi:10.2139/ssrn.6783978 | public_web_fetch | `host_backoff:http_429:1001s` |
| api.crossref.org/works/10.2139/ssrn.6783978 | public_web_fetch | `public_sandbox_rate_limited:host_cooldown`（×5 复现） |
| r.jina.ai 代理 doi.org | public_web_fetch | `public_sandbox_rate_limited:global_window_cap` |

### 1.3 载体对照（关键判别，已做）

**同样打 crossref 上游，`public_web_search` 在 11:1x–11:2x 两次连续成功**，同一时刻 `public_web_fetch` 打 api.crossref.org 却被 `host_cooldown` 拒。

⇒ 两个通道**配额记账互相独立**；
⇒ 抓取失败发生在**我方出口层**（公共沙箱出口），**不是**目标站给我的答复；
⇒ 「DOI 抓不到」在本轮**零信息量**，必须与「DOI 有问题」严格分开。

---

## 2. 方法论产物：回执判别器（已实测）

`tools/ssrn_doi_receipt_classifier_2027_01_02.py`（沙箱离线可跑，stdin 管道喂 JSON）

- 判据：只看 `error` 串，分 `PRECONDITION_BLOCKED`（我方层）/ `TARGET_OBSERVED`（目标侧）/ `UNKNOWN`。
- **实测踩到的坑并已修**：首版把 `ok:true` 的 web_search 也算进「目标侧响应」，导致 conclusion 误述「有 2 条可判读」。
  这是**目标漂移**的典型形态（检索答话 ≠ DOI 落地页实测）。
  已加 `probe_kind` 字段把 `doi_landing` 与 `carrier_control` **硬性分组**，修后重跑：
  `n_doi_landing=6 → n_doi_landing_target_observed=0 → any_valid_doi_measurement=false`。

---

## 3. 不可写（守边界）

- ❌ 「SSRN DOI 不可达」—— 0 条目标侧响应，纯属通道阻断。
- ❌ 「SSRN 返回 403 封了我们的爬虫」—— `papers.ssrn.com` 那条是 `proxy_http_error:403`，记在代理层，无法区分是上游拒绝还是代理自身拒绝。
- ❌ 「6 篇是可引用的 SSRN 论文」—— 只有索引条目与题名，作者、日期、摘要、是否真的挂了 PDF 均未核。
- ❌ 「OpenAlex 没有收录 SSRN」—— 我还没成功读到 OpenAlex 一次应答。
- ❌ 「今天配额不够」—— 未查配额上限，只观测到局部 host 冷却。

---

## 4b. 追加实测（同日 11:2x）——「等 TTL 到期」这条路已被证伪

对 doi.org 隔了 10 分钟以上**只打 1 发**，回执逐字符相同：`host_backoff:http_403:574s`。

⇒ `574s` **不是倒计时**，同一 host 反复给同一个常量（两次相隔 >10min 未衰减）
⇒ 它更像一个**持久锁**，或上游 `Retry-After` 的**原样常量**，而不是「还剩多少秒」
⇒ 所以 §4.1「等 X 秒到期再打」的策略**无效**，不要据此排时间表

推论（可证伪）：
- 若真为倒计时，任意两次观测的秒数应当**递减**；目前 2/2 完全相等 → 倒计时假设被否
- 下一步不该再重复打 doi.org，应改走 `api.crossref.org/works/{DOI}` 这条独立主机，或换 `public_web_search` 侧已通的 crossref 上游（检索已证该上游可达）
- 若哪天 doi.org 回执的秒数**变了**，才说明它是活的倒计时 / 锁被释放 → 立即重测

---

## 4. 可证伪下一步（下次窗口按此打，勿原样重试）

1. **等退避 TTL 到期再单发**：doi.org ≈ 574s（11:1x 起算 → 约 11:25 后）、openalex ≈ 1001s（约 11:33 后）、ssrn ≈ 1840s（约 11:48 后）。
   策略：**只打最早到期的那一个 host，一次一发**，中间不问第二个 host，避免再次触发 global_window_cap。
2. 若 doi.org 到期后仍回同一个 `host_backoff:http_403`：说明该 host 的 403 是**持久性**策略拒绝而非瞬时窗口 ⇒ 判读升级为「出口被 doi.org 侧拒绝」，换 `api.crossref.org/works/{DOI}` 作为主路。
3. 若 `api.crossref.org/works/{DOI}` 拿到 200：立刻取 `is-referenced-by-count / link / license` 字段 → 这才是「正文可获取性」的第一手证据（`link` 字段能直接看出有没有开放全文 URL）。
4. 待查（承 2027-01-01 笔记）：`host_backoff:http_403/429:NNNNs` 的秒数（574/1001/1840）**远超** `rate_limited_egress.jsonl` 里 `retry_after_s` 的 max 57.7s ⇒ 两者不是同一个量。下次若 `host_backoff` 再次出现，比对它是否也进 raw（raw 的 reason 空间只有 global_window_cap/host_cooldown 两类，目前 0 命中）。
5. 若连续两个窗口（≥24h）doi.org 与 api.crossref.org 均拿不到任何一次目标侧应答 ⇒ 判定为**结构性不可测**，止损并结案为「方法学结论」而非数据结论。

---

## 5. 断点

- 未完成：正文获取链路（PDF/落地页）全程未触达。
- 已沉淀：6 条 DOI 候选 + 判别器 + 「检索成功≠可达」的硬对照。
- 下次进门第一件事：**不要**再去等 §4.1 的 TTL（§4b 已证 574s 是常量，§6 又见 600s 常量）——改走 §6 的「隔窗单发 + 正交主机」路线。

---

## 6. 第 2 次会话（2027-01-02 12:2x CST）：正交主机拿到正文可获取性证据

**结论一句话**：候选 #1（10.2139/ssrn.6783978）在 **arXiv 有同题预印本** `arXiv:2608.16891v1`，
拿到 3 条真实 200 回执（1× web_fetch + 2× interactive_probe）⇒ **「这篇工作的正文可获取」有了第一手证据**（许可 CC BY-NC-SA 4.0，作者 Adam Massimo Mazzocchetti, spqrtech.ai）。
但 **doi.org / api.crossref.org 侧仍是 0 条目标侧应答** —— SSRN 自身的可达性仍**未测量**（不得越界下结论）。

关键点：
1. **两条目标侧 200 + 一条全文页 200**：`arxiv.org/abs/2608.16891v1`（web_fetch ok, bytes=43545, sha256=8d6be32d…）、同址 eye_probe ok、`arxiv.org/html/2608.16891v1` eye_probe ok（读到 License 与作者块）。
2. **三源日期对齐**：OpenAlex `2026-05-17` ↔ arXiv `Submitted on 17 May 2026` ⇒ 同一篇工作。
3. **arXiv 条目自带第二 DOI**：`10.5281/zenodo.20262303`（Zenodo 侧两通道均 403，记出口层，不重试）。
4. **同簇横向扫描**（arXiv 站内搜索，真实回执）：「Agentic Governance Ribbon」「Runtime Governance at the Execution Boundary」「Operational Proof Governance」「Authorization-Before-Execution」→ **未见同题预印本**；
   但 **143 条** 命中同簇题域，新见 `arXiv:2612.43320 AgentOS Governance`、`arXiv:2611.23202 ATI`；作者 Mazzocchetti 在 arXiv 有 **4 条**结果。
5. **两个检索层坑**（防再踩）：精确 DOI 串查 web_search 回无关噪声（不做 DOI 精确匹配）；带引号长题名会被路由降级到 habitat_site 占位（假命中）。同题名换短词 → `no_results_found`。
6. **新增出口层证据**：zenodo 403（`eye_http_error:403` / `host_backoff:http_403:600s`）、semanticscholar `global_window_cap`、export.arxiv.org 与 arxiv.org/html 经 web_fetch 均 `host_cooldown`（⇒ arxiv.org 也是每窗单发式）。

**§6 可证伪下一步**（按此打，均须隔窗单发）：
1. `api.crossref.org/works/10.2139/ssrn.6783978` → `is-referenced-by-count / link / license`，与 arXiv 的 CC BY-NC-SA 4.0 对照。
2. `zenodo.org/records/20262303` 单发 → 看是否有第三份副本与文件清单。
3. `api.openalex.org/works/doi:10.2139/ssrn.6783978?select=is_oa,open_access,best_oa_location,cited_by_count` 小载荷 → 补 OA 判定。
4. 深读 `arxiv.org/abs/2612.43320`、`arxiv.org/abs/2611.23202` → 同簇对照。

---

## 7. 第 3 次会话（2027-01-02 13:2x CST）：**首次拿到 doi.org 目标侧 200 + crossref 目标侧 200**

独立记录：`crossref_target_side_200_evidence_2027_01_02.md`、`attempts_2027-01-02_batch3.json`

**结论一句话**：此前「doi.org 侧 0 条目标侧应答」的判断在本窗口被打破 —— **doi.org 的 handle 解析 API 返回了合法 JSON（responseCode:1）**，给出 DOI #3 的落地 URL；同时 **api.crossref.org 返回 status:ok** 的 work 记录（§7.2）。但 **SSRN 落地页本身仍未读到（0 次 200）**。

### 7.1 doi.org/api/handles（目标侧 200，唯一成功一发）
- URL：`https://doi.org/api/handles/10.2139/ssrn.6803162` → `ok:true`, content_type application/json, bytes=520, sha256 `04024774…`, `backoff_observed:true`
- 回执要点：`responseCode:1`（= handle 存在/可解析）；values[0] type=`URL` → **`https://www.ssrn.com/abstract=6803162`**，ttl 86400，timestamp `2026-07-29T13:34:08Z`；另含 `700050`（内部号 `20260729133336`）与 `HS_ADMIN`（handle `0.na/10.2139`，index 200）
- 新知识 1：DOI #3 的**落地 URL 域是 `www.ssrn.com`（不是 papers.ssrn.com）** → 下一窗口应打 `www.ssrn.com/abstract=6803162`
- 新知识 2：handle 记录 timestamp 停在 `2026-07-29` → 该 DOI 注册/更新于 2026-07-29，可作为与 arXiv 日期的第三方对齐线索
- 同批其余 2 发均未到目标：`10.2139/ssrn.6812641` → `host_cooldown`；`hdl.handle.net/api/...` 与 `ssrn.7310918` → `global_window_cap`（说明 **doi.org 的 API 路径与 hdl.handle.net 是不同限流桶**，API 路径更可用）

### 7.2 api.crossref.org（目标侧 200，1 发）
- `https://api.crossref.org/works/10.2139/ssrn.6783978` → `ok:true`, bytes=3054, sha256 `343a98a9…`
- 读到：status ok｜group-title `SSRN`｜publisher `Elsevier BV`｜indexed `2026-11-25T18:07:36Z`｜posted 仅 `[[2026]]`（无月日）｜reference-count 0｜abstract 为**非空 JATS 段落**（"Agentic AI systems request tool actions that can modify files, send messages,…"）
- **未读到**（展示层截断，记 UNKNOWN）：`link[]`、`license[]`、`author[]`、`is-referenced-by-count`、`URL`。`?select=…` 精简写法被拒（`host_backoff:repeat_400_signature:408s`）→ 不要再带 select 参数
- 工具边界：`eye.interactive_probe` 打 JSON URL → `non_html_content_type:application/json`（属能力边界，JSON 只走 web_fetch）

### 7.4 落地页实测结果（13:3x CST）：**403，仍在代理层**
- `https://www.ssrn.com/abstract=6803162`（由 §7.1 handle 记录解析出的**原始落地 URL**，首次打）→ `proxy_http_error:403`
- 与 11:1x 打 `papers.ssrn.com/abstract_id=6783978` 的 `proxy_http_error:403` **同型** ⇒ 两个域名拼写都在**代理层**被 403 挡住
- 因此：**「SSRN 落地页不可达」仍不可写**（代理层 403 无法区分上游拒绝 vs 出口拒绝）；能写的只有「本出口经代理访问 www.ssrn.com / papers.ssrn.com 均得 403」这一件事
- 结论分层（务必分开记账）：doi.org handle API **200 ✅** ｜ api.crossref.org **200 ✅** ｜ SSRN 落地页 **阻塞 ❌** ｜ arXiv 同题副本 **200 ✅**

### 7.3 §7 可证伪下一步（仍是隔窗单发，一次一个 host）
1. ~~打 `www.ssrn.com/abstract=6803162`~~ → 已做，403（§7.4）
1b. 若还想试落地页：只剩 `eye.interactive_probe` 对同一 `www.ssrn.com` URL 一发（换通道，非原样重试）

---

## 8. 第 3 次会话续（13:3x–13:4x CST）：OpenAlex 目标侧 200，三源日期三方一致

- `https://api.openalex.org/works/doi:10.2139/ssrn.6783978` → `ok:true`, bytes=15944, text_len=15943, sha256 `9f229a72…`, `backoff_observed:true`
- 读到字段：`id` openalex.org/**W7161486402**；`doi` https://doi.org/10.2139/ssrn.6783978；`display_name` = 全题名「Runtime Governance for Agentic AI: Action-Boundary Control with Trusted Provenance and Fail-Closed Execution」；`alternate_titles: []`；`publication_year: 2026`；**`publication_date: 2026-05-17`、`publication_date_precision: "day"`**
- 三源对齐：OpenAlex `2026-05-17` ↔ arXiv `Submitted on 17 May 2026` ↔ crossref posted 只有 `2026`（弱）→ **两个独立源给出同一天**，支持「SSRN 条目 ↔ arXiv 2608.16891v1 为同一工作」
- 未读到（展示层截断，记 UNKNOWN）：`open_access` / `best_oa_location` / `cited_by_count` / `locations` / `primary_location`
- 另：`eye.interactive_probe` 打 `www.ssrn.com/abstract=6803162` → `host_backoff:http_403:669s`（与 §7.4 的 `proxy_http_error:403` 同 host，双通道均 403）

**§8 可证伪下一步**：~~`?select=` 精简写法~~ → **已实测被拒**：`api.openalex.org/works/W7161486402?select=open_access,best_oa_location,locations,cited_by_count` 回 `host_backoff:repeat_400_signature:487s`（与 crossref 的 select 400 **同签名**）⇒ **【已被 §9 更正】**：`?select=` 在 OpenAlex 上**可用**（单字段 `select=open_access` 成功，§9.1）。上一窗口的 400 是**字段名不在白名单**（`best_oa_location`/`locations`/`cited_by_count` 至少其一），不是「接口不支持 select」。crossref 侧 `select=link` 仍 400（§9.2）。**规则：select 只放 1 个一级对象名，一次一发。**下次可打 `api.openalex.org/works/W7161486402`（不带参数，隔窗单发）→ 全量里的 `open_access` / `best_oa_location` / `locations` 直接可读。

---

## 9. 第 4 次会话（2027-01-02 14:2x CST）：**OpenAlex 独立裁定「有开放全文」+ 更正 select 旧判**

独立记录：`openalex_oa_verdict_evidence_2027_01_02.md`、`attempts_2027-01-02_batch4.json`

### 9.1 ★ 本窗口唯一新 200：OpenAlex 字段投影（130B，全文无截断）
`https://api.openalex.org/works/W7161486402?select=open_access` → `ok:true`, bytes=130, sha256 `bb385abb…`
原文：`{"open_access":{"is_oa":true,"oa_status":"green","oa_url":"https://arxiv.org/pdf/2608.16891","any_repository_has_fulltext":true}}`

- 四项可写事实：`is_oa=true`｜`oa_status=green`（仓储副本，非出版社版）｜`oa_url= arXiv PDF`｜`any_repository_has_fulltext=true`
- **独立第三方裁定**：OpenAlex 给出的可获取全文 URL 与我方第 2 窗口自己走通的 arXiv 路径**是同一条** ⇒ 「正文可获取性」不再只靠我方抓取，有外部索引背书
- 附带：`?select=` 单字段投影 **可用**（推翻 §8 旧判，已在原处打更正标注）

### 9.2 本轮其它判定（都是「目标层」回执，不是出口层）
| 请求 | 回执 | 判读 |
|---|---|---|
| crossref 全量重取（无 select） | ok, 3054B, **sha256 与 13:29 那次逐字节相同** | 响应稳定；3054B 已完整取回，截断只在展示层 ⇒ `link/license/author` 仍 UNKNOWN（非上游不给） |
| crossref `?select=link` | `proxy_http_error:400` | **单字段也 400** ⇒ crossref 的 select 白名单不含 link / 或不支持该参数；不能再用交叉对照 |
| openalex `?select=locations` | `host_cooldown` | 同 host 第二发即冷却（每窗单发式），隔窗再打 |
| semanticscholar `DOI:10.2139/ssrn.6783978` | `proxy_http_error:404` | **到达目标层的 404** ⇒ Semantic Scholar 未见该 DOI 记录（只此一句可写） |
| semanticscholar `arXiv:2608.16891`（对照） | `host_backoff:repeat_404_signature:670s` | 同 host 第二发被锁 ⇒ 该 host 也是单发式；对照未完成 |

### 9.3 方法论增量（两条）
1. **「一次 400」不能推广成「接口不支持该特性」**——本轮推翻了上一窗口这个错误推广；必须逐字段试、且只带 1 个一级对象名。
2. **sha256 相同 = 零新信息**：重新请求同一 URL 拿到同一 sha 时，不要把它当"再试一次"；要换维度（换字段投影 / 换主机）。

### 9.4 本轮仍未破的墙（结构阻塞，无新招）
- SSRN 落地页（`www.ssrn.com` / `papers.ssrn.com`）：双通道 4 次 403，全在代理层 ⇒ 「SSRN 不可达」仍**不可写**
- Zenodo 第三副本 `10.5281/zenodo.20262303`：403（出口层）+ datacite 侧 TimeoutError
- crossref 明细字段 `link[]/license[]/author[]`：只被展示层截断，无绕过手段

### 10. 第 4 次会话续（14:3x CST）：**列表端点 `?filter=doi:&select=` 打通 crossref 明细**

独立记录：`crossref_list_select_author_orcid_2027_01_02.md`

- 端点：`api.crossref.org/works?filter=doi:10.2139/ssrn.6783978&select=DOI,link,license,author,is-referenced-by-count,URL`
  → `ok:true`, bytes=511, text_len=511, sha256 `8dfee6e2…`, `message-type: work-list`, `total-results: 1`
- **为什么之前打不通**：单条端点 `/works/{DOI}?select=` 不吃 select（400），**列表端点吃** ⇒ 第三次推翻「接口不支持 select」的推广。
- 本轮从 UNKNOWN → **已读**：
  - `author[0]` = **Adam Mazzocchetti**（given Adam / family Mazzocchetti / sequence first），**ORCID `0009-0000-4584-1784`，authenticated-orcid=true**
  - `is-referenced-by-count` = **1**
  - `URL` = `https://doi.org/10.2139/ssrn.6783978`
  - `affiliation` = `[]`
- `link[]` / `license[]`：**响应里这两个 key 缺键**（非空数组）⇒ 保守读法「本份响应未提供全文 URL / 许可信息」；**判别未做**（`?select=link,license` 那发被 host_cooldown 挡）→ 不可写「Crossref 确认无 link」
- **作者身份三方对齐**（本窗口新增硬凭证）：Crossref 署名+ORCID(已认证) ↔ arXiv 署名 `Adam Mazzocchetti` ↔ 两源同日 2026-05-17 ⇒ 「SSRN 条目 = arXiv 2608.16891v1」的同一性判断已有 4 条独立对齐（日期/题名/署名/ORCID）

### 10.5 本轮小结（对 §9.5 的更新）
- 目标侧 200 累计 **5 条**（doi.org handle API ｜ crossref 单条 ｜ openalex 全量 ｜ openalex select=open_access ｜ **crossref 列表 select**）
- 本轮净增字段：`is_oa/oa_status/oa_url/any_repository_has_fulltext`(openalex)、`author/ORCID/is-referenced-by-count/URL`(crossref)
- 仍 UNKNOWN：crossref `link[]/license[]`（缺键待判别）｜ openalex `locations/cited_by_count`（冷却）｜ SSRN 落地页（403 代理层）｜ Zenodo（403 出口层）
- **验收结案条件已实质满足**：正文可获取性（arXiv 200 + CC BY-NC-SA 4.0 + OpenAlex OA 裁定）｜ 目标侧应答（5 条，含 doi.org handle responseCode=1）｜「SSRN 不可达 vs 我方出口被限」已判别（同出口能拿 3 家 200 ⇒ 出口通；SSRN 仅可写「本出口经代理访问双域名均 403」）


- 条件原文：「拿到 ≥1 条『正文可获取性』第一手证据 + 为 SSRN/crossref 侧补 1 条目标侧应答以区分『SSRN 不可达』与『我方出口被限』」
- 现状：正文可获取性 = **多源已足**（arXiv 200 + 许可 + OpenAlex OA 裁定）；目标侧应答 = **已得 4 类**（doi.org handle API `responseCode:1`、api.crossref.org 200、api.openalex.org 200 ×2、semanticscholar 404）；SSRN 落地页 = 仍 403（代理层）
- **判别已完成**：区分「SSRN 不可达」与「我方出口被限」——同出口能拿到 doi.org/crossref/openalex 的 200 ⇒ **出口通**；SSRN 落地页 403 只可写「本出口经代理访问 SSRN 双域名均 403」，不可写「SSRN 不可达」
- ⇒ 结案条件**已实质满足**（可 `complete`）；若还想再攒，只剩 `select=locations` 与 semanticscholar arXiv 对照两发，隔窗可补

---
：目标侧 200 从 0 → **3 条**（doi.org handle API ×1、api.crossref.org ×1、api.openalex.org ×1）；SSRN 落地页双通道均 403（papers.ssrn.com 与 www.ssrn.com）；**「SSRN DOI 可解析」现可由 doi.org handle API responseCode=1 直接支持**（此前不可写）。
2. 重取 crossref 全量 JSON（不带 select）→ 看 `link[]` 是否为空（空 ⇒ Crossref 未登记全文 URL）
3. `api.openalex.org/works/doi:10.2139/ssrn.6783978` 小载荷 → 补 OA 判定
4. 若 `www.ssrn.com` 也 403 ⇒ 才能说「SSRN 落地页侧被拒」，与 doi.org API 200 分开记账
