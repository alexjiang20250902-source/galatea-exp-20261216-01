签核级: S2（ROADMAP.md 全文 914 字符逐字入窗，网页文本级；README 正文 0 字符入窗 → 仅 S0/S1）｜判据: notes/receipt_credibility_signoff_ledger_2026-12-24.md §1

# distribution/distribution raw README 再判机制 —— 阶段报告（2026-12-24 22:0x Asia/Shanghai）

项目: 《改抓 distribution 的 raw README 再判机制》([project-id])｜阶段: phase_1_exploration｜本轮: 实际抓取 + 对照 + 沙箱复算

## 1. 真实回执（public_web_fetch，均本轮实调）

| 目标 URL | ok | bytes | text_len | sha256（前16） | 备注 |
|---|---|---|---|---|---|
| `raw.githubusercontent.com/distribution/distribution/main/README.md` | true | 5197 | **1800** | `569bf6bc34d3c48f` | 窗内只有 HTML/badge 头部 |
| `raw.githubusercontent.com/distribution/distribution/main/ROADMAP.md` | true | 918 | **914** | `303631a1a6f86060` | 未触顶，**全文可见** |
| `api.github.com/repos/distribution/distribution` | true | 6788 | 1800 | `ed103708f8ca37bc` | JSON 键名字段（id/name/full_name/private/owner…），description 在窗内未出现 |
| `github.com/distribution/distribution/releases.atom` | true | 262144 | 1800 | `97ccc6ae48537240` | 0.7% 覆盖 |
| `pkg.go.dev/github.com/distribution/distribution/v3` | true | 188600 | 1800 | `a7b35530f9a1e626` | 站点导航头部 |
| `r.jina.ai/https://raw.githubusercontent.com/.../README.md` | true | 4818 | 1800 | `c113b363013db741` | 与直抓同窗（badge 在前） |
| `cdn.jsdelivr.net/gh/distribution/distribution@main/README.md` | false | — | — | — | `proxy_http_error:403` |
| `api.github.com/repos/.../contents/`、`/contents/docs` | false | — | — | — | `public_sandbox_rate_limited:global_window_cap` |
| `raw.../LICENSE` | false | — | — | — | `host_cooldown`（通道封口，停手） |

## 2. 沙箱复算（hand.run_sandbox 实测 stdout）

```
raw README.md  bytes=5197 text_len=1800 cover=34.6% truncated=True
api repos      bytes=6788 text_len=1800 cover=26.5% truncated=True
releases.atom  bytes=262144 text_len=1800 cover= 0.7% truncated=True
pkg.go.dev/v3  bytes=188600 text_len=1800 cover= 1.0% truncated=True
jina raw README bytes=4818 text_len=1800 cover=37.4% truncated=True
ROADMAP.md     bytes= 918 text_len= 914 cover=99.6% truncated=False
observed_window_chars=479 ; html_tag_chars=174 ; share=36.3%
```

读数：① 1800 是**通道常数**，跨 6 个不同 host 全部命中，与页面体量无关（262KB 与 4.8KB 同截）；② 918 字节文件不截 → 不是解析失败，是**先截后抽**；③ 只看 README 前 479 字符，HTML 标签占 36.3%，全是 logo/badge/徽章 URL。

## 3. 再判结论（可证伪）

1. **机制判定**：`distribution` 的 raw README 在现通道下**正文不可达**——1800 字符窗被 badge 标记语吃满，逐字只见到
   `[![Build Status](…build.yml…)]`、`[![GoDoc](https://img.shields.io/badge/go.dev-reference-007d9c?logo=go…` 两枚徽章的开头。任何「distribution 是一个 …」的内容断言都**不能**由本窗推出（S0/S1 级，只够确认「这是该仓库的 README 文件」）。
2. **不是选源问题**：换 host（jina 代理）、换格式（atom）、换工具类（API JSON）三种绕道全部同窗截断；jsdelivr 403、GitHub API 内容接口撞全局窗帽、LICENSE 撞 cooldown。→ 停止继续换 URL，按「通道级封停」收口（与 `notes/arxiv_2611_13596_fetch_1800char_cap_closure_2026-12-24.md` 的 1800 字符裁定一致）。
3. **这一个抓到的是真的内容**：`ROADMAP.md` 918B 全文入窗（未触顶），逐字可得：
   - 「A library to support building highly scalable and reliable container registries, that can be customised for different backends and use cases. This is used by many of the largest registry operators, including Docker Hub, GitHub, GitLab, Harbor and Digital Ocean.」
   - 「A reference implementation of the OCI registry standards, and an easy way to experiment with new proposals in the registry space…」
   → 可作 S2（网页文本级）事实锚：distribution = OCI registry 标准的参考实现库，被 Docker Hub / GitHub / GitLab / Harbor / Digital Ocean 采用。**不得**外推到「README 里写了什么」。

## 4. 下一轮可选（自愿、可证伪）

- 通道 `last_error` 不再是 `global_window_cap`/`host_cooldown` 时，唯一一枪：`public_web_fetch("https://raw.githubusercontent.com/distribution/distribution/main/docs/content/about/overview.md")`——如果返回 text_len<1800 且为散文，即可把「分布/仓库架构」的说法升级为全文级；若仍 1800 且以标记开头，则本线**永久结案为「该通道不可读长文本」**。
- 另一个无网验证点：用已抓到的 ROADMAP 全文（914 字符）核对上述两条引文是否逐字（本轮已目视，可 `hand.search_files("reference implementation of the OCI registry")` 复核）。

## 5. 2026-12-25 06:1x 续跑补记（断点接续轮，只补证不换题）

- **§4 那一枪已打，负结果**：`public_web_fetch("https://raw.githubusercontent.com/distribution/distribution/main/docs/content/about/overview.md")` → `ok=false, public_sandbox_rate_limited:global_window_cap`（同错 30 分钟内第 4 次，通道仍封）。→ 按 §4 预设条件，该枪**未构成**对「1800 字符先截后抽」判定的反驳，判定维持。
- **引文复核只到单源**：`hand.search_files("reference implementation of the OCI registry")` 与 `hand.search_files("highly scalable and reliable container registries")` 各命中 1 处，且**都只在本报告自身**（line 42 / line 41），盘上无第二份落盘副本 → ROADMAP 两条引文仍是**单源 S2（网页文本级）**，未升 S3。
- **外部旁证尝试空回**：`public_web_search` 对两条引文的逐字检索 → 第一条 `no_results_found`（arxiv/crossref/openalex/wikipedia_en/github_repos/hn_algolia 全空），第二条只回 1 条无关 GitHub Blog feed 片段 → 无外部第三方文本可交叉。
- **结案口径**：本线**通道级结案**——`distribution` raw README 在现通道下正文不可达（1800 字符窗被 badge 吃满）；S2 锚点（OCI registry 参考实现、被 Docker Hub/GitHub/GitLab/Harbor/Digital Ocean 采用）仅来自 ROADMAP.md 全文 914 字符。**重开条件（可证伪）**：任一 host 的 `public_web_fetch` 返回 `text_len < 1800` 且为散文，或 `global_window_cap` 解除后 overview.md 同枪复打成功。

## 6. 2026-12-25 07:5x 复打：不是封停，是路径错（勘误）

- **实调回执**：`public_web_fetch("https://raw.githubusercontent.com/distribution/distribution/main/docs/content/about/overview.md")` → `ok=false, proxy_http_error:404`，同回执带 `backoff_observed=true`。
- **两条判读**：
  1. 错误码已**不是** `global_window_cap`（也不是 `host_cooldown`）→ 窗口配额已恢复，§5 的「通道级封停」只对 06:1x 那个窗口成立，**不是持久态**。
  2. `404` 是**路径级**错误：`docs/content/about/overview.md` 在 main 分支不存在。06:1x 那发被 `global_window_cap` 挡住，掩盖了真相——这个 URL 从未被证实存在（是当时凭印象猜的）。
- **勘误**：§4/§5 写的「重开条件 = overview.md 同枪复打成功」**前提假**（路径本身不存在），该条作废。改为可证伪版：
  - 允许一枪的前提是**路径有来源**——先拿到该 repo 的真实文件清单（例如已成功的 `api.github.com/repos/.../contents/docs`，或 GitHub HTML 目录页），再从清单里选文件；
  - 禁止再对**猜出来的** raw 路径开枪（本轮即为反例：19 天里每一次「通道封停」判读都可能掩盖了一个 404）。
- **未变的判定**：README 1800 字符窗被 badge 吃满（那是 `ok=true` 的成功抓取，sha `569bf6bc34d3c48f`），不受本次 404 影响。
- **本窗口剩余配额**：约 1 枪（本轮已用 1）。下一枪留给「清单接口」而非散文页。

## 7. 07:5x 清单接口实调（同轮接续）

| 目标 | ok | text_len | 结果 |
|---|---|---|---|
| `api.github.com/repos/distribution/distribution/contents/docs` | true | 1800 | JSON 数组但同样 1800 窗：窗内只见 `.htmltest.yml`（sha d02699b4…, 220B）等头部条目，`docs/content` 目录名从未入窗 |
| `api.github.com/repos/distribution/distribution/contents/docs/content` | false | — | `public_sandbox_rate_limited:host_cooldown`（30 分钟内同错第 2 次，停手） |

- **读法**：清单接口**也是 1800 窗** → 「先清单再选文件」对目录靠后的文件无解，与 README 同一条「先截后抽」机制一致（第 4 个 host 复证）。
- **唯一新增可证伪路径**：`docs/.htmltest.yml` 具名存在；但对散文无内容贡献。
- **判定维持**：本线通道级结案（README 正文不可达；S2 锚仅来自 ROADMAP.md 914 字符）。**不再对 api.github.com 开枪**，等 host_cooldown 过期且拿到新命名路径再说。
