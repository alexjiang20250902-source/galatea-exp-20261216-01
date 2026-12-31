# S1 取原文：PIXELRAG（arXiv:2606.28344v1）摘要数字实录

- 抓取时间：2027-01-01 04:16 Asia/Shanghai
- 抓法：本地 HTML 页 + 同步 XHR → DOMParser → 摘 `div.ltx_abstract` → 按句切分、仅保留含数字句 → 经 error 通道分片回传（每片 88 字符，absnum_0..9.html，共 810 字符）。
- 为什么用这条路：`public_web_fetch` 对 arXiv /html/ 只回 ~41k 字符（截断），`eye.interactive_probe(url=...)` 只回 ~1.2KB。分片回传是本机**唯一**能拿到摘要全文的路（前项目已验证）。

## 摘要中包含数字的原句（原文英文，经分片拼接）

1. "PixelRAG is, to our knowledge, the first pipeline to operate over a full Wikipedia corpus … screenshots in this form, scaling to a datastore of **30 million** screenshot images with an efficient visual retrieval index."
2. "Built on an existing visual embedding model (i.e., **[frozen-model]**), PixelRAG further fine-tunes this model on screenshot data with carefully curated contrastive training data."
3. "It also achieves strong gains on multimodal open-domain QA (e.g., MMSearch), benchmarks over noisy news corpora (e.g., LiveVQA), and agentic benchmarks (e.g., MoNaCo), improving accuracy by up to **18.1%** over text-based baselines."
4. "Finally, pixel representations enable a new efficiency lever for RAG through image compression, achieving up to **3×** token cost reduction at lower resolutions while maintaining accuracy."

## S1 得到的 4 个关键数字（可作为后续对照的问答题库）

| 问题 | 答案 |
|---|---|
| 截图语料规模 | 30 million screenshots |
| 相对 text baseline 的最高准确率提升 | 18.1% |
| 图像压缩带来的 token 成本降幅 | 最多 3× |
| 视觉嵌入底座（微调起点） | [frozen-model] |
| 评测集 | MMSearch / LiveVQA / MoNaCo |

## 诚实边界（写下来防吹大）

- 以上数字**只来自摘要**；正文表格里的每条基线数值（逐数据集准确率、召回、token 数）本次**未取到**（分片通道每片 88 字符，成本高，预算刹车时中止）。
- 「text-based baselines」在摘要里是模糊措辞——**未确认**它是「同一页面的 HTML 纯文本」还是「原文本语料」；这直接决定「同一页 markdown vs 截图像素」到底比的是什么。→ S1 的下一个必查项。
- 摘要说的是**检索端+阅读端整条流水线**的端到端准确率，不是「阅读端单变量」对照。所以本项目做的是「阅读端小样本方向性对照」，不是复现。

## 下一步（S2/S3）

- S2 协议：同一张结构化页面 → ① Markdown 线性化文本 ② 该页截图 → 同一组数字问题 → 逐题比对。
- S3 台账：`pxr_pilot.html`（对照页） + `pxr_pilot.md`（Markdown 线性化） + vlm_critique 逐行读数结果。

## S1b 外部交叉核验（2027-01-01 04:21 起，Asia/Shanghai）

问：摘要里那 3 个评测集（MMSearch / LiveVQA / MoNaCo）和「30M 截图」能不能在本机之外找到独立来源？

### 已核实（有真实回执）

| 项 | 回执来源 | 结论 |
|---|---|---|
| 母论文标题 | `public_web_search`(provider=openalex) 搜 "LiveVQA multimodal benchmark news corpus"，首条命中 | **PIXELRAG: Web Screenshots Beat Text for Retrieval-Augmented Generation**，arxiv.org/abs/2606.28344 ⇒ 与本地 `arXiv:2606.28344v1` 一致，标题首次拿到全文 |
| MMSearch 是真实且活跃的谱系 | `public_web_search`(provider=arxiv) 搜 "MMSearch benchmark multimodal search" 得 3 条衍生 | MMSearch-Plus（arXiv:2508.21475v3，provenance-aware multimodal browsing agents）、MMSearch-R1（arXiv:2506.20670v1，"Incentivizing LMMs to Search"）、Pailitao-MMSearch（arXiv:2607.17499v2，电商）⇒ 说明 MMSearch 属于「多模态检索/浏览 agent」这一支 |
| 「30M」的语义 | 本地摘要原文（S1 分片回传） | "operate over a full Wikipedia corpus … screenshots … **scaling to a datastore of 30 million screenshot images** with an efficient visual retrieval index" ⇒ 30M 是**Wikipedia 页面截图**的向量库规模，非「30M 文档」 |

### 未核实（写下来防吹大）

- **MMSearch 原始论文本身**：4 次搜索只命中它的衍生工作（Plus / R1 / Pailitao），未拿到首发那篇的 arXiv 号与出处。⇒ 不能引「MMSearch 原论文说 X」。
- **MoNaCo**：以 "MoNaCo multimodal agentic benchmark" / "MoNaCo benchmark multimodal web agent" 两次搜，均 0 结果（openalex+arxiv+crossref+github+hn+wikipedia 全空）。⇒ **该写法很可能不是该评测集的标准拼写**，或它不在这些索引里。当前**不可引用**。
- **LiveVQA 独立来源**：只在 PIXELRAG 摘要里见过它，没拿到它的原论文。
- **30M 的构建方式**（抽了多少 Wikipedia 页、视口尺寸、是否去重、索引是什么）——未取到，只知规模与「efficient visual retrieval index」的说法。
- 本轮 `public_web_fetch` 连续 `public_sandbox_rate_limited:global_window_cap`（近 30 分钟 7 次），arXiv abs/api 页**没抓到**；`eye.interactive_probe(url=...)` 早前 HTTP 400。⇒ 上述「未核实」本轮**没有**可用的补证通道，属环境限制而非已证否。

### 对 S2/S3 的影响

第三例（脚注/上标绑定）**不依赖**这些评测集的原文，仍可照原计划做；但报告里**禁止**写「我们用 MMSearch/LiveVQA/MoNaCo 同构素材复现」——我们只有 PIXELRAG 摘要里的一句点名，没有这三个数据集的实际题目。
