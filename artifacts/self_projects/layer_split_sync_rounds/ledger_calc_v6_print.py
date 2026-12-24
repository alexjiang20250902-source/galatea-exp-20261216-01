"""v6_print: 紧凑打印 v6 关键格 (rtt=30ms 为主) —— 对比同步锁步 vs 异步流水线天花板"""
D, B, BW, C0, A = 8192, 2.0, 100.0, 2.0, 0.05
TX = D * B * 8.0 / (BW * 1e6) * 1000.0
BWC = BW * 1e6 / 8.0 / (D * B)
BASE = TX + C0
KF = 1000.0 / (A * BWC)


def s_of(bs):
    return BASE + A * bs


def tps_sync(k, bs, rtt):
    return min(bs * 1000.0 / (k * (rtt + s_of(bs))), BWC)


def best_sync(k, rtt, itl):
    if k * (rtt + s_of(0.0)) >= itl:
        return 0.0, 0.0
    lo, hi = 0.0, 1e7
    for _ in range(120):
        mid = (lo + hi) / 2
        if k * (rtt + s_of(mid)) <= itl:
            lo = mid
        else:
            hi = mid
    return tps_sync(k, lo, rtt), lo


def itl_async(k, bs, rho, rtt):
    s = s_of(bs)
    w = rho * s / (2.0 * (1.0 - rho))
    return k * (rtt + s + w)


def best_async(k, rtt, itl):
    best = (0.0, 0.0, 0.0)
    bs = 1.0
    while bs <= 2048.0:
        if itl_async(k, bs, 0.0, rtt) <= itl:
            lo, hi = 0.0, 0.999999
            for _ in range(120):
                mid = (lo + hi) / 2
                if itl_async(k, bs, mid, rtt) <= itl:
                    lo = mid
                else:
                    hi = mid
            s = s_of(bs)
            lam = min(lo * bs * 1000.0 / s, BWC)
            if lam > best[0]:
                best = (lam, bs, lo)
        bs *= 1.08
    return best


print('tx=%.3f BWC=%.1f k_flip(sync)=%.1f  1000/a=%.0f' % (TX, BWC, KF, 1000.0 / A))
for rtt in (30.0,):
    for itl in (100.0, 250.0, 500.0):
        print('== rtt=%.0f itl=%.0f ==' % (rtt, itl))
        for k in (1, 2, 3, 4, 8, 16, 32):
            st, sb = best_sync(k, rtt, itl)
            at, ab, ar = best_async(k, rtt, itl)
            print('k=%2d sync=%7.1f bs=%7.1f | async=%7.1f bs=%6.1f rho=%.3f' % (k, st, sb, at, ab, ar))
print('--- 单序列上限: 一条用户请求同一时刻只有 1 个 token 在飞 => 异步并发角需多用户 ---')
print('single-stream ITL(k) = k*(rtt+tx+c0+a): ' +
      ' | '.join('k=%d:%.1f' % (k, k * (30 + TX + C0 + A)) for k in (1, 2, 3, 4, 8)))
