"""Retry-admission policy simulator (toy model, NO external data).

Purpose: test whether an explicit 'retry admission matrix' (decide by failure
mode x operation class x verifiability) beats two naive baselines
(always_retry / never_retry) on duplicate side effects vs task completion.

IMPORTANT: the priors below are ASSUMED (illustrative), not measured from
RetryBench or any benchmark. Pure stdlib, deterministic LCG, no I/O.
"""

MASK = (1 << 31) - 1


class Rng:
    def __init__(self, seed=20261217):
        self.s = seed

    def roll(self, n):
        self.s = (1103515245 * self.s + 12345) & MASK
        return (self.s >> 7) % n


OPS = ["read", "idem_write", "keyed_write", "cond_write", "nonidem_write"]

# assumed priors (percent)
P_OK = 55
P_PRE_KNOWN = 15       # 429 Retry-After / connection refused -> definitely NOT applied
P_AMB_APPLIED = 15     # applied server-side, response lost -> ambiguous
P_AMB_NOT_APPLIED = 10 # timed out before reaching server -> ambiguous
P_CLEAN_ERR = 5        # 4xx invalid -> must not retry
P_RETRY_OK = 70        # retry attempt succeeds (percent)
P_VERIFIABLE = 60      # non-idempotent write is queryable by natural key (percent)


def draw_op(rng):
    u = rng.roll(100)
    if u < 25:
        return "read"
    if u < 45:
        return "idem_write"
    if u < 60:
        return "keyed_write"
    if u < 70:
        return "cond_write"
    return "nonidem_write"


def draw_first(rng):
    u = rng.roll(100)
    if u < P_OK:
        return "ok"
    if u < P_OK + P_PRE_KNOWN:
        return "pre_known"
    if u < P_OK + P_PRE_KNOWN + P_AMB_APPLIED:
        return "amb_applied"
    if u < P_OK + P_PRE_KNOWN + P_AMB_APPLIED + P_AMB_NOT_APPLIED:
        return "amb_not_applied"
    return "clean_err"


IDEMPOTENT = {"read", "idem_write", "keyed_write", "cond_write"}


def decide(policy, op, first, verifiable):
    """Return action: 'stop' | 'retry' | 'verify'"""
    if first == "ok" or first == "clean_err":
        return "stop"
    if first == "pre_known":
        return "retry" if policy != "never_retry" else "stop"
    # ambiguous outcome
    if policy == "always_retry":
        return "retry"
    if policy == "never_retry":
        return "stop"
    if policy == "retry_if_key":
        return "retry" if op == "keyed_write" else "stop"
    # matrix policy
    if op in IDEMPOTENT:
        return "retry"
    return "verify" if verifiable else "stop"


def run(policy, trials=20000, seed=20261217):
    rng = Rng(seed)
    applied = 0
    dup = 0
    confirmed = 0
    attempts = 0
    for _ in range(trials):
        op = draw_op(rng)
        first = draw_first(rng)
        verifiable = rng.roll(100) < P_VERIFIABLE

        effects = 0
        ack = False
        if first == "ok":
            effects = 1
            ack = True
        elif first == "amb_applied":
            effects = 1
        attempts += 1

        act = decide(policy, op, first, verifiable)
        if act == "verify":
            # verification reveals truth exactly, no side effect
            attempts += 1
            if effects == 1:
                ack = True  # found it: treat as done
            else:
                act2 = "retry"
            if effects == 0:
                if rng.roll(100) < P_RETRY_OK:
                    effects = 1
                    ack = True
            dupe_here = False
        elif act == "retry":
            attempts += 1
            if rng.roll(100) < P_RETRY_OK:
                # retry reached server and succeeded
                if effects >= 1 and op not in IDEMPOTENT:
                    effects = 2
                    dupe_here = True
                else:
                    effects = 1
                ack = True
            else:
                dupe_here = False
        else:
            dupe_here = False

        if effects >= 1:
            applied += 1
        if (effects >= 2) or (first == "amb_applied" and act == "retry"
                              and op not in IDEMPOTENT and ack and dup != -1 and effects >= 2):
            dup += 1
        if ack:
            confirmed += 1
    return {
        "policy": policy,
        "trials": trials,
        "effect_applied_pct": round(100.0 * applied / trials, 2),
        "agent_confirmed_pct": round(100.0 * confirmed / trials, 2),
        "duplicate_side_effect_pct": round(100.0 * dup / trials, 2),
        "calls_per_trial": round(attempts / trials, 3),
    }


if __name__ == "__main__":
    for pol in ["always_retry", "never_retry", "retry_if_key", "matrix"]:
        r = run(pol)
        print("%-12s | effect_applied %5.2f%% | confirmed %5.2f%% | DUP %5.2f%% | calls/trial %.3f" % (
            r["policy"], r["effect_applied_pct"], r["agent_confirmed_pct"],
            r["duplicate_side_effect_pct"], r["calls_per_trial"]))
