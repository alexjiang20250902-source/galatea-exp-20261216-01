"""v4 修正: v3 的「批大小-吞吐单峰」不成立 -> 正确形态是「单调升到天花板」.
同步批量模型: step(k,bs)=k*(RTT+tx+c0+a*bs);  tps=bs*1000/step, 再被 per-link 带宽盖板 min(762.9, 20000/k) 截断.
用法: hand.run_sandbox(rel_path='.../ledger_calc_v4.py')
"""
D, BW, C0, A = 8192, 100.0, 2.0, 0.05
TX = D * 2.0 * 8.0 / (BW * 1e6) * 1000.0
BWCEIL = BW * 1e6 / 8.0 / (D * 2.0)


def step(k, bs, rtt):
    return k * (rtt + TX + C0 + A * bs)


def tps(k, bs, rtt):
    return min(bs * 1000.0 / step(k, bs, rtt), BWCEIL)


def ceil_total(k):
    return min(BWCEIL, 1000.0 / (k * A))


print('TX=%.3f BWCEIL=%.1f 1000/(kA): k=1 %.0f k=8 %.0f k=32 %.0f k=128 %.0f' % (
    TX, BWCEIL, 1000 / A, 1000 / (8 * A), 1000 / (32 * A), 1000 / (128 * A)))

print('--- P1 单调性检查 rtt=30 k=8 ---')
for bs in (4, 16, 64, 128, 256, 512, 1024, 2048):
    print('bs=%4d step=%.1f tps=%7.1f' % (bs, step(8, bs, 30), tps(8, bs, 30)))

print('--- P2 达到 90% 天花板所需 bs (扫描, 步长 1% 倍增) ---')
for rtt in (1.0, 30.0, 200.0):
    for k in (1, 2, 8, 32, 128):
        c = ceil_total(k)
        bs, b = 1.0, None
        while bs < 200000.0:
            if tps(k, bs, rtt) >= 0.9 * c:
                b = bs
                break
            bs *= 1.01
        print('rtt=%-5s k=%3d ceil=%6.1f bs90=%s' % (rtt, k, c, ('%.1f' % b) if b else 'NONE'))

print('--- P3 k 翻转点: 1000/(kA) <= BWCEIL ---')
print('k_flip = %.1f' % (1000.0 / (A * BWCEIL)))

print('--- P4 ITL 下限与约束下吞吐 ---')
for rtt in (1.0, 30.0, 200.0):
    for k in (1, 8, 32):
        fl = k * (rtt + TX + C0)
        print('rtt=%-5s k=%2d ITL_floor=%.1f ms' % (rtt, k, fl))
for itl in (300.0, 500.0, 1000.0):
    for k in (1, 8, 32):
        room = itl / k - (30.0 + TX + C0)
        bs = room / A if room > 0 else 0.0
        print('itl=%-5.0f k=%2d bs_max=%7.1f tps=%7.1f' % (itl, k, bs, bs * 1000.0 / itl if bs > 0 else 0.0))

print('--- P5 抖动尾部: sd=sqrt(k)*base*(jitter/sqrt3) ---')
for jit in (0.2, 0.5):
    for k in (1, 8, 32):
        base = 30 + TX + C0 + A * 64
        sd = (jit / 3.0 ** 0.5) * base * (k ** 0.5)
        mu = k * base
        print('jit=%.1f k=%2d mean=%.1f sd=%.1f p95~%.1f (mean+1.645sd) p95/mean=%.2f' % (
            jit, k, mu, sd, mu + 1.645 * sd, (mu + 1.645 * sd) / mu))
