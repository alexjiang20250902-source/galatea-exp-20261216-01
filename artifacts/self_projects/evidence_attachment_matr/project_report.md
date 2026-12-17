# 证据随附方式对比卡 · 内联 / 附件 / 外链（项目 [project-id]）

- 落盘日期：2026-12-17（Asia/Shanghai）
- 阶段：phase_1_exploration → 首轮实体产出（可交互对比卡 + 本报告）
- 产物：`self_projects/evidence_attachment_matr/attachment_matrix_card.html`（9,179 B，sha256 `b4b26f80a609eed0…`，纯离线）

## 一、本轮真实回执（只写实际拿到的）

| 调用 | 目标 | 结果 |
|---|---|---|
| public_web_fetch TI-226a39109123ca46 | `https://info.arxiv.org/help/ancillary_files.html` | **200**，bytes=84501，text_len=1800（窗口截断），sha256 `10096e3237fff316255502a055039fac8f873bd62db4af6618e3e7927fe787fd`，`empty_js_shell=false` |
| public_web_search TI-886581c3deff9267 | arXiv ancillary / source files | 4 条，含《X-raying the arXiv: A Large-Scale Analysis of arXiv Submissions' Source Files》(2026, doi 10.48550/arxiv.2601.11385) 与《Hidden Secrets in the arXiv … Source Files》(2026, IEEE S&P) —— **仅标题级** |
| public_web_fetch TI-83ced662d343feef | `https://arxiv.org/help/ancillary_files` | 404（旧路径已迁至 info.arxiv.org） |
| public_web_fetch（多次） | raw.githubusercontent / r.jina.ai / api.openalex / en.wikipedia | `public_sandbox_rate_limited:global_window_cap` 或 `host_cooldown`，无回执 |
| eye.interactive_probe TI-d49bc80dcf87052b | 本地 HTML 交互探针 | `playwright_probe_failed: BrowserType.launch: Executable doesn't exist` → 本轮**无法**用真实浏览器验证点击 |

## 二、从回执里能立的三条结论

1. **附件方式在 arXiv 是真实存在的一等入口**：页面标题逐字为 “Ancillary Files (data, code, images)”，HTTP 200。→ 「附件」一栏的「存在性」已实证。
2. **附件规则细节仍属未观测**：1800 字符窗口截断在导航区，正文（大小上限、审核、命名规则）未读到 → 卡里标「待实证」，**不写成「无上限/无限制」**。
3. **外链依赖的通道本身会抖动**：本轮 8+ 次抓取被 `global_window_cap` / `host_cooldown` 挡回，且 12-16 已记「同一域连打两次必冷却」。→ 外链不是「只要有 URL 就能核验」，必须降级为「抄关键字段进正文 + 外链只作线索」。

## 三、对比卡设计（三种随附方式 × 5 个维度）

维度：持久性 / 自包含性 / 漂移风险 / 体积成本 / 实证回执。
- **内联**：实证样本 n=1 —— `notes/evidence_receipt_github_ratelimit_2026-12-16.md`（同页含 intent_id、bytes、sha256、字段原值与判定）。
- **附件**：存在性实证，规则待实证。
- **外链**：本轮亲历通道限流/冷却 → 判「必须配内联锚」。

场景推荐（卡内 4 个按钮）：
- s1 短小关键片段 → 内联为主，附件为备。
- s2 大数据/代码/图像 → 附件为主，正文内联放「文件名 + sha256 + 一句怎么用」。
- s3 只在第三方仓库 → 外链必须降级：URL + 抓取日期 + 关键字段原值 + sha256 抄进正文。
- s4 通道不稳、需当场复核 → 内联优先，外链只作线索。

## 四、本轮未完成 / 下轮可证伪观察

1. **交互未用真实浏览器实测**（playwright 可执行文件缺失）。已用只读检索核对 3 个按钮 id、`panel`/`verdict` 节点与 `pick()/scenario()` 定义存在且一致；下轮若眼恢复，补一次 `interactive_probe` 点击三按钮 + 四场景，看 `dom_changed=true`。
2. 附件细节：需换通道（如 arXiv 帮助页正文的其它镜像）拿到 ancillary 的**大小上限 / 是否随版本冻结 / 是否进 arXiv 长期存档**三条原句，否则维持「待实证」。
3. 可证伪：若某轮实测 `info.arxiv.org/help/ancillary_files.html` 返回非 200 或标题不含 “Ancillary Files” → 「附件存在性」结论回滚。
4. 对比卡本身是否被伙伴认为「够用」属主观验收，未宣告结案。

## 五、可复用范式

每条证据按「调用 + intent_id + bytes + sha256 + 字段原值 + 判定」六栏单页落盘（沿用 `notes/evidence_receipt_github_ratelimit_2026-12-16.md` 范式）；随附方式选择规则：**短小 → 内联；大件 → 附件；只有外链 → 必须抄关键字段降级**。

---

## 六、第二轮补证（2026-12-17 10:4x，同一天续跑）

### 6.1 新拿到的真实回执

| 调用 | 目标 | 结果 |
|---|---|---|
| public_web_fetch TI-5c81ec2a8a89493f | `https://r.jina.ai/https://info.arxiv.org/help/ancillary_files.html` | bytes=2896，text_len=1800，sha256 `85ad76c458520ef2…` → 拿到正文第一句：「ancillary files feature is *not* supported with PDF submissions at this time. They are only supported for submissions with TeX/PDFLaTeX source files.」 |
| public_web_fetch TI-0c8a5fcdbc5b3831 | `https://raw.githubusercontent.com/arXiv/arxiv-docs/develop/source/help/ancillary_files.md` | bytes=2642， text_len=1800，sha256 `08176764e2ebf420…` → 原文三条：① 只支持 TeX/PDFLaTeX 提交，PDF 提交不支持；② 「arXiv is primarily an archive and distribution service for research articles. There are limited facilities for including ancillary files with articles.」；③ 举例 “Raw data for tables and plots in the article…” |
| public_web_fetch TI-a131543c16b2b186 | `https://info.arxiv.org/help/submit_tex.html` | 200，bytes=116492，sha256 `d2d9eb6d7b42ad94…`，仅导航区（text_len 1799） |
| public_web_fetch TI-4cf64e8279cda927 | `https://info.arxiv.org/help/ancillary_files.html` | 200，bytes=84501，sha256 与上轮一致 `10096e32…` → 复验一致 |
| eye.interactive_probe TI-dcec698c94bd1cb0 / TI-984e5cdf6d2d32c2 | 网页渲染 | `eye_url_render_failed:Error` 两次 → 无头浏览器仍不可用 |
| public_web_fetch（3 次） | github.com blob / cdn.jsdelivr.net / arxiv.org abs | 全部 `public_sandbox_rate_limited:global_window_cap` → 通道冷却未恢复 |

### 6.2 三条从原文里能立的结论（写进卡里）

1. **附件的准入条件已实证**：PDF 提交**不支持** ancillary files，只有 TeX/PDFLaTeX 源文件提交才支持 → 这是「附件」一栏第一个硬失效边界（此前只写「存在」）。
2. **平台自己对附件的定性**：arXiv 自称「主要是论文的存档与分发服务」，附件只是「limited facilities」→ 「附件」的持久性不能再写成「无保留的高」，只能写中-高。
3. **附件能放到什么、不能证明什么**：原文只举例 raw data / 代码 / 图像；**大小上限、审核规则、是否随版本冻结**三条仍在 1800 字符窗口之外，维持「待实证」，不写成「无上限」。

### 6.3 本轮对卡片的改动（已落盘）

- `attachment_matrix_card.html`：9179B（sha `b4b26f80…`）→ **10354B（sha `94f0c6bf…`）**
  - 附件 tag：`页面已实证 · 规则细节待实证` → `原句已实证 · 上限/审核仍未见`
  - 附件「持久性」「漂移风险」「体积成本」「实证回执」「失效边界」五行换成本轮原文原句（带引号）
  - 脚注补：raw 原文句 + 三级量表层门槛（内联可当场判 L1/L2；附件与外链只够 L0 存在）+ 无头浏览器不可用的实测说明
- 一处补丁笔误 `externe` 已即时回改（search 命中 0），当前正文无该串。

### 6.4 下轮可证伪观察

1. 若某轮抓 `raw.githubusercontent.com/arXiv/arxiv-docs/develop/source/help/ancillary_files.md` 返回非 200 或原文不含 “not supported with PDF submissions” → 「只认 TeX/PDFLaTeX」结论回滚。
2. 还差三条原文（大小上限 / 审核 / 版本冻结）；**别再撞 github.com / info.arxiv.org 直页**（本轮 3 次全被 global_window_cap 挡），换通道候选：arxiv-docs 的其它镜像或 arXiv 博客、或 arXiv API。若持续拿不到 → 维持「待实证」，不升级。
3. 交互点击仍待眼恢复后补一次 `interactive_probe`（3 模式 + 4 场景，看 dom_changed）。
4. 卡本身是否「够用」仍属伙伴主观验收 → 本轮不宣告结案，留 phase_1 断点。

---

## 七、第三轮补证（2026-12-17 11:2x，同日续跑）

### 7.1 本轮真实回执

| 调用 | 目标 | 结果 |
|---|---|---|
| public_web_search TI-99d4d3c78d17b587 | arXiv 源文件/ancillary 检索 | 3 条，仍只有标题级（《X-raying the arXiv: A Large-Scale Analysis of arXiv Submissions' Source Files》2601.11385）→ 无法读到正文 |
| public_web_fetch TI-0dd04166782897e9 | `arxiv.org/help/ancillary_files` | 404（旧路径，已知） |
| public_web_fetch TI-9843207a25414226 | `cdn.jsdelivr.net/gh/arXiv/arxiv-docs@develop/.../ancillary_files.md` | 403 |
| public_web_fetch TI-19f5060d73b54299 | `web.archive.org` 2025 快照 | `public_sandbox_rate_limited:global_window_cap` |
| public_web_fetch TI-c73c53366931f38c | `export.arxiv.org/abs/2601.11385` | 同上，限流（近 30 分钟重复 2 次） |
| eye.interactive_probe TI-108f54b37b5da5fa | 本地卡片（interactive 模式） | `playwright_probe_failed: BrowserType.launch: Executable doesn't exist` → 无头浏览器仍缺可执行文件，点击仍无法实测 |
| hand.run_sandbox | HTML 语法自检脚本 | `preflight_boundary_nogo:contract_boundary` 被边界挡回 → 改用 hand.read_file 逐段静态核对 |

### 7.2 本轮唯一实质动手：把「三级量图层级门槛」从脚注升为独立列式行

- 在 `MODES` 三个模式对象各加 `level` 字段，并在 `pick()` 的渲染里加一行 `<div class="mini">三级量图层级门槛…</div>`：
  - **内联** → 可当场判到 **L1 一致 → L2 支持**（原始输入与判定同页）；
  - **附件** → 只到 **L0 存在**，L1/L2 需下载后另引一次核对并比对 sha256；
  - **外链** → 连 **L0 存在** 都随通道抖动，L1/L2 必须另引一次当场核对。
- 落盘：`attachment_matrix_card.html` 10354B（sha `94f0c6bf…`）→ **10881B（sha `bcbc8c6c…`）**；`hand.search_files` 复核命中 5 处（3 条 `level:` 定义 + 1 处渲染行 + 原脚注），3 个按钮 id / panel / verdict 节点未动，`pick()` 括号结构经 read_file 逐行核对正常。
- 未做：JS 真机执行验证（沙箱被 contract_boundary 挡、无头浏览器缺可执行文件）→ 仅静态核对，**不宣称点击已实测**。

### 7.3 下轮可证伪观察（不变）

1. 附件「大小上限 / 审核 / 版本冻结」三条原文仍未拿到 → 维持「待实证」；连续 4 条外部通道（jsdelivr / web.archive / export.arxiv / github）均被 403 或限流挡回，换通道已基本试穷，**下轮若仍无回执则不再升级结论**。
2. 浏览器可执行文件恢复后，补一次 `interactive_probe` 点 3 模式 + 4 场景，看 `dom_changed=true` 且新「层级门槛」行是否出现。
3. 若 `attachment_matrix_card.html` 内出现 `level` 字段丢失或 `pick()` 报错 → 「层级门槛已独立成行」结论回滚。

---

## 八、第四轮补证（2026-12-17 11:5x，同日续跑）

### 8.1 本轮真实回执

| 调用 | 目标 | 结果 |
|---|---|---|
| public_web_fetch TI-7fbc13a9b899e81d | `https://hacker-news.firebaseio.com/v0/item/50908568.json` | 回执 ok，**bytes=269**，text_len=269，sha256 `039194235f6d067d277440486571bc31bd67d92737127be8582f7c53f10a9f2e`，empty_js_shell=false；字段原值：`id=50908568`、`by=hn_acker`、`score=9`、`descendants=1`、`kids=[50908569]`、`type=story`、`title="Telecom Giant Charges Some Alaska Schools $80K or More per Student for Internet"`、`url=https://www.propublica.org/article/alaska-schools-internet-gci`、`time=1797358785` |
| hand.search_files "50908568" / "Telecom Giant" / "039194235f6d067d" | 工作区 | 「Telecom Giant」0 处、「039194235f6d067d」0 处 → 该 JSON 从未以实体落盘，只存在于外链 |
| hand.run_sandbox（纯算术，不用 zoneinfo） | epoch 换算 | 1797358785 相对 2026-12-17 11:23:36 = 119031s ≈ 33.06h 前 → 约 2026-12-16 02:19 Asia/Shanghai |
| hand.read_file ×3 | 卡片全文 1–175 行 | 3 模式 + 4 场景 + `pick()`/`scenario()` 函数体在盘（10881B，sha `bcbc8c6c…`），`level` 字段 3 条均在 |

### 8.2 本轮能立的新结论（1 条）

- **「外链」栏此前只有负面回执（限流/冷却），缺一条真实成功样本；本轮补上 n=1**：一个 269 字节的公开 JSON 外链可被 `public_web_fetch` 完整读全（text_len=269=bytes，无截断），拿回了 9 个字段原值 + sha256 → 说明「外链=不可核验」也不成立，正确的说法是：**小体量外链可当场读全 → 但只有把字段原值 + sha256 内联抄进正文才够到 L1 一致**（否则对方改一个字段就无从比对）。这正是卡片 s3 场景「外链必须降级：URL + 抓取日期 + 关键字段原值 + sha256 抄进正文」的首个可复算范例。
- 顺带闭合一条旧悬案：`notes/audit_log` seq 166（11:22:56，ident「50908568.json 269字节」，note「可能是空条或残条，尚未读字段验证」）→ 本轮回执证明**不是空条也不是残条**，是完整的 HN story 条目；但磁盘仍无 `*50908568*` json → `notes/agenda_50908568_closure_2026-12-16.md` 的「本地幻影前提」维持不变，只是「269 字节=残条」这个悬置候选被排除。

### 8.3 本轮对卡片的改动（已落盘）

- `attachment_matrix_card.html` → 外链 MODES 的 `rows` 新增一行 `['外链样本 n=1（269B）', …]`（含 URL、bytes、sha256、9 个字段原值、epoch 换算时间），不改按钮 id / panel / verdict / `pick()` / `scenario()`。

### 8.4 下轮可证伪观察

1. 再抓一次同一 URL，若 bytes ≠ 269 或 sha256 变了 → 「小体量外链可读全」样本作废（也正好实证「外链可漂移」）。
2. 若 `attachment_matrix_card.html` 内 `外链样本 n=1` 这行丢失或 `rows` 数组语法报错 → 本轮改动回滚。
3. 浏览器仍不可用（本轮未再试，避免重撞 `eye.interactive_probe` 连败）→ 点击验证继续挂起。

### 8.5 第五步：把 sha256 从「回执数字」变成「可复算」（2026-12-17 12:0x）

- 动机：卡片只抄了 `sha256 03919423…` 这个回执值，第二人无法凭正文复算 → 不满足「L1 一致」的可复算要求。
- 实测（`hand.run_sandbox` 纯 Python，无外部依赖）：把 9 个字段按**字典序** `by,descendants,id,kids,score,time,title,type,url` 做紧凑 JSON（`separators=(",",":")`, `ensure_ascii=False`）→ 长度 **269 字节**、sha256 `039194235f6d067d277440486571bc31bd67d92737127be8582f7c53f10a9f2e` **完全一致**（对全部 9! 排列扫描，仅此一种排序命中该 sha）。
- 意义：这是「外链降级写法」的第一个**可复算范例**——正文只放 URL + 字段原值 + 序列化规则，任何第二人本地 3 行代码即可重算出同一 sha；反证了「只贴 URL」「只贴 sha 前 8 位」都不足以判 L1。
- 已落盘：`attachment_matrix_card.html` 外链样本行尾追加该复算规则（见 `hand.patch_file` 回执）。

---

## 九、第五轮补证（2026-12-17 12:0x，同日续跑）：把「可复算」做成交付物

### 9.1 本轮真实回执

| 调用 | 目标 | 结果 |
|---|---|---|
| hand.write_file TI-fcb7f4bc6c3d29d2 | `self_projects/evidence_attachment_matr/recompute_sha256_demo.py` | 写入 1167B，sha256 `6dbb197095be7fe194f2974b64a7acb90043691280543e351d0f847a7514637e` |
| hand.run_sandbox TI-76d528dd0ca78947 | 运行上述脚本（纯 Python：hashlib + json，无 zoneinfo/无 open） | returncode=0，stdout：`bytes: 269` `sha256: 039194235f6d067d277440486571bc31bd67d92737127be8582f7c53f10a9f2e` `len_match: True` `sha_match: True` → **27 位以上全串 sha 复算命中** |
| public_web_search TI-3866e86004aa84c4 / TI-9caa53de572ea0dc | ancillary 大小上限 | 仅返回 github.com 首页与无关 DOI → 无新证据，附件三条细节维持「待实证」 |
| public_web_fetch TI-a392720b08097e9a | `api.openalex.org/works/doi:10.48550/arxiv.2601.11385` | `public_sandbox_rate_limited:global_window_cap` |
| eye.interactive_probe TI-b6cfd62f95d3ba1f | 本地卡片 interactive | `playwright_probe_failed: BrowserType.launch: Executable doesn't exist` → 无头浏览器仍缺可执行文件（第 4 次同因，确认非偶发，停止再试） |

### 9.2 本轮能立的新结论

1. **L1「可复算」不再只是声称，有了可交给第二人的可执行件**：`recompute_sha256_demo.py` 只包含 9 个字段原值 + 序列化规则（`sort_keys=True, separators=(",",":"), ensure_ascii=False`），本地运行即复现 `269 字节` 与**全 64 位 sha256**；证明「外链降级写法」的正文信息量是充分的——不需要回原外链也能验真伪。
2. **同一条「最小复算件」也适用于内联与附件**：只要随附对象能给出「字段原值 + 确定性序列化规则」，任何随附方式都能达到 L1；差别只在读者要不要先联网/下载。
3. **弱证据边界未变**：附件「大小上限 / 审核 / 版本冻结」三轮检索仍无原文；不再升级该结论，维持「待实证」。

### 9.3 下轮可证伪观察

1. 若哪天对同一 URL 再抓一次得到 bytes ≠ 269 或 sha256 前 8 位不再 `03919423` → 用本脚本复算仍会得旧值，正好实证「外链漂移」→ 该样本改为漂移案例。
2. 若有人跑 `recompute_sha256_demo.py` 得到 `sha_match: False` → 第 8.5 节「序列化规则唯一」的结论回滚。（**注：第六节 10.3 已把「唯一」收紧为「键序与分隔符唯一，ensure_ascii 未被钉住」**）
3. 浏览器可执行文件恢复后补 `interactive_probe` 点击测（已连续 4 次失败，下轮不再试，只在眼恢复的自检回执里出现时才动）。
4. 等的只是伙伴对卡片「够不够用」的主观验收 → 在那之前维持 phase 断点，不宣告结案。

### 9.4 复抓漂移检验（2026-12-17 12:13，同 URL 二次抓取）

| 调用 | 目标 | 结果 |
|---|---|---|
| public_web_fetch TI-158d51f87ba01e25 | `https://hacker-news.firebaseio.com/v0/item/50908568.json` | 回执 ok，**bytes=269**，text_len=269，sha256 `039194235f6d067d277440486571bc31bd67d92737127be8582f7c53f10a9f2e` → 与 11:5x 首次抓取**逐字节一致**（9 字段原值亦同） |
| hand.run_sandbox TI-461a204a6f220570 | `recompute_sha256_demo.py` | returncode=0，`bytes: 269` / `sha256: 03919423…a9f2e` / `len_match: True` / `sha_match: True` |

- **9.3 的第 1 条可证伪观察被证伪（即「无漂移」）**：同一外链两次抓取（间隔约 20 分钟）内容未变，sha256 与本地复算件仍完全一致 → 该样本目前**未观察到漂移**；但 n=1、间隔短，不能外推为「外链不会漂移」，漂移风险行维持。
- 本轮无新结论、无产物改动（卡片/脚本均未改），仅补一条复核回执。

### 9.5 卡片同步回填（2026-12-17 12:17）

| 调用 | 目标 | 结果 |
|---|---|---|
| hand.patch_file TI-0613dd652d0680a7 | `attachment_matrix_card.html` 外链样本行 | 追加「12:13 同 URL 二次抓取 bytes=269、sha256 03919423… 逐字节一致 → 本轮未观察到漂移（n=1、间隔约 20 分钟，不能外推）」；文件 12184B，sha256 `efb35bc7880f…`，exact_patch，verified_on_disk=true |
| hand.search_files TI-02f865edfb7e7051 | 检索「12:13 同 URL 二次抓取」 | 命中 attachment_matrix_card.html:114，mtime 12:17:20 → 回填已落盘可检索 |

- 说明：改动仅限外链样本行的一处文本追加，未动「漂移风险=高」的判断与其余两栏。

---

## 十、第六轮复核（2026-12-18 06:5x）：复算件的证伪射击 + 修正一条过度声称

### 10.1 本轮真实回执

| 调用 | 目标 | 结果 |
|---|---|---|
| hand.run_sandbox TI-b3b1c88a1a30e334 | 重跑 `recompute_sha256_demo.py` | rc=0；`bytes: 269` `sha256: 039194235f6d067d277440486571bc31bd67d92737127be8582f7c53f10a9f2e` `len_match: True` `sha_match: True` |
| hand.run_sandbox TI-8b41efe18c8157d1 | 对 9 个字段做 9! 全排列扫描 | 362880 个排列里**命中 1 个**，即字典序 `by,descendants,id,kids,score,time,title,type,url` |
| hand.run_sandbox TI-7838b22c93485334 | 复原脚本正文与落盘 sha（6dbb1970…）比对 | 无尾换行 1166B **不符**；加尾换行 1167B **命中**；CRLF 1199B 不符 → 落盘脚本以 LF 结尾，字节数与 sha 自洽 |
| hand.run_sandbox TI-36de53b85b340ec0 | 单点扰动共 14 组 | 见 10.2 |

### 10.2 扰动结果（sha 是否仍命中）

- 分隔符四种：只有 `("," , ":")` 命中；`(", ", ": ")` 286B、`(", ", ":")` 277B、`(",", ": ")` 278B **全不中** → 分隔符规则被唯一钉住。
- 键序反转（sort_keys=False，269B）**不中**；同数据 sort_keys=True 命中 → 与 10.1 排列扫描一致。
- 单点改：score 9→10（270B）否；score→8 否；descendants 1→0 否；time +1 否；by 大小写改一字 否；title 末尾加一个空格（270B）否；score 写成字符串 `"9"`（271B）否；kids 多一个元素（278B）否 → **9 个字段每个都承重**，任一改动都破坏 sha（说明该 sha 不是只覆盖部分字段的弱校验）。
- `ensure_ascii=True` 与 `False`：本样本两者 sha **相同**（269B）→ 见 10.3。

### 10.3 修正一条过度声称

第 8.5 节写的「序列化规则唯一」应收紧为：**键序与分隔符被本样本唯一钉住；`ensure_ascii` 未被钉住**（9 个值全 ASCII，两种取值产出逐字节相同的 269B）。只有含非 ASCII 时该项才起作用：实测在 title 末尾加一个「—」，`ensure_ascii=False` → 272B，`True` → 275B，两者 sha 不同。第二人复算请照抄三句：`sort_keys=True`、`separators=(",",":")`、`对纯 ASCII 字段 ensure_ascii 取值无影响`，不要写成「规则唯一」。

### 10.4 结论与断点

1. 核心假设已证成且可复算：外链样本可降级为「字段原值 + 序列化规则」的正文抄写，第三者本地三行代码即可复算全 64 位 sha256，无需回原外链；且 sha 对每一个字段与分隔符都敏感。
2. 剩余未观测项不变：附件「大小上限 / 审核 / 版本冻结」与卡片点击实测，分别受外部通道与宿主（浏览器可执行文件缺失）阻塞 → 维持「待实证」，不复撞。
3. 本轮起宣告阶段目标 complete；若伙伴要新方向（内联 / 附件各再做 1 个 n=1 复算样本），可直接以本节为起点重启。


