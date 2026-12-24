"""分层推理：同步轮数-带宽账本 v3  —— 批/流水两个 m 的口径分离 + 时延约束最优 + 尾时延抖动

发现(本轮待验): v2 的 tps_batched 把「inflight 深度 m」和「批内 token 数」混成同一个 m
(comp(m)=c0+a*m 又拿 m 当流水线内并行件数), 会双重计数。
v3 把两者分开:
   bs = 每步批内 token 数(批大小, 决定 stage 时间 c0 + a*bs)
   k  = 流水级数(每步串行走 k 级, 级间时延 rtt + tx)
   同步批量 decode:  step_time(k, bs) = k * (rtt + tx + c0 + a*bs)
                    tps(k, bs)        = bs * 1000 / step_time
   -> 峰值批大小 bs* = sqrt(k*(rtt+tx+c0)/a),  峰值 tps = 1000/(2*a*bs* + a*k)
   -> 峰值在 k 上仍按 ~1/sqrt(k) 衰减(高 k 渐近), 与 v2 结论同构但常数不同。

用法: hand.run_sandbox(rel_path='self_projects/layer_split_sync_rounds/ledger_calc_v3.py')
纯 Python 标准库 math, 无 IO, 无随机模块(自写 LCG)。
"""
import math

D = 8192
B_BYTES = 2.0
RTT = 30.0
BW = 100.0
C0 = 2.0
A = 0.05


def tx_ms(d=D, b=B_BYTES, bw=BW):
    return d * b * 8.0 / (bw * 1e6) * 1000.0


def t_net(rtt=RTT, d=D, b=B_BYTES, bw=BW):
    return rtt + tx_ms(d, b, bw)


# ---------------- 模型 A: 同步批量 decode (v3 口径) ----------------
def step_time(k, bs, rtt=RTT, c0=C0, a=A, d=D, b=B_BYTES, bw=BW):
    return k * (t_net(rtt, d, b, bw) + c0 + a * bs)


def tps_sync(k, bs, rtt=RTT, c0=C0, a=A, d=D, b=B_BYTES, bw=BW):
    if bs <= 0:
        return 0.0
    return bs * 1000.0 / step_time(k, bs, rtt, c0, a, d, b, bw)


def bs_star(k, rtt=RTT, c0=C0, a=A, d=D, b=B_BYTES, bw=BW):
    return math.sqrt(k * (t_net(rtt, d, b, bw) + c0) / a)


def peak_sync(k, rtt=RTT, c0=C0, a=A, d=D, b=B_BYTES, bw=BW):
    bsp = bs_star(k, rtt, c0, a, d, b, bw)
    return bs_prime_peak(k, bsp, rtt, c0, a, d, b, bw)


def bs_prime_peak(k, bsp, rtt=RTT, c0=C0, a=A, d=D, b=B_BYTES, bw=BW):
    return 1000.0 / (2.0 * a * bsp + a * k)


# ---------------- 模型 B: v2 流水车间口径(对照) ----------------
def tps_v2(k, m, rtt=RTT, c0=C0, a=A, d=D, b=B_BYTES, bw=BW):
    comp = c0 + a * m
    return m * 1000.0 / (m * comp + (k - 1) * (rtt + tx_ms(d, b, bw) + comp))


# ---------------- 时延约束下的最优批 ----------------
def bs_under_itl(k, itl_ms, rtt=RTT, c0=C0, a=A, d=D, b=B_BYTES, bw=BW):
    """要求单步 inter-token 时延 <= itl_ms 时能塞的最大批"""
    room = itl_ms / float(k) - t_net(rtt, d, b, bw) - c0
    if room <= 0:
        return 0.0
    return room / a


def tps_under_itl(k, itl_ms, rtt=RTT, c0=C0, a=A, d=D, b=B_BYTES, bw=BW):
    bs = bs_under_itl(k, itl_ms, rtt, c0, a, d, b, bw)
    if bs <= 0:
        return 0.0
    return bs * 1000.0 / itl_ms


# ---------------- 尾时延: 级间抖动(自写 LCG) ----------------
class LCG:
    def __init__(self, seed=20261224):
        self.s = seed % 2147483648

    def next_u(self):
        self.s = (self.s * 1103515245 + 12345) % 2147483648
        return self.s / 2147483648.0

    def uniform(self, lo, hi):
        return lo + (hi - lo) * self.next_u()


def step_jitter_stats(k, bs, jitter=0.5, n=20000, rtt=RTT, c0=C0, a=A,
                      d=D, b=B_BYTES, bw=BW, seed=20261224):
    """每一步的级间时延乘 (1 + U(-jitter, jitter)), 统计单步时延分位数"""
    rng = LCG(seed)
    base = t_net(rtt, d, b, bw) + c0 + a * bs
    samples = []
    for _ in range(n):
        tot = 0.0
        for _j in range(k):
            tot += base * (1.0 + rng.uniform(-jitter, jitter))
        samples.append(tot)
    samples.sort()
    mean = sum(samples) / n
    var = sum((x - mean) ** 2 for x in samples) / n
    return {
        'k': k, 'bs': bs,
        'mean': round(mean, 1),
        'sd': round(math.sqrt(var), 1),
        'p50': round(samples[int(0.50 * n)], 1),
        'p95': round(samples[int(0.95 * n)], 1),
        'p99': round(samples[int(0.99 * n)], 1),
        'theory_sd': round(base * jitter / math.sqrt(3.0) * math.sqrt(k), 1),
    }


def main():
    print('== 0. 基础量 ==')
    print('tx_ms = %.2f ms | t_net(rtt=30) = %.2f ms' % (tx_ms(), t_net()))
    print('per-link ceiling = %.1f tok/s | compute ceiling = %.1f tok/s'
          % (BW * 1e6 / 8.0 / (D * B_BYTES), 1000.0 / C0))

    print()
    print('== 1. 模型A(同步批量) 最优批与峰值 —— 数值扫描 vs 闭式 ==')
    worst = 0.0
    for rtt in (1.0, 30.0, 200.0):
        for k in (1, 2, 4, 8, 16, 32, 64, 128):
            # 粗扫 + 细扫
            best_bs, best_tps = 0.0, 0.0
            bs = 0.5
            while bs <= 4000.0:
                v = tps_sync(k, bs, rtt)
                if v > best_tps:
                    best_tps, best_bs = v, bs
                bs *= 1.01
            bsp = bs_star(k, rtt)
            pk = peak_sync(k, rtt)
            rel = abs(best_bs - bsp) / bsp
            if rel > worst:
                worst = rel
            print('rtt=%5.1f k=%3d | scan bs*=%.2f tps=%.2f | closed bs*=%.2f pk=%.2f | rel=%.3f | pk*sqrt(k)=%.1f'
                  % (rtt, k, best_bs, best_tps, bsp, pk, rel, pk * math.sqrt(k)))
    print('worst relative gap(扫描 vs 闭式 bs*): %.3f' % worst)

    print()
    print('== 2. 与 v2 口径对照 (rtt=30) ==')
    for k in (2, 8, 32):
        v2best, v2bs = 0.0, 0.0
        m = 1.0
        while m <= 2000.0:
            v = tps_v2(k, m)
            if v > v2best:
                v2best, v2bs = v, m
            m *= 1.01
        print('k=%3d | v2: m*=%.1f peak=%.1f | v3: bs*=%.1f peak=%.1f | 比 v3/v2=%.2f'
              % (k, v2bs, v2best, bs_star(k), peak_sync(k), peak_sync(k) / v2best))

    print()
    print('== 3. 时延约束(单步 ITL 上限) 下的最优批与吞吐, rtt=30 ==')
    for itl in (100.0, 250.0, 1000.0):
        line = []
        for k in (1, 2, 4, 8, 16, 32):
            bs = bs_under_itl(k, itl)
            line.append('k=%d:bs=%.1f,tps=%.1f' % (k, bs, tps_under_itl(k, itl)))
        print('ITL<=%6.1f ms | ' % itl + ' | '.join(line))

    print()
    print('== 4. 级间抖动对单步时延尾部的影响 (jitter=±50%, n=20000) ==')
    for k in (1, 8, 32):
        bs = 64.0
        st = step_jitter_stats(k, bs)
        print('k=%3d bs=%.0f | mean=%.1f sd=%.1f (theory %.1f) p50=%.1f p95=%.1f p99=%.1f | p95/mean=%.2f'
              % (k, bs, st['mean'], st['sd'], st['theory_sd'], st['p50'], st['p95'], st['p99'],
                 st['p95'] / st['mean']))

    print()
    print('== 5. 口径自检: 同一 step_time 下 v3 的 tps 是否随 bs 单峰 ==')
    for k in (8,):
        for bs in (4, 16, 64, 128, 256, 512, 1024):
            print('  k=%d bs=%4d step=%.1f ms tps=%.1f' % (k, bs, step_time(k, bs), tps_sync(k, bs)))


if __name__ == '__main__':
    main()
