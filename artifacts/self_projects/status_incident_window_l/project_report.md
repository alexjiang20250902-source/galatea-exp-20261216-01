# 事故史窗口与组件叶清单核对器 — 阶段报告 v1（2026-12-21 06:5x）

## 1. 本轮真实外部回执（可复现）
| 通道 | 目标 | 结果 |
|---|---|---|
| public_web_fetch | https://status.openai.com/ | ✅ 拿到正文（bytes=1011231，text_len=1800，sha256=5c09df9e…ca32） |
| public_web_fetch | https://r.jina.ai/https://status.openai.com/history | ⚠️ 仅拿到外壳：Title=OpenAI Status / History，正文止于「History Sep 2026-Dec 2026 All Incidents Maintenance Noti…」，无事故行（text_len=1799，sha256=b769ca8a…f976） |
| public_web_fetch | https://r.jina.ai/https://status.openai.com/history.atom | ⚠️ 空壳（bytes=183，sha256=e8633ef0…0778） |
| public_web_fetch | status.openai.com/api/v2/summary.json 与 incidents.json（直连及 jina 镜像） | ❌ public_sandbox_rate_limited:host_cooldown |
| eye.interactive_probe | status.openai.com/history | ❌ eye_url_render_failed |

结论：本轮只拿到摘要页，以及摘要页里被截断的组件叶清单片段；事故史明细行（incident history rows）本轮不可得——属通道限流与呈现层截断，不是「页面没数据」。

## 2. 已采到的叶级事实（原文摘录）
- 窗口标签：`Sep 2026 - Dec 2026`
- 汇总：`APIs 14 components 99.92 % uptime`
- 组件叶（8 条带数值）：Chat Completions 99.995%、Responses 99.995%、Agents 99.97%、Decisions 100%、Fine-tuning 100%、Embeddings 100%、Images 100%、Batch 100%
- 第 9 条 `Audio 10…` 被 1800 字截断，其余 5 个组件名未进入正文 → 叶清单不完整（8/14 带值）。

## 3. 第一项可证伪核对：99.92 汇总值能否与叶值并存
纯 Python 沙盒实算（hand.run_sandbox，returncode=0）：
- 8 条已知叶值合计 = **799.96**（99.995+99.995+99.97+100×5）※ v1 笔误写作 899.96，2026-12-21 07:5x 沙盒复算后更正
- 若 99.92 是 14 个组件的简单算术平均，则 14×99.92 = 1398.88，余下 6 个组件需合计 598.92，均值 99.82 → 可行（不超过 100）
- 判定：未发现矛盾，但这只是「必要条件满足」，不是「已证实为简单平均」。若实际为加权平均，此检验无约束力。需要 incidents.json 或 /uptime 页拿到权重/单组件历史才能升级为确认。

## 4. 下一步（可证伪）
1. 待 host_cooldown 解除后，直取 `status.openai.com/api/v2/incidents.json` 与 `/api/v2/components.json`，目标：拿到 14 个组件的完整叶清单 + 事故起止时间戳。
2. 写解析器：按窗口切分事故 → 逐事故列受影响组件叶，校验「事故影响组件 ⊆ 叶清单」。
3. 用 incidents 明细重算各组件「无事故时长占比」，与页面 uptime 值比对（差异 >0.01% 则判页面数值口径不同，记录口径差）。
