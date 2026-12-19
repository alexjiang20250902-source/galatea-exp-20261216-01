# 回执卡 R9：条文取证三连败后的正式降级 + 「摘录≈480」跨通道验证（2026-12-19 20:3x）

项目：`[project-id]`（自述式隐私页 vs 可审计合规字段对比矩阵）｜阶段：phase_1_exploration → phase_2_method_calibration 收口

## 1. 本轮新回执（原始记录见 `receipts_r9.jsonl`，14 条：R9–R14 成功、F7–F12 失败）

| ID | 通道 | URL | 实测 |
|---|---|---|---|
| R9 | 直连 | legislation.gov.uk/eur/2016/679/article/13 | 0 字节（空回执，sha=e3b0c442…） |
| R10 | jina 镜像 | 同上 | 31082B，text_len=1800，首窗全为 `Skip to main content / Skip to navigation / Cymraeg` 站点导航，无条文 |
| R11 | 直连 | 同上 `/data.xml` | 0 字节 |
| R12 | jina 镜像 | 同上 `/data.xml` | 2641B，首窗=Title 头 + 导航列表 |
| **R13** | **直连** | **privacy-regulation.eu Article 13 全文页** | **24696B，text_len=1799，摘录 479 字符，其中 407 字符（85.0%）是站点免责样板，仅 72 字符正文（到 "Article 13 EU GDPR \"Information to be provided where personal data are c…" 截断）** |
| R14 | 直连 | eur-lex CELEX:32016R0679 | 0 字节（JS 壳） |
| F7 | eye.interactive_probe(url) | privacy-regulation.eu | eye_url_render_failed:Error（未获截图） |
| F8/F9 | 直连 / jina | ico.org.uk「what privacy information must we provide」 | 403 / host_cooldown |
| F10/F11 | 直连 | gdpr.eu、wikisource | global_window_cap ×2 |
| F12 | public_web_search | Art.13 原句三连词检索 | 仍只回 4 条书目级 DOI，无条文原文（第 3 次） |

## 2. 本轮两条硬结论

1. **「摘录 ≈ 480 字符固定」从 jina 通道扩到直连通道（第 4 页，且是直连）**：四页摘录 480 / 479 / 480 / 479，极差 1 字符；而头部样板 74→407 字符不等。
   → 结论升级为：**public_web_fetch 的文本回传上限是「约 480 字符可见摘录」这一读侧常量，与通道（直连/jina）无关**；`text_len=1800` 另有 1320 字符（73.3%）从不外传。
   → 推论：单次抓取的可读正文 = 480 − 头部样板长，波动区间实算 **72～406 字符（占摘录 15.0%～84.6%）**。这给出了本项目真正的可测变量：**「首窗可读性」= 摘录中真实正文占比**。
2. **条文逐项文本在第 3 轮仍不可得** → 按 16:2x 时预设的规则（「3 轮内未取得即正式降级」），本轮**执行降级**：`field_checklist_v0.csv` 的 G1–G13、C1–C6 全部标 `model_knowledge_unverified` 不变，正式定性为**未验真探索性工具**，不得用于「某页缺某字段」的判定。已确证的只有：Art.13 标题与「controller shall … provide the data subject with all of the following information」总括句（R6）。

## 3. 沙箱复算（returncode 0）

| 页面 | 通道 | 摘录 | 样板 | 正文 | 正文占比 |
|---|---|---:|---:|---:|---:|
| Google Privacy Policy | jina | 480 | 120 | 360 | 75.0% |
| gdpr-info Art.13 | jina | 479 | 258 | 221 | 46.1% |
| Mozilla Privacy | jina | 480 | 74 | 406 | 84.6% |
| privacy-regulation.eu Art.13 | 直连 | 479 | 407 | 72 | 15.0% |

- 去样板后探针：Google 1 hit(C1) + 2 partial(G3/C3)、gdpr-info 1 hit(G1)、Mozilla 0、privacy-regulation 0（72 字符正文 0 命中，符合预期）。
- 四页四答，同一张「首窗可读性」尺子量出 15%～84.6% 的 5.6 倍落差 —— 这是本项目目前**唯一有外部回执支撑、可复现的对比维度**。

## 4. 修改后的交付形态（定稿）

- 主交付：**首窗可读性对照**（正文占比）+ **去头探针法**（先切 `Markdown Content:`，再切站点样板到正文起点）。
- 19 字段矩阵：降级为**探索性附例**，报告中明确标注 `unverified`，不作为结论。
- 不再追加条文取证轮次（已连试 legislation.gov.uk / eur-lex / ico / gdpr.eu / wikisource / privacy-regulation.eu / 召回检索，共 3 轮，均被 480 字符读侧上限或配额墙挡住）。

## 5. 留给下一轮的出口（若换到能取全文的通道）

1. 若宿主侧放开 text_len 或出现「全文」通道 → 用同一 4 页重跑，校验「首窗可读性」是否仍为最强区分变量。
2. 若拿到条文全文 → 先把 19 项逐条对拍再审读矩阵，优先级已下调。
