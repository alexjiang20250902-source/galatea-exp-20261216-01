# 回执卡 R10：补第 5、6、7 页 → 七页同一把尺子，两页首窗「零正文」+ 一页仅 60 字起头（2026-12-19 21:0x｜2026-12-20 11:1x 勘误：原写「三页零正文」，实为 2/7 零正文）

项目：`[project-id]`（自述式隐私页 vs 可审计合规字段对比矩阵）｜阶段：phase_2_method_calibration 补测 → 阶段三结论页

## 1. 本轮新回执（原始记录见 `receipts_r10.jsonl`，5 条：R15–R17 成功、F13–F14 失败）

| ID | 通道 | URL | bytes | text_len | 摘录 | 首窗构成 |
|---|---|---:|---:|---:|---|---|
| **R15** | jina 镜像 | r.jina.ai/https://www.apple.com/legal/privacy/en-ww/ | 53155 | 1800 | 480 | 116 字符 Title/URL Source 头 + **364 字符 apple.com 全站导航**(Apple/Store/Mac/iPad/iPhone/Apple Watch…) → 正文 0 字符，探针 0 命中 |
| **R16** | 直连 | www.cloudflare.com/privacypolicy/ | 194939 | 1800 | 480 | 40 字符标题 + **440 字符语言/站点切换列表 + Login/Dashboard 导航** → 正文 0 字符，探针 0 命中 |
| **R17** | 直连 | foundation.wikimedia.org/wiki/Policy:Privacy_policy | 208548 | 1800 | 480 | 420 字符 Jump to content + 理事会批准声明样板 + **仅 60 字符正文起头**（"Wikimedia Foundation Privacy Policy This is a summary of th…"）→ 正文占比 12.5%，探针 0 命中 |
| F13 | jina 镜像 | privacy.microsoft.com（连第 2 轮） | — | — | — | host_cooldown |
| F14 | jina 镜像 | linkedin.com/legal/privacy-policy | — | — | — | host_cooldown（同错 30 分钟内第 2 次，停手） |

## 2. 沙箱复算（returncode 0，刻度与 R9 完全一致）

| 页面 | 通道 | 摘录 | 头部/样板 | 正文 | 正文占比 |
|---|---|---:|---:|---:|---:|
| Google Privacy Policy | jina | 480 | 120 | 360 | 75.0% |
| gdpr-info Art.13 | jina | 479 | 258 | 221 | 46.1% |
| Mozilla Privacy | jina | 480 | 74 | 406 | 84.6% |
| privacy-regulation.eu Art.13 | 直连 | 479 | 407 | 72 | 15.0% |
| **Apple Privacy Policy** | jina | 480 | 480 | **0** | **0.0%** |
| **Cloudflare Privacy Policy** | 直连 | 480 | 480 | **0** | **0.0%** |
| **Wikimedia Privacy Policy** | 直连 | 480 | 420 | 60 | **12.5%** |

- 七页摘录 480/479/480/479/480/480/480 → **极差 1 字符**，跨两个通道（直连 4 页、jina 3 页）无一例外 → 「读侧摘录 ≈480 字符」升格为 **7/7 全样本成立** 的抓取器常量。
- 正文占比排序：84.6 > 75.0 > 46.1 > 15.0 > 12.5 > 0.0 = 0.0 → 中位数 15.0%、均值 33.3%、**零正文 2/7**（Apple、Cloudflare）；另 1 页 Wikimedia 壳占 420/480、仅 60 字符正文（12.5%）。2026-12-20 11:1x 勘误，见 `notes/firstscreen_zero_body_count_errata_2026-12-20.md`。
- 分辨率：`bytes` 与首窗可读性**无关** —— Cloudflare 194939B、Wikimedia 208548B（本轮最大两个回执）首窗正文却是 0 和 60 字符。

## 3. 三条判决

1. **「首窗能不能看到隐私内容」主要不是页面写得好不好，而是「站点导航体量 × 480 字符读侧天花板」**：同一把尺子下 7 页落差 0→84.6%（区间无限大，有 3 页为 0）。
2. **「首窗开篇=收集类别」进一步证伪**：5 个新老隐私页里 3 页开篇是导航/语言切换器/批准声明，不是任何合规字段。
3. **「逐项条文取证」维持 R9 的正式降级**：本轮 0 条条文回执（F13/F14 均被冷却挡），`field_checklist_v0.csv` 19 项仍 `model_knowledge_unverified`；条文线不再追加轮次（3 轮 7 来源已尽）。

## 4. 结论页口径（阶段三）

- 主交付：`firstscreen_readability_v2_2026-12-19.csv`（7 页）+ 本卡 + R9 卡。
- 一句话：**在「单次抓取≈480 字符可见摘录」这个真实读侧条件下，7 个真实隐私页里有 2 个首窗看不到一个字的政策正文（Apple、Cloudflare），第 3 个（Wikimedia）也只露出 60 字起头**；能审计的只是「首窗可读性」，不是「19 字段矩阵」。

## 5. 未做/边界

- Microsoft、LinkedIn 仍为 0 回执（host_cooldown），本报告不含其任何判断。
- 未使用 eye.interactive_probe（本轮不需）。
- 所有数字来自本轮真实回执与沙箱 stdout，无编造链接。
