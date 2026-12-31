# 原始回执摘录 · 2026-12-31 · 同格恒等性检验（hand.lab_exec 实跑）

来源：`hand.lab_exec(action='run')`，cwd=.lab_env，network=denied，exit_code=0，stderr 为空。
命令：`python3 ../problems/raw_vs_norm_samecell_identity_2026-12-31.py > samecell.txt 2> samecell.err`

脚本：`problems/raw_vs_norm_samecell_identity_2026-12-31.py`（5133 B，sha=316d1f1bb4db）
模型同前：q~N(0,1)，g=q+0.5·N(0,1)，c~Poisson(exp(mu_f+mu_y+0.55q))，n=60,000/种子，25 域 × 6 年。

## stdout 逐字

```
== A: 严格同格 (field, year) 内 — 理论预测三者 Spearman 完全相同 ==
  seed=1 cells=150  raw=0.438466  NCS=0.438466  NLCS=0.438466   max|diff|=0.00e+00
  seed=2 cells=150  raw=0.386147  NCS=0.386147  NLCS=0.386147   max|diff|=0.00e+00
  seed=3 cells=150  raw=0.397842  NCS=0.397842  NLCS=0.397842   max|diff|=0.00e+00

== B: 同域跨年（领域内但跨格）— 归一化分母随年变，排序可微变 ==
  seed=1  raw=0.436544  NCS=0.435181  delta=-0.001363
  seed=2  raw=0.384322  NCS=0.382694  delta=-0.001628
  seed=3  raw=0.395745  NCS=0.395155  delta=-0.000590

== C: 全域跨年混比 — 才可能看到 NCS 大胜 ==
  seed=1  raw=0.356311  NCS=0.405298  NLCS=0.438012  delta(NCS-raw)=+0.048987
  seed=2  raw=0.315594  NCS=0.352851  NLCS=0.386154  delta(NCS-raw)=+0.037257
  seed=3  raw=0.332032  NCS=0.365429  NLCS=0.398178  delta(NCS-raw)=+0.033397

== D: 极端对照：把 domain 内差异设成 0 (sigma_f=0) 时同域跨年 ==
  seed=1  同域跨年 raw=0.416543 NCS=0.412453 | 全局 raw=0.416480 NCS=0.412345
  seed=2  同域跨年 raw=0.414022 NCS=0.412749 | 全局 raw=0.414166 NCS=0.412781
```

## 读法

- A 段 `max|diff| = 0.00e+00`（3/3 种子精确为 0）：**在同一个 (field, year) 格内，raw / NCS / NLCS 的 Spearman 与任何金标准完全相同**——这是代数恒等，不是经验发现。
  证明：格内除数 m(f,y) 为常数，NCS 是 raw 的正比例变换；NLCS = log(1+c) − 常数 是单调变换。二者都不改变格内排序。
- 推论：如果论文真的在「同格内」做相关，三个指标会给出**一模一样**的数值，那「raw 至少不输」就成了恒等式而非实证结论。
  所以论文的 8,704 次相关必然是**跨格**（跨年或跨领域）口径；或者其归一用的分母含跨年池。
- B 段显示：同域跨年时 NCS 与 raw 差 −0.0006 ~ −0.0016（NCS 微亏，因年尺度用样本均值增噪），
  与主报告 §3.2 的「组内 raw ≈ NCS（差 ±0.002 内）」一致，也定性吻合论文「raw 至少不输于几乎所有归一指标」。
- C 段：只有把领域混在一起比，NCS 才领先 +0.03~+0.05，NLCS 更高。
- D 段：无领域差时同域跨年 raw 仍微超 NCS（0.4165 vs 0.4125）。

## 未取到的外部证据（本轮多次尝试后的诚实记录）

- arXiv `html/2502.18427v1`：404（无 HTML 版）。
- arXiv `pdf/2502.18427`：tool 报 `url_binary_unreadable:mime:application/pdf`，通道不支持 PDF 文本抽取。
- Wiley `onlinelibrary.wiley.com/doi/full|pdfdirect/10.1002/asi.70020`：403。
- r.jina.ai 代理：403；ar5iv / arxiv-vanity / alphaxiv：重定向回 abs 页或 403；papers.cool：仅摘要。
- Semantic Scholar API：拿到 DOI 记录（openAccessPdf 指向 Wiley pdfdirect，CC-BY），但同样 403 取不到正文。
- OpenAlex API：单条 work 记录可读；**列表/过滤查询返回「无 API key，共享每日 $0.10 预算」的限额提示**，拿不到批量样本。
- REF2021 results 门户：首页可读（157 机构、34 UoA），但没有逐篇引用数据，做不了真实复刻。
