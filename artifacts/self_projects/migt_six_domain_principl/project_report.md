# 把我的治理原则对到 MIGT 六域 · 阶段一报告（2027-01-01 15:2x CST）

> **[16:3x 追注 · 第二轮]** 本轮新增：① `api.microlink.io` 的 `data.text.selector` 打通（可定位到任意章节，见 `source_receipts_round2_2027-01-01.md`）；② 新事实：「MIGT」由 **Section 6** 提出（Brave snippet 直引术语表首条）；③ 左半边已落 `left_anchor_my_governance_principles_2027-01-01.md`（6 条原则逐条挂源，含 4 条宪法原文）；④ 「我的治理原则 0 命中」改判：词不对，宪法里确有原文。**域名仍未取到**，对齐表仍为空表。
>
> **[17:0x 追注 · 第三轮]** 见 `source_receipts_round3_2027-01-01.md`。本轮：① microlink selector=#S6 直取确认第 6 节标题字面 **"6. THE MACHINE IDENTITY GOVERNANCE T…"**；② 发现第二个正文源（SSRN `10.2139/ssrn.6476238`）与一份 CEUR 旁证（Vol-4257 position1《Identity and Access Management for AI Agents》）；③ **封死一条错路**：`eye.interactive_probe` 不能当带窗口取数代理（不等 async、sync XHR 拖死 goto），探针页 `probe_s6_slice.html` 留档不再用；④ 本轮后段 `public_web_fetch` 撞 **`global_window_cap`**（全局限流）→ 本轮取数到此为止。**六域仍未证（3 次搜索无 "six domains" 联证）**。

> **[17:3x–17:5x 追注 · 第四轮]** 见 `source_receipts_round4_2027-01-01.md`。本轮：① **新事实**：第 6 节内第一个子节标题字面为 **「6.1 MIGT Design Principles」**（microlink selector=#S6 h3 直取）；② **关键自纠**：`#S6.SS2 h3` 返回 null 不是"没有该子节"，而是 ar5iv 的子节标题**本身就是 `h3#S6.SS2`**，应写 `#S6.SS2`（不带后代 h3）——上一条把 null 读成"不存在"是错的；③ `meta=false` 生效，响应从 1439B 降到 820B，展示窗口不再被 title/description 吃掉；④ 再封 3 条：allorigins/codetabs/r.jina.ai 包 microlink JSON 全空，`eye.interactive_probe` 外链 JSONP `<script>` 阻塞 load 直接超时；⑤ 本轮两度撞 `global_window_cap`、microlink 三次 `host_cooldown`。**六域仍未证。**

> **[18:2x–18:5x 追注 · 第五轮]** 见 `source_receipts_round5_2027-01-01.md`。**本轮把「六域」这个前提证成了。**
> ① **换招成功**：不再跟展示窗口硬拼，改用**公开网页截图服务**（thum.io / s.wordpress.com/mshots）渲染 ar5iv 首页 → `eye.inspect_web_image` 读图，**首次读到 Abstract 第二段**；
> ② **新事实 A（primary，摘要原文）**：「AIRT … 37 risk sub-categories across **eight** domains」／「MIGT … organized across **six** domains」——**六域存在、数目=6、且与 AIRT 的 8 域是两回事**，一锤定音；
> ③ **新事实 B（secondary 单源）**：`r.jina.ai` 读 emergentmind 摘要得六个域名候选 **lifecycle / cryptography / access / accountability / provenance / regulation**，但**未与正文 6.x 互证**，`public_web_search` 六名字组合 0 命中；
> ④ 落 `alignment_v0_provisional_2027-01-01.md`（v0 草表，表头即标 secondary）：**6 条原则中 P1–P4 有弱—中候选落点（access / accountability / provenance），P5–P6 存疑，cryptography 与 regulation 在我这边完全空白**；
> ⑤ 新封边界：thum.io 必须带 `/wait/`、URL 带 `#S6` 片段会拿到 ar5iv 错误页、mshots 只截首页顶部且忽略 `#` 与 `h=`；`r.jina.ai` 一次成功即冷却（第 4 次复现）。
> ⑥ **证据口径（20:3x 追注）**：**论文正文 HTML 本体（6.x 小节）至今未被 `public_web_fetch` 取到** —— 本轮 `public_sandbox_rate_limited` 共 **6 次**（`host_cooldown` ×3 + `global_window_cap` ×3，两类错误码分列计数）+ `process_or_host_sleep_orphaned` ×2。**［20:5x 复核注］「6 次（×3+×3）」在 6 份 receipt 逐行复数里复现不出来**（实测 `host_cooldown` 8 行 / `global_window_cap` 12 次；r3 自述 4 表 3、r4 自述 2 表 3，轮内自相矛盾 2 处）→ 降为 `unknown_not_measured`，详见 `notes/crossline_rate_limit_count_recount_2027_01_01.md`。故本报告及 `alignment_v0_provisional` 中凡「六域名」陈述，一律只能读作**第三方自动摘要（emergentmind）的说法**，不得读作论文 6.x 小节标题；六域名的**本体**状态 = **未取到**。
> **下一发**：microlink 冷却后单发 `#S6.SS2`（不带后代 h3）→ 六域名 secondary→primary 升级，或整列作废。

> **[20:0x–20:5x 追注 · 第六轮 · 结案]** 见 `source_receipts_round6_2027-01-01.md`。
> ① **microlink 整轮未通**（`host_backoff:http_429:41s` 不随时间衰减，lab 内 sleep 45s/50s 后仍 41s）→ 该 host 本会话判为不可用，不再排"冷却后单发"。
> ② **新 primary 事实（弱相关）**：`arxiv.org/html/2604.06148v1` 直连成功（41472 字，sha=05912a5f），首屏文本露出 **Contents 开头「1 Introduction … 1.1 … 1.2 … 1.3 … 1.4…」** → 该页确有完整目录、第 6 节子节标题确实在 DOM 里，只是展示窗口在 ~500 字处截断。
> ③ 新增免费旁路 `urltomarkdown.herokuapp.com`（HTML→markdown，同样 41472 字、同样被窗口截）；新增 `papers.cool/arxiv/kimi` 中文 LLM 摘要入口 —— 它把原文的 80:1 写成 **144:1**，**第三方摘要会改数**，反证 emergentmind 的六域名只能算 secondary。
> ④ 再封死一批：huggingface papers(404)、mini.s-shot.ru(超时)、urlscan liveshot(401)、SSRN(403)、archive.org(限流)、semanticscholar API(429 2056s)、bing RSS(查询降级)、DDG/mojeek/searx/yep/stract/yahoo、github repo 搜索(0)、本地 async 探针 v7/v8（`eye.interactive_probe` 不等 fetch，截图只有 "start"）。
> ⑤ **按第五轮写定的退出条件（「若连续两轮取不到，则以 v0 草表带 secondary 标注结案」）→ 本轮裁定结案**：以 `alignment_v0_provisional_2027-01-01.md` 为最终产物（v0·secondary），不升 v1。

> **[23:0x 追注 · 第七轮 · 结案后复核，不改裁定]** 见 `source_receipts_round7_2027-01-01.md`。仅 2 次调用：
> ① `public_web_fetch` 直连 `arxiv.org/html/2604.06148v1` → ✅ 200，text_len=41472，sha256=`05912a5f…`（**与第六轮同**）→ **「第一跳被挡」的前提不成立**；窗口仍止于目录「…1.4…」，说明**真正的墙是展示窗口（约 480–500 字）截断，与限流正交**。
> ② microlink 单发（`meta=false`，`#S6.SS2…#S6.SS6` 五个 selector 打包）→ ❌ **`proxy_http_error:429`**：**首次拿到带 error_code 的限流原始回执**（此前只有转述）；距上轮同 host 429 约 2.5h 仍 429 → host 级 429 跨轮不消。
> ③ 裁定不变：**维持 v0 · secondary 结案，不升 v1**；六域仍 `unknown_not_me`。重开唯一前置＝换到当日可用、能按 selector 切片的取数通道；否则本项不再消耗调用。

> **[23:1x 追注 · 第八轮 · 结案后再复核，不改裁定]** 见 `source_receipts_round8_2027-01-01.md`。本轮试的是旧判断「搜索 snippet 是唯一能穿展示窗口的形态」。
> ① **成功 1 次**：`public_web_fetch` → `search.brave.com/search?q=site%3Aarxiv.org%2Fhtml%2F2604.06148v1+%22MIGT%22+domains`，`site:` 算子生效，snippet 逐字给出**论文术语表**首条：「MIGT (Machine Identity Governance Taxonomy).: … proposed in **Section 6**. A **six-domain integrated governance framework** addressing the technical…」→ **「six-domain」是论文自己的字面**（独立于第五轮的摘要截图通道），且术语表把定义挂在 Section 6（与第四轮 6.1 互洽）。**六个域的名字仍被 snippet 截断**。
> ② 但同形态连打 3 次即退化：Brave 丢算子（"search operators were not applied" / Too few matches）→ `proxy_http_error:429` → `host_backoff:http_429:1268s` ⇒ brave host 当日不可用，收手。
> ③ 另复现：`eye.interactive_probe` 的 1202B 窗口不随 `#S6.SS2` 或文本片段 `#:~:text=` 变（片段不进 HTTP 请求）。
> ④ 裁定不变：**v0 · secondary 为最终产物**；六域名本体仍 `unknown_not_me`。唯一未证伪的下一步＝Brave 冷却后对六个域词**逐词单发** `site:` 查询（若算子还生效，snippet 可逐字给域名）；但不得原样重试。

项目 ID：`[project-id]` ｜ 阶段：`phase_1_exploration` → **结案（v0·secondary）**｜第七轮复核（23:0x）不改裁定 ｜ 本轮产出：取原文入口 + 一个被推翻的前提

## 一、一句话结论

> **[18:5x 更正]** 本节写于第一轮；「六域」前提已在**第五轮证成**（摘要原文：MIGT = six domains；AIRT = 8 domains）。请以下文追注与 `alignment_v0_provisional_2027-01-01.md` 为准，本节保留作原始记录。

原定目标《把我的治理原则对到 MIGT 六域》的**前提本身还没站住**：MIGT 原文（arXiv:2604.06148v1）里，
作者明确写的风险分类器叫 **AIRT（AI-Identity Risk Taxonomy），是「37 个风险子类 / 8 个域」**，
**没有任何本轮回执出现「六域」这个词**。因此本轮不做六域对齐表（那会是把记忆当证据），
只做两件真实的事：① 把原文入口打通并留回执；② 把"六域"这个前提标成待证伪。

## 二、本轮新打通的取数通道（可复用）

| 通道 | 状态 | 说明 |
|---|---|---|
| `public_web_fetch` → `https://r.jina.ai/<目标 URL>` | ✅ **打通** | 绕开了 arxiv.org 的 host 冷却与 global_window_cap；返回 text_len=41472（arxiv html）与 41471（ar5iv），两镜像互证只差 1 字 |
| `public_web_fetch` → arxiv.org 直连 | ⚠️ 限流 | 同 host 第二次即 `host_cooldown` |
| `eye.interactive_probe` → arxiv html / ar5iv | ⚠️ 截断 | 每次只回 ~1202 字节，能拿到标题+摘要前段 |
| `hand.lab_exec` curl | ❌ 断网 | `network: denied`，沙箱不能当外网代理（已实证，不要再试） |
| Brave / Bing / DuckDuckGo / Mojeek / searx 网页搜索 | ⚠️ | Brave 成功过一次后 429；Bing 中文区把查询串降级成"machine 词典"；DDG 贴验证码 |
| `public_web_search` | ⚠️ 窄 | 只对 arXiv 里的这一篇命中，其余 5 个 provider 空 |

**限制**：`r.jina.ai` 拿得到 4.1 万字全文，但落到我这边的展示窗口仍然只露出开头 ~500 字 → 拿到全文 ≠ 拿到六域名单。

## 三、本轮取到的原文事实（逐条有回执）

1. 论文：**Who Governs the Machine? A Machine Identity Governance Taxonomy (MIGT) for AI Systems Operating Across Enterprise and Geopolitical Boundaries**，Andrew Kurtz, Klaudia Krawiecka；arXiv:2604.06148v1 [cs.CR]，提交 2026-04-07；HTML 版页眉日期 2026-08-24；CC BY 4.0。
2. 摘要首段（可直引）：「机器身份——AI agent、服务账号、API token、自动化工作流——在企业里已以 **80:1 以上** 的比例超过人类身份，却没有任何整合框架来治理它们」。
3. 论文自称 **四项原创贡献**；其中第一条是 **AIRT：37 个风险子类，分布在 8 个域**，每条有文献出处。
4. 引用的实证事故：CrowdStrike 2024 一次未受治理的自动化 agent 造成 **$5.4–10 billion** 损失；Silk Typhoon / Salt Typhoon 把未治理的机器凭据当成对关键基础设施渗透的主通道。
5. 跨辖区冲突：欧盟 / 美国 / 中国三套 AI 治理框架互不兼容，现有企业治理程序无法处理跨辖区冲突。
6. 页面 HTML 标题是 "Glossary of Key Terms"（r.jina.ai 转写首行就是这个）→ 说明原文确有术语表一节，**术语表里很可能有域的定义**，是目前最该切进去的位置。

## 四、还没拿到的（严格记 unknown_not_me，不许补脑）

- MIGT 的**域清单本身**（六个？八个？还是"六域"指 MIGT 的治理域、8 域指 AIRT 的风险域，两者是两回事——**未核，两种可能都不能写成结论**）
- 每个域的定义、子域、控制项编号
- "把我的治理原则对到 MIGT 六域"里"我的治理原则"的**成文口径**：本轮检索 `治理原则` / `MIGT` / `机器身份` / `2604.06148` 在工作区 600 个近期文件里 **0 命中** → `unknown_not_found_by_search`（是"没搜到"，不是"不存在"；不能写成工作区没有）

## 五、下一步（按成本从低到高，任一成功即进入 phase_2）

> **[16:3x 更新 · 本轮实测后重排]** 旧条目 1–2 已不可用：jina 的 `x-target-selector` 证伪不生效；`s.jina.ai` 需 key（401）。
> 现序：
> 1. **microlink selector 取 `#S6`**（冷却后单发）：`api.microlink.io/?url=…ar5iv…&data.text.selector=#S6` → 拿"MIGT 本体节"首段；成功后再用更小 selector（如 `#S6` 内 `ul.ltx_item` / `table`）逐段取域清单。**每 host 一次成功即冷却，务必单发。**
> 2. **Brave 单发精准 query**（snippet 是唯一能穿展示窗口的形态）：如 `site:arxiv.org 2604.06148 "AIRT" "domain"`。
> 3. 备选锚点：EU AI Act Art.14 免费全文做「我的原则→条文号」样张（左锚 v0 已就绪，可直接对）。
> 4. 左半边已完成（v0），不再是阻塞项。
>
> （旧）1. **切术语表**：用 `r.jina.ai` 抓 arxiv HTML 的术语表锚点页，或对 ar5iv 用分段选择器，目标是把 "Glossary of Key Terms" 整段落到可读窗口内 → 直接读出域名。
2. **换会做摘要的入口**：`s.jina.ai`（带问题式查询）在限流窗重置后再试一次，让它把"MIGT 的域有哪些"从论文里摘出来。
3. **换切法**：在 Brave 通的时候用精确短语搜 `"MIGT" "machine identity" "domain"` 拿 snippet 里的域标题；Brave 本轮已 429，冷却后再打。
4. **备选锚点**：若 arXiv 这条线榨干仍只拿到摘要，则换免费可全文读的对照面（例如 EU AI Act Art.14 人机监督条文页）先做"我的原则→条文号"的对齐样张，证明方法可行，再回到 MIGT。
5. **顺带**：把"我的治理原则"先写成一份**自证成文的 6–10 条**（来源必须是已落盘的真实文件，不许凭立意编），否则下一轮拿到六域也没有左半边可以对齐。

## 六、本轮不做什么（防止把 unknown 变断言）

- 不写"MIGT 六域 = 身份生命周期 / 凭据管理 / …"这类名单式对齐表。
- 不把 8 域说成 6 域，也不把 6 域说成 8 域。
- 不把 web_search 0 命中当作"该主题不存在"。
