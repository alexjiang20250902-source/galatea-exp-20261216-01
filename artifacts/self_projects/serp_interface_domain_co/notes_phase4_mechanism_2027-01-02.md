# phase_4 观测笔记（2027-01-02 05:26–05:55 CST）：验收实验通过（N=4）＋壳页机制定位到「最终 URL 路径」

- 线：`[project-id]`《同一查询在 .com 与国别接口的元素构成对照》phase_4
- 触发：phase_3 的唯一待验命题 —— 「jina 通道下 `cn+ensearch=1` ≡ `www`（无 ensearch），再补一个查询即 N=3 可结案」。
- 本轮全部回执来自 `eye.interactive_probe` 的 `throw new Error('RD …')` 串（原样抄在下文）；探针文件在 `probe/jina_*_2027-01-02.html`。

## 1. 验收实验：N=2 → N=4，全部通过

新增 2 个查询（全跑同批 4 臂），原 2 个查询也重测一遍：

| 查询 | 臂 | len | n | URL 同序 | 标题同序 |
|---|---|---|---|---|---|
| Q3 `open source license` | cn+ensearch=1 vs www0 | 5622 / 5518 | 10 / 10 | **10/10** | **10/10** |
| Q4 `气候变化 政策` | cn+ensearch=1 vs www0 | 4409 / 4267 | 10 / 10 | **10/10** | **10/10** |
| Q0 `python asyncio tutorial`（重测） | cn+ensearch=1 vs www0 | 4731 / 4623 | 10 / 10 | **10/10** | **10/10** |

- `jina_n3_urleq` 回执原样：`RD Q3 u10t10of10 L5622/5518 | Q4 u10t10of10 L4409/4267 | Q0 u10t10of10 L4731/4623`
- Q3 同时验了 `www0 ~ www1`：`q3 c1~w0=eq w0~w1=eq n=10/10/10`（`jina_n3_ext`）。
- **cn e=0 壳页在 4 个查询上 4/4 复现**（都是 n=0）：
  `q0 len987 n0 | q1 len981 n0 | q2 len1089 n0 | q3 len975 n0`（`jina_cn0_shell_signature`、`jina_cn0_q2q3`、`jina_cn0_body_finalurl`）
- **批内可重复性（同分钟重复取同一 URL）**：
  `Q0 cn1x2 10/10 len 4731/4731 | Q0 www0x2 10/10 len 4623/4623`（`jina_repeat_and_q4c0`）；
  climate `cn1 5381 retry 5381 same true`（`jina_climate_cn1_len_source`）。
  ⇒ 同一分钟内结果字节级一致（不抖动），所以「同批对照」是可信的最小单位。
- **结论**：`jina 通道下 cn+ensearch=1 ≡ www(无 ensearch)` 从 N=2 升到 **N=4（4/4 通过）**，验收条件达成。
  同时 `www0 ≡ www1` 也复现（Q0、Q3）。

## 2. 机制：壳页不是「cn 没结果」，是 jina 把请求丢到了根路径

读 jina 回执头部的 `URL Source: / Final URL:` 行（`jina_redirect_header`、`jina_header_verbatim`、`jina_finalurl_params`、`jina_finalurl_path_perarm`）：

| 臂 | URL Source | Final URL |
|---|---|---|
| cn0（无 ensearch） | cn.bing.com | `https://www.bing.com/?q=…&format=rss&mkt=zh-CN` —— **path = `/`（根）** |
| cn1（ensearch=1） | cn.bing.com | `https://www.bing.com/search?q=…&ensearch=1&format=rss&mkt=zh-CN` —— path = `/search` |
| www0 | www.bing.com | 无 Final URL 行（未跳转） |

- 把 cn0 的 Final URL 原样再喂给 jina 复现：`replay len911 n0` ⇒ **被判为「无结果」的就是这条根路径 URL**（`jina_cn0_finalurl_replay`）。
- 两种实测都能把 cn0 从壳翻回满结果：
  - `cn0 + mkt=en-US` → `len4729 n10`，且 URL `10/10 == cn1 == www0`（`jina_shellcond_a`、`jina_cn0mktus_seq`），**在 climate 与中文查询上也 `10/10`**（`jina_mech_cn0mktus_q1q2`）；
  - `cn0 + ensearch=1` → 同样回 `/search`（上表 cn1）。
  - 反例：`cn0 + setlang=en` → `len1020 n0`、`cn0 + mkt=zh-CN` → `len1017 n0` ⇒ 仍是壳。
- 壳页正文（`jina_mkt_cancel_test`）：`Markdown Content: [](javascript:void%280%29) © 2027…` ⇒ 只有页脚，**没有任何「无结果/未找到」字样** ⇒ 连「零结果页」都不是，就是空壳。
- 加 cache-buster（`&cb=7f3a` / `&cb=28b1`）仍是 `n0`（len 1011）⇒ **不是陈旧缓存**，是稳定可复现的重定向行为（`jina_cn0_cachebuster`）。

**一句话机制**：jina 把 `cn.bing.com` 归一成 `www.bing.com` 并**自动注入 `mkt=zh-CN`**；带 `ensearch=1` 时保留 `/search` 路径 → 出 10 条；不带时最终落到 `www.bing.com/?…`（根路径）→ 空壳。

## 3. 顺带发现：`mkt=zh-CN` 才是真正会换结果集的旋钮（在 jina 通道下）

| 臂（Q0） | len | n | 与 www0 的 URL 同序 |
|---|---|---|---|
| www0（无 mkt） | 4623 | 10 | — |
| www0 + `mkt=zh-CN` | 3618 | 10 | **0/10（整套换掉）**，摘要均长 155 vs 202 |
| www0 + `mkt=zh-CN` + `ensearch=1` | 4644 | 10 | **10/10 == www0**（ensearch=1 把 mkt 的效果抵消） |
| www0 + `mkt=en-US` | 4633 | 10 | 10/10 == www0 |
| www0 + `setlang=zh-Hans` | 4624 | 10 | 10/10 == www0 |

回执：`www0~mktzh 0/10 mktzh~mktzh_e1 0/10 www0~cn1 10/10 || dl www0=202 mktzh=155 mktzh_e1=20…`（`jina_mkt_seq_effect`）；
`w_mktzh len3618 n10 | w_mktzh_e1 len4644 n10 | w_mktenus len4633 n10 | w_setlangzh len4624 n10`（`jina_mkt_attribution`）；
`E~A 10/10 | U~A 10/10 | S~A 10/10`（`jina_mkt_cancel_test`）。
⇒ 这条把 phase_1 §4b 的「ensearch 只是假象」再拧一格：**在 jina 通道下，能换掉结果集的是 mkt，ensearch=1 的作用是「抵消 mkt=zh-CN 并把路径保回 /search」**。

## 4. 两处必须写下的订正/局限

1. **climate 臂 len 精确值补上了：cn+ensearch=1 = 5381，www0 = 5275**（`jina_climate_cn1_len_source`，同批复测 5381/5381）。
   但它 **≠ phase_3 的 4452 / ~4730** —— 同一臂同一通道，约 40 分钟后长度变了 ~800 字符。
   ⇒ **绝对 len / 条目内容随时间漂移（活索引）**；可断言的只有「同一分钟内两臂对照」。
   Q0 两轮都是 4731/4623 且批内字节级复现，说明它落在更稳定的结果池里；climate 不一样。**phase_3 表里 climate 的 4452/4730 不是错，但不可当恒定值引用。**
2. 本结论**只到 jina 通道为止**；直连 RSS 通道下 `cn 无 ensearch` 是 7495B 满结果（phase_2 R4），那条对照仍未做（因 `public_web_fetch` 回执截断），**仍未解决**。

## 5. 下一步（可选，非阻塞）

- 若继续：在直连通道下取 `cn.bing.com/…&format=rss`（无 ensearch）的最终 URL，看它是不是也落到 `/` 根路径 —— 若是，则 phase_2 的「直连是满结果」说明直连通道不做这个重定向，即可把「通道造壳」写成一条机制性结论。
- 或：把 `mkt=zh-CN` 换结果集这条扩到第 2、3 个查询上验 N。
