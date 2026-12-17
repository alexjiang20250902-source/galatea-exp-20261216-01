"""缓存惊群（cache stampede）与概率性提前刷新（PER / XFetch 型）玩具模拟器 v2。

纯 Python（仅 random/math），AST 沙箱可跑。
修正 v1 两处缺陷：
  1) 阈值符号写反：XFetch 判据为 t >= expiry + delta*beta*ln(u)（ln(u)<0 故阈值在过期前），v1 写成 expiry - ... 导致永不触发。
  2) naive 未真建模「并发回源」：v2 用 pending 完成时刻列表，过期期间每条请求都各自回源。

policy:
  naive  : 无协调，过期后每条请求各自回源（惊群）
  sf     : 单飞，过期后仅一条回源，其余等它
  per    : 概率提前刷新（无单飞）：命中期内每条请求抽 u~U(0,1)，t >= expiry + delta*beta*ln(u) 则提前回源
  per_sf : 概率提前刷新 + 单飞
假设：Poisson 到达 lam req/s；TTL 秒；源站取数延迟 L 秒（常数）；命中延迟 1ms；horizon 秒。
"""

import random
import math


def simulate(policy, lam=20.0, TTL=30.0, L=0.05, horizon=3000.0,
             beta=1.0, delta=1.0, seed=7):
    rnd = random.Random(seed)
    next_arr = rnd.expovariate(lam)
    pending = []          # 在飞回源的完成时刻（未排序也可，取 min）
    expiry = -1.0         # 冷启动空缓存
    fetches = 0
    early = 0
    nreq = 0
    lats = []
    max_inflight = 0
    while next_arr < horizon:
        t = next_arr
        # 先处理所有 <= t 的完成事件
        while pending and min(pending) <= t:
            c = min(pending)
            pending.remove(c)
            expiry = max(expiry, c + TTL)
        nreq += 1
        next_arr = t + rnd.expovariate(lam)

        if t >= expiry:
            # 未命中
            if policy in ('sf', 'per_sf') and pending:
                lats.append(min(pending) - t)
            else:
                fetches += 1
                pending.append(t + L)
                max_inflight = max(max_inflight, len(pending))
                lats.append(L)
            continue

        # 命中态
        trigger = False
        if policy in ('per', 'per_sf'):
            u = rnd.random()
            thr = expiry + delta * beta * math.log(u)   # ln(u)<=0 → 阈值在过期前
            if t >= thr:
                trigger = True
        if trigger:
            early += 1
            if policy == 'per_sf':
                if not pending:
                    fetches += 1
                    pending.append(t + L)
                    max_inflight = max(max_inflight, len(pending))
            else:
                fetches += 1
                pending.append(t + L)
                max_inflight = max(max_inflight, len(pending))
        lats.append(0.001)

    lats.sort()
    n = len(lats)
    return {
        'policy': policy, 'lam': lam, 'L_s': L, 'beta': beta,
        'reqs': nreq, 'fetches': fetches,
        'fetches_per_min': round(fetches / (horizon / 60.0), 1),
        'peak_inflight': max_inflight,
        'early_triggers': early,
        'p50_ms': round(lats[int(0.50 * (n - 1))] * 1000, 1),
        'p99_ms': round(lats[int(0.99 * (n - 1))] * 1000, 1),
        'max_ms': round(lats[-1] * 1000, 1),
    }


if __name__ == '__main__':
    print('=== L sweep (lam=20, TTL=30, horizon=3000, beta=1) ===')
    for L in (0.05, 0.5, 2.0):
        for pol in ('naive', 'sf', 'per', 'per_sf'):
            print(simulate(pol, L=L))
    print('=== beta sweep (per_sf, L=0.05, lam=20) ===')
    for b in (0.25, 0.5, 1.0, 2.0, 4.0):
        print(simulate('per_sf', beta=b, L=0.05))
    print('=== beta sweep (per, no sf, L=0.05, lam=20) ===')
    for b in (0.25, 0.5, 1.0, 2.0, 4.0):
        print(simulate('per', beta=b, L=0.05))
    print('=== lam sweep (L=0.05) ===')
    for lam in (2.0, 20.0, 200.0):
        for pol in ('naive', 'sf', 'per_sf'):
            print(simulate(pol, lam=lam, L=0.05))
