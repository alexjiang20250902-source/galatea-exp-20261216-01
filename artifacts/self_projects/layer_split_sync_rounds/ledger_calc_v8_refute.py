"""v8: 第三次自我证伪 —— 批量 decode 的跨级载荷随批大小线性增长 (tx 应乘 bs)。
v3/v4/v5 把 tx 当成"每批一次固定 1.311ms" (只算 1 个 token 的激活),
导致天花板公式 min(BWC, 1000/(k*a)) 与那个 k_flip=26.2。

修正后:
    每批 bs 个 token 的跨级载荷 = bs 份激活 => 传输时间 = bs * TX
    单级服务时延  S(bs) = RTT + c0 + (TX + a) * bs         (TX=1.311, a=0.05)
    同步锁步(一次一批):   tps_S(k,bs) = bs*1000 / (k * S(bs))     -> 天花板 1000/(k*(TX+a))
    异步连续批(每级独立): tps_A      = bs*1000 / S(bs)            -> 天花板 1000/(TX+a)  (与 k 无关)

关键数: 1000/(TX+a) = 734.8 tok/s;  sync 天花板 = 734.8/k
        bs90(同步) = 9*(RTT+c0)/(TX+a),  与 k 无关 (k 在分子分母对消)
"""
D, B, BW, C0, A = 8192, 2.0, 100.0, 2.0, 0.05
TX = D * B * 8.0 / (BW * 1e6) * 1000.0
PER = TX + A           # 每 token 的 (传输+计算) 边际成本 ms
CEIL = 1000.0 / PER


def S(bs, rtt):
    return rtt + C0 + PER * bs


def tps_sync(k, bs, rtt):
    return bs * 1000.0 / (k * S(bs, rtt))


def tps_async(bs, rtt):
    return bs * 1000.0 / S(bs, rtt)


print('TX=%.3fms  a=%.2fms  PER=%.4fms  CEIL=1000/PER=%.1f tok/s  (旧"BWC"=%.1f)' % (TX, A, PER, CEIL, BW * 1e6 / 8.0 / (D * B)))
print()
print('== A. 同步锁步天花板 (bs->inf): 734.8/k ==')
for k in (1, 2, 4, 8, 16, 32):
    print('  k=%2d -> ceiling_sync=%7.1f tok/s' % (k, CEIL / k))
print()
print('== B. 异步连续批天花板: 734.8 与 k 无关; 每级 bs 决定爬坡 ==')
for rtt in (1.0, 30.0, 200.0):
    print('  rtt=%5.1f | ' % rtt + ' | '.join('bs=%4d:%.1f' % (bs, tps_async(bs, rtt)) for bs in (1, 4, 16, 64, 256)))
print()
print('== C. bs90 (同步) 闭式 = 9*(RTT+c0)/PER, 与 k 无关 ==')
for rtt in (1.0, 30.0, 200.0):
    print('  rtt=%5.1f -> bs90=%.1f' % (rtt, 9.0 * (rtt + C0) / PER))
print()
print('== D. ITL 墙: 单序列 token 必须走完 k 级, 每级等 S(bs) ==')
print('  ITL(k,bs) = k*(RTT+c0+PER*bs);  k_max(bs=1, RTT=30, ITL=100) = %.2f' % (100.0 / S(1, 30.0)))
for itl in (50.0, 100.0, 250.0, 500.0):
    print('  itl=%4.0f | ' % itl + ' | '.join('rtt=%3.0f k_max(bs=1)=%5.1f' % (rtt, itl / S(1, rtt)) for rtt in (1.0, 30.0, 200.0)))
print()
print('== E. 同步锁步 18 格复算: tps(k,bs) 网格 (rtt=30) ==')
for k in (1, 2, 4, 8):
    print('  k=%d | ' % k + ' | '.join('bs=%4d:%7.1f' % (bs, tps_sync(k, bs, 30.0)) for bs in (4, 16, 64, 256)))
