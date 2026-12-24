"""v10: 闭环 S 条自回归流 + 逐级批处理(CB) —— 修正版离散事件模拟
每级: FIFO; 批在 (凑满 bs) 或 (窗口 W 到期) 时关闭; 服务时延 = RTT + c0 + PER*cnt
     PER = TX + a = 1.361ms (v8 修正: 跨级载荷随批大小线性增长)
闭式对照(同步锁步, 每步所有 S 条流一起过 k 级):
     step = k*(RTT+c0+PER*S) -> tps = S*1000/step, ITL = step
流水线(各级独立, 不同流错峰):
     tps = S*1000/(RTT+c0+PER*S) (与 k 无关),  ITL = k*(RTT+c0+PER*S)
"""
import heapq

D, B, BW, C0, A = 8192, 2.0, 100.0, 2.0, 0.05
TX = D * B * 8.0 / (BW * 1e6) * 1000.0
PER = TX + A


def sim(S, k, rtt, bs, W, n_steps=60):
    svc = rtt + C0
    pend = [[] for _ in range(k)]
    free = [0.0] * k
    alarm = [None] * k
    heap = []
    for s in range(S):
        heapq.heappush(heap, (0.0, 0, 0, s))
    arr = [[] for _ in range(S)]
    target = S * n_steps
    done = 0
    guard = 0
    while heap and done < target and guard < 4000000:
        guard += 1
        t, kind, st, sr = heapq.heappop(heap)
        if kind == 1 and alarm[st] != t:
            continue                      # 过期的窗口闹钟
        if kind == 0:
            pend[st].append(sr)
        if pend[st] and (len(pend[st]) >= bs or kind == 1):
            batch = pend[st][:bs]
            pend[st] = pend[st][len(batch):]
            fin = max(free[st], t) + svc + PER * len(batch)
            free[st] = fin
            if st + 1 < k:
                for s2 in batch:
                    heapq.heappush(heap, (fin, 0, st + 1, s2))
            else:
                for s2 in batch:
                    arr[s2].append(fin)
                    done += 1
                    if len(arr[s2]) < n_steps:
                        heapq.heappush(heap, (fin, 0, 0, s2))
            if pend[st]:
                if alarm[st] is None or alarm[st] < t + W:
                    alarm[st] = t + W
                    heapq.heappush(heap, (t + W, 1, st, -1))
            else:
                alarm[st] = None
        else:
            if kind == 0 and alarm[st] is None:
                alarm[st] = t + W
                heapq.heappush(heap, (t + W, 1, st, -1))
    allfin = [x for a in arr for x in a]
    span = max(allfin) - min(allfin)
    tps = done * 1000.0 / span if span > 0 else 0
    gaps = []
    for a in arr:
        a2 = sorted(a)
        gaps += [a2[i + 1] - a2[i] for i in range(len(a2) - 1)]
    gaps.sort()
    itl = gaps[len(gaps) // 2] if gaps else 0
    p95 = gaps[int(len(gaps) * 0.95)] if gaps else 0
    return tps, itl, p95


print('TX=%.3f PER=%.4f CEIL(bs->inf)=%.1f tok/s' % (TX, PER, 1000.0 / PER))
print('== 闭环 S 条流, k=2, bs=S, W=0.5 ==')
for S in (1, 4, 8, 16, 32, 64):
    tps, itl, p95 = sim(S, 2, 30.0, S, 0.5, n_steps=40)
    closed = S * 1000.0 / (2 * (30 + C0 + PER * S))
    print('S=%3d -> sim tps=%7.1f ITL=%7.1f p95=%7.1f | lockstep closed=%.1f itl=%.1f'
          % (S, tps, itl, p95, closed, 2 * (30 + C0 + PER * S)))
print('== 固定 S=16, bs=16, W=0.5, 扫 k ==')
for k in (1, 2, 4, 8):
    tps, itl, p95 = sim(16, k, 30.0, 16, 0.5, n_steps=40)
    print('k=%2d -> sim tps=%7.1f ITL=%7.1f p95=%7.1f | lockstep=%.1f'
          % (k, tps, itl, p95, 16 * 1000.0 / (k * (30 + C0 + PER * 16))))
print('== 小 bs 场景: S=64 但 bs=4 (每级只凑 4 个) ==')
for k in (1, 2, 4, 8):
    tps, itl, p95 = sim(64, k, 30.0, 4, 0.5, n_steps=12)
    print('k=%2d -> tps=%7.1f ITL=%7.1f' % (k, tps, itl))
