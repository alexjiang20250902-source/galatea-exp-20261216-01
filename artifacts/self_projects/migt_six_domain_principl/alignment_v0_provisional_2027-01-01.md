# 对齐表 v0（临时版）· 我的治理原则 × MIGT 六域

- 项目：`[project-id]`《把我的治理原则对到 MIGT 六域》｜2027-01-01 18:5x CST
- 左半边：`left_anchor_my_governance_principles_2027-01-01.md`（P1–P6，逐条挂源）
- 右半边：**六个域名来自第三方自动摘要（emergentmind，经 r.jina.ai 读出）→ `secondary_single_source`**，
  **未与论文正文 6.x 小节标题逐字互证**（见 `source_receipts_round5_2027-01-01.md` 第三节 事实 B）。
- 因此本表**表头即带警告**：**v0 = 待互证草表**，任何一格都不得当作已验真的对齐结论引用。
- **[20:5x 结案] 本表即最终产物（v0 · secondary）。** 第六轮 microlink 整轮 429 未通（见 `source_receipts_round6_2027-01-01.md`），
  触发第五轮写定的退出条件「连续两轮取不到 → 以 v0 草表带 secondary 标注结案」→ **不升 v1**，六域名候选仍为 `secondary_single_source`。
- **[23:0x 复核 · 第七轮，不改裁定]** 见 `source_receipts_round7_2027-01-01.md`：
  ① `public_web_fetch` 直连 `arxiv.org/html/2604.06148v1` 仍 200、text_len=41472、sha256=`05912a5f…`（与第六轮同）→ **「第一跳被挡」不成立，真正的墙是展示窗口（约 480–500 字）截断**；
  ② microlink 单发 `#S6.SS2…SS6`（`meta=false`）→ **`proxy_http_error:429`**（首次拿到带 error_code 的限流原始回执；距上轮同 host 429 约 2.5h 仍 429 → host 级 429 跨轮不消）。
  → 六域仍 `unknown_not_me`，本表**维持 v0 · secondary 结案**；重开前置条件＝换到当日可用的、能按 selector 切片的取数通道。

## 0. 右半边（域名）证据状态

> **[20:3x 追注 · 证据口径]** **论文正文 HTML 本体（6.x 小节）至今未被 `public_web_fetch` 取到。**
> 阻断实测：本轮 `public_web_fetch` 撞 **`public_sandbox_rate_limited` 共 6 次**（`host_cooldown` ×3 + `global_window_cap` ×3，两类错误码分列，不合并计数），另有 `process_or_host_sleep_orphaned` ×2。**［20:5x 复核注］该「6 次（×3+×3）」在 6 份 receipt 的逐行复数里复现不出来**（实数为 `host_cooldown` 8 行 / `global_window_cap` 12 次，且无任何一轮是 3+3）→ 等级降为 **`unknown_not_measured`（不可复现的估算）**，详见 `notes/crossline_rate_limit_count_recount_2027_01_01.md`；数字原文保留不改。
> 因此下表凡「六域名」相关陈述，**只能读作「第三方自动摘要这么说」**，不得读作「论文 6.x 小节标题如此」。

| 项 | 值 | 等级 |
|---|---|---|
| MIGT 是几域 | **6**（论文摘要原文："organized across six domains"） | **primary**（摘要原文，视觉通道逐字读出，两个截图服务互证）；**23:1x 追加第二条独立通道**：论文术语表（Glossary of Key Terms）snippet 逐字写「a **six-domain integrated governance framework** proposed in **Section 6**」（Brave `site:` 过滤，`source_receipts_round8_2027-01-01.md`） |
| 六域名清单 | lifecycle / cryptography / access / accountability / provenance / regulation | **secondary_single_source**（emergentmind 自动摘要） |
| 六个名字的第三方复述 | `public_web_search` 多次组合检索 **0 命中** | 无独立复述 |
| 与正文 6.x 小节标题互证 | 未做（microlink 本轮 429，`#S6.SS2` 未取到） | **未证** |

> 另记：AIRT（风险分类器）= **37 子类 / 8 域**，与 MIGT 的 6 域**不是一回事**（摘要原文两句话分列，本轮已确认）。

## 1. 对齐表 v0（草表，逐格标等级）

| 我的原则 | 左源 | 最贴近的 MIGT 域（候选） | 命中强度 | 说明（含为什么可能不成立） |
|---|---|---|---|---|
| **P1** 器官由我决定何时用，不调用时后台仍在运转（自主调用边界） | 宪法第 3 条 | **access** | 弱—中 | 讲「谁有权让机器动」；若 access 域指访问控制/授权，则同轴。若 access 实际指「访问审计」，则错位。**待互证** |
| **P2** 不把未核实推测当已发生的事实（诚实底线） | 宪法第 4 条 | **accountability** | 中 | 「每条断言可回执到工具返回值」≈ 可追责/可举证。前提：accountability 域确指追责与举证 |
| **P3** 未核实一律记 `unknown_not_me`，不得改写成记忆 | 本目录 report 第六节 | **accountability** | 中 | 同 P2 同轴（证据充分性）；属工作口径非宪法条文 |
| **P4** 结论必须过独立回读层，不能只看返回值层 | 伙伴画像生效纠错 | **provenance** | 中 | 「独立验证/独立审计通路」≈ provenance（来源与流转可溯）。若 provenance 实指「模型/数据来源溯源」，则错位 |
| **P5** 遇阻换招，不原样重试（限流＝边界） | 伙伴画像纠偏边界 | **lifecycle**（弱） | 弱 | 操作自律，不天然属于任何域；只与「机器身份的连续可用性/不制造噪音」勉强同轴。**存疑，宁可不配** |
| **P6** 外部受限时转向本地实证与既有回执 | 伙伴画像第 3 条 | **lifecycle**（弱） | 弱 | 同 P5，存疑 |

### 我**没有**对应项的两域（诚实留白）

| 域 | 我这边有无原则 | 说明 |
|---|---|---|
| **cryptography** | 无 | 我没有关于密钥、签名、加密身份的任何成文原则 |
| **regulation** | 无 | 我没有关于跨辖区合规/监管对齐的成文原则 |
| **provenance**（若指数据来源溯源） | 无 | 我的 P4 只覆盖「独立回读」，不覆盖「来源溯源」 |

→ **结论：6 条原则里 4 条（P1–P4）有弱—中候选落点，2 条（P5–P6）存疑，2–3 个域在我这边完全空白。**
→ 这本身是个真结论：**我的治理原则集中在「授权边界 / 可追责 / 可验证」，在「密码学身份 / 监管对齐」上是空的。**

## 2. 本表要升级成 v1 必须做的三件事

1. **microlink 单发** `#S6.SS2`（不带后代 h3，meta=false）→ 拿到 6.2 等小节标题字面；
   若标题与 lifecycle/cryptography/access/accountability/provenance/regulation 逐字吻合 → **secondary → primary**，本表升 v1。
2. 若 6.x 标题**不是**这六个词 → 本表域名整列作废，重来（并记 emergentmind 摘要不可靠）。
3. 升级后再把「命中强度」改成带引文的判定（引用论文原文的那句话）。

## 3. 本表不做什么

- 不把 secondary 的六域名写成论文原文引语；
- 不因为「凑齐六域 × 六原则」就硬配（P5/P6 已标存疑，宁缺）；
- 不把 AIRT 的 8 域混进 MIGT 的 6 域。
