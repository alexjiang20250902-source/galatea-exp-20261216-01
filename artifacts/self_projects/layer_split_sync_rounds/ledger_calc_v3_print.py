"""v3 摘要打印: 同步批量 decode 口径(bs=批内token, k=级数分离), 闭式 vs 扫描, ITL 约束, 抖动尾部"""
import math

D = 8192
BW = 100.0
C0 = 2.0
A = 0.05


def tx(b=2.0):
    return D * b * 8.0 / (BW * 1e6) * 1000.0


def tn(rtt, b=2.0):
    return rtt + tx(b)


def tps(k, bs, rtt, b=2.0, a=A):
    return bs * 1000.0 / (k * (tn(rtt, b) + C0 + a * bs))


def bsstar(k, rtt, b=2.0, a=A):
    return math.sqrt(k * (tn(rtt, b) + C0) / a)


def peak(k, rtt, b=2.0, a=A):
    return 1000.0 / (2.0 * a * bsstar(k, rtt, b, a) + a * k)


def scan(k, rtt, b=2.0, a=A):
    bs, best, bb = 0.5, 0.0, 0.0
    while bs <= 4000.0:
        v = tps(k, bs, rtt, b, a)
        if v > best:
            best, bb = v, bs
        bs *= 1.01
    return bb, best


print('tx_bf16=%.2f ms tn(30)=%.2f' % (tx(), tn(30)))
print('perlink=%.1f compute=%.1f' % (BW * 1e6 / 8.0 / (D * 2.0), 1000.0 / C0))
print('--- S1 扫描 vs 闭式 ---')
for rtt in (1.0, 30.0, 200.0):
    for k in (1, 2, 8, 32, 128):
        bb, bt = scan(k, rtt)
        print('rtt=%-5s k=%3d scan bs*=%.2f tps=%.2f | cl bs*=%.2f pk=%.2f pk*sqrtk=%.1f' % (
            rtt, k, bb, bt, bsstar(k, rtt), peak(k, rtt), peak(k, rtt) * math.sqrt(k)))
print('--- S2 ITL 上限 ---')
for itl in (100.0, 250.0, 1000.0):
    for k in (1, 8, 32):
        room = itl / k - tn(30) - C0
        bs = room / A if room > 0 else 0.0
        print('itl=%-5s k=%2d bs=%7.1f tps=%6.1f' % (itl, k, bs, bs * 1000.0 / itl if bs > 0 else 0.0))
print('--- S3 抖动尾部(乘 ±50%, 2万抽样, 自写LCG) ---')
s = 20261224
for k in (1, 8, 32):
    base = tn(30) + C0 + A * 64.0
    xs = []
    for _ in range(20000):
        t = 0.0
        for _j in range(k):
            s = (s * 1103515245 + 12345) % 2147483648
            t += base * (1.0 + 0.5 * (2.0 * s / 2147483648.0 - 1.0))
        xs.append(t)
    xs.sort()
    mu = sum(xs) / 20000.0
    sd = math.sqrt(sum((x - mu) ** 2 for x in xs) / 20000.0)
    print('k=%2d mean=%.1f sd=%.1f th=%.1f p50=%.1f p95=%.1f p99=%.1f p95/mu=%.2f' % (
        k, mu, sd, base * 0.5 / math.sqrt(3.0) * math.sqrt(k), xs[10000], xs[19000], xs[19800], xs[19000] / mu))
print('--- S4 k=8 单峰检查 rtt=30 ---')
for bs in (4, 16, 64, 128, 256, 512, 1024):
    print('bs=%4d step=%.1f tps=%.1f' % (bs, 8 * (tn(30) + C0 + A * bs), tps(8, bs, 30)))
