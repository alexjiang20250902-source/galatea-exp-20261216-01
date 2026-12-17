"""sim_cancel_ghost.py: 4th state -- cancelled in flight, cancel ack never arrives (stage 3).
Toy model, priors ASSUMED, LCG, no I/O.
Policies: always_retry / never_retry / matrix_v1(verify->retry) /
matrix_v2(verify->settle->retry) / matrix_v4(verify->settle->re-verify->retry) /
durable_key(retry with one idempotency key; server dedups -> at most one effect)."""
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
    """states: ok, pre, app, not_, fly, ghost, err(=rest)"""
    u = r.roll(100)
    for k, v in (("ok", P_OK), ("pre", P_PRE), ("app", P_APP),
                 ("not_", P_NOT), ("fly", P_FLY), ("ghost", g)):
        if u < v: return k
        u -= v
    return "err"


def run(policy, trials=20000, seed=20261217, acc=100, pset=P_SET,
        q_late=Q_LATE, g=8, c_ack=C_ACK):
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

        if f not in ("ok", "err"):
            idem = op in IDEM
            if policy in ("always_retry", "durable_key"): act = "retry"
            elif policy == "never_retry": act = "stop"
            elif policy == "matrix_v1": act = "retry" if idem else ("vg" if ver else "stop")
            elif policy == "matrix_v2": act = "retry" if idem else ("vs" if ver else "stop")
            else: act = "retry" if idem else ("vr" if ver else "stop")
            go = False
            if act == "retry": go = True
            elif act in ("vg", "vs", "vr"):
                at += 1
                if ef >= 1 and r.roll(100) < acc: ack = True
                elif act == "vg": go = True
                elif act == "vs":
                    if pend and r.roll(100) < pset:
                        pend = False; ef = max(ef, 1); ack = True
                    elif ghost and r.roll(100) < c_ack:
                        ghost = False; go = True      # cancel ack -> void, safe retry
                    else: at += 1; go = True
                else:
                    if pend and r.roll(100) < pset:
                        pend = False; ef = max(ef, 1); ack = True
                    elif ghost and r.roll(100) < c_ack:
                        ghost = False; go = True
                    else:
                        at += 1
                        if ef >= 1 and r.roll(100) < acc: ack = True
                        else: go = True
            if go:
                at += 1
                if r.roll(100) < P_ROK:
                    if policy == "durable_key": ef = max(ef, 1); ack = True
                    else:
                        ef = max(ef, 1) if idem else ef + 1; ack = True
        if ghost and r.roll(100) < q_late:            # unresolved ghost lands late
            if policy == "durable_key": ef = max(ef, 1); ack = True
            else: ef = max(ef, 1) if op in IDEM else ef + 1
        if pend:
            if policy == "durable_key": ef = max(ef, 1)
            else: ef = max(ef, 1) if op in IDEM else ef + 1
        if ef >= 1: ap += 1
        if ef >= 2: dup += 1
        if ack: cf += 1
    n = float(trials)
    return (round(100 * ap / n, 2), round(100 * cf / n, 2),
            round(100 * dup / n, 2), round(at / n, 3))


def main():
    ps = ["always_retry", "never_retry", "matrix_v1", "matrix_v2", "matrix_v4", "durable_key"]
    print("=== base: ghost=8 c_ack=40 late=50 settle=50 ===")
    res = {}
    for p in ps:
        a, c, d, k = run(p); res[p] = (a, c, d, k)
        print("%-12s applied %5.2f conf %5.2f DUP %5.2f calls %.3f" % (p, a, c, d, k))
    assert res["matrix_v2"][2] > 0, "ghost leak not reproduced"
    assert res["matrix_v4"][2] > 0, "re-verify should NOT close the ghost class"
    assert res["durable_key"][2] == 0.0, "durable key should dedup"
    assert res["durable_key"][1] > res["matrix_v2"][1], "durable key should confirm more"
    print("=== late-land sweep (v2 / v4) ===")
    for q in (0, 25, 50, 75, 100):
        a2 = run("matrix_v2", q_late=q); a4 = run("matrix_v4", q_late=q)
        print("late %3d -> v2 DUP %5.2f conf %5.2f | v4 DUP %5.2f conf %5.2f"
              % (q, a2[2], a2[1], a4[2], a4[1]))
    print("=== cancel-ack visibility sweep (v2) ===")
    for c in (0, 25, 50, 75, 100):
        a2 = run("matrix_v2", c_ack=c)
        print("c_ack %3d -> v2 DUP %5.2f conf %5.2f applied %5.2f" % (c, a2[2], a2[1], a2[0]))
    print("=== ghost prevalence sweep (0 = stage-2 world) ===")
    for gg in (0, 4, 8, 16):
        a2 = run("matrix_v2", g=gg); a4 = run("matrix_v4", g=gg)
        print("ghost %2d -> v2 DUP %5.2f conf %5.2f | v4 DUP %5.2f" % (gg, a2[2], a2[1], a4[2]))
    print("OK: assertions passed")


if __name__ == "__main__":
    main()
