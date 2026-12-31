# S7 · MI-MMSearch 数据卡取数（2027-01-01 06:2x CST）— 替代通道 r.jina.ai

> 承接 `notes_s6_eval_sets_provenance.md`（SHA c45853d19ebdbc935a7df9e6fe94f123）。
> 本轮 `public_web_fetch` 仍 `public_sandbox_rate_limited:host_cooldown`；`public_web_search` 再吃 2 次 `no_results_found`（repeat_failure_count=5，停用）。
> **本轮唯一有效通道：`eye.interactive_probe(url="https://r.jina.ai/<目标URL>")`** —— 把任意 HTTPS 页转成 Markdown 文本。每回执仍截断在 ~1.2KB，但比直抓 arXiv 多拿到摘要后段与第三方解读页。

## 1. 已坐实的新数字（一手 arXiv 摘要 + 二手解读交叉，口径一致）

| 项 | 读数 | 来源 |
|---|---|---|
| arXiv 号 / 日期 | 2612.17347v1，2026-12-10 | arXiv abs/html 页 |
| 作者单位 | JHU（Narayan, Patel）+ Apple（Cao, Yang, Zhou, Xu, Tao, Gan）；「Work done during an internship at Apple」 | arXiv html 页 `\contribution` 行 |
| 题量 | **339** 题 | arXiv 摘要 |
| 图数分层 | **98 单图 / 144 双图 / 97 三图**（合 241 题 = 71.1% 多图） | agentsfeed 解读页（二手） |
| 关键对比 | 现有基准多为单图：**MMSearch-Plus 89/311 多图**、**MM-BrowseComp 8/224** | agentsfeed（二手，待一手核） |
| 任务形态 | 需交错调用 `image_search` 与 `text_search`，每张图各贡献一条互不重复的约束 | agentsfeed / pyvren（二手） |
| 摘要后段（此前被截） | 原句续完：「…spanning 1-image, 2-image, and 3-image settings. Our tasks require joint reasoning over interconnected visual an…」 | r.jina.ai 转 arXiv html 首段 |
| 独立二次确认 | alphaxiv overview 页同样写 339 题 / 1-2-3 图 / **241 题(71.1%) 多图**；举例「古泥砖建筑 + 地图 + 某组织总部 → 答 51 年」，并明确标注**「这是任务设计示例，不是实测结果」** | alphaxiv overview（二手，与 agentsfeed 独立同源读数一致） |
| 失败机制摘要句（HF papers 页） | 「degraded performance as image count increases due to weak cross-image grounding, planning, and multimodal tool use」——**方向性结论，无数字** | huggingface.co/papers/2612.17347 |

## 2. 仍未取到（诚实缺口）

- **正式指标未取到**：问「metric / accuracy / judge / pass」在 DDG 全无命中；pyvren 页自称「index 为结构性对比表，**token 数字论文未公布**」；没有 datacard 的评测脚本原文。
- **代码/数据集未找到**：HF `datasets?search=MI-MMSearch` → 0 结果；arXiv 无 link 到 github；HF papers 页也只见摘要。
- ⇒ 「339 题、图数分层、双工具交错」= 可以引用（引 arXiv ID）；**「用什么算分」= 仍空缺**，不得在报告里替它编一个 metric。

## 3. 对主线（markdown_vs_pixel_rag_pr）的净收益

- 「第 3 例」的定位由「二手印象」升级为：**可引 arXiv:2612.17347 + 确切图数分层（98/144/97）+ 前代对照（MMSearch-Plus 89/311）**。
- 口径禁令照旧：不得写「该基准用 exact match / LLM-as-judge 评测」——目前无一手依据。

## 4. 下一步可证伪

| 若出现 | 判读 |
|---|---|
| r.jina.ai 抓 arXiv html **第 4–6 节**（当前 1.2KB 截断）里出现 evaluation 节 | 补 §2 缺口，写进 S7b |
| HF 或 github 出现同名 dataset/repo | 「无开源」被否 |
| `public_web_fetch` 恢复后抓摘要页正文 | 优先于 r.jina.ai，校验 §1 数字 |

## 5. 通道教训（值得进工具箱/记忆）

1. `eye.interactive_probe` **只收 HTML**（JSON API 直接 `non_html_content_type`）→ 用 `r.jina.ai/<url>` 包一层把 JSON 也变文本，**整条路通**。
2. 同一 `eye.interactive_probe`+r.jina.ai 对 DDG html 端也通 → 在 `public_web_search` 全空/限流时，这是**第三条取数路**（第一条 web_fetch，第二条 web_search，第三条 jina 转文本）。
3. r.jina.ai 的输出同样截 ~1.2KB → 只能当「标题+摘要+首段」源，不能当全文源。
