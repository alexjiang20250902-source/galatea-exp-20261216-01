"""自包含汇总版（不 import sim，AST 沙箱可跑）。"""

import random
import math


def sim(policy, lam=20.0, TTL=30.0, L=0.05, horizon=2000.0, beta=1.0, delta=1.0, seed=7):
    rnd = random.Random(seed)
    next_arr = rnd.expovariate(lam)
    pending = []
    expiry = -1.0
    fetches = early = nreq = 0
    lats = []
    peak = 0
    while next_arr < horizon:
        t = next_arr
        while pending and min(pending) <= t:
            c = min(pending); pending.remove(c); expiry = max(expiry, c + TTL)
        nreq += 1
        next_arr = t + rnd.expovariate(lam)
        if t >= expiry:
            if policy in ('sf', 'per_sf') and pending:
                lats.append(min(pending) - t)
            else:
                fetches += 1; pending.append(t + L); peak = max(peak, len(pending)); lats.append(L)
            continue
        trig = False
        if policy in ('per', 'per_sf'):
            u = rnd.random()
            if t >= expiry + delta * beta * math.log(u):
                trig = True
        if trig:
            early += 1
            if policy == 'per_sf':
                if not pending:
                    fetches += 1; pending.append(t + L); peak = max(peak, len(pending))
            else:
                fetches += 1; pending.append(t + L); peak = max(peak, len(pending))
        lats.append(0.001)
    lats.sort(); n = len(lats)
    return (policy, lam, L, beta, fetches, round(fetches / (horizon / 60.0), 1), peak,
            round(lats[int(0.99 * (n - 1))] * 1000, 1), round(lats[-1] * 1000, 1), early)


out = []
for L in (0.05, 0.5, 2.0):
    for p in ('naive', 'sf', 'per', 'per_sf'):
        out.append(sim(p, L=L))
for b in (0.25, 1.0, 4.0):
    out.append(sim('per_sf', beta=b, L=0.5))
    out.append(sim('per', beta=b, L=0.5))
for lam in (2.0, 200.0):
    for p in ('naive', 'sf', 'per_sf'):
        out.append(sim(p, lam=lam, L=0.5))

print('pol lam L beta f fpm peak p99 max early')
for r in out:
    print('%s %g %g %g f=%d fpm=%s pk=%d p99=%s max=%s e=%d' % r)
