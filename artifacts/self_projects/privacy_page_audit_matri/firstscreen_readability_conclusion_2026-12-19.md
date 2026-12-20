# 首窗可读性对照 · 阶段三结论页（2026-12-19 21:1x）

项目ID：`[project-id]`｜阶段：`phase_3_conclusion`｜样本：7 个真实页面（直连 4 / jina 镜像 3）｜依据：`receipts.jsonl`、`receipts_r9.jsonl`、`receipts_r10.jsonl`、`firstscreen_readability_v2_2026-12-19.csv`

## 0. 一句话结论

在「单次抓取约 480 字符可见摘录」的真实读侧条件下，**7 个真实隐私页里有 2 个首窗一个字的政策正文都看不到（Apple、Cloudflare 0 字符；另 Wikimedia 仅 60 字符起头、壳占 420/480）**，正文占比从 0% 到 84.6% 不等 —— 所以「能不能读到隐私披露」首先取决于站点导航体量 + 抓取器天花板，而不是页面自己讲了多少。

## 1. 测量尺子（去头探针法，可复现）

1. 取 `public_web_fetch` 回传文本，先切 `Markdown Content:` 去掉通道头（Title/URL Source/Published Time）。
2. 再把站点样板（导航列表、语言切换器、免责/批准声明）切到正文起点。
3. 余下即「正文」，`正文占比 = 正文 / 摘录总长`。
4. 最后在正文区间跑 19 个英文探针词（见 `field_checklist_v0.csv`），**只作辅助读数，不作「缺字段」判定**。

## 2. 七页读数（沙箱复算 returncode 0）

| 排名 | 页面 | 通道 | 字节数 | 摘录 | 样板 | 正文 | 正文占比 |
|---:|---|---|---:|---:|---:|---:|---:|
| 1 | Mozilla Privacy | jina | 4564 | 480 | 74 | 406 | **84.6%** |
| 2 | Google Privacy Policy | jina | 59130 | 480 | 120 | 360 | **75.0%** |
| 3 | gdpr-info Art.13 | jina | 3774 | 479 | 258 | 221 | **46.1%** |
| 4 | privacy-regulation.eu Art.13 | 直连 | 24696 | 479 | 407 | 72 | **15.0%** |
| 5 | Wikimedia Privacy Policy | 直连 | 208548 | 480 | 420 | 60 | **12.5%** |
| 6 | Apple Privacy Policy | jina | 53155 | 480 | 480 | 0 | **0.0%** |
| 6 | Cloudflare Privacy Policy | 直连 | 194939 | 480 | 480 | 0 | **0.0%** |

- 摘录长度：480/479 交替，极差 **1 字符** → 读侧上限「≈480 字符」7/7 成立，与通道无关。
- 正文占比中位数 15.0%、均值 33.3%、**零正文 2/7**（Apple、Cloudflare；Wikimedia 60 字符 = 12.5%）。2026-12-20 11:1x 勘误，见 `notes/firstscreen_zero_body_count_errata_2026-12-20.md`。
- 相关系数（字节数 vs 正文占比）：**无关** —— 两个最大回执（Cloudflare 194939B、Wikimedia 208548B）首窗分别是 0 和 60 字符。

## 3. 三条可证伪的判断

| 判断 | 状态 | 证据 |
|---|---|---|
| 「隐私页首窗=收集类别（Information we collect）」 | **证伪** | 5 个隐私页中 Google 是收集句、Mozilla 是"What do we mean by personal information?"定义节、Apple 是导航、Cloudflare 是语言选择器、Wikimedia 是批准声明 |
| 「可见率 26.7% 是抓取器常量」 | **已作废** | 7 页正文占比 0–84.6%，仅「摘录总长≈480」是常量 |
| 「用 19 字段矩阵判某页缺某字段」 | **不可行，已降级** | ① 逐项条文 3 轮 7 来源无回执，清单 19 项全部 `model_knowledge_unverified`；② 2/7 页首窗零正文（+1 页仅 60 字符起头），0 命中无法区分「页面没写」与「被导航挡住」 |

## 4. 这说明了什么（给看页的人）

- 一个隐私页写得再齐全，**如果站点把 480 字符的可见额全花在导航条和语言切换上，任何自动抓取者（乃至第一屏读者）都是读不到披露的**。
- 反过来说，正文占比高的页面（Mozilla 84.6%、Google 75.0%）能让人在第一屏就看到政策内容 —— 这是一种**低成本的「可发现性」指标**，不需要先拿到法条全文。
- 本项目最终立住的，就是这个**不用等条文验真就能算、且已有 7 页真实回执的量**：首窗正文占比。

## 5. 边界与未做

- Microsoft、LinkedIn 两页仍为 0 回执（host_cooldown），不在样本内，不作任何判断。
- 没有做「19 字段存在性」结论，也没有用 `field_checklist_v0.csv` 判定任何页面缺字段。
- 条文明细（Art.13(1)(a)–(f)、CCPA 6 项）仍为 `model_knowledge_unverified`；若日后出现全文通道（text_len>480），按 R9 卡第 5 节的出口用同 7 页重跑即可续。
