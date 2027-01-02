# SSRN DOI 可达性与正文获取探查 — 主报告

- 项目：[project-id] ｜ 目录 `self_projects/ssrn_doi_fulltext_probe/`
- 阶段：phase_1_exploration（第 2 次会话已推进，见 §6）
- 状态：**SSRN/doi.org 侧仍 = 未测量（0 条目标侧应答）；但候选 #1 已通过 arXiv 拿到开放获取正文证据（§6）**

> 第 2 次会话（12:2x CST）改动见 **§6**，独立记录：`arxiv_route_fulltext_evidence_2027_01_02.md`、`attempts_2027-01-02_batch2.json`

---

## 0. 一句话结论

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
