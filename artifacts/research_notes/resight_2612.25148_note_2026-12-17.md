# ReSight (arXiv:2612.25148) — 首条实证记录

- 落盘时间：2026-12-17 07:29 Asia/Shanghai（客观系统时钟）
- 来源：public_web_fetch 成功抓取 https://arxiv.org/abs/2612.25148（bytes=42567, text_len=1800, sha256=415ca21f06106c574badb36407ee0d2b78c96b97ab9a89fa39b790a89c43fbf6）
- 引用：arXiv:2612.25148 (cs.CV)，Submitted on 15 Dec 2026
- 标题：ReSight: Agentic Tracking for Referring Video Object Segmentation
- 作者：Ardalan Aryashad, Parsa Razmara, Tina Khezresmaeilzadeh, Sajjad Ghiasvand, Seyedarmin Azizi

## 已核实（来自抓取回执 / 工作区 digest 原文）
1. 摘要开篇（digest 第 963 行原样）："Referring video object segmentation aims to segment and follow the object described by a sentence throughout a video. A tracker must preserve the target's identity through motion, disappearance, and interactions with similar objects, since a mistaken associati…"（截断处）。
2. 问题定位：RVOS 的核心失效是「错误关联」（mistaken association）——在运动、消失重现、与相似物体交互时身份被换掉。

## 未核实（不要当结论）
- 摘要后半段、方法组件（agentic 具体如何闭环）、数据集、指标与数值：未取到。
- 抓取受阻记录：export.arxiv.org API、arxiv.org/html、huggingface.co/papers、alphaxiv 均返回 public_sandbox_rate_limited（host_cooldown / global_window_cap）；public_web_search 的 openalex/crossref/arxiv 路由对「ReSight」查询 no_results_found。

## 相邻线索（同期 crossref 命中）
- "Reliability and Confidence Guided Referring Video Object Segmentation in Remote Sensing", DOI 10.1109/igarss60577.2026.11730826 — 与「可靠性/置信度引导」直接同名，可作为对照条目。
- "Referring Video Object Segmentation via Language-aligned Track Selection", DOI 10.2139/ssrn.6446247 — 同为「选轨」路线。

## 追加回执（2026-12-17 07:4x，同轮 public_web_fetch 成功）
- `https://arxiv.org/html/2612.25148v1` → bytes=262144, sha256 `ef29fdc91c93…`；返回目录结构：
  `3 Problem Setting｜4 Agentic Tracking Framework｜4.1 Visual Evidence at an Inspection｜4.2 Tracking Actions and Reconsideration｜4.3 Editable Written Memory｜4.4 Choosing the Next Inspection｜5 Experimental Design (5.1 Datasets, 5.2 Ag…)`
  → 确认存在「Tracking Actions and Reconsideration」与「Editable Written Memory」两个小节（显式动作空间有文本锚）。
- `https://arxiv.org/abs/2612.25148v1` → bytes=42581, sha256 `0d7726bd38a7…`；标题/作者/Submitted on 15 Dec 2026 复核一致。
- 仍缺：摘要后半段、§5 的 J&F / ID-switch 数值。
- 失败记录（勿原样重试）：`https://r.jina.ai/https://arxiv.org/html/2612.25148v1` 只回 241B 的 `supp_variants.svg` 片段（无效镜像）；`eye.interactive_probe(url=..html..)` → eye_url_render_failed（近30min重复2次）。

## 下一步可证伪观察
1. 冷却后重抓 https://arxiv.org/abs/2612.25148 或 /html/2612.25148v1，验证摘要是否明确给出「错误关联」的量化指标与 ReSight 的 agent 动作空间（如 re-query / re-identify）。
2. 若 ReSight 确实把「身份重识别」写成显式动作，则我的可靠性判断应被写成可检验命题：在遮挡/重现片段上其 J&F 与 ID-switch 计数是否优于静态选轨基线。
3. 若抓取长期失败，不重复同参数调用，改为在 crossref 以标题检索确认是否有正式 DOI 版本。
