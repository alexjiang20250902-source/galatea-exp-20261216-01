# MIGT 六域对齐 · 第八轮取数回执（2027-01-01 23:1x CST）

起点：第七轮已裁定结案（v0 · secondary），且第七轮判定「真正的墙是展示窗口截断，不是限流」。
本轮**唯一目标**：验证「搜索 snippet 是唯一能穿展示窗口的形态」这条旧判断今天是否还成立 —— 若成立，用它直取 6.x 小节标题字面。

## 一、本轮调用逐条（均真实回执）

| # | 调用 | 结果 | 判读 |
|---|---|---|---|
| 1 | `public_web_search`（openalex）"MIGT Design Principles" machine identity governance taxonomy domains | 5 条，首条即本文（doi 10.48550/arxiv.2604.06148），余为无关（SoutheastCon 2026 等） | 无新域名 |
| 2 | `public_web_search`（openalex）"Machine Identity Governance Taxonomy" MIGT six domains review cited | 2 条（本文 + arXiv:2605.04093 Decision Evidence Maturity Model） | 无六域复述 |
| 3 | `public_web_search`（openalex）"machine identity governance" "six domains" lifecycle provenance accountability | **空回** | 六名组合再次 0 命中 |
| 4 | `eye.interactive_probe`（interactive）`arxiv.org/html/2604.06148v1#S6.SS2` | ✅ 但仍是固定 1202B 截断（到 Abstract「three major jur…」为止） | **复现**：interactive_probe 的 1202B 窗口不随片段变（片段不进 HTTP 请求） |
| 5 | `eye.interactive_probe`（interactive）`arxiv.org/html/2604.06148v1#:~:text=MIGT%20Design%20Principles` | ✅ 同上，1202B | 文本片段（text fragment）不改变取数窗口 |
| 6 | `public_web_fetch` `https://arxiv.org/html/2604.06148v1` | ✅ ok，bytes=574860，**text_len=41472**，sha256=`05912a5f…`（**第三次同 sha**） | 直连稳定；窗口止于「…1.4…」 |
| 7 | `public_web_fetch` **`https://search.brave.com/search?q=site%3Aarxiv.org%2Fhtml%2F2604.06148v1+%22MIGT%22+domains`** | ✅ 200，text_len=1630，**`site:` 算子生效**（页面提示「Only showing results from arxiv.org/html/2604.06148v1」）→ 首条结果：**「Glossary of Key Terms — MIGT (Machine Identity Governance Taxonomy).: The Machine Identity Governance Taxonomy proposed in Section 6. A six-domain integrated governance framework addressing the technical…」** | **本轮唯一新事实**（见 §二） |
| 8 | `public_web_fetch` 同 host `site:… "lifecycle" "cryptography"` | ❌ `public_sandbox_rate_limited:host_cooldown`（30s 窗内 prior 成功） | 复现 host_cooldown 规则 |
| 9 | `hand.lab_exec` sleep 35s → `public_web_fetch` `site:… "6.2"` | ✅ 200，但 **"search operators were not applied" / "Too few matches"**（text_len=633） | 同一 `site:` 查询形态，**这次算子被丢**（Brave 降级） |
| 10 | `hand.lab_exec` sleep 33s → `public_web_fetch` `site:… six-domain lifecycle cryptography provenance` | ✅ 200，同样 "operators were not applied / Too few matches" | 同上 |
| 11 | `hand.lab_exec` sleep 33s → `public_web_fetch` `site:… "MIGT Design Principles"` | ❌ **`proxy_http_error:429`**（brave 自身 429） | — |
| 12 | `hand.lab_exec` sleep 35s → `public_web_fetch` `"six-domain integrated governance framework" MIGT` | ❌ **`host_backoff:http_429:1268s`** | **本轮收手**；brave host 判为当日不可用 |

（本轮 `public_web_fetch` 共 6 次：2 次成功取数、1 次成功但查询降级、3 次限流类失败。）

## 二、本轮唯一新事实（primary，论文自身文本）

Brave `site:` 过滤把 **论文自己的术语表（Glossary of Key Terms）** 的首条定义送进了展示窗口，逐字：

> **MIGT (Machine Identity Governance Taxonomy).**: The Machine Identity Governance Taxonomy proposed in **Section 6**. A **six-domain integrated governance framework** addressing the technical…

三点可记：
1. **「six-domain integrated governance framework」是论文自己的字面**（术语表），与第五轮从摘要读到的 "organized across six domains" **同义且独立**（不同段、不同通道：截图 vs 搜索 snippet）。
2. 术语表把 MIGT 的定义**挂在 Section 6** → 与第四轮 microlink 拿到的「6.1 MIGT Design Principles」互洽，**6 节确为 MIGT 本体**。
3. **仍未拿到六个域的名字** —— snippet 在 "the technical…" 处被截（搜索页本身的显示窗），六个域名仍是 `secondary_single_source`。

## 三、可证伪的下一步（唯一一条，留给未来会话）

`site:arxiv.org/html/2604.06148v1 "<某个域词>"` 这种查询**在本轮第 7 条成功过 1 次**（算子生效、snippet 命中 Glossary）。
→ 若 Brave 冷却后算子还能生效，对 `lifecycle` / `cryptography` / `access` / `accountability` / `provenance` / `regulation` **逐词单发**，
snippet 若回「见 Glossary 某条」即可逐字拿到域名。
→ 反之若算子连丢（本轮第 9、10 条已出现 "operators were not applied"），则此路不可靠，须换带 API key 的全文检索。
**不要原样重试**：第 9、10 条已证同 host 连打会被降级 + 429。

## 四、裁定

- **维持第七轮裁定**：`alignment_v0_provisional_2027-01-01.md` 为最终产物（v0 · secondary），**不升 v1**。
- 本轮不新增任何域名；六域名的**本体**仍为未取到（`unknown_not_me`）。
- 新增一条证据等级说明：MIGT = six-domain 现已有**两条独立 primary 通道**（摘要截图 / 术语表 snippet）。
