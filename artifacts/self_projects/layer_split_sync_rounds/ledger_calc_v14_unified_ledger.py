"""v14 (phase_6): 统一账本 —— 定义校正 + 蒙特卡洛抖动复核 + ITL 预算下的操作点优化器

校正 phase_5 的 1 处口径不一致：
  v13 代码里 kmax_hard = floor(ITL/(RTT+c0)) 没有含 PER（ITL=100,RTT=30 -> 3）
  但 phase_5 报告表用的是含 PER 的 bs=1 版本（ITL=100,RTT=30 -> 2）
  本脚本两者都打，并统一采用「含 PER」的版本作为硬墙。
"""
import math
import random

D, B, BW, C0, A = 8192, 2.0, 100.0, 2.0, 0.05
TX = D * B * 8.0 / (BW * 1e6) * 1000.0
PER = TX + A
SIG = 5.0
Z = 1.645


def kmax_no_per(ITL, RTT):
    return int(ITL // (RTT + C0))


def kmax_with_per(ITL, RTT):
    k = 0
    for kk in range(1, 400):
        if kk * (RTT + C0 + PER) <= ITL:
            k = kk
    return k


print('=== [A] 定义校正: kmax 含/不含 PER (bs=1) ===')
print('%-6s %-6s %-12s %-12s %s' % ('ITL', 'RTT', 'floor(ITL/(RTT+c0))', '含PER硬墙', '差'))
for ITL in (50, 100, 250, 500):
    for RTT in (5, 10, 30, 100):
        a, b = kmax_no_per(ITL, RTT), kmax_with_per(ITL, RTT)
        print('%-6d %-6d %-20d %-12d %s' % (ITL, RTT, a, b, '' if a == b else '<-- 报告表用后者'))

print('\n=== [B] 蒙特卡洛抖动复核 (n=20000, sigma=5ms/跳, 独立; 对照 1.645*sigma*sqrt(k)) ===')
random.seed(20261224)
print('%-3s %-10s %-10s %-10s %-12s' % ('k', 'MC p95', '闭式p95', 'MC sd', '相对差'))
mc = {}
for k in (1, 2, 4, 8, 16):
    n = 20000
    s = sorted(sum(random.gauss(0, SIG) for _ in range(k)) for _ in range(n))
    p95 = s[int(0.95 * n)]
    sd = (sum(x * x for x in s) / n) ** 0.5
    f = Z * SIG * math.sqrt(k)
    mc[k] = p95
    print('%-3d %-10.2f %-10.2f %-10.2f %-12.2f' % (k, p95, f, sd, p95 - f))

print('\n=== [C] ITL 预算下「层切 k 从不提高吞吐」的证明性表格 (锁步, 无抖动) ===')
print('tps = bs*1000/(RTT+c0+PER*bs), bs_max(k) = (ITL/k - RTT - c0)/PER')
print('%-5s %-4s %-10s %-10s %-12s' % ('ITL', 'RTT', 'k', 'bs_max', 'tps'))
best = {}
for ITL in (100, 250, 500):
    for RTT in (5, 30):
        km = kmax_with_per(ITL, RTT)
        for k in range(1, min(km, 4) + 1):
            bs = (ITL / k - RTT - C0) / PER
            tps = bs * 1000.0 / (RTT + C0 + PER * bs)
            print('%-5d %-4d %-10d %-10.1f %-12.1f' % (ITL, RTT, k, bs, tps))
        bs1 = (ITL - RTT - C0) / PER
        best[(ITL, RTT)] = bs1 * 1000.0 / (RTT + C0 + PER * bs1)
        print('  -> k=1 最优 tps=%.1f ; k>=2 全部 <= 它 (k 唯一作用是压 bs_max)' % best[(ITL, RTT)])

print('\n=== [D] 抖动后 p95 预算下的操作点 (ITL_p95 预算, 独立抖动 sigma=5) ===')
print('%-5s %-4s %-4s %-10s %-10s' % ('ITL', 'RTT', 'k', 'bs_max_p95', 'tps'))
for ITL in (100, 250):
    for RTT in (5, 30):
        for k in (1, 2, 4):
            bs = (ITL - k * (RTT + C0) - Z * SIG * math.sqrt(k)) / (k * PER)
            if bs < 1:
                print('%-5d %-4d %-4d %-10s %-10s' % (ITL, RTT, k, 'infeasible', '-'))
                continue
            tps = bs * 1000.0 / (RTT + C0 + PER * bs)
            print('%-5d %-4d %-4d %-10.1f %-10.1f' % (ITL, RTT, k, bs, tps))

print('\n=== [E] 带宽/精度临界面 (b=2B, a=0.05ms) ===')
Bstar = D * B * 8.0 * 1000.0 / (A * 1e6)
print('tx = 131.072/B ms ; tx=a -> B* = %.0f Mbps' % Bstar)
for BWV in (100, 1000, 2500, 2621, 10000):
    tx = D * B * 8.0 * 1000.0 / (BWV * 1e6)
    print('  B=%5d Mbps -> tx=%.4f ms, PER=%.4f, a占PER=%.1f%%' % (BWV, tx, tx + A, 100 * A / (tx + A)))
