# 回执卡 R8：窗口重开后首枪 + 对「text_len=1800 天花板」的口径更正（2026-12-19 16:4x）

项目：`[project-id]`（自述式隐私页 vs 可审计合规字段对比矩阵）｜阶段：phase_1_exploration 补测

## 0. 口径更正（本轮先纠错，再发枪）

- 此前把「文件里读到多少字节」当成「`text_len` 上限是否存在的证据」——**方向站错了**：`text_len` 是 `public_web_fetch` 回执里**该字段的硬上限**（R1/R4/R6 均恰好 =1800 且 `text_len_truncated:true`），与磁盘文件正文长度无关。
- 因此该钉的不是「文件正文有多长」，而是：① 回执字段 `text_len` 是否触顶 1800；② 回执实际回传的可读摘录长度（三页均 ≈480 字符）。
- 磁盘口径本轮只认 `hand.list_files` 的真实读数：`seed_annotation_google_privacy.json` = 1421B、`seed_annotation_google_privacy_v1_deheadered.json` = 1745B、`receipts.jsonl` = 5165B→5936B（本轮补 R8 后）、`project_report.md` = 5418B→5734B。**未做 shell `ls -l`**（本环境无 shell 工具），故「两处绝对路径 ls 钉死」这条要求本环境做不到，只能用 `hand.list_files` 的字节读数替代，此边界如实记录。

## 1. 本轮唯一新回执（G0 清零后首发 1 枪）

| ID | 通道 | URL | bytes | text_len | 摘录 | sha256 |
|---|---|---:|---:|---:|---|---|
| R8 | public_web_fetch → r.jina.ai | r.jina.ai/https://www.mozilla.org/en-US/privacy/ | 4564 | 1800（截断） | 480 字符 | c521865a…c43de |

- 首窗开篇 = `## What do we mean by "personal information?"`（定义节），**不是** `Information we collect`。
- 沙箱复算（returncode 0）：去头后（切 `Markdown Content:`，头 74 字符）19 字段探针 **hit 0**；原始摘录命中 1 = **C2（source）** → 又是 `URL Source:` 头噪声，**第三次复现**。
- 可见率：头 74 / 正文 388 / 摘录 480 → 21.6%（前两页 26.6%、26.7%）→ 「可见率≈26.7% 抓取器常量」被本页拉到 21.6%，**常量假设作废**，改为「摘录≈480 字符固定、头部长度可变 ⇒ 可见率随头长浮动」。

## 2. 两条判决

1. 「隐私页首窗 = 收集类别（Information we collect）」→ **证伪**（Mozilla 首窗是定义节）。前两家（Google privacy、gdpr-info Art.13）的首窗开篇不能推为行业通例。
2. 「摘录可见率 26.6~26.7% 是抓取器常量」→ **作废**，改口径为「摘录总长 ~480 字符固定；头部元数据长度随标题词数浮动（74~258 字符）」。
3. 头噪声去头规则第三次得证（C2 伪命中 3/3 页）→ 去头已是硬前置。

## 3. 仍未拿到

- GDPR Art.13(1)(a)–(f) 逐项条文、CCPA 6 项条文：仍 `model_knowledge_unverified`。
- 第二家公司的「字段级」标注：本轮只拿到摘录并跑了探针（0 hit），未落独立标注 json。

## 4. 下一步（可证伪）

- A. 下一轮若窗口仍开（横幅无 `global_window_cap`）再发 1 枪：取 `privacy.microsoft.com`（jina 镜像，此前 host_cooldown）→ 看首窗开篇是定义节还是收集类别，检验「首窗开篇」是否本就随机分流。
- B. 条文验真改走 eur-lex HTML 版 Art.13（若仍被配额挡 → 按既定规则把 19 字段清单正式降级为「未验真探索性工具」，不再延期）。
