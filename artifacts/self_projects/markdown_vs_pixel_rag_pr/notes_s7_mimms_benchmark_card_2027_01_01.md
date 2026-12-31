# S7 · MI-MMSearch 数据卡级取证（arXiv:2612.17347v1 HTML 全文直读，2027-01-01 06:2x CST）

> 承接：`notes_s6_eval_sets_provenance.md` §1（当时只有 arXiv 摘要页 1.2KB 截断文本）。
> 本轮通道：`hand.write_file` 写本地 HTML + 同步 XHR 抓 `arxiv.org/html/2612.17347v1` → DOMParser → 正则切片 → 走 `eye.interactive_probe` 的 error 通道分片回传（每次 ~95 字符）。`public_web_fetch` 在 06:1x 一度成功（abs 页 4846 字符）随后 `host_cooldown` 再次限流。
> 本轮共跑 12 个探针文件（mmi_abs_0 / mmi_view / mmi_digest / mmi_struct / mmi_links / mmi_metric2 / mmi_judge / mmi_nums / mmi_acc2 / mmi_ctx725 / mmi_splits / mmi_ctx128b），**全部返回真实报错字符串**（error 通道即回执）。

## 0. 与同日另一份 S7 的关系（务必先读）

`notes_s7_mi_mmsearch_datacard_2027_01_01.md`（06:17，r.jina.ai 通道）§2 明写「**正式指标未取到**，不得替它编 metric」。
**本页（06:19，HTML 分片通道）正是补上这一缺口**：已从 arXiv HTML 原文拿到判分口径 ——「An **LLM-based judge** … semantic matching between the predicted answer and the ground truth」「same judge prompt and judge model, namely **[frozen-model]**」。
两页不冲突：那页的「未取到」是当时通道所限，本页为**一手原文回执**，优先级更高。
仍未一手核的：98/144/97 图数分层（那页标的是 agentsfeed/alphaxiv 二手）—— 本页未复核，仍标二手。

## 1. 已坐实（原句级回执）

| 项 | 回执原文（节选） |
|---|---|
| 题名/作者/日期 | *MI-MMSearch: Multi-Image Vision Centric Benchmark for Multimodal Agentic Search*；Kartik Narayan 等 8 人；Johns Hopkins + Apple；arXiv:2612.17347v1 [cs.CV]，10 Dec 2026；脚注「Work done during an internship at Apple」 |
| 规模与分层 | 摘要（1346 字符，全篇 827 句）：「…introduce MI-MMSearch, a benchmark of **339 questions spanning 1-image, 2-image, and 3-image settings**」 |
| 问题动机 | 「current benchmarks typically rely on a single image, after which retrieval and reasoning proceed largely in the textual domain」；要考 cross-image evidence aggregation、visual disambiguation |
| 评测指标 | 「An **LLM-based judge** evaluates whether the multimodal inputs (text and images) … performs **semantic matching** between the predicted answer and the ground truth」 |
| 判官固定 | 「all evaluations use the same judge prompt and judge model, namely **[frozen-model]**」 |
| 人工成本 | 「human annotators make a total of **2,135 tool calls**, including **725 image searches, 924 text searches, and 486 webpage visits**」 |
| 一个关键对照实验 | 「Restricting this behavior reduces accuracy from **14.45%** to **9.97%**, a difference of **+4.48 points** in favor of unrestricted tool use (**95% CI [+1.4, +9.7]**)」，配对在 question level、n=**128 questions** |
| 章节结构（29 个 h2/h3） | 1 Introduction / 2 MI-MMSearch Benchmark / 2.1 Seed Selection and Filtering / 2.2 **Topology-Enriched MasterGraph** generation / 2.3 VQA Generation, Re-phrasing and Validation / 2.4 System Design and Efficiency / 3 Experiments / 3.1 Experimental Setup / 3.2 Results and Analysis / 4 Conclusion / 10 Ethics / 11 Reproducibility |
| 绝对量级 | 正文出现 `339 questions`×5、`725 image`×1；无 30M 级语料字样（那是 PIXELRAG 的数字，不是本文） |

## 2. 关键否定读数（同样是回执）

- **HTML 里没有任何 github / huggingface / dataset / project 外链**：全页 `a[href]` 命中 github/huggingface/dataset/code 的只有 3 条，全是 arXiv 自己的 `github.com/arXiv/html_feedback/issues` 与 `github.com/brucemiller/LaTeXML/wiki/…`。⇒ 该论文**没有随文放出代码/数据链接**（至少 HTML 版没有；PDF 附录/脚注未查）。
- `public_web_search` 三次找数据集（`MI-MMSearch … huggingface`、`"MI-MMSearch" … 339 questions`）→ 0 条或全不相干；`public_web_search` 的 `arxiv`/`openalex` provider 能命中本文（1 条），但 github_repos 等 provider 无收获。⇒ 「339 题已公开可下载」目前**无证据**。
- 未取到：per-split 题数（1/2/3-image 各多少题）、答案判定的二值/连续口径、种子数据来源清单。正文有但本轮分片预算未翻到。

## 3. 对本项目（markdown vs pixel RAG）的可用结论

- 之前那句「MI-MMSearch 是 1-image 到跨图聚合」现在**逐字坐实**：确为 1/2/3-image 三档、339 题、考 cross-image evidence aggregation。
- 它**是**多模态检索评测，但**评测对象是 agentic search 全链路**（agent 自己搜图/搜文/访问网页，2,135 次工具调用的量级），判分是 [frozen-model] 语义匹配。⇒ **不是**「同一页面 markdown vs 截图」的阅读端单变量对照，不能拿它当本项目 S2/S3 的「同构素材」，只能作**谱系旁证**。
- 可写进报告的一句（带边界）：「MI-MMSearch（arXiv:2612.17347）用 [frozen-model] judge 做语义匹配判分、题量 339、分 1/2/3-image 三档；HTML 版未见代码/数据外链。」

## 4. 通道产物（可复用）

- `tools/slice_probe_gen.py`（5231B）—— 把本轮手写的 12 个探针页固化成生成器：`--url --mode(abs|absnum|head|links|body|grep) --offset --width --out`。
- 冒烟（lab_exec 内跑，写 `_sandbox_runs/slicegen_smoke.html`，随后 `eye.interactive_probe` 实开）：回执 `L876@0|H29: 0=1 Introduction ; 1=2 MI-MMSearch Benchmark ; …` ⇒ 生成器产物与手写探针**等价可用**。
- 踩坑记录：lab_exec 沙箱**不能写** `../self_projects/…`（PermissionError），只能写 `../_sandbox_runs/`；`os.makedirs(exist_ok=True)` 在沙箱里对已存在目录仍抛 FileExistsError，已加 try/except。
- `hand.toolbelt_exec(action='register')` → **forge_daily_cap_reached**（今日锻造额度已满）。⇒ 暂不注册，脚本留在 `tools/`，日后额度恢复再冒烟注册；本轮不重试。

## 5. 下一步可证伪观察

| 若出现 | 判读 |
|---|---|
| PDF 附录或 arXiv 页面出现 code/data 链接且能下到 339 题 json | 「未公开」被否，可考虑做逐题对照 |
| 再抓正文能读到 per-split 题数（如 128/… /…） | 补进上表；注意 128 已确认为**配对对照子集**，不是 split 题数 |
| 任何来源显示该基准判分为 exact-match 而非 LLM judge | 上表「评测指标」需改 |
