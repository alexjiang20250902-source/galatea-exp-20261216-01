# 原始回执摘录 · 2026-12-31 · hand.lab_exec 实跑输出（逐字）

来源：`hand.lab_exec(action='run')`，cwd=.lab_env，network=denied。
三次运行的 stdout 逐字记录如下（无删改）。

## R1 `problems/raw_vs_norm_dual_gold_sim_2026-12-31.py`（→ out1.txt, 1097 B, err 为空）

```
scenario                                raw      NCS     NLCS
A 干净字段/25域/6年                        0.3410   0.3857   0.4205
B 干净字段/5域/6年(宽分类)                    0.3636   0.4119   0.4392
C 干净字段/60域/6年(细分类)                   0.3368   0.3789   0.4159
D 30%标签错分/25域                        0.3412   0.3657   0.3745
E 30%错分/60域                          0.3335   0.3567   0.3687
F 无领域差异(sigma_f=0)                   0.4151   0.4116   0.4053
G 强领域差异 sigma_f=1.4                  0.2650   0.3557   0.4313
H 金标准更噪 gold_noise=1.0               0.2697   0.3050   0.3319
I 重尾 skew=1.4                        0.4440   0.4897   0.5251

粒度扫描（干净标签）: n_fields -> raw / NCS
  n_fields=  5  raw=0.3636  ncs=0.4119  delta=+0.0483
  n_fields= 10  raw=0.3461  ncs=0.3934  delta=+0.0473
  n_fields= 25  raw=0.3410  ncs=0.3857  delta=+0.0447
  n_fields= 50  raw=0.3375  ncs=0.3805  delta=+0.0430
  n_fields=100  raw=0.3371  ncs=0.3782  delta=+0.0411
  n_fields=200  raw=0.3382  ncs=0.3794  delta=+0.0412
```

## R2 `problems/raw_vs_norm_mechanism_probe_2026-12-31.py`（→ m1.txt, 1428 B, err 为空）

```
=== 机制 M1：全局相关 vs 组内相关（每域 Spearman 均值）===
  n_fields=  5  组内 raw=0.4245  NCS=0.4246  delta=+0.0001
  n_fields= 25  组内 raw=0.4114  NCS=0.4100  delta=-0.0013
  n_fields= 60  组内 raw=0.4081  NCS=0.4076  delta=-0.0005

=== 机制 M2：小格子噪声（固定 60k 篇，格子 = 域×年）===
  n_fields= 10  每格≈1000 篇  raw=0.3310  NCS=0.3737  delta=+0.0427
  n_fields= 25  每格≈ 400 篇  raw=0.3361  NCS=0.3785  delta=+0.0423
  n_fields= 60  每格≈ 166 篇  raw=0.3289  NCS=0.3727  delta=+0.0438
  n_fields=120  每格≈  83 篇  raw=0.3318  NCS=0.3793  delta=+0.0475
  n_fields=250  每格≈  40 篇  raw=0.3395  NCS=0.3865  delta=+0.0470

=== 机制 M3：金标准噪声扫描（25 域全局相关）===
  gold_noise=0.1  raw=0.3754  NCS=0.4221  delta=+0.0467
  gold_noise=0.3  raw=0.3607  NCS=0.4059  delta=+0.0452
  gold_noise=0.5  raw=0.3361  NCS=0.3785  delta=+0.0423
  gold_noise=0.8  raw=0.2925  NCS=0.3296  delta=+0.0371
  gold_noise=1.2  raw=0.2389  NCS=0.2695  delta=+0.0306
  gold_noise=1.6  raw=0.1972  NCS=0.2227  delta=+0.0256

=== 机制 M4：领域间均值差(领域偏置) 扫描 ===
  sigma_f=0.0  raw=0.4130  NCS=0.4102  delta=-0.0028
  sigma_f=0.2  raw=0.4053  NCS=0.4083  delta=+0.0030
  sigma_f=0.4  raw=0.3908  NCS=0.4041  delta=+0.0133
  sigma_f=0.8  raw=0.3361  NCS=0.3785  delta=+0.0423
  sigma_f=1.4  raw=0.2592  NCS=0.3440  delta=+0.0848
```

## R3 `problems/raw_vs_norm_within_field_check_2026-12-31.py`（→ w1.txt, err 为空）

```
组内（同领域内）三个指标与金标准的 Spearman：
  n_fields= 5 sigma_f=0.8  raw=0.4245 NCS=0.4246 NLCS=0.4137 | raw~真质量Q=0.4766
  n_fields=25 sigma_f=0.8  raw=0.4114 NCS=0.4100 NLCS=0.3964 | raw~真质量Q=0.4613
  n_fields=25 sigma_f=1.4  raw=0.4107 NCS=0.4110 NLCS=0.3921 | raw~真质量Q=0.4607

全局（跨领域混在一起）相关，对照：
  n_fields=25 sigma_f=0.8  全局 raw=0.3361 NCS=0.3785 NLCS=0.4135
  n_fields=25 sigma_f=1.4  全局 raw=0.2592 NCS=0.3440 NLCS=0.4201
```

## 注

- R2 的 M1 段与 R3 的组内段互为独立实现的交叉验证（两脚本各自定义 gen/build，随机种子一致）。
  R2 报 0.4114 / 0.4100，R3 报 0.4114 / 0.4100 —— 一致。
- 以上全部为**模拟数据**，非论文实测数字；论文实测数字未能读到（见主报告 §1 诚实标注）。
