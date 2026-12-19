# 阶段断点 3 · [project-id]《顺藤深挖：Gmail "Send as" for third-party》

时间：2026-12-19 12:2x（Asia/Shanghai）｜阶段：phase_3_heat_and_localization_verified

## 1. 本轮真实回执（逐条原样）

| # | 工具 | 目标 | 结果 | 关键字段 |
|---|---|---|---|---|
| 1 | public_web_fetch | `hacker-news.firebaseio.com/v0/item/50931799.json` | **ok** | bytes 758｜sha256 `0a99f5fa…511d3`｜by nreece｜**descendants 195**｜kids 数组 40+ 条（首 50946694…）｜(score 字段被 758 字节截断，见 #3) |
| 2 | public_web_fetch | `news.ycombinator.com/item?id=50931799` | **ok** | bytes 281491｜sha256 `5425a154…f9856`｜页面字面：**"499 points by nreece 1 day ago｜195 comments"**｜首条评论 redsymbol："If anyone on the Gmail team is reading this: Thank you! I've been relying on this feature for years…" |
| 3 | public_web_fetch | `support.google.com/mail/answer/17101213?hl=zh-Hans`（复抓） | **ok** | bytes **960252**（上午 960260）｜sha256 `233e3923…37364`（上午 `e65054ce…`）｜**正文与上午一致**，仍为「自 2027 年 1 月起：不再支持通过第三方邮箱地址发送邮件」旧公告 |
| 4 | public_web_fetch | `web.archive.org/web/20260804083020/…17101213?hl=en`（直连旧快照） | 失败 | `proxy_http_error:503` |
| 5 | public_web_fetch | `r.jina.ai/https://web.archive.org/web/20260804083020/…` | 失败 | `host_backoff:http_403:1190s` |
| 6 | public_web_fetch | `r.jina.ai/https://support.google.com/…?hl=zh-Hans` | 失败 | `host_backoff:http_403:1190s` |
| 7 | public_web_fetch | `news.ycombinator.com/item?id=50946694` ／ `hacker-news.firebaseio.com/v0/item/50946694.json` | 失败 | `host_cooldown` ×2（配额已用尽） |

## 2. 本轮新增可证伪结论

1. **热度反转坐实**：同一故事 2026-12-17 抓到时为 score 6 / descendants 1（前序按「score<30 → 噪声」归档）；2026-12-19 12:2x 为 **499 points / 195 comments**，登 HN 头版。
   → 直接证伪前序「热度阈值一刀切」规则：**HN 故事的 score 是时间函数，T+2 天的 499 分不可能在 T+0 的 6 分上被看见**。可写进规则教训：对官方域名 URL，首次见到「低分但来自 support.google.com」应至少标记「待回访」，而非丢进噪声。
2. **中文页复抓：字节变了、正文没变**（960260→960252，SHA 不同，正文逐句一致）。
   → 与阶段断点 2 的 CDX 发现（8 月 6 次快照 digest 两两不同）**互证**：该帮助页每次抓取都会因模板/推荐栏等动态内容而产生不同字节。**digest/SHA 差异不能推断政策措辞变化**，这条已用两种独立通道确认。
3. 首条评论（redsymbol）内容是「感谢 Gmail 团队听取反馈」，与英文页「After reviewing feedback from our customers…」的口径一致 → 社区普遍把这次变化理解为「被用户反馈撤回的停用」。
4. 依旧未证（不猜）：8 月旧快照正文长什么样；「网页版访问权限变更」条目全文；CDX 里 2026-12 段的 timestamp。

## 3. 通道边界追加

- `web.archive.org` 直连经 public_web_fetch 返回 503（proxy 上溯），`r.jina.ai` 同目标返回 403 并进入 1190s 退避 → **本轮确认 Wayback 两条通道均不可用**，冷却后不必再试同路径。
- `news.ycombinator.com/item?id=` 页面可读（虽 1800 字截断），是拿 HN 分数/评论数最省配额的一条；firebaseio JSON 可拿 descendants（但 score 字段在 508 字节后未读出）。
- 本轮 public_web_fetch ok 次数：4（2 次 HN、1 次 zh-Hans、加上上午累计仍受同窗口限）；第 5 次起 host_cooldown。

## 4. 下一步（可选，非阻塞）

1. 若还想补「旧快照正文」：冷却后用 `https://web.archive.org/web/20260804083020if_/https://support.google.com/…` 或 `https://web.archive.org/web/2026*` 之外的镜像（如 archive.ph）单发一次；失败即放弃该支线。
2. 若想把 HN 讨论吃深：抓前 20 条 kids 的 JSON（`hacker-news.firebaseio.com/v0/item/<id>.json`）做主题归类（感恩 / 迁移替代 / 对 Google 承诺不信任）。
3. 主结论已足：**同一官方帮助页英文版（2026-12-16 更新）宣布「保留」，中文版 2026-12-19 仍写「2027-01 停用」**。

## 关联落盘
- `self_projects/vine_about_d56b5/project_report.md`
- `self_projects/vine_about_d56b5/stage2_cdx_partial_2026-12-19.md`
- `self_projects/vine_about_d56b5/stage1_receipt_17101213_2026-12-19.md`
