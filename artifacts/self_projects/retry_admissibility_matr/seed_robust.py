"""seed_robust.py: 5-seed averaging for the key-acceptance sweep. Self-contained (no imports).
Q1: at k_accept=0, is `hybrid` == `matrix_v2` within noise?
Q2: at k_accept=100, is `durable_key` 0.00 DUP across seeds?
Q3: at k_accept=50, does hybrid beat durable_key?
"""
M = (1 << 31) - 1
P_OK, P_PRE, P_APP, P_NOT, P_FLY = 44, 15, 13, 6, 9
P_ROK, P_VER, P_SET = 70, 60, 50
C_ACK, Q_LATE = 40, 50
IDEM = ("read", "idem_write", "keyed_write", "cond_write")
SEEDS = (20261217, 7, 99, 12345, 20260101)


class R:
    def __init__(s, seed): s.s = seed
    def roll(s, n):
        s.s = (1103515245 * s.s + 12345) & M
        return (s.s >> 7) % n


def op_of(r):
    u = r.roll(100)
    if u < 25: return "read"
    if u < 45: return "idem_write"
    if u < 60: return "keyed_write"
    if u < 70: return "cond_write"
    return "nonidem_write"


def first_of(r, g):
    u = r.roll(100)
    for k, v in (("ok", P_OK), ("pre", P_PRE), ("app", P_APP),
                 ("not_", P_NOT), ("fly", P_FLY), ("ghost", g)):
        if u < v: return k
        u -= v
    return "err"


def run(policy, trials=20000, seed=20261217, acc=100, pset=P_SET,
        q_late=Q_LATE, g=8, c_ack=C_ACK, k_accept=100, ttl=100):
    r = R(seed); ap = dup = cf = at = 0
    for _ in range(trials):
        op = op_of(r); f = first_of(r, g)
        ver = r.roll(100) < P_VER
        ef = 0; pend = False; ack = False; ghost = False
        at += 1
        if f == "ok": ef = 1; ack = True
        elif f == "app": ef = 1
        elif f == "fly": pend = True
        elif f == "ghost": ghost = True
        key_live = (r.roll(100) < k_accept) and (r.roll(100) < ttl)

        if f not in ("ok", "err"):
            idem = op in IDEM
            if policy in ("always_retry", "durable_key"): act = "retry"
            elif policy == "never_retry": act = "stop"
            elif policy in ("matrix_v2", "hybrid"): act = "retry" if idem else ("vs" if ver else "stop")
            else: act = "stop"
            go = False
            if act == "retry": go = True
            elif act == "vs":
                at += 1
                if ef >= 1 and r.roll(100) < acc: ack = True
                else:
                    if pend and r.roll(100) < pset:
                        pend = False; ef = max(ef, 1); ack = True
                    elif ghost and r.roll(100) < c_ack:
                        ghost = False; go = True
                    else: at += 1; go = True
            if go:
                at += 1
                if r.roll(100) < P_ROK:
                    dedup = policy in ("durable_key", "hybrid") and key_live
                    if dedup: ef = max(ef, 1); ack = True
                    else: ef = max(ef, 1) if idem else ef + 1; ack = True
        if ghost and r.roll(100) < q_late:
            dedup = policy in ("durable_key", "hybrid") and key_live
            if dedup: ef = max(ef, 1); ack = True
            else: ef = max(ef, 1) if op in IDEM else ef + 1
        if pend:
            dedup = policy in ("durable_key", "hybrid") and key_live
            if dedup: ef = max(ef, 1)
            else: ef = max(ef, 1) if op in IDEM else ef + 1
        if ef >= 1: ap += 1
        if ef >= 2: dup += 1
        if ack: cf += 1
    n = float(trials)
    return (round(100 * ap / n, 2), round(100 * cf / n, 2),
            round(100 * dup / n, 2), round(at / n, 3))


def mean(policy, seeds=SEEDS, **kw):
    rows = [run(policy, seed=sd, **kw) for sd in seeds]
    n = float(len(rows))
    return tuple(round(sum(x[i] for x in rows) / n, 3) for i in range(4))


def main():
    print("5-seed mean DUP:   k=0      k=50     k=100")
    for p in ("always_retry", "never_retry", "matrix_v2", "hybrid", "durable_key"):
        print("%-12s %7.3f  %7.3f  %7.3f"
              % (p, mean(p, k_accept=0)[2], mean(p, k_accept=50)[2], mean(p, k_accept=100)[2]))
    print("full 5-seed rows:")
    for p in ("matrix_v2", "hybrid", "durable_key"):
        for k in (0, 50, 100):
            print("  %-12s k=%3d -> %s" % (p, k, mean(p, k_accept=k)))
    h0 = mean("hybrid", k_accept=0)[2]; v2 = mean("matrix_v2")[2]
    print("hybrid@k=0 vs matrix_v2 DUP: %.3f vs %.3f" % (h0, v2))
    assert all(run("durable_key", seed=sd, k_accept=100)[2] == 0.0 for sd in SEEDS), \
        "durable_key not zero across seeds"
    assert abs(h0 - v2) < 0.10, "hybrid@k=0 should tie matrix_v2 within noise"
    assert mean("hybrid", k_accept=50)[2] < mean("durable_key", k_accept=50)[2], \
        "hybrid should beat durable_key when key acceptance is imperfect"
    print("OK: assertions passed")


if __name__ == "__main__":
    main()
