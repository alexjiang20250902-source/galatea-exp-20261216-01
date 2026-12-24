"""v7b: 连续批处理(CB)管线的精确离散事件模拟
每级: 单服务台; 到达流为等间隔 g(ms) 的 token; 批窗口 W(ms), 批上限 bs。
服务时延 = (RTT + tx + c0) + a*批大小。逐级 FIFO。
量: 稳态吞吐 tps, 单 token 端到端时延 e2e, 相邻输出间隔(ITL) 中位/p95
"""
D, B, BW, C0, A = 8192, 2.0, 100.0, 2.0, 0.05
TX = D * B * 8.0 / (BW * 1e6) * 1000.0
BWC = BW * 1e6 / 8.0 / (D * B)
BASE = TX + C0


def stage(t_in, rtt, bs, W):
    base = rtt + BASE
    out = []
    n = len(t_in)
    i = 0
    t_free = 0.0
    while i < n:
        start = max(t_free, t_in[i])
        j = i
        while j < n and (j - i) < bs and t_in[j] <= start + W:
            j += 1
        cnt = j - i
        fin = start + base + A * cnt
        for _ in range(cnt):
            out.append(fin)
        t_free = fin
        i = j
    return out


def run(k, rtt, bs, W, g, n=6000):
    t = [i * g for i in range(n)]
    for _ in range(k):
        t = stage(t, rtt, bs, W)
    # 稳态: 去掉前 20%
    cut = int(n * 0.2)
    st = t[cut:]
    span = st[-1] - st[0]
    tps = (n - cut) * 1000.0 / span
    gaps = sorted(st[i + 1] - st[i] for i in range(len(st) - 1))
    itl = gaps[len(gaps) // 2]
    p95 = gaps[int(len(gaps) * 0.95)]
    e2e = sum(t[i] - i * g for i in range(cut, n)) / (n - cut)
    return tps, itl, p95, e2e


print('tx=%.3f  base(rtt=30)=%.3f  BWC=%.1f  1000/a=%.0f' % (TX, 30 + BASE, BWC, 1000.0 / A))
print('== 固定到达率 g=2.0ms (500 tok/s 需求) 下, k 对吞吐/时延的影响 ==')
for k in (1, 2, 4, 8, 16):
    tps, itl, p95, e2e = run(k, 30.0, 64, 5.0, 2.0)
    print('k=%2d bs=64 W=5 g=2.0 -> tps=%7.1f ITL_med=%6.1f p95=%6.1f e2e=%8.1f' % (k, tps, itl, p95, e2e))

print('== 同样的 k, 固定 bs=64 W=5, 但 g=0.5ms (2000 tok/s 过载, 看天花板) ==')
for k in (1, 2, 4, 8):
    tps, itl, p95, e2e = run(k, 30.0, 64, 5.0, 0.5)
    print('k=%2d bs=64 W=5 g=0.5 -> tps=%7.1f ITL_med=%6.1f p95=%6.1f e2e=%8.1f' % (k, tps, itl, p95, e2e))

print('== 带宽上限校验: bs 足够大, g 足够小 ==')
for k in (1, 4):
    tps, itl, p95, e2e = run(k, 30.0, 1024, 2.0, 0.2)
    print('k=%2d bs=1024 W=2 g=0.2 -> tps=%7.1f ITL_med=%6.1f p95=%6.1f e2e=%8.1f' % (k, tps, itl, p95, e2e))
