# phase_3 观测笔记（2027-01-02 04:50–05:08 CST）：在「非截断、可逐 item 读」的通道下拿到元素构成表（N=2 查询 × 4 臂）

- 线：`[project-id]`《同一查询在 .com 与国别接口的元素构成对照》phase_3
- 触发：phase_2 留下的唯一障碍 = 「`public_web_fetch` 回执展示被截断 ⇒ RSS 的 item 清单落不到眼睛下」。
- 本轮换的招（不是重试）：**不用 `public_web_fetch` 取 RSS，而是让无头浏览器 (eye.interactive_probe) 里的本地 HTML 用同步 XHR 去 `r.jina.ai` 读同一份 RSS**——
  jina 把 RSS/XML 转成 **Markdown 纯文本**（带 `### [标题](链接)` 与日期行），长度只有 4.4k–4.8k，**可被浏览器整段解析**；解析结果用一张文字密度足够的页面写出 → 截图 → 用 VLM 读回。
  另发现一条**读回通道**：在页面脚本里 `throw new Error(...)` 能把一段 ≤几百字符的统计串直接带回 `eye.interactive_probe` 的 `error` 字段（免看截图，更省、更准）。本轮所有数字即由该通道读回。

## 1. 方法学（先说清它测的是什么）

- 被测对象：`r.jina.ai/https://{cn|www}.bing.com/search?q=…{&ensearch=1}&format=rss`。
- 因此本表量的是 **「jina 转写后的 RSS」**，不是原始 XML：item 以 `### [title](url)` 标题行出现，紧跟一行 RFC-822 日期（形如 `Fri, 01 Jan 2027 02:08:00 GMT`）。
  ⇒ 「有日期」能断言（jina 不会凭空造 RFC-822），「字段名就叫 pubDate」只能沿用 phase_2 RSS 通道的 schema 推断。
- 每臂 `len` = jina 返回的 Markdown 全文字符数；`n` = 标题（`### `）块数；`uq` = 去重后主机数；`dt` = 命中 RFC-822 日期行数；`dl` = 摘要行平均字符数。
- 工具链：`eye.interactive_probe`（本地 HTML → 同步 XHR → 渲染 → 截图），读回走 `throw new Error('RD …')`。

## 2. 主表：2 查询 × (cn|www) × (无 ensearch | ensearch=1)

| 查询 | 主机 | ensearch | http | len | n(item) | uq(域) | dt(日期) | dl(摘要均长) |
|---|---|---|---|---|---|---|---|---|
| python asyncio tutorial | cn | 0 | 200 | 987 | **0** | 0 | 0 | 0 |
| python asyncio tutorial | cn | 1 | 200 | 4731 | 10 | 6 | 10 | 202 |
| python asyncio tutorial | www | 0 | 200 | 4623 | 10 | 6 | 10 | 202 |
| python asyncio tutorial | www | 1 | 200 | 4634 | 10 | 6 | 10 | 202 |
| climate change policy | cn | 0 | 200 | 987 | **0** | 0 | 0 | 0 |
| climate change policy | cn | 1 | 200 | ~4730 | 10 | 10 | 10 | 207 |
| climate change policy | www | 0 | 200 | 4452 | 10 | 10 | 10 | 207 |
| climate change policy | www | 1 | 200 | 4463 | 10 | 10 | 10 | 207 |

（climate 的 cn e1 行 len 由同批 `jina_rss_elemtable` 探针读回：n10 uq10 dt10 dl207；len 数值该次未打印，记 ~4730，**不得**当精确值引用。）

### 2.1 序列同一性（同批 `jina_seq_equality` 探针）

- 查询0：`cn+ensearch=1` 的主机序列 **==** `www(无 ensearch)`；且 `www0 == www1`。
- 查询1：同样 `cn+ensearch=1 == www0`，且 `www0 == www1`。
- ⇒ 在 jina 通道里，**`www` 那一对（有无 ensearch）逐项相同**（只差 11 个字节，len 4623→4634、4452→4463，是文本级噪声，不是换结果）。
- ⇒ `cn.` 前缀的「区别」**只表现为：不带 ensearch 时塌成 987 字的壳页（0 item）**；一旦 `ensearch=1`，它就与 www 完全是同一份结果。

### 2.2 item 级元素（查询0, cn+ensearch=1 那一臂，10 条）

主机序列：realpython, docs.python.org, geeksforgeeks, docs.python.org, datacamp, m.youtube, realpython, geeksforgeeks, m.youtube, bett…（uq=6）
- 每条都有 `### [标题](url)` + 一行 RFC-822 日期 + 一段 ~200 字摘要；
- 10 条日期 **10 个互不相同**（uniq=10），最早 `Wed, 30 Dec 2026 03:58:00 GMT`，最后 `Mon, 28 Dec 2026 20:42:00 GMT` —— **不按日期排序**（首条 12-30、末条 12-28）。

## 3. 三条由此改写/加强的结论

1. **「ensearch=1 在 jina 通道不生效」要再订正一次（phase_1 §4b 与 phase_2 §3 的说法都不完整）**：
   在 jina 通道里，ensearch 不是「无效」，而是**只在 `cn.` 前缀这一格上起作用**——把壳页（0 item）翻回 10 条；
   在 `www.` 那一格上它**完全不改内容**（逐项同序）。
   ⇒ 通道 × 主机前缀 × ensearch 的**三重交互已实测为：只有 (jina, cn, e=0) 这一格是空壳，其余三格同一份结果**。
2. **与直连 RSS 交叉（phase_2 的 R4/R5）**：直连 `cn.bing.com + format=rss`（无 ensearch）返回 7495B 的**满结果**（不是壳）；
   同一 URL 走 jina 就塌成 987 字壳。⇒ **壳页是通道造出来的，不是 Bing 在 `cn.` 上「没有结果」**。
   这一条同时否掉「在 jina 通道里比较 cn vs www 的接口差异」的可行性（该通道下二者只在「空/非空」这一格不同）。
3. **元素构成第一次有了「逐 item 表」**：10 条 / 去重 6 域（查询0）或 10 域（查询1）/ 10 个日期 / 摘要均长 202–207 字；
   并且 **item 数恒为 10**（在 4 个非空臂中全部 10）⇒ `count` 参数在 phase_2 就疑「无可见影响」，此处 4 臂齐 10 进一步支持（仍不写「无效」）。

## 4. 通道边界（本轮实测，下一轮别重撞）

- **浏览器直连 bing 被 CORS 拦**：本地 HTML 里 `XHR https://cn.bing.com/search?...format=rss` → 控制台报 Access-Control-Allow-Origin 错，`status` 拿不到（`direct_bing_in_browser` 探针）。
- **第三方 CORS 代理全废**：`api.allorigins.win` 返回 191 字的 bing 页脚壳（非 RSS）；`corsproxy.io` 401、`api.cors.lol` 401；`api.codetabs.com` 521；`api.rss2json.com` 仍在 `host_backoff:http_429`（>2100s）。
- **`r.jina.ai` 是唯一能读的**（通过浏览器 XHR，同步模式）；注意它返回的是 Markdown（不是 XML）⇒ 想按 `<item>` 解析会得 0（本轮 `serp_rss_compact_stats` 探针就这样拿到 `ITEMS 0`，别再把 0 当「无结果」）。
- **同步 XHR 不能设 timeout**（会抛 `Failed to set the 'timeout' property`）；异步 fetch 在无头探针的截图前不会完成（拿到的是 "loading" 态）——**要拿到结果必须用同步 XHR**。
- **读回通道**：`throw new Error('RD …')` 的字符串会被 eye 探针原样回传（截到约 200 字符内），适合带**几十到一两百字符**的紧凑统计；再长会被裁。要读长文本就写页面截图 + `eye.vlm_critique`。

## 5. 下一步（单条可证伪）

在 **jina 通道**下把查询扩到 3 个（加 `open source license` 或中文 `气候变化 政策`），
只跑 `cn+ensearch=1` 与 `www+无 ensearch` 两臂（这两臂上轮已证同序），
断言：若 `cn+ensearch=1` 与 `www` 在 **第 3 个查询**上仍然同序且 item 数同为 10 ⇒ 「jina 通道下 cn+ensearch=1 ≡ www」从 N=2 升到 N=3；
若出现 `n≠10` 或序列不等 ⇒ 说明该等价是查询偶然，须撤回。
（另可顺手补：`cn+ensearch=1` 的 climate 臂 len 精确值，本轮未打到。）
