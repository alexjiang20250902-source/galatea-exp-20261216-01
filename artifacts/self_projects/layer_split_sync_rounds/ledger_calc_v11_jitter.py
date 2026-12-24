"""v11: 抖动/尾部在 PER 修正下重算 + 量化收益饱和点 + p95 ITL 预算下的 k 上限。

参数沿用 phase_4: d=8192, b=2B, B=100Mbps, c0=2ms, a=0.05ms/token, RTT=30ms。
新增: 每跳 RTT 抖动 sigma，两种模型
  (a) 独立: 每跳抖动独立 -> sd = sigma*sqrt(k)
  (b) 相关: 同一瓶颈/路径抖动共享 -> sd = sigma*k
ITL p95 = 均值 + 1.645*sd。
"""
import math

d = 8192
b = 2.0
B = 100.0  # Mbps
tx = d * b * 8 / (B * 1e6) * 1000.0  # ms / token
a = 0.05
c0 = 2.0
PER = tx + a
RTT = 30.0


def S(bs):
    return RTT + c0 + PER * bs


def ceil_tps():
    return 1000.0 / PER


print("tx=%.4f ms/token  a=%.3f  PER=%.4f  CEIL=%.1f tok/s" % (tx, a, PER, ceil_tps()))

# 1) 抖动放大：sd 随 k 的两种标度
print("\n[1] 抖动 sd (ms) 随 k: sigma_hop=5ms, bs=16")
sig = 5.0
for k in (1, 2, 4, 8, 16, 32):
    m = k * S(16)
    sd_ind = sig * math.sqrt(k)
    sd_cor = sig * k
    print("  k=%2d mean=%7.1f  sd_ind=%5.2f  p95_ind=%7.1f | sd_cor=%6.2f p95_cor=%7.1f"
          % (k, m, sd_ind, m + 1.645 * sd_ind, sd_cor, m + 1.645 * sd_cor))

# 2) ITL p95<=100ms 预算下最大 k (bs=16)
print("\n[2] ITL p95<=100ms 下最大 k (bs=16):")
for sig in (0.0, 2.0, 5.0, 10.0):
    for model in ("ind", "cor"):
        kmax = 0
        for k in range(1, 65):
            sd = sig * math.sqrt(k) if model == "ind" else sig * k
            if k * S(16) + 1.645 * sd <= 100.0:
                kmax = k
        print("  sigma=%4.1f model=%-3s -> k_max=%d" % (sig, model, kmax))

# 3) p95 ITL 预算下的可服务并发流数 S_max = ITL*tps/1000
print("\n[3] ITL p95<=100ms 时 S_max (Little), bs=16, sigma=5ms 独立:")
for k in (1, 2, 4, 8):
    sd = sig * math.sqrt(k)
    p95 = k * S(16) + 1.645 * sd
    tps = 16 * 1000.0 / S(16)
    print("  k=%d p95=%.1fms tps=%.1f S_max=%.1f" % (k, p95, tps, 100.0 * tps / 1000.0))

# 4) 量化收益饱和点: tx(B) 与 a 的比较
print("\n[4] 量化: tx 随 b 与带宽; a 固定 0.05")
for bb in (2.0, 1.0, 0.5, 0.25):
    t = d * bb * 8 / (B * 1e6) * 1000.0
    p = t + a
    print("  b=%.2fB tx=%.4f PER=%.4f CEIL=%.1f  (a 占比 %.1f%%)"
          % (bb, t, p, 1000.0 / p, 100.0 * a / p))
for Bm in (100.0, 1000.0, 2500.0, 10000.0):
    t = d * b * 8 / (Bm * 1e6) * 1000.0
    print("  B=%7.0f Mbps tx=%.4f  a/tx=%.2f" % (Bm, t, a / t))
print("  tx=a 的带宽点 B* = %.0f Mbps (b=2B)" % (d * b * 8 / (a * 1e-3) / 1e6))

# 5) 抖动对最优 bs 的影响: 同 ITL 预算, 找 bs 使 tps 最大且 p95<=ITL
print("\n[5] 同 ITL p95<=100ms 预算下的最优 bs (k=2, sigma=5ms 独立):")
for bs in (4, 8, 16, 32, 64, 128):
    sd = sig * math.sqrt(2)
    p95 = 2 * S(bs) + 1.645 * sd
    tps = bs * 1000.0 / (2 * S(bs))
    print("  bs=%3d p95=%6.1f tps=%6.1f %s" % (bs, p95, tps, "OK" if p95 <= 100 else "over"))
