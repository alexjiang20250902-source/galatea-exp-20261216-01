"""v6: 把「同步批量 decode」换成 Petals 式的异步流水线（continuous batching）
   —— 检验 C1 的 k_flip 是不是同步锁步假设的产物。

同步模式(phase_3 的 v3/v4):
    step(k, bs) = k*(RTT + tx + c0 + a*bs)      # 一批 bs 个 token 走完 k 级才放下一批
    tps_sync(k, bs) = min(bs*1000/step, BWC)    # 天花板 min(BWC, 1000/(k*a))  ← k 相关

异步模式(本轮):
    每一级是独立的服务台，连续批处理。级服务时延 s(bs) = RTT + tx + c0 + a*bs  (一个微批)
    每级吞吐: bs*1000/s(bs) -> 1/a  (bs 大)  => 流水线总吞吐 = min(BWC, 1000/a)  ← 与 k 无关
    但排队税: M/D/1, rho = (lam/bs)*s, 等待 w = rho*s/(2*(1-rho))
    ITL_async(k, bs, rho) = k*(RTT + tx + s + w)
    吞吐 lam = rho * bs*1000/s
"""
import math

D, B, BW, C0, A = 8192, 2.0, 100.0, 2.0, 0.05
TX = D * B * 8.0 / (BW * 1e6) * 1000.0
BWC = BW * 1e6 / 8.0 / (D * B)
KF = 1000.0 / (A * BWC)
BASE = TX + C0


def s_of(bs):
    return BASE + A * bs


def tps_sync(k, bs, rtt):
    return min(bs * 1000.0 / (k * (rtt + s_of(bs))), BWC)


def best_sync(k, rtt, itl):
    """同步模式: 受 ITL 约束的最大吞吐 (ITL 必须覆盖整批串行 step)"""
    lo, hi = 1e-6, 1e6
    for _ in range(200):
        mid = (lo + hi) / 2
        if k * (rtt + s_of(mid)) <= itl:
            lo = mid
        else:
            hi = mid
    bs = lo
    if k * (rtt + s_of(bs)) > itl:
        return 0.0, 0.0
    return tps_sync(k, bs, rtt), bs


def itl_async(k, bs, rho, rtt):
    s = s_of(bs)
    w = rho * s / (2.0 * (1.0 - rho)) if rho < 1.0 else float('inf')
    return k * (rtt + s + w)


def best_async(k, rtt, itl):
    """异步: 在 bs x rho 网格上找满足 ITL 的最大吞吐"""
    best = (0.0, 0.0, 0.0)
    bs = 1.0
    while bs <= 4096.0:
        # 二分 rho 上界
        lo, hi = 0.0, 0.999999
        if itl_async(k, bs, 1e-9, rtt) <= itl:
            for _ in range(200):
                mid = (lo + hi) / 2
                if itl_async(k, bs, mid, rtt) <= itl:
                    lo = mid
                else:
                    hi = mid
            rho = lo
            s = s_of(bs)
            lam = min(rho * bs * 1000.0 / s, BWC)
            if lam > best[0]:
                best = (lam, bs, rho)
        bs *= 1.05
    return best


print('tx=%.3fms  BWC=%.1f tok/s  k_flip(sync)=%.2f' % (TX, BWC, KF))
print('== 异步流水线天花板（不受 ITL 约束，rho->1 极限）==')
print('ceiling_async = min(BWC, 1000/a) = min(%.1f, %.1f) = %.1f  (与 k 无关)'
      % (BWC, 1000.0 / A, min(BWC, 1000.0 / A)))

for rtt in (1.0, 30.0, 200.0):
    for itl in (100.0, 250.0, 500.0):
        print('--- rtt=%.0fms itl=%.0fms ---' % (rtt, itl))
        print('  k |  sync tps (bs)   |  async tps (bs, rho)')
        for k in (1, 2, 3, 4, 8, 16, 32):
            st, sb = best_sync(k, rtt, itl)
            at, ab, ar = best_async(k, rtt, itl)
            print('  %2d | %8.1f (%7.1f) | %8.1f (%7.1f, %.3f)' % (k, st, sb, at, ab, ar))
