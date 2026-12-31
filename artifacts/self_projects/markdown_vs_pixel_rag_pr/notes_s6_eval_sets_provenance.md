# S6 · 三个评测集名字的一手取证（arXiv 页面直读）

日期：2027-01-01（Asia/Shanghai）
通道：`eye__interactive_probe(url=arxiv 页面)` —— 因 `sandbox_tool` / `sandbox_tool` 均 rate-limited（host_cooldown），改走交互眼抓 arXiv 摘要页与检索页。注意：该通道返回正文约截断在 1.2KB，只能拿到题名+作者+摘要前段。

## 1. MI-MMSearch ✅ 已坐实

> **补记（06:2x）**：本节已被 `notes_s7_mimms_benchmark_card_2027_01_01.md` 升级为数据卡级取证 —— 用本地 HTML + 同步 XHR 分片通道读到了 arXiv HTML 全文：339 题 / 1-2-3-image 三档 / [frozen-model] LLM judge 语义匹配 / 人工 2,135 次工具调用（725 图搜 + 924 文搜 + 486 网页）/ 128 题配对对照 +4.48 点 / 全页无 github·huggingface 数据外链。以下 S6 原文保留作时间戳。

- arXiv:2612.17347（cs.CV / cs.AI / cs.IR），Submitted 10 Dec 2026。
- 题名 *MI-MMSearch: Multi-Image Vision Centric Benchmark for Multimodal Agentic Search*
- 作者：Kartik Narayan, Tian Cao, Zhen Yang, Peng Zhou, Vishal M. Patel, Lunbo Xu, Xiaohui Tao, Zhe Gan
- 摘要要点：现有 MLLM 检索评测多用单图，检索与推理主要退化成文本域；新基准 339 题，覆盖 1-image / 2-image …（后文被截断），强调跨图证据聚合、视觉消歧、分布式视觉上下文推理。
- 检索：`searchtype=title&query=MMSearch` → 7 条结果，首条即此篇。

## 2. MoNaCo ✅ 已坐实（但注意：它是纯文本 QA，不是多模态）
- arXiv:2508.11133（cs.CL / cs.AI / cs.DB），v1 15 Aug 2025，v2 3 Sep 2025。
- 题名 *MoNaCo: More Natural and Complex Questions for Reasoning Across Dozens of Documents*
- 作者：Tomer Wolfson, Harsh Trivedi, Mor Geva, Yoav Goldberg, Dan Roth, Tushar Khot, Ashish Sabharwal, Reut Tsarfaty
- 摘要要点：1,315 条自然、耗时的问题，需数十乃至数百步中间步骤；decomposed annotation pipeline 人工解答；前沿 LLM 最高 F1 仅 61.2%，受限于低 rec…（截断）。
- 关键修正：它属于 LLM agent 的文档推理评测，**不是多模态评测集**。原先「三个多模态评测集」的框架对 MoNaCo 不成立。

## 3. LiveVQA ❌ 尚未坐实（只有二手提及）
- `searchtype=title&query=LiveVQA` → 0 结果（"Sorry, your query for title: LiveVQA produced no results"）。
- `searchtype=all&query="LiveVQA"` → 4 条结果，只有一条命中且是**引用方**：arXiv:2608.29357 *LiteSearch-VL: Small Multimodal Search Agents via Trajectory Distillation and Synthetic Step-DPO*（Khaki, Safaei, Ginotra），它把 LiveVQA 与 SimpleVQA / FVQA / VDR-Bench-testmini 并列当作 rollout 评测集。
- 结论：LiveVQA 在 arXiv 标题中没有同名论文；它可能来自非 arXiv 渠道（HF 数据集卡 / 网页榜单）。**不能作为「第 4 例」引用**，除非再找到一手出处。

## 待办 / 下一步可证伪观察
1. LiveVQA 一手出处：查 HuggingFace 数据集页或带引用的论文 appendix（`sandbox_tool` 限流恢复后重试）。
2. arXiv 摘要页正文被截断在 1.2KB，若要页面的完整数据表 / 30M 截图语料来源，需等 web_fetch 恢复或改抓 ar5iv/HTML 版。
3. 原计划的「检索端 30M 截图语料」仍无任何一手证据，暂记为未验证。
