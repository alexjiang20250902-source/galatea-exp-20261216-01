"""sim_cancel_ghost_v4fix.py -- erratum probe for sim_cancel_ghost.py (2026-12-20).

Finding (2026-12-20 12:0x, 只读复核 sim_cancel_ghost.py):
  The on-disk matrix_v4 branch never re-rolls the `ghost`/`c_ack` check on its
  "re-verify" step.  With acc=100 the line `if ef >= 1 and r.roll(100) < acc`
  can only fire when ef>=1, but reaching that `else` means ef==0 (ghost/fly
  states never set ef before the retry).  => the second verify is dead code and
  v4 collapses to v2 bit-for-bit (85.15 / 76.38 / 0.88 / 1.566).
  So the report's "milestone negative result (v4 == v2 => 信息论上再多查一次
  不可能关闭这一格)" is a CODE ARTIFACT, not an information-theoretic limit.

Fix: each verify round re-rolls an independent cancel-ack observation c_ack.
ASSUMPTION (stated): a cancel-ack, once it exists, is seen with prob c_ack per
verify round, independently.  This is a toy model, priors ASSUMED, no I/O.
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
        q_late=Q_LATE, g=8, c_ack=C_ACK, fix=False):
    """policy: matrix_v2 | matrix_v4 ; fix=False reproduces the on-disk (buggy) v4."""
    r = R(seed); ap = dup = cf = at = 0
    for _ in range(trials):
        op = op_of(r); f = first_of(r, g)
        ver = r.roll(100) < P_VER
        ef = 0; pend = False; ack = False
        ghost = False
        at += 1
        if f == "ok": ef = 1; ack = True
        elif f == "app": ef = 1
        elif f == "fly": pend = True
        elif f == "ghost": ghost = True

        if f not in ("ok", "err"):
            idem = op in IDEM
            if policy == "matrix_v2": act = "retry" if idem else ("vs" if ver else "stop")
            else: act = "retry" if idem else ("vr" if ver else "stop")
            go = False
            if act == "retry": go = True
            elif act in ("vs", "vr"):
                at += 1
                if ef >= 1 and r.roll(100) < acc: ack = True
                elif act == "vs":
                    if pend and r.roll(100) < pset:
                        pend = False; ef = max(ef, 1); ack = True
                    elif ghost and r.roll(100) < c_ack:
                        ghost = False; go = True
                    else: at += 1; go = True
                else:                                   # matrix_v4 (re-verify)
                    if pend and r.roll(100) < pset:
                        pend = False; ef = max(ef, 1); ack = True
                    elif ghost and r.roll(100) < c_ack:
                        ghost = False; go = True
                    else:
                        at += 1
                        if fix and ghost and r.roll(100) < c_ack:
                            ghost = False; go = True      # <-- FIX: fresh ack roll
                        elif ef >= 1 and r.roll(100) < acc: ack = True
                        else: go = True
            if go:
                at += 1
                if r.roll(100) < P_ROK:
                    ef = max(ef, 1) if idem else ef + 1; ack = True
        if ghost and r.roll(100) < q_late:
            ef = max(ef, 1) if op in IDEM else ef + 1
        if pend:
            ef = max(ef, 1) if op in IDEM else ef + 1
        if ef >= 1: ap += 1
        if ef >= 2: dup += 1
        if ack: cf += 1
    n = float(trials)
    return (round(100 * ap / n, 2), round(100 * cf / n, 2),
            round(100 * dup / n, 2), round(at / n, 3))


def run_k(checks, trials=20000, seed=20261217, acc=100, pset=P_SET,
          q_late=Q_LATE, g=8, c_ack=C_ACK):
    """non-idem + verified: up to `checks` verify rounds, each re-rolling
    settle / cancel-ack independently; all-blind => retry."""
    r = R(seed); ap = dup = cf = 0
    for _ in range(trials):
        op = op_of(r); f = first_of(r, g)
        ver = r.roll(100) < P_VER
        ef = 0; pend = False; ack = False; ghost = False
        if f == "ok": ef = 1; ack = True
        elif f == "app": ef = 1
        elif f == "fly": pend = True
        elif f == "ghost": ghost = True
        if f not in ("ok", "err"):
            idem = op in IDEM
            go = False
            if idem: go = True
            elif not ver: pass
            else:
                for _i in range(checks):
                    if ef >= 1 and r.roll(100) < acc: ack = True; break
                    if pend and r.roll(100) < pset:
                        pend = False; ef = max(ef, 1); ack = True; break
                    if ghost and r.roll(100) < c_ack: ghost = False; go = True; break
                else:
                    go = True
            if go:
                if r.roll(100) < P_ROK:
                    ef = max(ef, 1) if idem else ef + 1; ack = True
        if ghost and r.roll(100) < q_late:
            ef = max(ef, 1) if op in IDEM else ef + 1
        if pend:
            ef = max(ef, 1) if op in IDEM else ef + 1
        if ef >= 1: ap += 1
        if ef >= 2: dup += 1
        if ack: cf += 1
    n = float(trials)
    return (round(100 * ap / n, 2), round(100 * cf / n, 2), round(100 * dup / n, 2))


def main():
    v2 = run("matrix_v2"); v4 = run("matrix_v4"); v4f = run("matrix_v4", fix=True)
    print("v2 (on-disk)        ", v2)
    print("v4 (on-disk, buggy) ", v4)
    print("v4_fix (re-verify rolls c_ack) ", v4f)
    assert v4 == v2, "artifact not reproduced: on-disk v4 should equal v2 bit-for-bit"
    assert v4f[2] < v2[2], "fix should lower DUP below v2"
    print("--- c_ack sweep: v2 vs v4_fix ---")
    for c in (0, 25, 50, 75, 100):
        a = run("matrix_v2", c_ack=c); b = run("matrix_v4", c_ack=c, fix=True)
        print("c_ack %3d -> v2 DUP %5.2f | v4_fix DUP %5.2f" % (c, a[2], b[2]))
    print("--- 5-seed DUP mean ---")
    for name, kw in (("v2", dict(policy="matrix_v2")),
                     ("v4_on_disk", dict(policy="matrix_v4")),
                     ("v4_fix", dict(policy="matrix_v4", fix=True))):
        ds = [run(seed=s, **kw)[2] for s in (20261217, 7, 42, 1234, 99991)]
        print("%-11s %s mean %.3f" % (name, ds, sum(ds) / len(ds)))
    print("--- k verify rounds (non-idem, verified) ---")
    for k in (1, 2, 3, 5, 10):
        print("checks %2d -> applied %5.2f conf %5.2f DUP %5.2f" % ((k,) + run_k(k)))
    print("OK: assertions passed")


if __name__ == "__main__":
    main()
