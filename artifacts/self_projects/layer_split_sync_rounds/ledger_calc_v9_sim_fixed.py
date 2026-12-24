"""v9: 修正后的连续批处理离散事件模拟 (对齐 v8 的 PER 修正)
S(bs) = RTT + c0 + (TX + a)*bs   ← 跨级载荷随批大小线性增长 (v3-v5 把它当成常数, 已证伪)
每级: 单服务台 + 批窗口 W + 批上限 bs; 逐级 FIFO; 输出以"批"为单位同时到达
ITL 按"同一用户流"计: 一条流每批只拿 1 个 token, 所以 ITL = 相邻批完成时刻差
"""
D, B, BW, C0, A = 8192, 2.0, 100.0, 2.0, 0.05
TX = D * B * 8.0 / (BW * 1e6) * 1000.0
PER = TX + A
BASE = C0  # 每级固定部分 (不含 RTT)


def stage(t_in, rtt, bs, W):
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
        fin = start + rtt + BASE + PER * cnt
        out.append(fin)          # 记录"批完成时刻"
        t_free = fin
        i = j
    return out


def run(k, rtt, bs, W, g, n_req=6000):
    # 一条流: 等间隔 g 到达; 每级把流切成批
    t = [i * g for i in range(n_req)]
    for _ in range(k):
        t = stage(t, rtt, bs, W)
    cut = int(len(t) * 0.25)
    st = t[cut:]
    # 同一流的 ITL = 相邻批完成时刻差 (每个批只代表该流 1 个 token)
    gaps = sorted(st[i + 1] - st[i] for i in range(len(st) - 1))
    itl = gaps[len(gaps) // 2]
    p95 = gaps[int(len(gaps) * 0.95)]
    tps = (len(t) - cut) * 1000.0 / (st[-1] - st[0])
    return tps, itl, p95


print('TX=%.3f  PER=%.4f  CEIL=1000/PER=%.1f' % (TX, PER, 1000.0 / PER))
print('== 稳流需求 g=2.0ms (500 tok/s), C-B 批处理 ==')
for k in (1, 2, 4, 8):
    tps, itl, p95 = run(k, 30.0, 64, 5.0, 2.0)
    print('k=%2d bs=64 W=5 -> tps=%7.1f  per-stream ITL=%7.1f p95=%7.1f' % (k, tps, itl, p95))
print('== 过载 g=0.5 (2000 tok/s 需求): 看天花板是否 = 734.9 ==')
for k in (1, 2, 4, 8):
    tps, itl, p95 = run(k, 30.0, 64, 5.0, 0.5)
    print('k=%2d bs=64 -> tps=%7.1f  ITL=%7.1f' % (k, tps, itl))
print('== 大 bs 逼近天花板 (g=0.2) ==')
for k in (1, 4):
    tps, itl, p95 = run(k, 30.0, 1024, 2.0, 0.2)
    print('k=%2d bs=1024 -> tps=%7.1f  ITL=%7.1f' % (k, tps, itl))
print('== ITL 墙复测: k=1..4, 单条流 ITL 中位 ==')
for k in (1, 2, 3, 4, 8):
    tps, itl, p95 = run(k, 30.0, 1, 0.1, 5.0)   # bs=1: 纯串行
    print('k=%2d bs=1 (串行) -> ITL=%7.1f (理论 %.1f)' % (k, itl, k * (30 + C0 + PER)))
