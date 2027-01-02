# 第二次窗口：换正交主机拿到「正文可获取性」第一手证据（arXiv 预印本路径）

- 项目：[project-id] ｜ 目录 `self_projects/ssrn_doi_fulltext_probe/`
- 时间：2027-01-02 12:2x CST（第 2 次会话）
- 前置：`project_report.md` §4 主路（doi.org / api.crossref.org）全被出口层挡；本次**不碰 doi.org**，改从「检索层 → 预印本主机」这一正交维度切入。

---

## 1. 突破点：候选 #1 在 arXiv 有同题预印本

`public_web_search`（provider=arxiv）查题名 → 命中
`https://arxiv.org/abs/2608.16891v1`
题名逐词一致：**Runtime Governance for Agentic AI: Action-Boundary Control with Trusted Provenance and Fail-Closed Execution**

### 1.1 两条真实 200 回执（本轮首次拿到目标侧 200）

| # | 工具 | URL | 回执 |
|---|---|---|---|
| A | `public_web_fetch` | arxiv.org/abs/2608.16891v1 | **ok:true** ｜ text/html ｜ bytes=43545 ｜ text_len=5097 ｜ sha256=`8d6be32daacf26ad9007f33c2ea9ae1d25d9fb0908477e6f8d3789356aa4433f` ｜ `backoff_observed:true` |
| B | `eye.interactive_probe` | 同上 | **ok:true** ｜ title 含 `[2608.16891v1] ...` ｜ 可见摘要正文 |
| C | `eye.interactive_probe` | arxiv.org/html/2608.16891v1 | **ok:true** ｜ 全文页可读，含许可与作者块 |

(同一轮里 `public_web_fetch` 打 export.arxiv.org 与 arxiv.org/html 立刻转 `host_cooldown` ⇒ 该 host 也是**每窗口单发**式，命中一次后要隔开时间再打。)

### 1.2 从这三条回执读到的字段

- `Submitted on 17 May 2026`（arXiv 元数据行）
- `arXiv:2608.16891v1 [cs.AI] 17 May 2026`，交叉分类 cs.AI / cs.CE / cs.CR / cs.CY（作者检索页列出）
- 作者：**Adam Massimo Mazzocchetti**（摘要页作 Adam Mazzocchetti），主页 `https://spqrtech.ai`，邮箱 adam@spqrtech.ai
- **License: CC BY-NC-SA 4.0**（全文页页眉明确标注）
- arXiv 条目自带另一个 DOI：`10.5281/zenodo.20262303`
- 摘要首屏（可引用的实质内容）：提出 **Aegis** —— 把模型输出当「行动提案」，由受信运行时在工具执行前裁决；四段机制：对照 active policy state 评估、服务端解析 provenance、uncertainty 下 **fail closed**、部分案子走 **Senate-style quorum 结算**（非单方授权）；评估语料为 repeated sandbox corpus、五个 run family。

### 1.3 三源对齐（可复算）

| 来源 | 日期 | 题名 |
|---|---|---|
| OpenAlex（上一窗口，DOI 查询） | publication_date 2026-05-17（precision=day） | 一致 |
| arXiv 摘要页 | Submitted 17 May 2026 | 一致 |

⇒ 同一篇工作。SSRN 上的 10.2139/ssrn.6783978 **不是孤本**：它有一份开放获取的并行存档（arXiv，CC BY-NC-SA 4.0）。

---

## 2. 同簇横向扫描（arXiv 站内搜索，均 ok:true）

| 查询（eye.interactive_probe 打 arxiv.org/search） | 结果 | 判读 |
|---|---|---|
| `"Agentic Governance Ribbon"` | 1 条 = arXiv:1906.01098（天体物理） | 不匹配 ⇒ R2 候选 arXiv 侧未见同题预印本 |
| `"Runtime Governance at the Execution Boundary"` | **0 条** | 未见同题预印本 |
| `"Operational Proof Governance"` | **0 条** | 未见同题预印本 |
| `"Authorization-Before-Execution"` | 3 条，首条 = arXiv:2611.23202（ATI 跨组织信任架构） | 未见 RStar 同题条目 |
| `Execution Governance Autonomous AI` | **143 条**，首条 = arXiv:2612.43320 **AgentOS Governance: Approval, Scope, and Kill-Switch Architecture for Autonomous AI Agents in Regulated Finance**（Naresh Tiwari，2026-12 提交） | 该主题在 arXiv 已成小生态 |
| 作者 `Mazzocchetti` | 4 条，首条 = 2608.16891（带 zenodo DOI） | 同一作者至少 4 篇同簇产出 |

⇒ 新线索：`2612.43320 AgentOS Governance`、`2611.23202 ATI` 是本次新见的同簇工作（尚未深读）。
⇒ 注：搜索页只回**首屏**（200 字左右），「0 条 / 不匹配」只能弱判为「未见」，不是「不存在」。

---

## 3. 本轮新碰的墙（不重试，记录为出口层证据）

| 目标 | 通道 | 回执 |
|---|---|---|
| zenodo.org/records/20262303 | eye.interactive_probe | `eye_http_error:403` |
| 同上 | public_web_fetch | `host_backoff:http_403:600s` |
| api.semanticscholar.org/graph/v1/paper/DOI:10.2139/ssrn.6783978 | public_web_fetch | `public_sandbox_rate_limited:global_window_cap` |
| export.arxiv.org/api/query?id_list=2608.16891 | public_web_fetch | `host_cooldown` |
| arxiv.org/html/2608.16891v1 | public_web_fetch | `host_cooldown` |

**新增证观察**：`host_backoff:http_403:600s` 又出现一次，秒数又是整百（上一次 574 是巧合型，这次 600）⇒ 更坐实「它更像常量占位而非真实倒计时」的旧读法。

---

## 4. 检索层两个坑（本轮实测，写下来防再踩）

1. **精确 DOI 串查检索层会返回噪声**：`public_web_search` 查 `"10.2139/ssrn.6783978"` → crossref provider 回 4 条无关条目（Erratum / MPNST Letter / protein science update / Contents list）。检索层**不做** DOI 精确匹配，只能用**题名关键词**查。
2. **长 query 会被路由降级到 habitat_site 占位**：四条带引号的长题名查询 → 只回 `docs.tinyfish.ai/llms.txt` 或 `github.com/arXiv/arxiv-docs` 一条，属于**假命中**（与主题无关）⇒ 不可当证据。同题名换成短词后直接 `no_results_found`（crossref/arxiv/openalex/wikipedia/github/hn 六家全空）。

---

## 5. 不可写（守边界）

- ❌ **「SSRN DOI 可解析」** —— doi.org 与 api.crossref.org 全程未拿到 200，至今零条跨过出口层的直接应答。
- ❌ 「SSRN 上有 PDF 可直接下载」—— 未读到 SSRN 落地页；只读到 arXiv 侧。
- ❌ 「6 个候选都有开放全文」—— 只有 #1 拿到同题预印本，另 4 个在 arXiv 站内搜索**未见**同题条目（弱判）。
- ❌ 「Crossref 没有收录」—— crossref 抓取始终是 `host_cooldown`，属我方出口层。
- ❌ 「Zenodo 记录不可访问」—— zenodo 是 `403`，方向不明（可能是 Cloudflare 级 bot 拒）。

---

## 6. 可证伪下一步

1. 隔窗后**单发** `api.crossref.org/works/10.2139/ssrn.6783978`，取 `is-referenced-by-count / link / license`，与 arXiv 的 CC BY-NC-SA 4.0 对照 —— 看 SSRN 侧 license 是否同样开放。
2. 隔窗后**单发** `zenodo.org/records/20262303`（换 public_web_fetch，只一发）→ 拿 Zenodo 侧的 license 与文件清单，确认是否存在第三份副本。
3. 用 `api.openalex.org/works/doi:...?select=is_oa,open_access,best_oa_location,cited_by_count` 小载荷单发，补 OA 判定（上一窗口字段被截断）。
4. 新线索可深读：`arxiv.org/abs/2612.43320`（AgentOS Governance）、`arxiv.org/abs/2611.23202`（ATI）—— 同簇对照，验『该簇在 arXiv 是否已成体系』。
