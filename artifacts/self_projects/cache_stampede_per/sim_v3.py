import random, math

def sim(pol='naive', lam=20.0, TTL=30.0, L=0.5, hor=600.0, beta=1.0, seed=7,
        sig=0.0, jit=0.0, rep=1, dl=None):
    r = random.Random(seed); d = dl or L
    t = r.expovariate(lam); pend = []; ex = -1.0; f = 0; lat = []; pk = 0
    while t < hor:
        while pend:
            k = min(range(len(pend)), key=lambda i: pend[i][0])
            if pend[k][0] > t: break
            c, p, tt = pend.pop(k); ex = max(ex, c + tt)
        rp = r.randrange(rep) if rep > 1 else 0
        if t >= ex:
            w = None
            if pol in ('sf', 'per_sf') and pend: w = min(x[0] for x in pend) - t
            if pol == 'per_rf':
                q = [x[0] for x in pend if x[1] == rp]
                if q: w = min(q) - t
            if w is None:
                f += 1; s = L * math.exp(r.gauss(0, sig)) if sig else L
                pend.append([t + s, rp, TTL * (1 - jit * r.random())]); pk = max(pk, len(pend)); lat.append(s)
            else: lat.append(w)
        else:
            if pol in ('per', 'per_sf', 'per_rf') and t >= ex + d * beta * math.log(r.random()):
                ok = not (pol == 'per_sf' and pend) and not (pol == 'per_rf' and any(x[1] == rp for x in pend))
                if ok:
                    f += 1; s = L * math.exp(r.gauss(0, sig)) if sig else L
                    pend.append([t + s, rp, TTL * (1 - jit * r.random())]); pk = max(pk, len(pend))
            lat.append(0.001)
        t += r.expovariate(lam)
    lat.sort(); q = len(lat)
    return f / (hor / 60), pk, round(lat[int(.99 * (q - 1))] * 1000, 1)

def m3(**k):
    rs = [sim(seed=s, **k) for s in (7, 11, 23)]
    return tuple(sorted(x[i] for x in rs)[1] for i in range(3))

print('A. lognormal sigma, pol -> (fpm, peak, p99ms)   [3-seed median]')
for sig in (0.0, 0.5, 1.0):
    for pol in ('naive', 'sf', 'per_sf'):
        print(' sig', sig, pol, m3(pol=pol, sig=sig, beta=1.0))
print('B. sig=1.0, per_sf, beta sweep, dl=L=0.5')
for b in (0.25, 1.0, 4.0):
    print(' beta', b, m3(pol='per_sf', sig=1.0, beta=b))
print('B2. sig=1.0, per_sf, dl=L*p99ratio(5.1)')
for b in (0.25, 1.0, 4.0):
    print(' beta', b, m3(pol='per_sf', sig=1.0, beta=b, dl=0.5 * math.exp(2.326)))
print('D. jitter, naive, sig=0 (does jitter break the stampede?)')
for j in (0.0, 0.1, 0.3):
    print(' jit', j, m3(pol='naive', jit=j))
print('E. per_rf replicas (no shared lock), sig=0, beta=1')
for rp in (1, 4, 16):
    print(' rep', rp, m3(pol='per_rf', rep=rp))
print('F. seed7-only check, const L=0.5')
for pol in ('naive', 'sf', 'per_sf'):
    print(' ', pol, sim(pol=pol, seed=7))
