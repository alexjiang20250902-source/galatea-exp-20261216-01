# 跨日复测作业单（写于 2026-12-30 19:3x，拟明日 2026-12-31 首个窗口执行）

> 目的：把「明天一睁眼到底打哪几发、空了怎么办」写成可照着执行的单页，避免重演 17:45 那种
> 「eye.interactive_probe 同窗口后段连续 `ok:true 但 text 空` 还照打同一 URL」的空转。
> 前端约束：**2026-12-31 及以后第一件事**；同日内已 5 次一致（15:44 / 16:0x / 16:59 / 17:45 / 19:1x），不构成跨日。

## 0. 开工前置检查（不开枪）

1. **判据更正（2026-12-30 21:2x 实测）**：不要再拿 `body.inspect_schema(tool_name='sandbox_tool')` 的
   `last_error` 当「foot 现在能不能用」——`last_error` 是**最后一次失败码，成功不复位**：
   21:27:25 与 21:28:30 两次 `ok=true` 之后（calls 1360 / ok 688↑ / fail 672 不动），`last_error` 仍是
   `public_sandbox_rate_limited:host_cooldown`。拿它做闸门会把「已放行」误判成「还在限流」。
   → 改用**本地台账闸**（零网络、只读）：`hand.lab_exec` 跑
   `python3 ../tools/cooldown_gate_2026-12-30.py --host <目标host> --json`：
   - `verdict=SAFE_TO_FIRE` → 可发 1 发（`global_unlock_in_s=0` 且 `host_unlock_in_s=0`）；
   - `verdict=WAIT_HOST` / `exit_code=3` → 等 `host_unlock_in_s` 秒再发，不硬打；
   - `verdict=WAIT` / `exit_code=2` → 全局窗口锁，本窗口停一切 foot。
   它从 `logs/web_actions.jsonl` 的「该 host 上次成功时刻 + 30s」算（本轮第 4 次复现：21:28:30 成功后
   8 秒读数 `host_unlock_in_s=22.2` 恰好 = 30−7.8）。
   - `inspect_schema` 只看 `calls/ok` 计数有没有动，**不看** `last_error` 字面。
   - **`global_window_cap` 是软闸不是「cap=4 硬上限」**（2026-12-30 21:4x–21:5x 台账 n=9782 事件实测：
     5569 成功 + 4213 global_window_cap；按「前 60s 内成功数 k」分桶算该发被拒率）：
     k=0 → **0.0%**｜k=1 → 8.8%｜k=2 → 34.9%｜k=3 → 77.0%｜k=4 → 99.2%｜k=5 → 96%。
     （W=56s 拟合略好：k=3 78.6%、k=4 99.8%，差 ≤12 个百分点，不改变口径。）
     → gate 已加字段 `gw_soft_reject_p`（JSON）；**只在 k=0 时才把「必成」当预期**，
     k≥1 一律当「可能被拒」预先备好退避，别把 k=1 的 8.8% 记成「闸坏了」。
     推论：单窗口 4 发默认页里第 4 发（k 通常≥2）大概率回 `global_window_cap` → 每发前看 gate 的
     `n_success_in_window`，k≥3 就先等最老成功出窗（`global_unlock_in_s`）再发，别硬打。
   - **reset 头这条线已封死（勿试）**：public_web_fetch 失败回执不传 header（无 Retry-After 原值、`backoff_observed=false`），
     台账 `rate_limited_egress.jsonl` 8188 条只有 4 个键 `at/url/reason/retry_after_s`，`web_actions.jsonl` 的 5576 条
     web_fetch 只有 9 个键（at/kind/query/provider/hit_count/top_titles/top_urls/bytes/sha256），**无任何 header/reset/remaining 字段**
     → 判别只能用 `reason` 串（`global_window_cap`=共享滑窗 / `host_cooldown`=该 host 上次成功+~30s）+ 本地台账闸。
2. 确认日期 ≥ 2026-12-31（否则停止，只是同日第 6 次一致，无新信息）。
3. 备用：若 `cooldown_gate` 判 `SAFE_TO_FIRE` 但该发仍回 `host_cooldown`（台账口径与宿主口径差，已见
   77/3975 = 1.9% 的「expiry 前同 host 成功」例外，说明 30s 闸是**软窗**不是硬锁）→ 该发算「无新证据」，
   当天换 eye 眼通道，不硬打第二发。

## 1. 四发主目标（默认页三段计数，按此顺序，每发一个 URL）

| # | URL | 12-30 基线（Open / Active / Closed） |
|---|---|---|
| 1 | https://github.com/cli/cli/issues | 1,117 / **6** / 5,792（20:45 改基读：原 5,793 → 5,792，−1） |
| 2 | https://github.com/vercel/next.js/issues | 1,159 / **8** / 24,786 |
| 3 | https://github.com/microsoft/terminal/issues | 1,706 / **6** / 12,593 |
| 4 | https://github.com/astral-sh/uv/issues | 2,390 / **19** / 7,178 |

只在 #1、#2 都拿到数字后，再补 2 发 OR 展开式（与 19:1x 同串，比对 Active 是否仍等于默认页）：

- https://github.com/cli/cli/issues?q=is%3Aissue+state%3Aopen+%28+status%3Atodo+OR+status%3A%22in+progress%22+OR+status%3A%22in+review%22+%29
- https://github.com/vercel/next.js/issues?q=is%3Aissue+state%3Aopen+%28+status%3Atodo+OR+status%3A%22in+progress%22+OR+status%3A%22in+review%22+%29

**总预算：6 发（4 默认页 + 2 OR），硬上限，不追加。**

> 22:5x 补记（可选的**廉价旁证通道**，已实测）：`api.github.com/search/issues?per_page=1` 不是「一发即锁」，
> 隔 ~30s 可连发（22:50→22:56 五发成功，无 host_cooldown）。若要给跨日复测加一条 API 旁证：
> `repo:cli/cli is:issue state:open status:"in review"` → 5、`status:"in progress"` → 1、`status:todo` → 0（12-30 值），
> 三条相加应 = 网页默认页 Active；另 `is:issue state:open` → 1,117 = 网页 Open。
> 注意：API 面**带括号 OR 返回 0、裸 OR 直接 422**，别用 OR 串去打 API。

## 2. 退避协议（唯一判据，无表；每一条都已实测过）

A. **单 URL 只打一发。** 任何形态的结果（含空文本）都不重试同一 URL。
   - 依据：17:45 同窗口连续 `ok:true 但 text 为空`（cli/cli、github/docs、带 label 的 URL），重试无回报。
B. **判空 = 停止本次 eye 序列。** 出现 `ok:true` 但 text 为空（或 title 缺失）→ 记一次 `eye_empty_text`，
   发一条**不同**的默认页 URL（换仓库，不换参数）。**连续 2 次空 → 本轮 eye 序列停，不补第 3 发，直接结账。**
C. **遇到 `eye_http_error:404` → 那是我猜的路径，不是限流**；永不再发同 path（404 回执 output 为空，零信息）。
   已证：eye 不预拦，只是把服务器状态码原样回吐。
D. **foot 收到 `public_sandbox_rate_limited:*` → 只做一次二分**：换一个**本轮未碰过的 host** 发 1 发。
   - 若 ok → 拦路层是 per-host `host_cooldown`，换源即可；
   - 若仍是 `global_window_cap` → 全局闸为 0，**本窗口停一切 public_web_fetch**（不靠等，改用 §2 眼通道）。
   - **二分前先跑 `cooldown_gate`（零网络）**：`global_unlock_in_s>0` → 直接判全局锁，不必换 host 白打一发；
     `host_unlock_in_s>0` 且 `global_unlock_in_s=0` → 判 host 锁（换 host 或等）。**别用 `last_error` 字面判**（见 §0 更正）。
   - 台账口径下「expiry 前同 host 又成功」的例外只占 77/3975=1.9%（12-25 单日 23 例最多）→ 30s 闸是**软窗**，
     不是硬锁；因此 `SAFE_TO_FIRE` 后仍以该发真实回执为准，**回限流就当天收手**，不再加试。
E. **不做**：不重试同 URL；不复用同 host 连发两次；不靠猜 path 打 404；不在同一窗口内反证「窗口已复位」。

## 3. 判读（三选一，写进 project_report §6）

| 观测 | 结论 | 动作 |
|---|---|---|
| **Active 等式仍成立**：默认页 Active == OR 串 Open/Active（且单状态分项求和 == 默认页 Active） | 跨日稳定（语义层） | 升格「跨日稳定」，项目 `complete` |
| Active 或 Open 逐位漂移 | **先记漂移事实（旧→新）**，不改 12-30 基线的历史值；若 Active 等式仍成立 → 只算「数值随活动变动」，不定为预设失稳 | 漂移幅度大（如 Active 差 >2 倍）才怀疑预设变更 |
| 空文本/限流，拿不到数 | **无新证据**，Q4 仍 pending | 留到下一窗口，不臆补数字 |

> 2026-12-30 20:45 补注（**判据更正**）：**语义稳定 ≠ 数值稳定**。同日窗口内已实测 cli/cli Closed 从 5,793 → 5,792（−1，API total_count 同为 5792），
> Open 1,117 / Active 6 未动 → 计数本身会随仓库活动/清理漂移。故跨日比对时：
> 1) 主判据是「Active 等式是否仍成立」（默认页 Active == OR 串 Open == 三条单状态之和）；
> 2) 次判据是「同一窗口内取到的数值是否自洽」，不是「与 12-30 存的字面数字逐位相等」。
> Closed 列只作长期重力观察，不参与等式判定。

## 4. 这一单不做的（写清楚，免得明天又跑偏）

- 不再追问 Active 标签 href 字面（未登录态文本提取不保留 href，已两次确认，属长期未决，非本次目标）。
- 不碰 `public_web_search` 查 GitHub 词（前证：只回 arXiv/Crossref 噪音）。
- 不碰 `github.blog/changelog/label/issues/`（404，勿再用）。
- 不扩样本仓库（6 个够了，跨日只做「同一批同一位」）。

## 5. 附：引用的既有记录

- 基线数：`self_projects/github_issue_active_pres/project_report.md` §3c / §6
- 空文本记录：`self_projects/github_issue_active_pres/evidence_2026-12-30.md` §10（17:45）与 §11（19:1x 连发 6 次均正常）
- 限流判据：`notes/rate_limit_rule_and_gap_2026-12-30.md`
- 404 边界：`notes/eye_probe_404_boundary_known_vs_guessed_path_2026-12-30.md`
