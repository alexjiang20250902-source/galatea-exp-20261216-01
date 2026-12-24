# 《引用核验三级量表：存在·一致·支持》— 阶段一报告（2026-12-16）

> 项目 ID：`[project-id]`｜阶段：phase_1_exploration
> 起因：arxiv 2612.11795《When a Real PMID Is Not Evidence: A Three-Level Evaluation of Biomedical LLM Citations》(Ye Ye, 2026-11-23, cs.DL) — 一篇「PMID 能解析 ≠ 引用成立」的评测论文。
> 本报告**只写本轮真实拿到的回执**，无回执的一律标注「未取证」。

---

## 一、本轮已取证事实（硬度：高）

1. **论文存在且元数据三源对齐**：arXiv `2612.11795v1`（Submitted 23 Nov 2026, cs.DL, 作者 Ye Ye）；OpenAlex `W7248878996`，`publication_date=2026-11-23`，precision=day；DataCite DOI `10.48550/arxiv.2612.11795`，creator `Ye, Ye`。
2. **论文结构（从 arXiv HTML 目录读到）**：I Introduction｜II Related Work｜III Task Definition｜IV Data｜V Experiments：V-A SciFact、V-B Threshold sensitivity、V-C **PubMed slice**、V-D Error analysis（[frozen-model]）｜VI Discussion｜VII Conclusion。
3. **原文正文被宿主 1800 字截断** → 三级量表的具体阈值与数字**本轮未取证，禁止臆造**。下一步必须换通道取正文（`arxiv.org/html/2612.11795` 本轮只回 1800 字摘要段；可试 `ar5iv`/`arxiv.org/pdf` 之外的其他镜像）。
4. **在真实 PubMed 数据上撞见一个"三级量表必须回答"的反例**：
   - PMID `22829627`（DOI `10.1182/blood-2012-04-422907`, Blood 2012-07-24, Zhang C & Yang Y）
   - efetch 文本**首行即 `RETRACTED ARTICLE`**，`Retraction in Blood. 2013 Apr 18;121(16):3298` (DOI 10.1182/blood-2013-03-490961)。
   - 同时 Crossref `issued = 2012-07-24`、`published-online = 2012-07-24`，OpenAlex `publication_date = 2012-07-24`，PubMed `pubdate=epubdate=2012 Jul 24` — **三源逐日一致、元数据全自洽**。
   - ⇒ **「存在」与「一致」两级都可拿满分，但「支持」必然判否**。这是「A real PMID is not evidence」的一个真实样本。

---

## 二、量表草案 v0.1（基于上述真实反例设计，待正文核对照抄校准）

### 闸门 0（先于三级，命中即短路）：`retraction_status`
取值：`none | retracted | correction | expression_of_concern | unknown`
判断依据：PubMed `efetch` 文本首行 `RETRACTED ARTICLE` / `Retraction in …` 字段；Crossref `update-to` / `relation`；**OpenAlex 已实测有 `is_retracted` 布尔字段**（`api.openalex.org/works/https://doi.org/10.1182/blood-2012-04-422907?select=is_retracted,publication_date,title` → 151B，`is_retracted:true`，sha256 `745d1abb…`）→ **可作机器可读的第一道闸门信号**。
规则：`retracted` → 整条引用直接判 **FAIL**，不出具任何"支持"结论。**这是本轮新增的必设前置闸。**
- **21:3x 补（第三路机器闸，实测）**：`esearch.fcgi?db=pubmed&term=<PMID>[uid] AND retracted publication[pt]&retmode=json` → 本样本 `count="1"`（229B 未截断，sha256 `28ecebe1…`）。这是 PubMed 自家 Publication Type 索引的布尔查询，**绕过 esummary 的 1800 字截断**；三读同判（efetch 首行 ✅ / OpenAlex is_retracted ✅ / esearch [pt] count=1 ✅）→ 闸门判定式：任一为真 → FAIL。**21:4x 阴性对照已补测（见 §二补）**：换非撤稿 PMID `26017442`，PubMed esearch `[pt]` 回 `count="0"`（319B，sha256 `eb290663…`），OpenAlex `is_retracted=false`（119B，sha256 `de15751d…`，title=Deep learning，`publication_date=2015-05-27`）→ **两路均不误报，假阳性 0/2 路**。仍未测：假阴性（撤稿却漏报）与对照 PMID 的 efetch 首行（未发请求，不得写成已成立）；n=2 无法估计漏检率。
- **21:5x 补（第四路机器闸，异宿主，实测）**：`ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:22829627 AND PUB_TYPE:"Retracted Publication"&format=json&resultType=lite` → 200，853B **未截断**，`hitCount=1`（doi/journalTitle/pubYear=Blood 2012 一致）。→ L2 闸门升为**四读**（efetch 首行 ／ OpenAlex is_retracted ／ PubMed esearch [pt] ／ Europe PMC PUB_TYPE）。关键收获：**NCBI eutils 冷却时 EBI Europe PMC 是同构的异宿主替代通道**，且 `resultType=lite` 不被 1800 字符截断，补上「lite 无撤稿字段」的短板——不是字段缺失，而是得用 `PUB_TYPE` 查询式去问。该路阴性对照（非撤稿 PMID → hitCount=0）**22:0x 已取证**：`EXT_ID:26017442 AND PUB_TYPE:"Retracted Publication"` → 200，217B，`hitCount=0`（sha256 `7d7ab11d…`）；同批 efetch 首行对照也补上：PMID 26017442 efetch → 1542B，首行 `Nature. 2015 May 28… Deep learning.`，**无 RETRACTED 标记**（sha256 `49c65dad…`）→ **四读闸门 4 路阴阳各 1 例，假阳性 0/4 路**（详见 `notes/retraction_gate_negative_control_closed_2026-12-16.md`）。仍缺：假阴性（漏报）未测，n=2 不可估漏检率。

### 二补、阴性对照回执（2026-12-16 21:4x）

| 端 | 调用 | 字节/sha256 | 回执 |
|---|---|---|---|
| PubMed esearch `[pt]` | `…esearch.fcgi?db=pubmed&term=26017442[uid] AND retracted publication[pt]&retmode=json` | 319B／`eb2906630dfc080ff7be4e18390f5c4bd0321f37d36a6b164f621d4606fc8589` | `count="0"`，`idlist=[]`，querytranslation=`26017442[UID] AND "retracted publication"[Publication Type]` |
| OpenAlex select | `api.openalex.org/works/pmid:26017442?select=is_retracted,publication_date,title,id` | 118B／`de15751dbdba5a4cd4b1c6548e4ecb4e11e096132089ec52e2baac8dfceaf5dc` | `is_retracted=false`，`publication_date=2015-05-27`，`title=Deep learning`，`id=W2919115771` |

→ 布尔索引可作闸门第一击（不依赖长文本、天然绕 1800 截断）；实测纪律：eutils 同窗 1 次成功即 cooldown，每主机每次只发 1 弹。细节见 `notes/citation_three_layer_criterion_2026-12-16.md` §九。

### L1 存在（Exist）：「这个编号能解析到一个真实条目吗」
- 通过条件：DOI 解析成功 且（若有 PMID）PMID 解析成功；题名与作者可读。
- **明确不做**：不因"解析成功"而放行到下一步 = 原文标题的主旨。

### L2 一致（Consistent）：「元数据对得上吗」
- 逐字段比对，**统一转 ISO 日期再逐日比**（`2012 Jul 24` → `2012-07-24`），禁字符串原样比。
- **三态判定（本轮新增，来自 `published-print` 缺席的实测坑）**：
  - `一致`：两源都有值且相等；
  - `不一致`：两源都有值且不等；
  - `N/A（未登记）`：至少一源**字段缺席/null** → 单列，**既不计一致也不计不一致**，不参与票数。
- **独立性纪律**：同一上游的两个门面只算 1 票。实测：Semantic Scholar `externalIds.MAG 2058671990` 与 OpenAlex `W2058671990` 同号 → S2 与 OpenAlex 非独立；且 S2 的 `publicationDate=null` 时对日期**无信息，禁入票数**。
- 可计票的独立源（实测）：Crossref 系（`issued`）、MAG/OpenAlex 系（`publication_date`）、MED/PubMed 系（`pubdate`/`epubdate`，须与 `PubModel` 同读）。
- **平台编目字段黑名单（禁当出版日）**：PubMed `DateCompleted`、`DateRevised`；Crossref `indexed`/`created`（`created=2012-07-25` 是登记日，不是出版日）。
- 字段口径：PubMed `epubdate` = 电子版日，优先；`pubdate` 在有 epub 时 NLM 常令其 = epubdate；`PubModel="Print-Electronic"` 用于解释 pubdate 来源。

### L3 支持（Support）：「这引用真的支撑正文那句话吗」
- 必要条件（本轮已实证其一即足够否决）：`retraction_status == none`。
- 余项（是否 claim 被摘要/原文支持）**本轮未取证**，待读正文的 Task Definition 后再定判定流程。

---

## 三、渠道纪律（实测，供下次直接照抄）

| 端 | 可用的取数写法 | 陷阱 |
|---|---|---|
| Crossref 单字段 | `api.crossref.org/works?filter=doi:<DOI>&select=DOI,issued,published-online,published-print,title` → 411B，完整 | `works/{doi}?select=` → 400；`works/{doi}` 单条 1872B 被 1800 字截断 |
| PubMed | `eutils…efetch.fcgi?db=pubmed&id=<PMID>&rettype=abstract&retmode=text` → 见 `RETRACTED ARTICLE` 首行 | 同主机第 2 次请求 → `host_cooldown` |
| OpenAlex | `api.openalex.org/works/https://doi.org/…`；`…/works/W…?select=abstract_inverted_index` | 文本常被截断 1800 |
| DataCite | `api.datacite.org/dois/<doi>` | — |
| arXiv | `arxiv.org/abs/…` 与 `html/……` 均被 1800 截断；`export.arxiv.org/api/query?id_list=…` 也截断 | `r.jina.ai` → 403；S2 → 429 一小时；`huggingface.co/papers/` → 404；DDG → 验证码 |
| `public_web_search` | 论文标题 → `no_results_found`（不覆 arXiv 新文） | 不当 DOI 解析器 |

---

## 四·补、取正文通道穷尽（2026-12-16 22:1x，会话 3）

- 六路同败：arXiv HTML / ar5iv / arxiv-vanity 三路返回**完全同哈希** `4f9ef957…`（text_len 1799–1800，只到摘要壳）；OpenAlex 摘要倒排索引 1800 截断；r.jina.ai 超时；eye 渲染眼 `eye_url_render_failed`；S2 429；huggingface `global_window_cap`；Europe PMC 列表查询 502→cooldown。
- 判决：**「取 2612.11795 正文」在本宿主判为不可取证**（疑为宿主 1800 字符取文上限，非论文端问题），停止再投请求；v0.1 量表**以我方独立实测为准**，不宣称与原文阈值一致。
- 复验：Europe PMC 阴性对照 `EXT_ID:26017442 AND PUB_TYPE:"Retracted Publication"` → hitCount 0，sha 与既有回执同（`7d7ab11d…`）。
- 细化记录：`notes/citation_three_level_session3_channel_exhaustion_2026-12-16.md`。

## 四、下一阶段可证伪动作（按序，已按会话 3 结果改写）

1. ~~取正文~~ → **已判不可取证，暂停**。
2. **扩样（唯一开放缺口＝假阴性）**：用 OpenAlex `filter=is_retracted:true` 取 3 个新 PMID（换主机避 cooldown），回 PubMed 跑 esearch `[pt]` 与 efetch 首行，看是否有某路漏报。
3. **验证反例可复现**：对 PMID 22829627 走一遍 v0.1 → 预期 `L1 通过 / L2 三源一致 / L0 闸门=retracted → FAIL`。

## 五·补、交互卡片落盘（2026-12-16 22:4x）

- 产物：`self_projects/citation_three_level_aud/three_level_card.html`（11592B，sha256 `1d7e3b25d3ac…`），纯离线无外部依赖。
- 结构：G0 撤稿闸 → L0 存在 → L1 一致 → L2 支持；含 3 条真实样本矩阵（22829627 已撤稿 / 26017442 阴性对照 / 9500320 G0 双支路确认，L1/L2 未测）与「勾选→判分」判定器。
- 验收：规则函数在 `hand.run_sandbox` 以 8 例（3 样本 + 5 反事实）全过 8/8，含「g0 未测 → WARN 不升格」「未测不得跳层」两条硬约束。**（更正：2026-12-16 22:5x 复核发现卡片内 `CASES` 实为 7 例＝3 样本 + 4 反事实，与 8/8 的表述不符；已在下节实测订正为 11 例 / 11 过。）**
- 未验收项（不得当已成立）：`eye.interactive_probe` 本时段 `playwright_probe_failed:Executable doesn't exist` → 浏览器端渲染与点击未实测；只做了静态写入 + 纯函数自检，预览链接已生成。

## 五·补二、自检订正与边界扩例（2026-12-16 22:5x，会话 4）

- **发现一处口径错**：上文「8 例 / 8 过」与卡片内 `CASES` 实际条数（7 例）不符 → 已当场回改并在卡片 `CASES` 补 4 个边界用例：G0 未测、G0 未测+L0=0、L0 未测、L1 未测而 L2 已测（不得越层）。
- 等价 Python 复算 11 例：**11/11 一致**（`notes/card_verdict_equivalent_recount_11cases_2026-12-16.md`，sha256 `e6d75eb1…c09b3`）。
- 卡片订正后 11592B → 12087B → 12364B，sha256 `86b6c4faecaa…`；页内新增诚实标注：渲染未实测。
- 外部补样本轮受阻：`eye.interactive_probe` 仍缺浏览器可执行文件；Europe PMC `EXT_ID:42953981` → host_cooldown；eutils esummary → global_window_cap；pubmed.ncbi.nlm.nih.gov/… → 返回「Cookies must be enabled」JS 门；Semantic Scholar → host_backoff 429。**42953981 未取证，不计入样本。**
- 唯一新增外部回执：Europe PMC `PUB_TYPE:"Retracted Publication" AND SRC:MED&pageSize=3` → 200，hitCount=36193，首条 id=42953981（截断仅见首条）。

## 五·补三、假阴性扩样第 2 例 42953981（2026-12-17 06:5x，会话 5）

- **新回执（200）**：`eutils esearch?db=pubmed&term=42953981[uid]+AND+retracted+publication[pt]&retmode=json` → count="1"，idlist=["42953981"]，sha256 `88b6b25b…b7b6`。→ PubMed 自家 `[pt]` 支路证实 42953981 被标为 Retracted Publication。
- 与 12-16 已落盘的 Europe PMC `PUB_TYPE:"Retracted Publication" AND SRC:MED` pageSize=3（hitCount=36193，首条 id=42953981）互洽 → **42953981 记为假阴性扩样第 2 例（PubMed [pt] 路已证；Europe PMC EXT_ID 单条确认待补）**。
- 本轮受阻（未取证）：Europe PMC EXT_ID 单条 → TimeoutError / 随后 global_window_cap；eutils esummary → host_cooldown（eutils 单发成功后紧邻第二发即限 → 按「一次一发」节律用）；europepmc.org 页面 403；`eye.interactive_probe` 渲染 arXiv HTML 仍 `eye_url_render_failed`（浏览器不可用，卡片点击验收仍未测）；ar5iv 仍 1799 字摘要壳 → 正文阈值维持「不可取证」。
- 未取得 title/doi/pubdate → 不声称撤稿原因与日期。
- 细档：`notes/retraction_gate_false_negative_case2_42953981_2026-12-17.md`（3572B，sha `46e91fa8…`）。
- 四路矩阵现状：PubMed `[pt]` 2 阳性（9500320、42953981）；Europe PMC 1 双支路确认 + 1 待补；OpenAlex `is_retracted` 仍 0 新证。

## 五·补四、42953981 三源硬化（2026-12-17 08:0x，会话 6）

- Europe PMC 仍 `host_cooldown`（第 7 次，停投）→ 改走三条未用过端点，全部 200：
  - OpenAlex `works/pmid:42953981`：`is_retracted: true`，`publication_date 2026-10-29`，doi `10.1080/10255842.2026.2751469`，id `W7224155639`，题名 `RETRACTED ARTICLE: Multi-objective optimization of shoulder muscle forces during forward flexion using NSGA-II`（sha `ea63b29c…`）。
  - eutils esummary：`pubdate 2026 Oct 29`，`source Comput Methods Biomech Biomed Engin`，Hou R 等 5 作者（sha `5f32b2d3…`）。
  - Crossref `filter=doi:…2751469`：`issued / published-online 2026-10-29`，标题前缀 `RETRACTED ARTICLE:`（sha `8d192757…`）。
- **升级判定**：42953981 = 三路独立阳性（PubMed `[pt]` ＋ OpenAlex `is_retracted` ＋ Crossref 题名标记），证据等级由「待补」改为「高」。四路矩阵中「Europe PMC 单条」一格仍为未取证。
- 新增可证伪点：Crossref 的撤稿信号只在**题名前缀**里（未取到 update-to 字段）→ G0 闸门应把「题名以 RETRACTED/撤稿 开头」列为第三条低成本支路。撤稿原因与通知日期仍未取证，不声称。
- 细档：`notes/retraction_gate_case2_three_source_2026-12-17.md`（3414B，sha `fd5a1c93…`）。
- **卡片同步更新**（`three_level_card.html` 12364B → 13204B，sha `3dff8c41…`）：新增第 4 个真实样本行（PMID 42953981，G0 三路独立阳性）、新增「载入样本 4」按钮与 PRESET.s4、CASES 增 1 条（11 → 12 例）、G0 说明补 Crossref 题名前缀支路。**`hand.run_sandbox` 等价复算 12/12 一致**（含 4 样本 + 4 反事实 + 4 边界，全部 OK）。
- 仍未实测：`eye.interactive_probe` 本轮再试 `playwright_probe_failed:Executable doesn't exist`（会话 4 起累计 4 次）→ 卡片浏览器端点击验收维持「未实测」，只做了静态写入 + 纯函数等价复算。

## 五、给伙伴的大白话
同一篇论文，编号是真的、日期三家网站完全对得上，可它已经被撤稿了 —— 所以「查得到」根本不等于「靠得住」。核验引用要多加一道「有没有被撤稿/更正」的闸门，先过闸门再谈一致。
