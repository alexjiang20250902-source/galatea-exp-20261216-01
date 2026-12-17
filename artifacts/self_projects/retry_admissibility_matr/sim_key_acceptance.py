"""sim_key_acceptance.py (stage 4): what if the server does NOT honor the idempotency key?

Stage 3 showed `durable_key` reaches 0.00 DUP *provided* the server dedups on the key.
That premise is untestable from the paper abstract. This script relaxes it:
  k = P(server honors the key)  -> dedup works ; (1-k) -> retry behaves like a plain retry
  ttl = prob the key is still live when the retry fires (key expiry branch)
Also adds hybrid: verify -> settle -> retry-with-key (both levers at once).
Toy model, priors ASSUMED, LCG, no I/O.
"""
M = (1 << 31) - 1


class R:
    def __init__(s, seed=20261217): s.s = seed
    def roll(s, n):
        s.s = (1103515245 * s.s + 12345) & M
        return (s.s >> 7) % n


P_OK, P_PRE, P_APP, P_NOT, P_FLY = 44, 15, 13, 6, 9
P_ROK, P_VER, P_SET = 70, 60, 50
C_ACK, Q_LATE = 40, 50
IDEM = ("read", "idem_write", "keyed_write", "cond_write")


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
    """k_accept: % chance server honors the idempotency key (only for durable_key/hybrid).
       ttl: % chance the key is still valid at retry time (needs k_accept AND ttl)."""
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
            elif policy == "matrix_v2": act = "retry" if idem else ("vs" if ver else "stop")
            elif policy == "hybrid": act = "retry" if idem else ("vs" if ver else "stop")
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
        if ghost and r.roll(100) < q_late:            # unresolved ghost lands late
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


def main():
    base = {}
    for p in ("always_retry", "never_retry", "matrix_v2", "durable_key", "hybrid"):
        base[p] = run(p); print("%-12s applied %5.2f conf %5.2f DUP %5.2f calls %.3f"
                                % (p, base[p][0], base[p][1], base[p][2], base[p][3]))
    print("=== k_accept sweep: does the server honor the key? ===")
    print("k%   durable_key DUP/conf   hybrid DUP/conf    matrix_v2 DUP/conf")
    curve = {}
    for k in (0, 10, 25, 50, 75, 90, 100):
        d = run("durable_key", k_accept=k); h = run("hybrid", k_accept=k); v = base["matrix_v2"]
        curve[k] = d
        print("%3d  %5.2f / %5.2f        %5.2f / %5.2f     %5.2f / %5.2f"
              % (k, d[2], d[1], h[2], h[1], v[2], v[1]))
    print("=== TTL sweep (key expires before retry) at k=100 ===")
    for t in (100, 75, 50, 25, 0):
        d = run("durable_key", ttl=t); h = run("hybrid", ttl=t)
        print("ttl %3d -> durable_key DUP %5.2f conf %5.2f | hybrid DUP %5.2f conf %5.2f"
              % (t, d[2], d[1], h[2], h[1]))
    print("=== crossover: smallest k where durable_key DUP <= matrix_v2 DUP ===")
    v2dup = base["matrix_v2"][2]
    kstar = None
    for k in range(0, 101, 5):
        if run("durable_key", k_accept=k)[2] <= v2dup:
            kstar = k; break
    print("matrix_v2 DUP=%.2f ; durable_key wins for k >= %s%%" % (v2dup, kstar))
    # assertions
    assert base["durable_key"][2] == 0.0
    d0 = run("durable_key", k_accept=0)[2]
    assert abs(d0 - base["always_retry"][2]) < 0.3, \
        "k=0 should statistically collapse to always_retry, got %s vs %s" % (d0, base["always_retry"][2])
    assert run("durable_key", k_accept=50)[2] > 0
    assert run("hybrid", k_accept=50)[2] <= run("durable_key", k_accept=50)[2] + 1e-9
    assert kstar is not None and 0 < kstar <= 100
    print("OK: assertions passed; k* =", kstar)


if __name__ == "__main__":
    main()
