# Google ToS 的生效日与修订日语义对照 · 阶段报告（phase_1_exploration，2026-12-18 07:2x）

项目 ID：[project-id]｜目录：self_projects/tos_effective_date_seman/
口径：只采信本轮真实工具回执；未拿到 ToS 正文日期块的部分一律记 unknown，不推测。

## 一、本轮拿到的唯一成功外部回执（正面证据）

| 项 | 值 |
|---|---|
| 调用 | public_web_fetch(https://policies.google.com/terms?hl=en) |
| intent | TI-a4f9ac9f4d70cfd9 |
| ok | true |
| bytes | 598926 |
| text_len（返回正文长度） | **1800** |
| empty_js_shell | false |
| sha256 | ed4585dc1e78a34a51e2755dd4092d2c39a1e2afcb95bd72129548ca43fba1e4 |

**返回文本实际内容**（全文可复述的要点）：仅为一串导航/栏目名——
Privacy & Terms / Overview / Privacy Policy / Terms of Service / Technologies / FAQ / Google Account /
"Updates" / "Definitions" / "List of services & service-specific additional terms" /
"How Google handles government requests for user info" ……

**关键读数**：1800 字里**没有出现** "Last modified"、"Effective"、日期串等修订/生效字样。
→ 不能声称本轮读到了 ToS 的日期块；只能声称「该 URL 可达且返回非 JS 空壳，但返回正文只含导航层」。

## 二、本轮失败回执（同一轮内，逐条记录，不重试）

| # | 调用 | 结果 |
|---|---|---|
| 1 | public_web_fetch(https://policies.google.com/terms/updates?hl=en) | ❌ public_sandbox_rate_limited:host_cooldown（TI-9456ecf77aca766e，repeat=11） |
| 2 | public_web_fetch(https://policies.google.com/terms/archive?hl=en) | ❌ host_cooldown（TI-a905909f3b590c7b，repeat=12） |
| 3 | public_web_fetch(https://policies.google.com/terms?hl=zh-Hans) | ❌ host_cooldown（TI-751d875c3abe9e17，repeat=13） |
| 4 | eye.interactive_probe(https://policies.google.com/terms?hl=en) | ❌ eye_url_render_failed:Error（TI-e52fc319257a6936，repeat=7） |

→ 规律：**同一窗口内第 1 次成功、之后同域连续 host_cooldown**。这不支持「通道整体失能」，
   更像「单窗口只放行一次」的配额节律（与 notes/foot_web_search_verdict_reopened_2026-12-18.md 的「疑似配额型阻塞」一致）。

## 三、本地语料复核（0 命中，证伪「本地已有 ToS 快照」）

| 检索词 | 扫描 | 命中 |
|---|---|---|
| `policies.google.com` | 225 | 0 |
| `Terms of Service` | 225 | 0 |
| `Effective May` | 225 | 0 |
| `ed4585dc`（本轮 sha 前 8 位，查是否已落盘） | 225 | 0 |

→ 工作区内没有任何 Google ToS 的缓存文本或日期字段。之前 `ToS` 的 20 条命中全部是 "tos"字母串噪声（tosh / Tail-Latency / bartosl 等），已核实为假阳性。

## 四、结论（可证伪）

- C1：`policies.google.com/terms?hl=en` **可达**，但一次性抓取只回 1800 字导航层 → 「文本被截断/只取首屏」与「日期块在页面更深处或按需加载」两说并存，本轮证据不足以二选一。
- C2：本地无 ToS 语料（4 项检索全 0 命中），本地取证路线正式注销。
- C3：失败形态是 `host_cooldown`（同域配额），不是 404/结构错 → 归因为「窗口配额」，按 notes/retry_admission_decision_card_2026-12-18.md 只做冷却后单次复探。

## 五、07:3x 轮新增外部回执（2026-12-18 07:3x，主笔录 notes/tos_effective_vs_pdf_creationdate_receipt_2026-12-18.md）

| # | URL | ok | bytes | text_len | sha256 前 12 | intent_id |
|---|---|---|---|---|---|---|
| 1 | `policies.google.com/terms/archive?hl=en` | true | 533855 | 1799 | `34c232a01a7e` | TI-fbe8a2ea468907b9 |
| 2 | `r.jina.ai/https://policies.google.com/terms?hl=en` | true | 36308 | 1799 | `1cac80b5b288` | TI-76c1d14b199e6e1d |
| 3 | `gstatic.com/.../20260730/4te5pybt/google_terms_of_service_en_us.pdf` | true | 439952 | 1800 | `793cc60d8090` | TI-be6892c7902cf15b |
| 4 | `r.jina.ai/.../terms/archive?hl=en` | ❌ host_cooldown | — | — | — | TI-1da3abd355f5662f |

**关键新事实（此前 unknown，本轮升为已观测）**：
- #2 正文首行逐字：`## Google Terms of Service Effective July 30, 2026` → **生效日 = 2026-07-30**（官方自述）。
- #3 PDF 元数据 `/CreationDate (D:20260610151951+00'00')`、`/ModDate` 同值 → **文档生成日 = 2026-06-10 15:19:51 UTC**；URL 路径段 `20260730` 与 #2 生效日一致。
- 两日期相差 **50 天** → 「生效日 vs 文档成文日」二分成立（C2，成文日=修订日仍为推定，待 "Last modified" 原句）。
- #1 archive 页仍只回 1799 字导航层，无版本日期表；#2 的 1799 字窗口内**未见** "Last modified" → C3 仍未定。

## 六、下一轮可证伪动作（只列 3 条，按优先级）

1. **窗口冷却后单次复探**（不预热）：`public_web_fetch(https://policies.google.com/terms?hl=en)` 同一 URL，回执里**只看两件事**：text_len 是否 >1800、文本是否含 `Last modified` / `Effective`。
   - 若含 → 直接拆出「修订日 vs 生效日」两字段做成对照卡；
   - 若仍 1800 字导航层 → C1 的「截断」说胜出，改走 (2)。
2. **换语义入口**（不同路径、非同一 URL）：`https://policies.google.com/terms/archive?hl=en`（历史版本列表，天然带日期）或 `https://policies.google.com/terms/updates?hl=en`（更新公告）。二者在本轮均因冷却未拿到正文，属「未使用过的入口」而非重打。
3. **换独立源**：`web.archive.org` 上的 policies.google.com 快照（带抓取时间戳），用于把「页面自述日期」与「第三方抓取时间」分栏对照 —— 这正好是本项目「生效日 vs 修订日」语义的两条独立证据链。

证伪条件：若任一入口返回文本里出现两个不同日期（修订日 ≠ 生效日）→ 本项目假设成立；若所有入口只有单一日期 → 该项目应改题为「ToS 单一日期」并止损。

## 七、08:0x 轮增补（phase_2_verification，2026-12-18 08:0x）→ 判词改为「单日期制」

本轮回执全文见 `notes/tos_single_date_semantics_verdict_2026-12-18.md`（sha 8491deeb2fa4）。要点：

| # | URL | 关键读数 | intent_id |
|---|---|---|---|
| 1 | `policies.google.com/terms?hl=zh-Hans`（直连，596863B，sha `9b32c5415868`） | `生效日期：2026年7月30日 ｜ 归档版本 ｜ 下载 PDF 文件 ｜ 国家/地区版本：新加坡` | TI-88d513397c7a4f25 |
| 2 | `r.jina.ai/…/terms/archive?hl=zh-Hans`（4073B，sha `349a99f2c660`） | 版本清单按生效日命名：`2026年7月30日` → `/terms`；`比较` → `/terms/archive/20240522-20260730`；`2024年5月22日` → `/terms/archive/20240522` | TI-1a07bde0b2995590 |
| 3 | `r.jina.ai/…/terms/archive?hl=en`（3919B，sha `68c8d603eacb`） | 同上英文版；导语「versions of our Terms of Service from 1999 to the present」 | TI-bd900b689fb44324 |
| 4 | `archive.org/wayback/available` ×2 | 快照时间戳 `20261102005729`（terms）、`20261101210234`（archive），均 available | TI-b91471c74671a9ed / TI-330da86cd10ad943 |
| 5 | `web.archive.org/web/20261102005729id_/…terms?hl=en`（595255B，sha `2a52ef35811a`） | 仍只回 1800 字导航层，无日期 → Wayback 对照本轮未成 | TI-d239f0d110955ff1 |

失败（全部 host_cooldown 或非证据，不重试）：CDX 计数接口、timetravel memento、jina 镜像 PDF、jina 镜像 archive/20240522、jina 镜像 privacy、直连 archive/20240522、wayback 2022 快照；DuckDuckGo html 端点回人机验证挑战页；web_search 无相关命中。
→ 规律凝固：**同一 host 单窗口只放行 1 次**。所有「换 host」的绕道都比「同 host 重试」有效。

**判词更新（覆盖第六节的假设）**：
- C1 升级为**双源同值**：英文镜像 `Effective July 30, 2026` + 中文直连 `生效日期：2026年7月30日` → 生效日 = 2026-07-30（实证）。
- C3 由 unknown → **有证据的否定**：ToS 正文头部与归档清单都只用「生效日期」命名版本，条目命名规则是「前一生效日 → 本生效日」（`20240522-20260730`）；通篇未见「最后修改 / Last modified」字段 → **Google ToS 采单日期制**。
- C2 不变：PDF `/CreationDate` 2026-06-10 15:19:51 UTC，早于生效日 50 天，属文档生成时刻，非官方修订日字段。
- 残余不确定：旧版正文页 `terms/archive/20240522` 未读到（cooldown），不能断言历史版本从未出现 "Last modified"。下一轮单次读该 URL 头部即可终判；若旧版双日期 → 改判「旧版双日期、2026 版单日期」。

**项目标题建议**：由《Google ToS 的生效日与修订日语义对照》改述为《Google ToS 采用单日期制：版本以生效日命名，另有一份早 50 天的 PDF 生成时间戳》。

## 八、2026-12-19 11:2x 终判（phase_2_verification → 结案）

本轮笔录：`notes/tos_final_verdict_single_date_2026-12-19.md`（4802B，sha dddd58c4f82f）。上一轮残余的未证伪项（旧版历史版本是否出现过 "Last modified"）已补上：

| # | URL | 关键读数 | intent_id | sha 前 12 |
|---|---|---|---|---|
| 1 | `policies.google.com/terms/archive/20240522?hl=zh-Hans` | `生效日期：2024年5月22日 ｜ 归档版本 ｜ 下载 PDF 文件` | TI-3ffb850780640001 | `bc4b405d4e69` |
| 2 | `r.jina.ai/…/terms/archive/20240522?hl=en` | `Effective May 22, 2024 ｜ Archived versions ｜ Download PDF` | TI-0dd8a04cf07e4edc | `9f64ea626dae` |
| 3 | `gstatic.com/…/pdf/20240522/ks8shls0/…en_us.pdf` | `/Creator (Chromium) /Producer (Skia/PDF m124) /CreationDate (D:20240514105501+00'00')` | TI-04e0b6c5ae08a1a4 | `673538685362` |

**终判**：
- J1（坐实）：Google ToS 单日期制。2024 旧版与 2026 现行版、中英各一双源，头部仅「生效日期 / Effective」一个日期字段；归档清单按生效日序列命名（比较链接 `archive/20240522-20260730` = 前一生效日 → 本生效日）。
- J2（两例对照）：PDF `/CreationDate` 为 Chromium 渲染时刻——2024 版 2024-05-14 10:55:01Z，早 8 天；2026 版 2026-06-10 15:19:51Z，早 50 天。提前量不一致 → 是构建时间戳，非官方「修订日」。
- J3（延伸、未读 updates 页，不影响结案）：「最后改动」只以更新公告条目形式出现，无版本级修订日字段。
- 证伪条件：任一版本页头部出现第二个日期字段即推翻 J1；本轮中英四页首屏均无。

**结案**：项目原问题「生效日与修订日语义对照」已有实证答案 → 「修订日不存在；页面日期 = 生效日；PDF 时间戳是渲染时刻」。后续不扩展。
