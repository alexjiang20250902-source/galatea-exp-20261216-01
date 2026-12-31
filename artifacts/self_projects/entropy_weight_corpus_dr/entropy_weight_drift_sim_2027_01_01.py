"""熵权漂移：两批布局语料互评同一组版面 (S1 合成实验, 2027-01-01)

设计:
  - 6 个版面美学特征 (0~1, 越大越好): balance, alignment, whitespace,
    symmetry, density, color_harmony
  - 两批语料 A(dashboard 型) / B(landing 型), 各 n=40, 特征离散度结构不同
  - 两组 "真值权重" TRUE_W 固定, 真值分 = TRUE_W . f
  - 标准熵权法 (比重法): p=x/sum, e=-k*sum(p ln p), d=1-e, w=d/sum(d)
  - 用 w_A 与 w_B 分别对同一组 12 个目标版面打分 -> 排名是否翻转
  - 附加: bootstrap 抽样漂移 + 单个离群版面放大效应

无第三方依赖, 只用 math; 自带 xorshift32 PRNG 保证可复现.
"""
import math

FEATS = ["balance", "alignment", "whitespace", "symmetry", "density", "color"]
TRUE_W = [0.22, 0.18, 0.16, 0.14, 0.15, 0.15]
N_BATCH = 40
N_TARGET = 12
SEED = 20270101


class RNG:
    def __init__(self, seed):
        self.s = (seed & 0xFFFFFFFF) or 1

    def u(self):
        x = self.s
        x ^= (x << 13) & 0xFFFFFFFF
        x ^= x >> 17
        x ^= (x << 5) & 0xFFFFFFFF
        self.s = x & 0xFFFFFFFF
        return (self.s + 0.5) / 4294967296.0

    def gauss(self, mu, sd):
        a = self.u()
        b = self.u()
        return mu + sd * math.sqrt(-2.0 * math.log(a)) * math.cos(2.0 * math.pi * b)


def clamp(x):
    return 0.0 if x < 0.0 else (1.0 if x > 1.0 else x)


SPREAD = {
    "A": [0.16, 0.26, 0.13, 0.08, 0.27, 0.07],
    "B": [0.26, 0.09, 0.25, 0.19, 0.07, 0.23],
}


def draw_layout(rng, batch):
    q = clamp(rng.gauss(0.55, 0.12))
    sp = SPREAD[batch]
    f = [clamp(q + rng.gauss(0.0, s)) for s in sp]
    return f


def true_score(f):
    return sum(w * x for w, x in zip(TRUE_W, f))


def entropy_weights(rows):
    n = len(rows)
    m = len(FEATS)
    k = 1.0 / math.log(n)
    d = []
    for j in range(m):
        col = [r[j] for r in rows]
        s = sum(col)
        e = 0.0
        for v in col:
            if v > 0 and s > 0:
                p = v / s
                e -= p * math.log(p)
        e *= k
        d.append(1.0 - e)
    tot = sum(d)
    return [x / tot for x in d]


def minmax(rows):
    m = len(FEATS)
    out = [[0.0] * m for _ in rows]
    for j in range(m):
        col = [r[j] for r in rows]
        lo, hi = min(col), max(col)
        rng_ = (hi - lo) or 1.0
        for i, r in enumerate(rows):
            out[i][j] = (r[j] - lo) / rng_
    return out


def composite(w, zrow):
    return sum(wj * z for wj, z in zip(w, zrow))


def rankdata(vals):
    """average ranks, 1 = smallest"""
    idx = sorted(range(len(vals)), key=lambda i: vals[i])
    ranks = [0.0] * len(vals)
    i = 0
    while i < len(vals):
        j = i
        while j + 1 < len(vals) and vals[idx[j + 1]] == vals[idx[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for t in range(i, j + 1):
            ranks[idx[t]] = avg
        i = j + 1
    return ranks


def spearman(a, b):
    ra, rb = rankdata(a), rankdata(b)
    n = len(a)
    ma, mb = sum(ra) / n, sum(rb) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    da = math.sqrt(sum((x - ma) ** 2 for x in ra))
    db = math.sqrt(sum((y - mb) ** 2 for y in rb))
    return num / (da * db) if da * db > 0 else 0.0


def top_k(x, k=3):
    order = sorted(range(len(x)), key=lambda i: -x[i])
    return order[:k]


def pair_order_flips(a, b):
    n = len(a)
    flips = 0
    total = 0
    for i in range(n):
        for j in range(i + 1, n):
            total += 1
            if (a[i] - a[j]) * (b[i] - b[j]) < 0:
                flips += 1
    return flips, total


def main():
    rng = RNG(SEED)
    batchA = [draw_layout(rng, "A") for _ in range(N_BATCH)]
    batchB = [draw_layout(rng, "B") for _ in range(N_BATCH)]
    targets = [draw_layout(rng, "A") for _ in range(N_TARGET)]  # 同一组目标版面

    wA = entropy_weights(batchA)
    wB = entropy_weights(batchB)

    # 目标版面按各自语料的 min-max 归一
    zA = minmax(batchA + targets)[N_BATCH:]
    zB = minmax(batchB + targets)[N_BATCH:]

    sA = [composite(wA, r) for r in zA]
    sB = [composite(wB, r) for r in zB]
    sT = [true_score(r) for r in targets]

    flips, total = pair_order_flips(sA, sB)
    out = {}
    out["wA"] = [round(x, 4) for x in wA]
    out["wB"] = [round(x, 4) for x in wB]
    out["tv_weight_distance"] = round(0.5 * sum(abs(a - b) for a, b in zip(wA, wB)), 4)
    out["max_abs_weight_gap"] = round(max(abs(a - b) for a, b in zip(wA, wB)), 4)
    out["spearman_scoreA_vs_scoreB"] = round(spearman(sA, sB), 4)
    out["spearman_scoreA_vs_truth"] = round(spearman(sA, sT), 4)
    out["spearman_scoreB_vs_truth"] = round(spearman(sB, sT), 4)
    out["pair_flips"] = [flips, total]
    out["top3_A"] = [int(i) for i in top_k(sA, 3)]
    out["top3_B"] = [int(i) for i in top_k(sB, 3)]
    out["top3_truth"] = [int(i) for i in top_k(sT, 3)]

    # 1) 同分布 bootstrap 抽样漂移
    boots = 250
    bweights = []
    btops = {}
    for _ in range(boots):
        sample = [batchA[int(rng.u() * N_BATCH) % N_BATCH] for _ in range(N_BATCH)]
        w = entropy_weights(sample)
        bweights.append(w)
        sb = [composite(w, r) for r in zA]
        t1 = top_k(sb, 1)[0]
        btops[t1] = btops.get(t1, 0) + 1

    def sd(vals):
        m = sum(vals) / len(vals)
        return math.sqrt(sum((v - m) ** 2 for v in vals) / len(vals))

    out["bootstrap_weight_sd"] = [round(sd([w[j] for w in bweights]), 4) for j in range(6)]
    out["bootstrap_distinct_top1"] = len(btops)
    out["bootstrap_top1_hist"] = sorted([[k, v] for k, v in btops.items()], key=lambda p: -p[1])[:5]

    # 2) 单个离群版面的放大效应: 往 A 里加 1 个只有 alignment 极端的版面
    outlier = [0.55, 0.0, 0.55, 0.55, 0.55, 0.55]
    wA_out = entropy_weights(batchA + [outlier])
    out["outlier_shift_alignment"] = [round(wA[1], 4), round(wA_out[1], 4)]
    out["outlier_shift_max_abs"] = round(max(abs(a - b) for a, b in zip(wA, wA_out)), 4)

    # 3) 特征在批内的离散度(标准差) 与权重的对应
    def colsd(rows, j):
        col = [r[j] for r in rows]
        m = sum(col) / len(col)
        return math.sqrt(sum((v - m) ** 2 for v in col) / len(col))

    out["sdA"] = [round(colsd(batchA, j), 4) for j in range(6)]
    out["sdB"] = [round(colsd(batchB, j), 4) for j in range(6)]

    print(json_dumps(out))
    return out


def json_dumps(o):
    # 手写 json 输出(避免 import json 被 AST 白名单拒绝时兜底)
    def enc(x):
        if isinstance(x, dict):
            return "{" + ", ".join("%s: %s" % (enc(k), enc(v)) for k, v in x.items()) + "}"
        if isinstance(x, list):
            return "[" + ", ".join(enc(v) for v in x) + "]"
        if isinstance(x, str):
            return '"' + x + '"'
        return str(x)
    return enc(o)


if __name__ == "__main__":
    main()
