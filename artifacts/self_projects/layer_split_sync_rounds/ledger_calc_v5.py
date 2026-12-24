"""v5: 闭式复核 (bs90 闭式 vs 数值扫描) + ITL 约束下的 k_max"""
D, BW, C0, A = 8192, 100.0, 2.0, 0.05
TX = D * 2.0 * 8.0 / (BW * 1e6) * 1000.0
BWC = BW * 1e6 / 8.0 / (D * 2.0)
KF = 1000.0 / (A * BWC)


def tps(k, bs, rtt):
    return min(bs * 1000.0 / (k * (rtt + TX + C0 + A * bs)), BWC)


def ceil_total(k):
    return min(BWC, 1000.0 / (k * A))


def bs90_closed(k, rtt):
    n = rtt + TX + C0
    if k < KF:
        return 0.9 * BWC * k * n / (1000.0 - 0.9 * BWC * k * A)
    return 9.0 * n / A


def bs90_scan(k, rtt):
    t = 0.9 * ceil_total(k)
    bs = 0.01
    while bs < 300000.0:
        if tps(k, bs, rtt) >= t:
            return bs
        bs *= 1.001
    return -1.0


print('k_flip=%.2f' % KF)
bad = 0
for rtt in (1.0, 30.0, 200.0):
    for k in (1, 2, 8, 26, 32, 128):
        a, b = bs90_closed(k, rtt), bs90_scan(k, rtt)
        rel = abs(a - b) / b if b > 0 else 9
        if rel > 0.01:
            bad += 1
        print('rtt=%-5s k=%3d closed=%9.1f scan=%9.1f rel=%.4f' % (rtt, k, a, b, rel))
print('mismatch(>1%%): %d / 18' % bad)

print('--- ITL 约束 k_max = ITL/(RTT+tx+c0) ---')
for itl in (50.0, 100.0, 250.0, 500.0, 1000.0):
    row = []
    for rtt in (1.0, 30.0, 200.0):
        row.append('rtt=%-4s k_max=%.1f' % (rtt, itl / (rtt + TX + C0)))
    print('itl=%-6.0f | ' % itl + ' | '.join(row))
