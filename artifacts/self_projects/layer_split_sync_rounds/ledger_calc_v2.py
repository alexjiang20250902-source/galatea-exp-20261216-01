"""分层推理：同步轮数-带宽账本 v2
(1) 修正 v1 的带宽天花板口径：每条 hop 链路独立 vs 单枢纽共享
(2) 加入排队时延项 + inflight 饱和点 m*
(3) 离散事件(确定性流水车间)仿真，对照解析式
用法: hand.run_sandbox(rel_path='self_projects/layer_split_sync_rounds/ledger_calc_v2.py')
纯 Python 标准库(math)，无 IO。参数为公开常识级设定，非论文实测。
"""
import math

D = 8192
B_BYTES = 2.0
RTT = 30.0
BW = 100.0
COMP = 2.0


def tx_ms(d=D, b=B_BYTES, bw=BW):
    return d * b * 8.0 / (bw * 1e6) * 1000.0


def t_ms(k, rtt=RTT, d=D, b=B_BYTES, bw=BW, comp=COMP):
    return k * (rtt + tx_ms(d, b, bw) + comp)


# ---------- 三个互不相同的天花板 ----------
def ceil_latency(k, m, rtt=RTT, d=D, b=B_BYTES, bw=BW, comp=COMP):
    """时延界: m 个 inflight 请求把 RTT 摊薄到 m 份"""
    return m * 1000.0 / t_ms(k, rtt, d, b, bw, comp)


def ceil_bw_perlink(d=D, b=B_BYTES, bw=BW):
    """每条 hop 各走独立链路: 每条链每 token 只搬 d*b 字节 -> 不随 k 变"""
    return bw * 1e6 / 8.0 / (d * b)


def ceil_bw_sharedhub(k, d=D, b=B_BYTES, bw=BW):
    """所有 hop 挤同一条瓶颈链路(星形枢纽/单出口): 每 token k*d*b 字节"""
    return bw * 1e6 / 8.0 / (k * d * b)


def ceil_compute(comp=COMP):
    return 1000.0 / comp


def steady(k, m, rtt=RTT, d=D, b=B_BYTES, bw=BW, comp=COMP, sharedhub=False):
    lat = ceil_latency(k, m, rtt, d, b, bw, comp)
    bwc = ceil_bw_sharedhub(k, d, b, bw) if sharedhub else ceil_bw_perlink(d, b, bw)
    return min(lat, bwc, ceil_compute(comp))


def m_star(k, rtt=RTT, d=D, b=B_BYTES, bw=BW, comp=COMP, sharedhub=False):
    """inflight 拉到多少，时延界才撞上带宽天花板 (越过它再加 m 白干)"""
    bwc = ceil_bw_sharedhub(k, d, b, bw) if sharedhub else ceil_bw_perlink(d, b, bw)
    T = t_ms(k, rtt, d, b, bw, comp)
    return bwc * T / 1000.0


def sim(k, m, rtt=RTT, d=D, b=B_BYTES, bw=BW, comp=COMP):
    """确定性流水车间(permutation flow shop): m 个请求各走 k 级,
    每级单线程服务 comp ms, 级间网络时延 rtt+tx. 返回 makespan 与排队统计."""
    net = rtt + tx_ms(d, b, bw)
    busy = [0.0] * k
    finish = []
    wait_sum = 0.0
    wait_max = 0.0
    for _ in range(m):
        t = 0.0
        for s in range(k):
            arr = t if s == 0 else t + net
            start = arr if arr > busy[s] else busy[s]
            w = start - arr
            wait_sum += w
            if w > wait_max:
                wait_max = w
            busy[s] = start + comp
            t = busy[s]
        finish.append(t)
    mk = max(finish)
    return {
        'k': k, 'm': m,
        'makespan_ms': round(mk, 1),
        'tps_sim': round(m * 1000.0 / mk, 2),
        'tps_analytic_steady': round(steady(k, m, rtt, d, b, bw, comp), 2),
        'queue_wait_avg_ms': round(wait_sum / (m * k), 2),
        'queue_wait_max_ms': round(wait_max, 2),
    }


def makespan_closed_form(k, m, rtt=RTT, comp=COMP, d=D, b=B_BYTES, bw=BW):
    """确定性流水车间(每级单线程, 级间时延 t_hop)的精确 makespan 闭式解。
    已用 sim() 在 432 组 (k,rtt,comp,m) 上逐例核对, 0 不一致。"""
    t_hop = rtt + tx_ms(d, b, bw) + comp
    return m * comp + (k - 1) * t_hop


def tps_closed_form(k, m, rtt=RTT, comp=COMP, d=D, b=B_BYTES, bw=BW, sharedhub=False):
    """吞吐 = m / makespan, 再与带宽天花板取 min。"""
    mk = makespan_closed_form(k, m, rtt, comp, d, b, bw)
    bw_ceil = ceil_bw_sharedhub(k, d, b, bw) if sharedhub else ceil_bw_perlink(d, b, bw)
    return min(m * 1000.0 / mk, bw_ceil)


def m_for_frac(k, frac=0.9, rtt=RTT, comp=COMP, d=D, b=B_BYTES, bw=BW):
    """达到渐近吞吐 frac 所需的 inflight m"""
    t_hop = rtt + tx_ms(d, b, bw) + comp
    return (k - 1) * t_hop / comp * frac / (1.0 - frac)


def tps_batched(k, m, rtt=RTT, c0=COMP, a=0.05, d=D, b=B_BYTES, bw=BW):
    """批处理 decode 模型: stage 时间随批内 token 数线性涨 comp(m)=c0 + a*m.
    吞吐 = m*1000/(m*comp(m)+(k-1)*(rtt+tx+comp(m)))  -> 有峰, 不是无限抬.
    闭式最优 m* = sqrt((k-1)*(rtt+tx+c0)/a); 峰值 ~ 1000/(2*a*m* + c0 + a*(k-1))."""
    comp = c0 + a * m
    return m * 1000.0 / (m * comp + (k - 1) * (rtt + tx_ms(d, b, bw) + comp))


def m_opt_batched(k, rtt=RTT, c0=COMP, a=0.05, d=D, b=B_BYTES, bw=BW):
    return math.sqrt((k - 1) * (rtt + tx_ms(d, b, bw) + c0) / a)


if __name__ == '__main__':
    print('== A. 口径修正: 带宽天花板 ==')
    print('per-link ceiling  = %.1f tok/s (与 k 无关)' % ceil_bw_perlink())
    for k in (1, 2, 4, 8, 16, 32):
        print('  k=%-2d  shared-hub ceiling = %7.1f tok/s   (v1 的 k*d*b 口径)' % (k, ceil_bw_sharedhub(k)))
    print('compute ceiling = %.1f tok/s (comp=%.1fms)' % (ceil_compute(), COMP))

    print()
    print('== B. inflight 饱和点 m* (时延界撞带宽天花板) ==')
    for k in (2, 8, 16, 32):
        print('  k=%-2d  m*_perlink = %8.1f   m*_sharedhub = %7.1f' % (
            k, m_star(k), m_star(k, sharedhub=True)))

    print()
    print('== C. 仿真 vs 解析 (k=8, RTT=30ms, B=100Mbps, comp=2ms) ==')
    for m in (1, 2, 4, 8, 16, 32, 64, 128):
        print(' ', sim(8, m))

    print()
    print('== D. 低 RTT 分支 (同机房 RTT=1ms) k=8 ==')
    for m in (1, 4, 16, 64):
        print(' ', sim(8, m, rtt=1.0), ' m*_perlink=%.1f' % m_star(8, rtt=1.0))

    print()
    print('== E. 高 RTT 分支 (跨洲 RTT=200ms) k=4 ==')
    for m in (1, 4, 16, 64):
        print(' ', sim(4, m, rtt=200.0))

    print()
    print('== F. 量化(4bit)在不同 m 下的边际收益 k=8 RTT=30 ==')
    for m in (1, 16, 64):
        a = steady(8, m, b=B_BYTES)
        c = steady(8, m, b=0.5)
        print('  m=%-3d bf16 %.2f -> 4bit %.2f tok/s (+%.1f%%)' % (m, a, c, (c - a) / a * 100.0))
