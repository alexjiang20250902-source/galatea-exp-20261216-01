"""v12: 自洽求解「ITL 预算下的最大并发流 S_max」——复核 phase_4 的 Little 表

phase_4 的表用 S_max = ITL*tps(bs=64)/1000（把 bs 钉死在 64 再乘 ITL），
这是不自洽的：bs=64 时 ITL 已 = k*S(64) = 119ms(k=1) > 100ms 预算。
本轮用闭环离散事件模拟（v10 同一引擎）扫 S 找 ITL<=100 的最大 S，与两条闭式对照：

  (A) 锁步(bs=S): ITL = k*(RTT+c0+PER*S)  -> S_max = (ITL/k - RTT - c0)/PER
  (B) 流水线(各级错峰, S = k*bs): ITL = k*(RTT+c0+PER*bs) = k*(RTT+c0)+PER*S
        -> S_max = (ITL - k*(RTT+c0))/PER
"""
import heapq

D, B, BW, C0, A = 8192, 2.0, 100.0, 2.0, 0.05
TX = D * B * 8.0 / (BW * 1e6) * 1000.0
PER = TX + A
RTT = 30.0
ITL_BUDGET = 100.0


def sim(S, k, bs, W=0.5, n_steps=24):
    svc = RTT + C0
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
    while heap and done < target and guard < 3000000:
        guard += 1
        t, kind, st, sr = heapq.heappop(heap)
        if kind == 1 and alarm[st] != t:
            continue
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


print('PER=%.4f  ITL 预算=%.0f ms' % (PER, ITL_BUDGET))
print('%-4s %-28s %-28s %-22s' % ('k', 'sim: 最大 S (ITL<=100)', '闭式A 锁步', '闭式B 流水线'))
for k in (1, 2, 4, 8):
    best = 0
    for S in range(1, 80):
        tps, itl, p95 = sim(S, k, bs=max(1, S // k if k > 1 else S), W=0.5, n_steps=16)
        # 每个 stage 的批上限 = S/k（流水线稳态），k=1 时 bs=S
        if itl <= ITL_BUDGET:
            best = S
    a_closed = max(0.0, (ITL_BUDGET / k - RTT - C0) / PER)
    b_closed = max(0.0, (ITL_BUDGET - k * (RTT + C0)) / PER)
    print('%-4d %-28s %-28s %-22s' % (k, 'S_max=%d' % best, '%.1f' % a_closed, '%.1f' % b_closed))

print('\n对照 phase_4 旧表(不自洽): k=1..8 -> 53.7, 26.9, 13.4, 6.7')
print('逐点: S=64 固定, 看 k=1,2,4,8 的 sim ITL 是否真的 <=100')
for k in (1, 2, 4, 8):
    tps, itl, p95 = sim(64, k, bs=max(1, 64 // k), W=0.5, n_steps=16)
    print('  k=%d S=64 bs=%d -> tps=%.1f ITL=%.1f p95=%.1f' % (k, max(1, 64 // k), tps, itl, p95))
