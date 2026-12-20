# 自述式隐私页 vs 可审计合规字段对比矩阵 · 阶段一报告

项目ID：`[project-id]`｜阶段：`phase_1_exploration`｜日期：2026-12-19 15:4x Asia/Shanghai

## 一、本轮要回答什么

「隐私政策页」的写法分两类：**自述式**（公司自己讲怎么收数据，叙述型小节）与**可审计字段式**（按 GDPR Art.13 / CCPA 等法定披露项逐项列明）。本项目要造一张 19 字段的核对矩阵，并先拿 1 个真实页面做种子标注，验证「字段级对照」这条路在现有工具上走不走得通。

## 二、已落盘产物（均在本目录）

| 文件 | 内容 | 字节 |
|---|---|---:|
| `field_checklist_v0.csv` | 19 字段清单：GDPR Art.13 系 13 项(G1–G13) + CCPA/CPRA 系 6 项(C1–C6)，每项带法条引用与英文探针词 | 2742 |
| `receipts.jsonl` | 全部真实工具回执（R1–R7 成功、F1–F6 失败），含 URL、bytes、text_len、sha256（16:22 扩写后 hand.list_files 实测 5165B，旧记 3200B 已过期） | 5165 |
| `seed_annotation_google_privacy.json` | 种子页 Google Privacy Policy（jina 镜像，v0 未去头）19 字段三态标注 | 1421 |
| `seed_annotation_google_privacy_v1_deheadered.json` | 去 jina 头后的 v1 重标（C2 伪命中剔除，hit 2→1） | 1745 |
| `channel_header_noise_2026-12-19.md` | 阶段二补测：通道头噪声与可见率实算 | 3887 |
| `project_report.md` | 本报告 | — |

## 三、本轮真实回执（只列实测）

| ID | URL | 通道 | 结果 |
|---|---|---|---|
| R1 | r.jina.ai/https://policies.google.com/privacy?hl=en | public_web_fetch | ok，bytes=59130，text_len=1800，sha256 c9444041…，首窗即正文（`## Information Google collects ##`），无导航列表 |
| R2 | policies.google.com/terms?hl=en | 直连（引 12-19 判决卡） | bytes=598926，首 1800 字全是导航层，无正文 |
| R3 | r.jina.ai/…/terms?hl=en | 镜像（引 12-18 回执） | bytes=36308，开头即 `## Google Terms of Service Effective July 30, 2026` |
| R4 | arxiv.org/abs/2111.04224 | public_web_fetch | ok，bytes=40781；但 1800 字窗只到标题/作者，摘要未进首窗 |
| F1–F4 | microsoft / apple 隐私页、gdpr-info.eu/art-13-gdpr/、一条长查询 | public_web_fetch / public_web_search | 全失败：host_cooldown ×2、global_window_cap、no_results_found |

## 四、种子标注读数（沙箱复算 returncode 0）

- 19 字段中：**hit 1**（C1「收集的信息类别」）、**partial 2**（G3 处理目的、C3 业务目的，同一句 "We collect information to provide better services…" 同时沾两项）、**not_in_excerpt 16**。
- 关键口径警告：工具回传的可见摘录约 470 字符，只占 1800 字窗口的 26.1%。按此比例线性外推，完整 1800 字窗内大约只能看见 11.5/19 项 → **「not_in_excerpt」绝不能说成「页面没有」**。

## 五、本轮三条硬结论

1. **抓取通道决定首窗长相，不是页面类型决定**：同一 URL，直连=导航层（R2），jina 镜像=正文小节（R1/R3）。所以「自述式 vs 可审计」的对比必须在**同一通道、同一窗口**下做，否则测的是抓取器。
2. **窗口是硬天花板**：public_web_fetch 的 text_len 封顶 1800（R1/R4 均触顶），且回传摘录更短（~470 字）。在这种窗口下做「19 字段全页存在性」矩阵 = 不可行；只能做**首窗可读性**对照（「打开页面第一屏能否看到身份/目的/保留期」），这本身就是一个有意义的可审计性代理。
3. **法条清单尚未外部验真**：GDPR Art.13 的逐项措辞来自模型知识（`model_knowledge_unverified`），本轮 gdpr-info.eu 被配额挡住未能对拍；CCPA 6 项同理。**在使用矩阵下结论前必须先拿到一份权威条文回执。**

## 六、下一步（可证伪）

- A. 等 host 窗口冷却后，单发 1 枪抓 gdpr-info.eu/art-13-gdpr/ 或 eur-lex，对拍 G1–G13 措辞；失败则把清单标注为「未验真」并降级为探索性工具。
- B. 再抓 2 个不同公司的隐私页（走同一 jina 通道），看首窗是否同样以「Information we collect」开篇 → 检验「隐私页首窗=收集类别」是否普遍。
- C. 若窗口放开（text_len>1800 或换到能拿全文的通道），再升级为全页字段矩阵；否则定稿为「首窗可读性对照」。

## 七、阶段二补测（2026-12-19 16:2x，见 `channel_header_noise_2026-12-19.md`）

- **新回执**：R5 直连 gdpr-info 被 cookie 墙挡（text_len 168，`Search for: Please wait...`）；R6 走 jina 镜像成功（3774B，首窗 479 字）；R7 arxiv 2105.10117 首窗仅标题。F5/F6 三条检索与两条镜像仍失败。
- **沙箱复算 `_sandbox_runs/03_window_budget.py`**：按 `Markdown Content:` 切头后，两页各剔掉 1 个伪命中 **C2**（探针词 `source` 命中 `URL Source:`）。gdpr 头 258 字符（占可见摘录 53.9%）、google 头 120 字符（25.0%）；可见率 26.6% vs 26.7% → 抓取器常量。
- **结论更新**：1) 探针法须先去头（Google 种子页 hit 2→1）；2) GDPR Art.13 的逐项措辞仍未验真，但条文标题与「controller 须向数据主体提供全部下列信息」总括句已由 R6 真实回执确认，披露义务结构属实。
- **下一步**：优先 eur-lex HTML 版/全文通道取 Art.13 逐项文本；3 轮内未取得则清单正式降级为「未验真探索性工具」。

## 八、阶段三（2026-12-19 20:3x，R9–R14 / F7–F12，见 `round_r9_final_window_cap_downgrade_2026-12-19.md` 与 `receipts_r9.jsonl`）

- **新回执共 14 条**：直连 legislation.gov.uk Art.13 与 data.xml 均 0 字节（R9/R11）；其 jina 镜像首窗是站点导航（R10/R12）；eur-lex 直连 0 字节（R14）；**R13 直连 privacy-regulation.eu Article 13 全文页 24696B 成功，但摘录 479 字符中 407 字符(85.0%)是声明样板，正文只到 72 字符** → 条文逐项仍未进窗。视觉眼渲染失败（F7），ico 403、gdpr.eu/wikisource 触窗口上限、检索仍只回书目（F8–F12）。
- **硬结论升级**：「摘录 ≈480 字符」从 jina 扩到**直连**通道（4 页 480/479/480/479，极差 1 字符），而样板头 74→407 字符 ⇒ **单次抓取的可见正文 = 480 − 样板，实测区间 72～406 字符（15.0%～84.6%）**。这是目前唯一可复现的对比维度 → 主交付定为**首窗可读性对照**，数据已落 `firstscreen_readability_v1_2026-12-19.csv`。
- **正式降级（按 16:2x 预设的 3 轮规则）**：GDPR Art.13 逐项与 CCPA 6 项仍未取得外部条文回执，`field_checklist_v0.csv` 的 19 项全部保持 `model_knowledge_unverified`，**定性为未验真探索性工具，不用于任何「缺字段」判定**。仅 Art.13 标题与总括句已由 R6 确证。
- **闭环**：条文取证不再追加轮次（3 轮已试 7 个来源、全部被 480 字符读侧上限或配额墙挡住）；若日后出现全文通道，用同 4 页重跑即可续。

## 八之二、阶段三轮次补测（2026-12-19 21:0x，R15–R17 / F13–F14，见 `round_r10_seven_page_firstscreen_2026-12-19.md` 与 `receipts_r10.jsonl`）

- **新增 3 页回执**：R15 Apple 隐私页（jina 镜像，53155B，首窗 480 = 116 头 + 364 apple.com 全站导航 → 正文 0）、R16 Cloudflare 隐私页（直连，194939B，首窗 480 = 40 标题 + 440 语言/站点切换器 → 正文 0）、R17 Wikimedia 隐私政策（直连，208548B，首窗 480 = 420 批准声明样板 + 60 正文起头 → 12.5%）。F13 Microsoft、F14 LinkedIn 仍 host_cooldown（前者连续第 2 轮）。
- **样本扩到 7 页**：正文占比 84.6 / 75.0 / 46.1 / 15.0 / 12.5 / 0.0 / 0.0 → 中位 15.0%、均值 33.3%、**零正文 2/7（Apple、Cloudflare；Wikimedia 60 字 12.5%）**；摘录 480/479 极差 1 字符 7/7 成立（直连 4、jina 3）。〔2026-12-20 11:1x 勘误：原写「3/7 页首窗零正文」有误，见 `notes/firstscreen_zero_body_count_errata_2026-12-20.md`〕
- **新判决**：1) 首窗可读性与 `bytes` 无关（两个最大回执首窗正文为 0 和 60 字符）；2) 「首窗=收集类别」在 5 个隐私页上 4 页不成立 → 彻底证伪；3) 条文取证维持降级、不再追加轮次。
- **阶段三交付**：`firstscreen_readability_conclusion_2026-12-19.md`（结论页）+ `firstscreen_readability_v2_2026-12-19.csv`（7 页数据）。

## 九、未做/边界

- 未对 Apple/Microsoft 隐私页取得任何回执，本报告不含它们的任何字段判断。
- 未使用 eye.interactive_probe（impaired:true，不碰）。
- 无编造链接或数字；所有数字来自上表回执与沙箱 stdout。
