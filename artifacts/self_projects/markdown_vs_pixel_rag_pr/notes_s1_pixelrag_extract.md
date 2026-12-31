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
