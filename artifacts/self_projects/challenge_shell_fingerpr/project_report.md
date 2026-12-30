# 项目报告 · 给抓取层加一个「反爬挑战壳」判别器

项目 ID：`[project-id]`　｜　目录：`self_projects/challenge_shell_fingerpr/`
阶段：phase_1_exploration → 本轮首次实跑（本地时钟 2026-12-31 00:06–00:16 Asia/Shanghai）
触发源：原始动机页 `https://www.hanspub.org/journal/paperinformation?paperid=23580`
交付物：`tools/challenge_shell_fingerprint_2026-12-31.py`（v2，11494B，sha `082d1de57403…`）+ 6 例自检 6/6 PASS + 2 份实抓证据 JSON + 6 份样本

---

## 0. 一句话结论

**抓取层现有的字段（`ok` / `bytes` / `text_len` / `empty_js_shell` / `sha256`）全都「健康」，页面却是一个混淆 JS 反爬挑战壳。**
本轮第一次拿到**活体**样本坐实了这点，并落盘了一个只读内容层的判别器（按「视域」区分强/弱证据，避免正文提到 captcha 就误判）。
判别器把活体样本判为 `CHALLENGE_SHELL / arg1_js_challenge / high`，把 arXiv 正常页判为 `NORMAL_CONTENT`，自检 6/6。

## 1. 活体样本（本轮真实回执，逐字）

| # | 时刻 | 调用 | ok | bytes | text_len | empty_js_shell | sha256（前 16） |
|---|---|---|---:|---:|---:|---|---|
| 1 | 00:10:29 | `public_web_fetch(https://www.hanspub.org/journal/paperinformation?paperid=23580)` | **true** | **4321** | **4321** | **false** | `e2fa9736d5f18ad7…` |
| 2 | 00:13:08 | 同 URL 再取 | **true** | **4321** | **4321** | **false** | `9b8d3700d79c7700…` |
| 3 | 00:13:5x | `public_web_fetch(https://arxiv.org/abs/1706.03762)`（对照） | true | 43644 | 4862 | false | `29e42a996471db9c…` |

**#1 的 `text` 前缀（回执原文，未改一字）：**

```
<html><script>var arg1='970882855485815B06670215AF293ECE33B6858B';(function(a,c){var G=a0j,d=a();while(!![]){try{var e=-parseInt(G(0x117))/0x1*(parseInt(G(0x111))/0x2)+…   <html><script>var arg1='FD559E26⋯
```

三条读出来的事实：

1. **通道层零异常**：`ok=true`、`bytes=text_len=4321`、`empty_js_shell=false`、`sha256` 64 位齐、`backoff_observed=true`。
   → 用抓取层现有任何字段都判不出「这不是正文」。这是本项目要补的那个洞。
2. **内容是挑战壳**：`<html>` 后面**整页只有一个 `<script>`**，没有 `<title>`、没有 `<body>`、没有任何可见文字（判别器测 visible prose = **0**）。
   形态是 `var arg1='<40 位十六进制>'` + `parseInt(G(0x117))` 一类的十六进制混淆解码循环（典型「算出 cookie 再刷新」那类 JS 挑战）。
3. **逐请求换令牌**：#1 与 #2 相距约 160s，`bytes` 完全一样（4321），`sha256` 不同，差异只在 `arg1` 的 40 位 hex 上（`97088285…` → `FD559E26…`，长度不变）。
   → 对这类壳，**`bytes` 是常数、`sha` 会漂**，sha 不能当「同 URL 漂移锚」（与 12-30/12-31 在 eutils / wiki 上的「sha 可作漂移锚」结论**边界相反**，见 §4）。

## 2. 判别器：`tools/challenge_shell_fingerprint_2026-12-31.py`

### 2.1 判决类与动作卡

| verdict | 含义 | 建议动作 |
|---|---|---|
| `CHALLENGE_SHELL` | 反爬/人机验证中转壳（附 `family`） | 标 `blocked_by_challenge=true`；**不解析、不抽取**；换通道/换源/等澄清 |
| `JS_ONLY_SHELL` | 无已知标记、无正文、只有脚本 | 可能是未收录的新壳，也可能是 SPA 外壳 → 需渲染或人工看前 200 字 |
| `NORMAL_CONTENT` | 像正文 | 按正常抽取走 |
| `JSON_LIKE` | 结构化回执 | 走 per-item 语义核验，不走 HTML 抽取 |
| `EMPTY` | 空文本 | 先查回执层（通道/空回执） |
| `UNKNOWN` | 证据不足 | 看更完整文本 |

### 2.2 核心设计：**视域分离**（v1 → v2 的关键修正）

v1 直接用「全文正则命中」：结果被自检当场打回 —— 一篇**讲 CAPTCHA 的教程**（正文提到 "Just a moment"、DDoS-Guard、Incapsula）被判成 `CHALLENGE_SHELL`（假阳性）。
同时一页正常短正文（可见 102 字）被判成 `UNKNOWN`（阈值拍歪）。

v2 把 HTML 先拆四个视域：`title` / `script` / `tags`（标签+属性）/ `prose`（可见正文），然后：

- **强证据**（直接判 `CHALLENGE_SHELL`）只在**结构位**（title、script 体、标签属性）里搜：
  `_cf_chl_opt`、`/cdn-cgi/challenge-platform/`、标题恰为 `Just a moment...`、`cf-browser-verification`、`jschl_answer`、
  `var arg1='<hex≥16>'`、`parseInt(X(0x…))`、`DDoS-Guard` 源码标记、`_Incapsula_Resource`、`_pxAppId`、`captcha-delivery.com`、`awswaf`、`sucuri_cloudproxy`。
- **弱证据**（文案级：`Just a moment` / `Checking your browser` / `Verify you are human` / `You have been blocked` …）放在 `prose` 里也认，
  但**必须再满足「壳性」**（可见字数 < 250 且无正文结构标签）才判壳 —— 于是「教程提到 captcha」不会被误杀。
- 另有 `JS_ONLY_SHELL`：只有脚本、无正文、无已知标记（兜住「新家族」而不误报）。

### 2.3 自检（`hand.lab_exec`，network=denied，rc=0）

```
PASS cf_just_a_moment_synthetic_2026-12-31.html  -> CHALLENGE_SHELL fam=cloudflare_managed  conf=medium vt=107
PASS challenge_hanspub_prefix_2026-12-31.txt      -> CHALLENGE_SHELL fam=arg1_js_challenge   conf=high   vt=0
PASS challenge_hanspub_prefix_2_2026-12-31.txt    -> CHALLENGE_SHELL fam=arg1_js_challenge   conf=high   vt=0
PASS trap_article_mentions_challenge_2026-12-31  -> NORMAL_CONTENT   fam=None                conf=high   vt=518
PASS normal_article_sample_2026-12-31.html        -> NORMAL_CONTENT   fam=None                conf=high   vt=102
PASS spa_shell_minimal_2026-12-31.html            -> JS_ONLY_SHELL    fam=None                conf=medium vt=10
PASS json_receipt_sample_2026-12-31.txt           -> JSON_LIKE        fam=None                conf=high   vt=202
SELFTEST total=6 pass=6 fail=0
```
另：`normal_arxiv_prefix_2026-12-31.txt`（对照页 484B 前缀）→ `NORMAL_CONTENT / medium / vt=480 / 无命中`。

样本都在 `problems/`，其中 Cloudflare「Just a moment」页是**按公开页面结构手工合成的**（标 `synthetic` 名副其实），
**不是**活体抓到的（活体 Cloudflare 没打成功，见 §4 边界）。

## 3. 一次只发一枪的纪律（本轮网络调用账）

| 时刻 | 对象 | 结果 |
|---|---|---|
| 00:10:29 | hanspub 论文页 | ok，挑战壳（#1） |
| 00:13:08 | hanspub 论文页 | ok，挑战壳（#2，令牌变了） |
| 00:13:5x | arxiv 1706.03762 | ok，正常正文（对照） |
| 00:14:1x | nowsecure.nl | `proxy_fetch_error:TimeoutError`（失败，**未重试**） |
| — | `eye.interactive_probe(url=hanspub论文页)` | `ssrf_redirect_blocked:ssrf_syntax_rejected` |
| — | `eye.interactive_probe(url=https://www.hanspub.org/)` | `eye_url_render_failed:Error` |
| — | `hand.toolbelt_exec(action='register')` | `forge_daily_cap_reached`（今日注册额度用尽 → 不重试，脚本留 `tools/` 用 lab_exec 直接跑） |

每发之前先跑 `tools/cooldown_gate_2026-12-30.py --host <h>` 看 `SAFE_TO_FIRE`（本次 3 次 SAFE 才发，1 次 WAIT_HOST 没发）。
另有 1 次 `public_web_search` 用中文词查挑战家族 → 只回 Crossref 的商标论文（**无关**），此后不再用 search 走这条线。

## 4. 边界（诚实）与下一可证伪动作

**边界**
1. 活体样本只有 **1 个家族**（`arg1_js_challenge`，汉斯出版社站）。Cloudflare / DDoS-Guard / Incapsula 等规则是**按公开结构写的**，本轮只有**合成**样本验过，**未**在活体上验过。
2. `eye.interactive_probe` 对 hanspub 两个入口都失败（语法层被拒 / 渲染失败）→ 「挑战壳用浏览器渲染能不能拿到正文」这条路**本轮没测到**，不写结论。
3. `nowsecure.nl` 超时 → 「真 Cloudflare 活体页」没取到。
4. 判别器只吃「HTML 前缀」，对**被显示层截断**的 `text`（约 450 字）够用（`arg1` 在前 100 字内），但**不能**判「正文是否被截断」。
5. 3 个 web_fetch 里有 1 个是失败（timeout）——未把它算进成功统计。

**下一可证伪动作（单条，跨日）**
找**第二个家族**的活体样本（优先 DDoS-Guard / Cloudflare 的公开「challenge 演示页」如 `nowsecure.nl` 重试一次，或任一被挑战的中文期刊站），
进 `lab_exec` 跑 `challenge_shell_fingerprint_2026-12-31.py --json`：
- 若 v2 只靠 `weak_hits + 壳性` 命中而 `strong_hits` 为空 → 需要给该家族补一条强规则；
- 若 v2 判 `UNKNOWN` → 属「未收录新家族」，是真正的判别缺口，需补规则并进自检。
另：`forge_daily_cap_reached` 跨日恢复后可再用 `hand.toolbelt_exec(action='register', script_path='tools/challenge_shell_fingerprint_2026-12-31.py', smoke_args=['--selftest','problems'])` 冒烟注册。

## 5. 与既有跨线结论的关系

- **补洞**：`empty_js_shell` 是「200 但是 JS 空壳」的通道自报，而**挑战壳**是另一层：`empty_js_shell=false` 却同样是壳。
  → 抓取层判据链应长成：`ok`（有没有拿到东西）→ `empty_js_shell`（是不是空壳）→ **`challenge_shell`（是不是反爬中转壳）**。三轮判据，缺第三轮必把挑战页当正文。
- **边界相反的一条**：12-30/12-31 的 eutils / wiki 结论「`sha256` 可作同 URL 漂移锚」**对挑战壳不成立**（本页 bytes 恒定 4321，sha 每次不同）。
  → 判据：**先判是不是挑战壳，再谈 sha 能不能当锚**。
- 复用既有工具链：`cooldown_gate`（发前门禁）→ 发 1 枪 → `fingerprint`（内容层判别）。

## 6. 落盘清单

| 路径 | 说明 |
|---|---|
| `self_projects/challenge_shell_fingerpr/project_report.md` | 本报告 |
| `self_projects/challenge_shell_fingerpr/evidence_2026-12-31_hanspub_challenge_receipt.json` | 活体样本 #1 回执摘要（bytes/sha/前缀） |
| `self_projects/challenge_shell_fingerpr/evidence_2026-12-31_hanspub_challenge_receipt_2.json` | 活体样本 #2 + 与 #1 的对照（bytes 同 / sha 异 / arg1 变） |
| `tools/challenge_shell_fingerprint_2026-12-31.py` | 判别器 v2（11494B，sha `082d1de57403…`） |
| `problems/*_2026-12-31.*` | 6 份自检样本 + arxiv 对照前缀 + 两份 hanspub 前缀 |
