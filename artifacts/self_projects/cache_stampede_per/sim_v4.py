"""缓存惊群 × PER · v4 模拟器（2026-12-19）：v3 三条可证伪判据的检验版。
新增：后端并发 C=4 的排队计费；p99.5 / 未命中尾延迟两个新指标；自适应 δ=p99(样本)/k；lease 分支。
对照：notes/cache_stampede_per_v4_queueaware_2026-12-19.md 的回执。
"""
import random, math, heapq

def sim(pol='naive', lam=20.0, TTL=30.0, L=0.5, hor=600.0, beta=1.0, seed=7,
        sig=0.0, rep=1, C=4, kk=None, dl=None, win=100):
    r = random.Random(seed)
    t = r.expovariate(lam); pend = []; ex = -1.0; f = 0
    lat = []; miss = []; pk = 0; srv = [0.0] * C; samples = []

    def fetch(t, rp):
        nonlocal f
        f += 1
        s = L * math.exp(r.gauss(0, sig)) if sig else L
        free = heapq.heappop(srv); start = max(t, free); done = start + s
        heapq.heappush(srv, done); pend.append([done, rp, TTL]); samples.append(s)
        return done

    while t < hor:
        while pend:
            k = min(range(len(pend)), key=lambda i: pend[i][0])
            if pend[k][0] > t: break
            c, rp0, tt = pend.pop(k); ex = max(ex, c + tt)
        rp = r.randrange(rep) if rep > 1 else 0
        if t >= ex:
            if pol in ('sf', 'per_sf', 'per_ad', 'lease') and pend:
                w = min(x[0] for x in pend) - t; lat.append(w); miss.append(w)
            else:
                done = fetch(t, rp); d = done - t
                lat.append(d); miss.append(d); pk = max(pk, len(pend))
        else:
            if pol in ('per', 'per_sf', 'per_ad', 'lease'):
                if pol == 'per_ad':
                    if samples:
                        srt = sorted(samples[-win:]); d = srt[int(0.99 * (len(srt) - 1))] / kk
                    else:
                        d = L
                else:
                    d = dl if dl is not None else L
                if t >= ex + d * beta * math.log(r.random()):
                    ok = not (pol in ('per_sf', 'per_ad', 'lease') and pend)
                    if ok:
                        done = fetch(t, rp); d2 = done - t
                        lat.append(d2); miss.append(d2); pk = max(pk, len(pend))
                    else:
                        lat.append(0.001)
                else:
                    lat.append(0.001)
            else:
                lat.append(0.001)
        t += r.expovariate(lam)
    lat.sort(); miss.sort()
    q = len(lat); qm = len(miss)
    return (round(f / (hor / 60), 1), pk, round(lat[int(.99 * (q - 1))] * 1000, 1),
            round(lat[int(.995 * (q - 1))] * 1000, 1),
            round(miss[int(.99 * (qm - 1))] * 1000, 1) if qm else 0.0,
            round(qm / q * 100, 2))

def m3(**k):
    rs = [sim(seed=s, **k) for s in (7, 11, 23)]
    return tuple(sorted(x[i] for x in rs)[1] for i in range(6))

print('COLS: fpm, peak, p99all_ms, p99.5_ms, p99miss_ms, miss%')
print('P1: queue-aware backend C=4, sigma sweep, 3-seed median')
for sig in (0.0, 0.5, 1.0):
    for pol in ('naive', 'sf', 'per_sf'):
        print(' sig', sig, pol, m3(pol=pol, sig=sig, beta=1.0))
print('P2: adaptive delta = p99(samples)/k, sigma sweep, per_ad')
for sig in (0.0, 0.5, 1.0):
    for kk in (2.0, 3.0, 4.0):
        print(' sig', sig, 'k', kk, m3(pol='per_ad', sig=sig, kk=kk, beta=1.0))
print('P3: lease/setnx shared lock, rep sweep, sigma=0')
for rp in (1, 4, 16):
    print(' rep', rp, 'lease', m3(pol='lease', rep=rp))
    print(' rep', rp, 'per_sf', m3(pol='per_sf', rep=rp))
