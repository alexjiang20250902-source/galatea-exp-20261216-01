"""v7: 异步流水线(连续批处理)的离散事件验证 —— 检验 v6 的解析式
   (a) 天花板 min(BWC, 1000/a) 是否与 k 无关
   (b) 单条 token 的 ITL ≈ k*(RTT + tx + c0 + a*bs + w)
规则: 每条 token 依序过 k 级; 每级单服务台, 队内 FIFO, 一次取 up to bs 个做一批,
      批服务时延 = base + a*批大小 (base = RTT+tx+c0)。无抖动。
"""
D, B, BW, C0, A = 8192, 2.0, 100.0, 2.0, 0.05
TX = D * B * 8.0 / (BW * 1e6) * 1000.0
BWC = BW * 1e6 / 8.0 / (D * B)
BASE = TX + C0


def sim(k, bs, rtt, n_tok=4000, arrive_gap=0.0):
    """arrive_gap: 每 1 token 的到达间隔(ms); 0 表示一次性灌满(背压满载)"""
    base = rtt + BASE
    # 每级: 队列(list of (arrive_time, seq)), 服务台空闲时刻 free, 上一批完成时刻
    q = [[] for _ in range(k)]
    free = [0.0] * k
    done = []
    # 初始: 全部 token 进第 0 级
    for i in range(n_tok):
        q[0].append(i * arrive_gap)
    # 逐级处理: 由于每级只依赖上一级完成时刻, 可顺序做 (确定性, 无反馈环)
    t_in = list(q[0])
    for s in range(k):
        out = []
        idx = 0
        n = len(t_in)
        t_free = 0.0
        while idx < n:
            batch = t_in[idx:idx + bs]
            start = max(t_free, batch[0])
            serv = base + A * len(batch)
            fin = start + serv
            for _ in batch:
                out.append(fin)
            t_free = fin
            idx += len(batch)
        t_in = out
    t_in.sort()
    span = t_in[-1] - t_in[0]
    tps = n_tok * 1000.0 / span if span > 0 else 0.0
    # 每 token 的 ITL: 相邻完成时刻差的中位数 (稳态)
    gaps = sorted(t_in[i + 1] - t_in[i] for i in range(n_tok - 1))
    med = gaps[len(gaps) // 2]
    p95 = gaps[int(len(gaps) * 0.95)]
    return tps, med, p95


print('tx=%.3f base(30ms)=%.3f  BWC=%.1f' % (TX, 30 + BASE, BWC))
for rtt in (30.0,):
    for k in (1, 2, 4, 8):
        for bs in (4, 16, 64, 256):
            tps, med, p95 = sim(k, bs, rtt, n_tok=3000)
            print('rtt=%g k=%d bs=%3d -> tps=%8.1f  ITL_med=%6.1f p95=%6.1f' % (rtt, k, bs, tps, med, p95))
