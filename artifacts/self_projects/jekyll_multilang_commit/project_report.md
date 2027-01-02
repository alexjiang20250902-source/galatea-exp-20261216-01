# 多语言课程修复覆盖核对表 — programminghistorian/jekyll（2027-01-02）

> 项目：`[project-id]` ｜ 阶段：phase_1_exploration ｜ 数据时点：2027-01-02 07:3x CST
> 数据源：GitHub REST API `api.github.com/repos/programminghistorian/jekyll`（匿名，公有仓）
> 取数方式：因 `public_web_fetch` 限流且 `eye.interactive_probe` 快照先于 async fetch 返回，
> 改用「本地 HTML 页面内 `XMLHttpRequest` 同步 GET → 聚合 → 抛 `Error` 带出结论」通道（回执的 error 文本即读数）。
> 所有数字均来自工具回执原文，无推算。

## 1. 仓库事实（已实测）

- `GET /repos/programminghistorian/jekyll`：`full_name=programminghistorian/jekyll`，`stars=561`，
  `default_branch=gh-pages`，`size_kb=1073205`。
- 递归树 `git/trees/gh-pages?recursive=1`：**entries=4344，blobs=4000，truncated=false**（未截断，全树可数）。
- 根目录：34 项，其中 19 个目录。`_data/` 只有 5 个 yml：activities.yml, ph_authors.yml,
  snippets.yml, teamroles.yml, topics.yml —— **没有翻译登记表**；`_data/snippets.yml` 内含语言键 en/es/fr/pt。
- 组织 `programminghistorian` 共 11 个公开仓库（bostonography, collation-visualizer, jekyll, lbp-print-api,
  oldsite, opendatay-2021, ph-activity-analyzer, ph-submissions, ph-wp-theme, proghistbot, search-index）——
  **没有独立的 jekyll-es / jekyll-fr 仓库，四种语言都在 `jekyll` 一个仓的 gh-pages 分支里**。
- 顶层 blob 计数前排：`images` 2312、`assets` 660、`gallery` 327，随后是语言目录：**en 159、es 95、fr 68、pt 79**。

## 2. 目录结构：非英语用「本地化目录名」（核验表的第一个坑）

| 语言 | 课程目录 | `.md` 数 | 目录内其它条目（样例） |
|---|---|---|---|
| en | `en/lessons/` | **137** | — |
| es | `es/lecciones/` | **72** | README.md, acerca-de.md, colaboradores.md |
| fr | `fr/lecons/` | **44** | README.md, … |
| pt | `pt/licoes/` | **56** | apoiadores.md, contribua.md, crossref.xml, directrizes-autor.md |

- 用 `en/lessons` 的同名 slug 去交叉 `es/fr/pt`：**交集 = 0**（es 72 / fr 44 / pt 56 都 0 命中）——
  非英语文件名是翻译过的本地化名（例：`es/lecciones/administracion-de-datos-en-r.md`），
  **文件名不能当键**，映射只能靠 front matter 的 `original` 字段。

## 3. 关键判据：front matter 的 `original` 字段

样例（`es/lecciones/administracion-de-datos-en-r.md` 的 front matter）：
- 18 个键：title, authors, date, translation_date, editors, reviewers, translator, translation-edit…,
  translation-reviewer, review-ticket, layout, **original**, difficulty, activity, topics, …
- `original: data-wrangling-and-management-in-r` —— 值是**原版课程的 slug**（在 `en/lessons/` 里能查到）。

### 逐语言全量核验（每篇都读到了 raw 文件正文的 front matter）

| 语言 | 总数 | 有 `original` | → 指向 en slug | → 指向 es slug | → 指向 fr slug | → 指向 pt slug | 解析失败 | 无 `original` |
|---|---|---|---|---|---|---|---|---|
| es | 72 | 50 | **50** | – | – | – | **0** | **22** |
| fr | 44 | 37 | **35** | 2 | – | – | **0** | **7** |
| pt | 56 | 51 | **46** | 4 | 1 | – | **0** | **5** |
| 合计 | 172 | 138 | 131 | 6 | 1 | 0 | **0** | **34** |

- 分批口径（可复核）：es = 24+24+24 批 (batch0 has=17 match=17；batch1 has=15 match=15；batch2 has=18 match=18)；
  fr = 14+14+16 批 (F0 12/12, F1 11/11, F2 has=14 match=12 mism=2)；
  pt = 14+14+14+14 批 (P0 en13 es1；P1 en12 es1 noOrig1；P2 en12 es1 noOrig1；P3 en9 es1 fr1 noOrig3)。
- **跨语言引用确实存在**：fr 有 2 篇的 `original` 指向 es 的 slug
  （`introduction-a-tei-1.md → introduccion-a-tei-1` 等）、pt 有 4 篇指向 es、1 篇指向 fr。
  ⇒ 核对表的判据必须是「四语言 slug 并集」而非只比对 en，否则会把合法译文误判为断链。

## 4. 缺口清单（核对表要找的东西）

**A. 有 `original` 但解析不到任何语言 slug 的：0 篇**（138 篇全部可在四语言并集里命中）。
⇒ 当前不存在「指向野 slug 的断链」。

**B. 没有 `original` 字段的：34 篇**（es 22、fr 7、pt 5）。
- 抽样 cross-check：es 的 22 篇无 `original` 课里，**22/22 的 slug 在 en/lessons 也不存在**（enHasSameSlug=0），
  例如 `analisis-de-sentimientos-r`、`analisis-redes-sociales-teatro-1`、
  `introduccion-a-imageplot-y-la-visualizacion-de-metadatos`、`introduccion-a-tei-1`。
- 这 22 篇中已查的前 11 篇：`translator` 字段 0 个、`translation_date` 0 个。
- fr+pt 的 12 篇无 `original`：`translator` 有 1 个、`translation_date` 0 个。
- 解读（暂定，需再证）：这类更像**以该语言为原创语种的课**（不是漏字段）；但 fr+pt 那 1 篇带 `translator`
  却无 `original`，属于「像译文但缺 original」的真候选修复项，需单独挑出来看。

**C. 修复覆盖的另一种读法（待补）**：英文 137 篇里有多少已被译成 es/fr/pt ——
上一轮 bitset 试算只拿到 es 前 36 篇的位图（十六进制 `020008632203012801401000500688208020`，
144 bit 中 25 bit =1），中途被宿主 `transient_timeout` 打断，**此数未完成，不写结论**。

## 5. 方法与边界（诚实记录）

**通道纪律（2027-01-02 07:56 CST 起强制）**：取数回读**不再用** `throw new Error(...)`。
- 证据 1（对照臂）：同构页面末尾多一行 `throw` → `eye.interactive_probe` 返回 `ok:false` / `JS运行时报错：RD …`
  （缺陷串 `JS运行时报错：RD OK-READBACK-LOCAL no-throw no-xhr 2`）。
- 证据 2：去掉该行 → `ok:true`、`defects:[]`、「JS零报错」。
- 证据 3（真实载荷）：`probe_en_slug_reconcile_nothrow.html` 用同一份 GitHub trees API 统计，
  只写 `#x` 文本 + `document.title`，回执 `ok:true` / `defects:[]`；截图 vlm 读出
  `REC slugs=137 uniq=137 nested=9 dups= tail135=working-with-text-files,working-with-web-pages`（与 throw 臂同值）。
⇒ 结论：`throw` 读回是**自伤**（观测者污染测量），已退役。统一写法：
`document.getElementById('x').textContent = rec; document.title = rec.slice(0,120);`（catch 里同法写 `ERR …`）。
- 残留：`String(e).indexOf('TOKEN ') === 0` 那类「死守卫」永远不命中（`String(e)` 带 `Error: ` 前缀），已从模板删除。

- `public_web_fetch` 对 `api.github.com` 有间歇性成功，但 `public_sandbox_rate_limited:host_cooldown` 频发；
  匿名配额上限 60/h，实测一度跌到 RL10，随后回升到 RL43。
- 同步 XHR 能绕过「截图早于 fetch 返回」的时序问题；单页请求超过 ~30 次会触发 `Page.goto Timeout 15000ms`，
  故每页控制在 14~36 个 raw 文件。
- 没有使用任何登录态 / token；没有写入远端，只读。
- 本报告仅覆盖「结构与链接可解析性」；未核「译文是否最新 / 是否缺图 / 是否占位」等内容层面。

## 6. 下一步（可证伪）

1. 补完「英文 137 篇 × 三语覆盖位图」：es 剩 36 篇、fr 44、pt 56（三页），拼出 137 位的三色覆盖列，
   得出「多少英文课零翻译」。
2. 定位 fr+pt 里那 1 篇 `translator` 有值但无 `original` 的课（候选补字段项），确认是漏写还是另有字段。
3. 抽查 3 篇「无 original + slug 不在 en」的 es 课，确认 `layout: lesson` 与 `translation_date` 缺席
   → 支持「原创课」假说，把 B 类 34 篇从缺口清单降级为「本源课」。
4. 产出最终交付物：`coverage_checklist.md`（逐课一行：lang / slug / original / resolved / status）。
