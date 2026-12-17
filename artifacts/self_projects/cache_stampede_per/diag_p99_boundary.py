import random, math

# 诊断：sigma=1.0 时 naive 的 p99 为什么 = 1.0ms？统计"延迟>1ms 的请求占比"
def diag(sig, seed=7, lam=20.0, TTL=30.0, L=0.5, hor=600.0):
    r = random.Random(seed); t = r.expovariate(lam); pend = []; ex = -1.0
    lat = []; nmiss = 0; n = 0; fetch_L = []
    while t < hor:
        while pend:
            k = min(range(len(pend)), key=lambda i: pend[i][0])
            if pend[k][0] > t: break
            c = pend.pop(k)[0]; ex = max(ex, c + TTL)
        n += 1
        if t >= ex:
            nmiss += 1
            s = L * math.exp(r.gauss(0, sig)) if sig else L
            pend.append([t + s]); lat.append(s); fetch_L.append(s)
        else:
            lat.append(0.001)
        t += r.expovariate(lam)
    lat.sort(); fetch_L.sort()
    return dict(n=n, nmiss=nmiss, miss_frac=round(nmiss / n, 4),
                p99_ms=round(lat[int(.99 * (n - 1))] * 1000, 1),
                top_share=round(nmiss / n * 100, 2),
                L_med=round(fetch_L[len(fetch_L) // 2], 3),
                L_p99=round(fetch_L[int(.99 * (len(fetch_L) - 1))], 2))

for sig in (0.0, 0.5, 1.0):
    print('sigma', sig, diag(sig))
