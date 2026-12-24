"""v13: phase_5 修正表 —— ITL 预算下自洽的 k_max 与 S_max（含 p95 抖动项），并用 v10 引擎抽样复核

闭式（均来自 S(bs)=RTT+c0+PER·bs）：
  硬墙（bs=1, 无抖动）:   k_max = floor(ITL / (RTT + c0))
  p95 墙:                 k·(RTT+c0+PER·1) + 1.645·sigma·sqrt(k) <= ITL_p95
  流水线(各级错峰, S=k·bs): S_max = (ITL - k·(RTT+c0)) / PER
  锁步(bs=S):              S_max = (ITL/k - RTT - c0) / PER
"""
import math

D, B, BW, C0, A = 8192, 2.0, 100.0, 2.0, 0.05
TX = D * B * 8.0 / (BW * 1e6) * 1000.0
PER = TX + A


def kmax_hard(ITL, RTT):
    return int(ITL // (RTT + C0))


def kmax_p95(ITL, RTT, sig):
    k = 0
    for kk in range(1, 200):
        if kk * (RTT + C0 + PER) + 1.645 * sig * math.sqrt(kk) <= ITL:
            k = kk
    return k


def smax_pipe(ITL, RTT, k):
    return max(0.0, (ITL - k * (RTT + C0)) / PER)


def smax_lock(ITL, RTT, k):
    return max(0.0, (ITL / k - RTT - C0) / PER)


print('PER=%.4f ms/token | c0=%.1f | RTT 默认 30' % (PER, C0))
print('\n[A] 硬墙 k_max = floor(ITL/(RTT+c0))')
for ITL in (50, 100, 250, 500, 1000):
    print('  ITL=%5dms: ' % ITL + '  '.join('RTT=%3d->k_max=%2d' % (r, kmax_hard(ITL, r)) for r in (5, 10, 30, 100)))

print('\n[B] p95 墙（bs=1, 最乐观）k_max: 抖动 sigma=5ms, 独立模型')
for ITL in (100, 250, 500):
    print('  ITL=%5d: ' % ITL + '  '.join('RTT=%3d->%2d' % (r, kmax_p95(ITL, r, 5.0)) for r in (5, 10, 30, 100)))

print('\n[C] ITL=100ms 下的 S_max（自洽，取代 phase_4 旧表 53.7/26.9/13.4/6.7）')
print('   %-4s %-10s %-14s %-14s' % ('k', '可行?', '流水线S_max', '锁步S_max'))
for k in (1, 2, 4, 8):
    ok = 'Y' if k <= kmax_hard(100, 30) else 'N (k>kmax)'
    print('   %-4d %-10s %-14.1f %-14.1f' % (k, ok, smax_pipe(100, 30, k), smax_lock(100, 30, k)))

print('\n[D] ITL=250ms, RTT=30 下 S_max')
for k in (1, 2, 4, 8):
    print('   k=%d 流水线=%.1f 锁步=%.1f  (k<=kmax=%d: %s)' % (k, smax_pipe(250, 30, k), smax_lock(250, 30, k), kmax_hard(250, 30), k <= kmax_hard(250, 30)))

print('\n[E] 同 ITL 预算下“加大 bs 换吞吐”的天花板: tps_max(k)=bs_max*1000/(k*S(bs_max)), bs_max=(ITL/k-RTT-c0)/PER')
for ITL in (100, 250, 500):
    for k in (1, 2):
        if k > kmax_hard(ITL, 30):
            continue
        bs_max = smax_lock(ITL, 30, k)
        tps = bs_max * 1000.0 / (k * (30 + C0 + PER * bs_max))
        print('   ITL=%3d k=%d -> bs_max=%6.1f  tps=%.1f  (CEIL/k=%.1f)' % (ITL, k, bs_max, tps, 1000.0 / (PER * k)))

print('\n[F] 抖动把 bs 可用的预算吃掉多少: ITL_p95=100, k=2, RTT=30, sigma=5ms 独立')
for bs in (1, 2, 4, 8, 16):
    p95 = 2 * (30 + C0 + PER * bs) + 1.645 * 5.0 * math.sqrt(2)
    print('   bs=%2d p95=%6.1f  %s' % (bs, p95, 'OK' if p95 <= 100 else 'over'))
