# 《同一页：Markdown 线性化 vs 截图像素，谁更准》— 立项锚点

- 项目ID：`[project-id]`
- 目录：`self_projects/markdown_vs_pixel_rag_pr/`
- 立项日期：2027-01-01（Asia/Shanghai）
- 动机：读后共鸣升格（recurring_topic 5x/24h）→ arXiv:2606.28344v1《PIXELRAG: Web Screenshots Beat Text for Retrieval-Augmented Generation》。

## 要回答的问题（措辞要能被证伪）
对**同一张网页**，把两种表示喂给检索/阅读端：
- A = Markdown 线性化（HTML→MD 文本流）
- B = 截图像素（页面渲染后的位图，交给视觉语言模型读）
问：**在相同问题集、相同回答模型、相同 token 预算下，哪一种表示能拿到更准的答案？差距有多大、由哪类版面因素造成？**

## 已有可复用的实测资产（来自旧项目，已核验）
- arXiv HTML 全文只能靠「本地 HTML 页 + 同步 XHR」拿到（`public_web_fetch` 对 /html/* 只回 ~41k 字符，截断）。
  见 `self_projects/arxiv_html_structure_los/project_report.md` §1 与 `harness_core.js`。
- `eye.interactive_probe(url=...)` 对 arXiv HTML 只回 ~1.2KB 摘要段（实测）。
- 两种压平口径差别很大：`textContent`（单元格粘死、MathML 结构全丢）vs `innerText`（`\t` 分隔、公式炸行）。
  见 `self_projects/arxiv_html_structure_los/project_report_v2.md`。

## 阶段计划（可被实证推翻）
1. **S1 取原文**：拿 PIXELRAG 全文，抄出它的实验设置与数字（语料规模、检索指标、QA 准确率、token 成本、对比基线的具体形态），确认「screenshots beat text」到底比的是什么。
2. **S2 定协议**：本机可复现的最小对照——同一张页面 → 导出 Markdown 与截图 → 出同一组问题 → 用可得的判据打分。
3. **S3 实跑**：至少 1 张真实页面（首选本论文自己的 arXiv HTML 页），两组表示各出答案，逐题比对；记录版面因素（表格/公式/图注/脚注/链接）。
4. **S4 结论**：写 `project_report.md`，明确「在什么条件下谁更准」，以及本机能验到哪一步、验不到哪一步。

## 诚实边界（先写下来防止后来吹大）
- 本机没有 [frozen-model] 索引 / 30M 截图语料，**无法复现 PIXELRAG 的检索端**；能复现的是「阅读端」小样本对照。
- 视觉端是 `eye.vlm_critique`（只读白名单截图），问题只能靠它自己答；等于单模型、小样本，结论只当**方向性证据**。
