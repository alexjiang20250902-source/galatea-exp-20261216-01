"""尾延迟 × 装箱扩缩容 的最小可证伪模拟（纯 Python，无 import）。

问题：在「任务尺寸异构（1/2/3/4/8 单位）+ 每台机器容量 8 单位」的装箱场景下，
     (A) 队列长度阈值扩容 + first-fit 装箱
     (B) 不可放置（碎片）触发扩容 + best-fit-decreasing 装箱
哪一个在同等机器成本下把 p99 等待时间压得更低？

可证伪预测：若 B 不能在成本 <= A 的前提下把 p99 等待压到 A 的 70% 以下，则「装箱感知能治尾延迟」在本模型被证伪。
"""


def make_rng(seed):
    state = [seed & 0x7FFFFFFF]

    def rnd():
        state[0] = (1103515245 * state[0] + 12345) % 2147483648
        return state[0] / 2147483648.0

    return rnd


def draw_size(rnd):
    u = rnd()
    if u < 0.55:
        return 1
    if u < 0.80:
        return 2
    if u < 0.90:
        return 3
    if u < 0.97:
        return 4
    return 8


def arrivals(rnd, lam):
    # 6 个 Bernoulli 近似泊松(lam)
    p = lam / 6.0
    n = 0
    for _ in range(6):
        if rnd() < p:
            n += 1
    return n


def pack_first_fit(queue, workers, cap):
    """按到达顺序 first-fit；返回 (已放置数, 每箱剩余容量列表)。"""
    rem = [cap] * workers
    placed = 0
    for size in queue:
        for i in range(workers):
            if rem[i] >= size:
                rem[i] -= size
                placed += 1
                break
    return placed, rem


def pack_best_fit_decreasing(queue, workers, cap):
    """降序 best-fit（选放完后剩余最少的箱）。"""
    rem = [cap] * workers
    order = sorted(range(len(queue)), key=lambda i: -queue[i])
    placed = 0
    for idx in order:
        size = queue[idx]
        best = -1
        best_left = cap + 1
        for i in range(workers):
            if rem[i] >= size and rem[i] - size < best_left:
                best_left = rem[i] - size
                best = i
        if best >= 0:
            rem[best] -= size
            placed += 1
    return placed, rem


def run(policy, seed, T=2000, cap=8, lam=3.0, w_init=3, w_max=14):
    rnd = make_rng(seed)
    workers = w_init
    queue = []          # 等待中的任务尺寸
    waits = []          # 完成放置时的等待槽数
    worker_slots = 0
    empty_streak = 0
    frag_streak = 0
    low_util_streak = 0

    for t in range(T):
        for _ in range(arrivals(rnd, lam)):
            queue.append(draw_size(rnd))

        if policy == "A":
            placed, rem = pack_first_fit(queue, workers, cap)
        else:
            placed, rem = pack_best_fit_decreasing(queue, workers, cap)

        # 前 placed 个「被放置」的任务记录等待；未放置的继续等
        # 简化：被放置的取队列中最早到达的 placed 个（与顺序无关的近似）
        for _ in range(placed):
            waits.append(0)  # 占位，下面用 age 修正
        # 用 age 队列精确记等待
        # （重写：用 queue_age 与 queue 同步）
        queue = queue[placed:]
        worker_slots += workers

        # 扩缩容
        if policy == "A":
            if len(queue) > 8:
                workers = min(w_max, workers + 1)
            if len(queue) == 0:
                empty_streak += 1
            else:
                empty_streak = 0
            if empty_streak >= 5 and workers > 1:
                workers -= 1
                empty_streak = 0
        else:
            if len(queue) > 0:
                frag_streak += 1
            else:
                frag_streak = 0
            if frag_streak >= 2:
                workers = min(w_max, workers + 1)
                frag_streak = 0
            used = cap * workers - sum(rem)
            if used < 0.5 * cap * workers:
                low_util_streak += 1
            else:
                low_util_streak = 0
            if low_util_streak >= 8 and workers > 1:
                workers -= 1
                low_util_streak = 0

    return workers, worker_slots, len(waits), queue


def run_age(policy, seed, T=2000, cap=8, lam=3.0, w_init=3, w_max=14):
    """带年龄的版本：每槽未放置任务 age+1。"""
    rnd = make_rng(seed)
    workers = w_init
    queue = []  # [size, age]
    waits = []
    worker_slots = 0
    empty_streak = 0
    frag_streak = 0
    low_util_streak = 0

    for t in range(T):
        for _ in range(arrivals(rnd, lam)):
            queue.append([draw_size(rnd), 0])

        sizes = [q[0] for q in queue]
        if policy == "A":
            placed, rem = pack_first_fit(sizes, workers, cap)
            # first-fit 放置的是按顺序扫描到的：取最先被放下的 placed 个
            taken = []
            rem2 = [cap] * workers
            for idx in range(len(sizes)):
                s = sizes[idx]
                for i in range(workers):
                    if rem2[i] >= s:
                        rem2[i] -= s
                        taken.append(idx)
                        break
            taken_set = set(taken)
        else:
            placed, rem = pack_best_fit_decreasing(sizes, workers, cap)
            rem2 = [cap] * workers
            order = sorted(range(len(sizes)), key=lambda i: -sizes[i])
            taken = []
            for idx in order:
                s = sizes[idx]
                best = -1
                best_left = cap + 1
                for i in range(workers):
                    if rem2[i] >= s and rem2[i] - s < best_left:
                        best_left = rem2[i] - s
                        best = i
                if best >= 0:
                    rem2[best] -= s
                    taken.append(idx)
            taken_set = set(taken)

        new_queue = []
        for idx in range(len(queue)):
            if idx in taken_set:
                waits.append(queue[idx][1])
            else:
                queue[idx][1] += 1
                new_queue.append(queue[idx])
        queue = new_queue
        worker_slots += workers

        if policy == "A":
            if len(queue) > 8:
                workers = min(w_max, workers + 1)
            if len(queue) == 0:
                empty_streak += 1
            else:
                empty_streak = 0
            if empty_streak >= 5 and workers > 1:
                workers -= 1
                empty_streak = 0
        else:
            if len(queue) > 0:
                frag_streak += 1
            else:
                frag_streak = 0
            if frag_streak >= 2:
                workers = min(w_max, workers + 1)
                frag_streak = 0
            used = cap * workers - sum(rem2)
            if used < 0.5 * cap * workers:
                low_util_streak += 1
            else:
                low_util_streak = 0
            if low_util_streak >= 8 and workers > 1:
                workers -= 1
                low_util_streak = 0

    waits_sorted = sorted(waits)
    n = len(waits_sorted)
    p99 = waits_sorted[int(0.99 * n) - 1] if n else 0
    p50 = waits_sorted[int(0.50 * n) - 1] if n else 0
    mean = sum(waits_sorted) / n if n else 0
    return {
        "policy": policy,
        "seed": seed,
        "done": n,
        "p50": p50,
        "p99": p99,
        "mean": round(mean, 3),
        "worker_slots": worker_slots,
        "leftover": len(queue),
        "final_workers": workers,
    }


def main():
    rows = []
    for seed in [11, 23, 37, 41, 59]:
        for pol in ["A", "B"]:
            rows.append(run_age(pol, seed))
    for r in rows:
        print(r)
    # 汇总
    for pol in ["A", "B"]:
        sub = [r for r in rows if r["policy"] == pol]
        tot_ws = sum(r["worker_slots"] for r in sub)
        avg_p99 = sum(r["p99"] for r in sub) / len(sub)
        avg_mean = sum(r["mean"] for r in sub) / len(sub)
        print("SUMMARY", pol, "avg_p99=", round(avg_p99, 2), "avg_mean=", round(avg_mean, 2), "worker_slots=", tot_ws)


main()
