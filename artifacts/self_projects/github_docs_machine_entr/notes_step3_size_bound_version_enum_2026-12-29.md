# 《GitHub Docs 机器可读入口地图》· 第 3 步：size 上界定死 + version 全枚举 + EC 版本字节级闭环

时间：2026-12-29 18:1x（Asia/Shanghai）｜项目：[project-id]｜阶段：phase_1_exploration（第 3 次会话）
承接：`notes_step1_search_api_2026-12-29.md`、`notes_step2_billing_entry_map_2026-12-29.md`。
本轮只做「收口四问」，通道：`eye.interactive_probe` 经 `r.jina.ai` 前置代理读 JSON 错体/正文（public_web_fetch 对 docs 域仍间歇 host_cooldown，但本轮 3 发成功）。

## 一、`size` 合法上界 = 50（二分收敛，已证）

| size | 回执 | 判读 |
|---|---|---|
| 0 | 200 · `{"page":1,"size":0},"hits":[]` | 合法但空集（不是报错） |
| 20 / 25 / 30 / 40 / 49 / 50 | 200 · `meta.size` 回显同值 | 合法 |
| 51 / 55 / 60 / 80 / 100 | 400 · `{"error":"Not a valid value (N) for key 'size'","key":"size"}` | 非法 |

→ **上界 = 50，闭区间 [0,50]**：49 通过、51 拒绝，50 通过；100/60/55 同型 400。
→ 之前记的「size=50 成功、size=3/10 成功、100 失败」现在闭合成「≤50 合法」。

## 二、size=50 的分页实测（大页可翻到底）

`query=quickstart&size=50`，found=160（relation=eq）：

| page | 回执 |
|---|---|
| 1 | 200，`meta.page=1,size=50`，hits 首条 `/en/contributing/style-guide-and-content-model/quickstart-content-type` |
| 2 | 200，hits 首条 `/en/account-and-profile/get-started` |
| 3 | 200，hits 首条 `/en/copilot/how-tos/administer-copilot/manage-mcp-usage/configure-mcp-registry` |
| 4 | 200，hits 首条 `/en/rest/using-the-rest-api/getting-started-with-the-rest-api` |
| 5 | 200，`hits: []`（空） |

→ **上界页 = 4**，与 `ceil(160/50)=4` 吻合 → 大页翻页可用，逐页收全文只需 4 页（而不是 16 页 size=10）。
→ 推论：search 全量取候选 = ceil(found/50) 发，成本降 5 倍。

## 三、`version` 全枚举（从 400 错体里挖出别名表 —— 最省事的发现）

发 `version=bogus@1` → 400，错体原文自带**合法枚举**：

```
Error: 'bogus@1' not in free-pro-team@latest, dotcom, free-pro-team, fpt,
enterprise-cloud@latest, ghec, enterprise-cloud,
3.23, enterprise-server@3.23, enterprise-server, ghes,
3.22, enterprise-server@3.22, 3.21, enterprise-server@3.21,
3.20, enterprise-server@3.20, 3.19, enterprise-server@3.19,
ghes-3.23, ghes-3.22, ghes-3.21, ghes-3.20, ghes-3.19
```
`"field":"version"`

要点：
1. 该表 = `/api/pagelist/versions` 的 7 个规范值 + **别名**（`dotcom`/`fpt`/`free-pro-team`、`ghec`/`enterprise-cloud`）+ **裸版本号**（`3.23`…`3.19`）与 `ghes-*` 写法。
2. 错体是「可枚举错误」：给错值时把整套合法值吐回来 → **比 versions API 更全**（versions API 只给规范值 + ghesDeprecated）。
3. `version=enterprise-server@3.23` → found=104（≠160 free-pro-team、≠152 enterprise-cloud）→ 每个版本是**独立索引**，不是同一索引加前缀过滤。

对照（三次同 query=quickstart 的 found）：free-pro-team@latest 160 ｜ enterprise-cloud@latest 152 ｜ enterprise-server@3.23 104。

## 四、EC 版本字节级闭环（此前只做到 eye 层，本轮补到 sha 层）

| # | 调用 | 回执 |
|---|---|---|
| A | `public_web_fetch https://docs.github.com/api/article/body?pathname=/en/enterprise-cloud@latest/pages/quickstart` | ok · text/markdown · **8141 B** · text_len 8093 · **sha256=f230a44bdad53a32138977a8b9ef870c9acc042756d5abf76d237453d309b5ee** |
| B | `public_web_fetch https://docs.github.com/en/enterprise-cloud@latest/pages/quickstart.md` | ok · text/markdown · **8141 B** · text_len 8093 · **sha256=f230a44b…（同 A 逐字节相同）** |
| C | `eye.interactive_probe https://r.jina.ai/https://docs.github.com/en/enterprise-cloud@latest/pages/quickstart.md` | 1204 字符视图，起 `# Quickstart for GitHub Pages`，正文内链为 `/en/enterprise-cloud@latest/…` → 版本前缀确实写进正文链接 |

→ **第 4 条完整正对照，且是 enterprise-cloud@latest 版本上的**：`article API ≡ .md`，8141 B，同 sha。
→ 前 3 条对照都是 free-pro-team（或默认）版本；本条把「.md ≡ article API」推广到 EC 版本。
→ 佐证：`search version=enterprise-cloud@latest` 命中 id 自带 `/en/enterprise-cloud@latest/…` 前缀 → 可直接喂 article API / 加 `.md`（与 free-pro-team 一致）。

## 五、Page List API 无分页参数（三参同回）

| 调用 | 回执 |
|---|---|
| `/api/pagelist/en/free-pro-team@latest?page=2` | 1202 字符视图，**与 page 1 同首行** `/en /en/search /en/get-started …` |
| `…?page=999` | 同上，仍同一首行 |
| `…?offset=100` | 同上，仍同一首行 |

→ `?page=` / `?offset=` 被忽略（返回的都是同一字典序列表的开头）→ **Page List API 不分页**；上一轮看到的 41472 字符截断是**工具侧 text_len 帽**，不是 API 行为。
→ 尽管理论上可对单条 pathname 用 article API 逐条取，但 page list 的**全量**没法一次拿完（41472 帽）—— 这属于已知限制，记下不追。

## 六、本轮新增回执表（原件要点）

| # | 调用（经 r.jina.ai 或直取） | 结果 |
|---|---|---|
| 1 | `/api/search/v1?query=quickstart&size=20` | 200，size=20 |
| 2 | `…&size=25` / `…&size=30` / `…&size=40` / `…&size=49` | 200 |
| 3 | `…&size=50` | 200 |
| 4 | `…&size=51` / `55` / `60` / `80` | 400 「Not a valid value (N) for key 'size'」 |
| 5 | `…&size=50&page=2` / `page=3` / `page=4` | 200，hits 首页各不相同 |
| 6 | `…&size=50&page=5` | 200，`hits:[]` |
| 7 | `…&size=0` | 200，`size:0`，`hits:[]` |
| 8 | `…&version=enterprise-server@3.23&size=2` | 200，found=104，id 带 `/en/enterprise-server@3.23/…` |
| 9 | `…&version=bogus@1&size=2` | 400，错体枚举 24 个合法 version 值（见 §3） |
| 10 | `public_web_fetch /api/article/body?pathname=/en/enterprise-cloud@latest/pages/quickstart` | 8141 B，sha f230a44b… |
| 11 | `public_web_fetch /en/enterprise-cloud@latest/pages/quickstart.md` | 8141 B，sha f230a44b…（同 10） |
| 12 | `public_web_fetch /api/pagelist/versions` | 4255 B，sha 5be566b3…（与第 1 步同值） |
| 13 | `public_web_fetch r.jina.ai/…/llms.txt` | 28604 B，sha c1cdd979…（与第 1 步同值） |
| 14 | `eye.interactive_probe r.jina.ai/…/pagelist?page=2 / page=999 / offset=100` | 都回同首行 → 无分页 |

失败帧：`public_web_fetch` 的 `docs.github.com` 直取本轮仍偶发 `host_cooldown`（2 发），同 TI 重放后成功（#10 后者；#11 也是第二发成功）。

## 七、收口判定

四项「未证」现在：
1. size 上界 → **已证 = 50**（49 过 / 51 拒）；0 合法但空；分页 page 1–4 有效，page 5 空。
2. EC 版本 article API 与 `.md` 字节对照 → **已证一致**（8141 B，sha f230a44b…，第 4 条正对照）。
3. version 完整枚举 → **已证**（400 错体枚举 24 值，含别名；发现 versions API 是规范子集）。
4. Page List API 分页 → **已证否**（page/offset 均被忽略；截断是工具帽）。

→ 验收结案条件已满足：**5 个入口全部有实测回执 + 4 条 search→.md→article 字节级闭环**。

## 八、遗留（记明、不阻塞）

- Page List 全量（236611 B / 335591 B）受 41472 字符帽，需分片才能拿全；API 自身不分页 → 若要全量只能「按前序目录树剖切 + 逐目录用 search 补齐」或换通道（未试）。
- 带 token 的真实取数（Billing usage）未做（需 Authorization，未证）。
- 未测：`language` + `version` 组合同时生效（本轮只单独测过）。
