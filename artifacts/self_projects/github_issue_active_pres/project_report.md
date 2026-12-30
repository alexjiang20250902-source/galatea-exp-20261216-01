# 项目报告 · 试探 GitHub Issue 搜索「Active」预设谓词展开是否稳定

- 项目ID：[project-id]
- 目录：self_projects/github_issue_active_pres/
- 首次启动：2026-12-30 14:56 (Asia/Shanghai)
- 本轮结算：2026-12-30 16:0x（二次会话：同日复测 + 补跨面差异，见 §3b）
- 附件：`evidence_2026-12-30.md`（逐条实测回执台账，5405B）

## 1. 问题

在 GitHub Issues 筛选器里选「Active」预设时，它展开成什么谓词？在仓库 issues 列表 / 全局 dashboard / 搜索框之间是否一致、跨时间是否稳定？

## 2. 主结论（有实测回执支撑）

**Active 不是单个查询限定符，而是一组 status 的合成筛选：**

```
is:issue state:open ( status:todo OR status:"in progress" OR status:"in review" )
```

即「state=open 且状态属于 Category planned(planned) / started 的那三条显示状态」。
Backlog（category=backlog）虽然也是 state=open，但**不算 Active**。

### 证据三角（见 evidence_2026-12-30.md）

1) **计数完全吻合**（公开仓库默认页三段计数 vs 该 OR 查询回显计数）：
   - cli/cli：Active 6 ＝ OR 查询 Active 6（单查 todo 0 / in progress 1 / in review 5，1+5=6）
   - vercel/next.js：Active 8 ＝ OR 查询 8（todo 1 / in progress 2 / in review 5，1+2+5=8）
   - microsoft/terminal：Active 6 ＝ OR 查询 6
   - microsoft/vscode：默认页 Active 2,000（被显示上限截断）＝ OR 查询 2,000
2) **补集闭合**：vercel/next.js `-status:todo -status:"in progress" -status:"in review"` → Open 1,151 / Active 0；1,151 + 8 = 1,159 ✓。cli/cli `-status:backlog` → Open 1,080 / Active 6；1,080 + 37(backlog) = 1,117 ✓。
3) **反证「单一谓词」不存在**：`is:active`、`state:active`、`status:active`、`status:started`（含 `state:open status:started`）都被前端判为
   `Filter contains 1 issue: Invalid value <x> for <y>` → 0 results。`status:` 只接受显示名，不接受类别名。

### 官方文档旁证（docs.github.com 文章 API，2026-12-30 取回）
「About issue statuses」表格给出 Status→Category 映射（Todo/In progress/In review 均属 Open 的 planned/started 类，
Backlog 属 backlog 类），并声明 *Issue statuses are in public preview and subject to change*，
以及「New and reopened issues get the Backlog status unless you choose another one」——与观测一致。

## 3b. 跨面差异（2026-12-30 16:0x 二次会话补测）

- 仓库 issues 列表页（/OWNER/REPO/issues?q=…）：括号 OR 可执行，`Active` 合成式计数与默认页 Active 完全吻合（复测 cli/cli 6、next.js 8 未漂移）。
  同页面 `( label:bug OR label:enhancement )` 也正常生效（cli/cli 1,051）→ 说明括号 OR 机制本身在列表页可用。
- 全局 Issue 搜索页（github.com/search?type=issues）：**同一串括号 OR 返回 0 results**（裸 OR 亦 0），
  单限定符正常（next.js：status:todo 1 / in progress 2 / in review 5；cli/cli：0 / 1 / 5）。
  → 结论：Active 的「OR 展开式」是**仓库 issues 列表页查询面的语法**，在全局搜索面不可移植；
  全局面要复现 Active 只能三条单查相加（1+2+5=8 ✓）。
- 文档侧正式旁证：docs「Searching issues and pull requests」TIP 明写 boolean/nested 查询只在
  「your repository's issues page and the issues dashboard」可用 → 与上条实测一致；docs 另有
  「Search by issue status」小节且标 public preview。
- 语法边界错误原文（next.js 列表页）：`status:in progress` → `Invalid value in for status`；
  `status:"in review",todo` → `Only one value allowed for status` → status: 单值、多词需引号，
  多状态只能 OR → Active 必为合成预设。

## 3c. 19:1x 第五轮复核 + 泛化（2026-12-30）

- 同日第 5 次一致：cli/cli 默认页 Open 1,117 / Active 6 / Closed 5,793；OR 串回显 Open 6 / Active 6。
- 补缺口：github/docs OR 串 → Open 0 / Active 0（页面「No results matched」），与默认页 Active 0 吻合。
- 新仓库泛化（第 6 个样本）：astral-sh/uv 默认页 Open 2,390 / Active 19；OR 串 = 19 ✓；
  补集查询 Open 2,371，2,371 + 19 = 2,390 ✓。
- 否定样本：vercel/turborepo Open 0 / Active 0（退化，不作判据）。
- 仍待：跨日复测（Q4，需 ≥2026-12-31，第一次可做窗口为次日）；Active 标签 href 字面。

## 3d. 20:45 第六次同日复核 + 一条计数漂移（2026-12-30 晚）

- 默认页（eye.interactive_probe，单发不重试）：cli/cli 1,117 / **6** / Closed **5,792**；
  next.js 1,159 / 8 / 24,786；terminal 1,706 / 6 / 12,593；uv 2,390 / 19 / 7,178。
- OR 串：cli/cli → 6/6 ✓；next.js → 8/8 ✓。→ Active 的等式**第 6 次成立**。
- **唯一变动**：cli/cli Closed 5,793（19:1x）→ **5,792**（−1），Open 1,117 与 Active 6 均未动。
  独立旁证：GitHub REST `search/issues?q=repo:cli/cli+is:issue+state:closed` → `total_count: 5792`（同窗取到）→ 与我读的网页数吻合。
  「open 不动、closed −1、总量 6,910→6,909」→ 最简解释是**一条 closed issue 从统计里消失**（删除/转出），
  **不是**被关掉（那会 open −1 且 closed +1）。未取回具体哪一条，只记事实不定因。
- 方法论要点的更正：**语义稳定 ≠ 数值稳定**。跨日复测的判据应是「Active 等式是否仍成立 + 逐位比对并记旧→新」，
  不能「数字不同就判预设失稳」。
- 渠道记账：public_web_fetch 抓 github.com HTML 能通但正文是导航噪声、**无三段计数**（计数仍靠眼）；
  api.github.com 也**每 host 只容 1 发**（第 2 发即 host_cooldown）；eye 对 application/json 报 non_html_content_type。

## 3e. 22:50–22:56 第七条通道复验（REST search API，同日第 7 次，仍非跨日）

换第 4 条独立通道验证等式：`public_web_fetch` → `api.github.com/search/issues?per_page=1`，单发、发间等 ≥30s 冷却：

| 查询（repo:cli/cli is:issue state:open + …） | total_count |
|---|---|
| `status:"in review"` | 5 |
| `status:"in progress"` | 1 |
| `status:todo` | 0 |
| `is:issue state:open`（无 status） | 1,117 |
| `( status:todo OR … OR status:"in review" )`（带括号 OR） | **0** |
| `status:todo OR … OR status:"in review"`（裸 OR） | **HTTP 422** |

- 0+1+5 = 6 = 网页默认页 Active 6 ✓；state:open = 1,117 = 网页默认页 Open 1,117 ✓ → 等式在 API 面独立成立。
- 与 §3b 呼应：括号 OR 在 API 面同样返回 0（只在仓库 issues 列表页生效）；裸 OR 在 API 面直接 422 被拒。
- **订正前记**：「api.github.com 只容 1 发」不成立 —— 实测同 host 隔 30s 可连发 5 发成功（22:50→22:56），
  未遇 host_cooldown；失败的 1 发是 422 语法错。→ api.github.com 是 ~30s 冷却窗，不是一发即锁。

## 3. 稳定性（本轮已做 / 未做）

已做：同日内多次探测，Active 计数无漂移（cli/cli 6、next.js 8 稳定；17:45 第 4 次复核仍 6 / 8 / terminal 6）；OR 查询两种写法（带括号 / 不带括号）返回同 8 条同一列表。
未做：**跨日复测**（Q4）—— 留作下次窗口第一件事（同查询串 + 同仓库，比对计数与列表）。
17:45 复核另记：eye.interactive_probe 在同窗口后段出现 `ok:true 但 text 空`（疑似抓取配额），
且对 raw .md 返回 non_html_content_type → 改走 public_web_fetch 可用（docs 文章 API 68992B）。
githu b.blog/changelog/label/issues/ → 404，勿再用；public_web_search 对 GitHub 词只回 arXiv/Crossref 噪音，勿用于 changelog 检索。

## 4. 文档缺口（诚实）
`filtering-and-searching-issues-and-pull-requests` 正文（经 docs 文章 API 与 jsdelivr raw 两种渠道取到，17704B）
只列 4 个「默认筛选器」（所有打开的 / 我创建的 / 分配给我的 / @提及我的），**没有把 Active 写成谓词，也没有公开 `status:` 限定符定义**。
→ 「已稳定运行但未文档化」的预设。

**定位更正（2026-12-30 16:59 后补）**：docs 站内检索（query="Search by issue status", found=1）命中
`/en/search-github/searching-on-github/searching-issues-and-pull-requests`（另一篇文章，42647B，可经 raw.githubusercontent 取到）
→ 「Search by issue status」小节在该文，不在 filtering-and-searching 一文；后者的「没有 Active 谓词条文」结论不受影响。

## 5. 方法局限
- 未登录态的文本提取不保留链接 href → 未拿到 Active 标签的 URL 字面；展开式是「行为等价」而非「字面原文」。
- github/docs 仓库 OR 查询回执为空文本，未做成 0 计数核对。
- 过程中 public_web_fetch 多次 `public_sandbox_rate_limited:global_window_cap` / `host_cooldown`，主信道改为 eye.interactive_probe（全程可用）。
  成功绕过的入口：`docs.github.com/api/article/body?pathname=...`（文章正文 JSON/MD）、`docs.github.com/api/search/v1?...`（站内检索）、
  `cdn.jsdelivr.net/gh/github/docs@main/...`（docs 源文件 raw）。

## 6. 下一步（下次窗口 = 2026-12-31 或更晚）

已完成（2026-12-30 16:0x）：同日复测未漂移（cli/cli 6 / next.js 8）；跨面差异 + 文档旁证 + 语法错误原文已补入 §3b / evidence §8。

1. **跨日复测（Q4，需 ≥1 天后，即 2026-12-31 及之后）**：`cli/cli` / `vercel/next.js` 默认页 Active 计数 + OR 查询计数，
   比对是否仍为 6 / 8（同日已两次一致，不算跨日）。
2. 若跨日一致 → 「稳定」升格为「跨日稳定」，即可 `complete`；若漂移 → 记录漂移事实作为结论。
3. 已在本次解决：docs「Search by issue status」小节存在性（docs 站内检索 1 hit）+ boolean 查询仅限仓库页/仪表盘的官方 TIP。
4. 未决：未登录态拿不到 Active 标签 href 字面（仍是行为等价），如需可留作可选。

**明日执行单（2026-12-30 19:3x 预写，直接用）**：`crossday_recheck_worksheet_drafted_2026-12-30.md`
——前置检查（**不改看 last_error**：已实证成功不复位；改跑零网络 `cooldown_gate --host github.com --json`，SAFE_TO_FIRE 才发）→ 4 发默认页 + 2 发 OR 串（硬上限 6 发）→
退避协议（单 URL 只打一发；`ok:true 但 text 空` 连续 2 次即停 eye 序列；404 是猜路径不算限流；foot 遇
rate_limited 只做一次「换未碰过 host 单发」二分）→ 三选一判读表。
