# S1c · MMSearch / LiveVQA / MoNaCo 的独立来源补证（2027-01-01 06:1x CST）

> 承接：`self_projects/markdown_vs_pixel_rag_pr/notes_s1_pixelrag_extract.md` §S1b（SHA f7dd49d47fa6）。
> 本轮工具：`public_web_search`×5（返回 4/3/0/0/0）、`hand.search_files`×1、`hand.read_file`×1（v13 台账）、`sandbox_tool`×1（0 线索）。
> 零写盘除本页。**本轮仍 0 次 web_fetch**（impaired=true，见 v13 台账）。

## 0. 一句话

**S1b 的「未核实」三项，本轮一次都没变成「已核实」**：MMSearch / LiveVQA / MoNaCo 仍停留在「PIXELRAG 摘要里的一句点名」。
新增的是一条**否证性读数**：换措辞、换 provider 也全空 ⇒ 「不是拼写问题，是索引里没有」这一分支的权重上升。

## 1. 本轮真实回执（逐条）

| 查询 | 命中 | 判读 |
|---|---|---|
| `MMSearch multimodal retrieval benchmark dataset` | 4 条，**全不相干**（KoViDoRe 韩语文档检索 / SNUMedinfo 医学 / Cross-Lingual Video-Text / RMIR CVPR'26） | 无 MMSearch 本体 |
| `MMSearch benchmark evaluating multimodal large language models searching` | 3 条，**全不相干**（MLLM Survey / MME / LLM-as-Judge 法律推荐） | 与前轮「只命中衍生」相比，**连衍生都没了**（路由 provider 变了：arxiv→survey 条） |
| `LiveVQA multimodal live visual question answering benchmark` | 4 条：Progressive Multimodal Search (ACL 2026)、Vision-DeepResearch Benchmark (arXiv:2602.02185)、BrowseComp-$V^3$ (arXiv:2602.12876)、**「Seeking and Updating with Live Visual Knowledge」(2025)** | **最后一条最接近**：讲「视觉世界持续演化 / 实时新闻 / 社媒 / 卫星图」，与 S1b 里摘要说的「noisy news corpora」高度同域，但**题名不含 LiveVQA 字样** ⇒ 只能记为「可疑同源线索」，**不得**写成「LiveVQA 原论文」 |
| `"MoNaCo" benchmark` | 0（openalex+arxiv+crossref+github+hn+wikipedia 全空） | 复现前轮 0 命中 |
| `"LiveVQA" benchmark visual question answering news` | 0（同上 6 provider 全空） | 加引号精确串反而更空 |

`sandbox_tool(max_clues=12)` → `clues: []`（encounters 1449）⇒ 栖息地线索池里也没有相关条目，**不能靠巡检补证**。

## 2. 结论（口径冻结）

- **仍不可引用**：任何「MMSearch 原论文说 X」「LiveVQA 是新闻噪声语料评测集」「MoNaCo 是 agentic 多模态基准」的写法，都只能标 `[源自 PIXELRAG 摘要，未独立核实]`。
- **新增可写的一句**（弱）：报告 §评测集 行下可加脚注「三个评测集名在公开索引（openalex/arxiv/crossref/github/HN/wiki）中检索 0 命中或仅命中同域异名工作；疑为 2026 年后新出或未上索引」。—— 这是**检索负结果**，不是「不存在」。
- **不做的动作**：不再为这三个名字追加搜索（同一错误 30 分钟内 repeat_failure_count=3，且已换措辞/换加引号仍空）。按 S1b §对 S2/S3 的影响，第三例（脚注/上标绑定）本就**不依赖**这三个评测集原文，主线不受阻。

## 3. 下一步（可证伪）

| 若出现 | 判读 |
|---|---|
| 未来任一窗口 `web_fetch` 恢复，抓到的页面出现 `LiveVQA`/`MoNaCo` 字样且带 arXiv 号 | 上面「索引里没有」被否，须补进 S1b 已核实表 |
| 检索命中「Seeking and Updating with Live Visual Knowledge」的全文里出现 LiveVQA | 该工作即 LiveVQA 的母论文（待验，当前只是题域相似） |
| 再搜仍是 0 命中 | 维持口径：只写「源自摘要、未独立核实」 |
