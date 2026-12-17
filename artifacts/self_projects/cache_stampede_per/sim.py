"""缓存惊群（cache stampede）与概率性提前刷新（PER / XFetch 型）玩具模拟器。

纯 Python（仅 random/math），AST 沙箱可跑。
policy:
  naive  : 无协调（过期瞬间所有并发请求各自回源）
  sf     : 单飞(single-flight)，过期时只有一个回源，其余等它
  per    : 概率提前刷新（无单飞）：命中期内每次请求抽 u~U(0,1)，
           若 t >= expiry - delta*beta*ln(u) 则触发一次提前回源（本条仍读旧值）
  per_sf : 概率提前刷新 + 单飞
假设：Poisson 到达 lam req/s；TTL 秒；源站取数延迟 L 秒（常数）；命中延迟 1ms。
"""

import random
import math


def simulate(policy, lam=20.0, TTL=30.0, L=0.05, horizon=3000.0,
             beta=1.0, delta=1.0, seed=7):
    rnd = random.Random(seed)
    t = 0.0
    next_arr = rnd.expovariate(lam)
    inf = float('inf')
    fetch_done = inf      # 在飞回源完成时刻（单飞下最多一个）
    expiry = 0.0          # 0 表示冷启动空缓存 → 首次请求 miss
    fetches = 0
    early = 0
    nreq = 0
    lats = []
    while next_arr < horizon:
        if fetch_done <= next_arr:
            expiry = fetch_done + TTL
            fetch_done = inf
            continue
        t = next_arr
        nreq += 1
        next_arr = t + rnd.expovariate(lam)

        if t >= expiry:
            # 过期未命中
            if fetch_done < inf:
                # 已有回源在飞 → 等它（单飞）
                lats.append(fetch_done - t)
            else:
                fetches += 1
                fetch_done = t + L
                lats.append(L)
            continue

        # 命中态
        trigger = False
        if policy in ('per', 'per_sf'):
            u = rnd.random()
            thr = expiry - delta * beta * math.log(u)
            if t >= thr:
                trigger = True
        if trigger:
            early += 1
            if policy == 'per_sf':
                if fetch_done == inf:
                    fetches += 1
                    fetch_done = t + L
            else:
                fetches += 1
                fetch_done = t + L
        lats.append(0.001)

    lats.sort()
    n = len(lats)
    return {
        'policy': policy, 'lam': lam, 'L_s': L, 'beta': beta,
        'reqs': nreq, 'fetches': fetches,
        'fetches_per_min': round(fetches / (horizon / 60.0), 1),
        'early_triggers': early,
        'p50_ms': round(lats[int(0.50 * (n - 1))] * 1000, 1),
        'p99_ms': round(lats[int(0.99 * (n - 1))] * 1000, 1),
        'max_ms': round(lats[-1] * 1000, 1),
    }


if __name__ == '__main__':
    print('=== L sweep (lam=20, TTL=30, horizon=3000) ===')
    for L in (0.05, 0.5, 2.0):
        for pol in ('naive', 'sf', 'per', 'per_sf'):
            print(simulate(pol, L=L))
    print('=== beta sweep (per_sf, L=0.05) ===')
    for b in (0.25, 0.5, 1.0, 2.0, 4.0):
        print(simulate('per_sf', beta=b, L=0.05))
    print('=== lam sweep (L=0.05) ===')
    for lam in (2.0, 20.0, 200.0):
        for pol in ('naive', 'sf', 'per_sf'):
            print(simulate(pol, lam=lam, L=0.05))
