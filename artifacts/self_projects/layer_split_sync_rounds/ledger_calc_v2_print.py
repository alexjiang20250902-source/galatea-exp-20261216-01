"""v2 摘要打印（自包含，紧凑行，防 stdout 截断）"""

D = 8192
RTT = 30.0
BW = 100.0
COMP = 2.0


def tx_ms(b=2.0, d=D, bw=BW):
    return d * b * 8.0 / (bw * 1e6) * 1000.0


def t_ms(k, rtt=RTT, b=2.0, comp=COMP):
    return k * (rtt + tx_ms(b) + comp)


def steady(k, m, rtt=RTT, b=2.0, comp=COMP):
    lat = m * 1000.0 / t_ms(k, rtt, b, comp)
    bw_perlink = BW * 1e6 / 8.0 / (D * b)
    return min(lat, bw_perlink, 1000.0 / comp)


def sim(k, m, rtt=RTT, b=2.0, comp=COMP):
    net = rtt + tx_ms(b)
    busy = [0.0] * k
    fin = []
    ws = 0.0
    wm = 0.0
    for _ in range(m):
        t = 0.0
        for s in range(k):
            arr = t if s == 0 else t + net
            st = arr if arr > busy[s] else busy[s]
            w = st - arr
            ws += w
            if w > wm:
                wm = w
            busy[s] = st + comp
            t = busy[s]
        fin.append(t)
    mk = max(fin)
    return (round(m * 1000.0 / mk, 2), round(mk, 1), round(ws / (m * k), 2), round(wm, 1))


def row(k, m, rtt, b=2.0):
    a, mk, qa, qm = sim(k, m, rtt, b)
    return 'k=%2d m=%-4d rtt=%-5s sim=%7.2f analytic=%7.2f qavg=%6.2f qmax=%6.1f mk=%7.1f' % (
        k, m, rtt, a, steady(k, m, rtt, b), qa, qm, mk)


print('C1 rtt=30 k=8')
for m in (1, 2, 4, 8, 16, 32, 64, 128, 256):
    print(row(8, m, 30))
print('C2 rtt=1 k=8')
for m in (1, 4, 16, 64, 128, 256):
    print(row(8, m, 1))
print('C3 rtt=200 k=4')
for m in (1, 4, 16, 64, 128):
    print(row(4, m, 200))
print('C4 k sweep rtt=30 m=32')
for k in (1, 2, 4, 8, 16, 32):
    print(row(k, 32, 30))
print('C5 4bit vs bf16 sim k=8 rtt=30')
for m in (1, 16, 64):
    x = sim(8, m, 30, 2.0)[0]
    y = sim(8, m, 30, 0.5)[0]
    print('m=%-3d bf16=%7.2f 4bit=%7.2f gain=%+6.1f%%' % (m, x, y, (y - x) / x * 100.0))
print('perlink ceil=%.1f  compute ceil=%.1f  tx_bf16=%.3f ms  t_tok(k=8)=%.1f ms' % (
    BW * 1e6 / 8.0 / (D * 2.0), 1000.0 / COMP, tx_ms(), t_ms(8)))
