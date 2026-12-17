#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sensitivity sweep for the retry-admission matrix.

Question: in sim_retry_policy.py the 'matrix' policy reached ~identical
outcome to always_retry with 0% duplicate effects -- but only because the
model assumed verification is PERFECT (always reveals ground truth).
Here verification is noisy: a lookup can miss an applied effect (false
negative -> policy retries -> duplicate) or falsely believe it exists
(false positive -> policy stops -> task left incomplete).

All priors ASSUMED (illustrative toy model), not measured externally.
Pure stdlib, deterministic LCG.
"""
MASK = (1 << 31) - 1

class Rng:
    def __init__(self, seed=20261217):
        self.s = seed
    def roll(self, n):
        self.s = (1103515245 * self.s + 12345) & MASK
        return (self.s >> 7) % n

P_OK = 55; P_PRE_KNOWN = 15; P_AMB_APPLIED = 15; P_AMB_NOT_APPLIED = 10
P_CLEAN_ERR = 5; P_RETRY_OK = 70; P_VERIFIABLE = 60
IDEMPOTENT = {"read", "idem_write", "keyed_write", "cond_write"}

def draw_op(rng):
    u = rng.roll(100)
    if u < 25: return "read"
    if u < 45: return "idem_write"
    if u < 60: return "keyed_write"
    if u < 70: return "cond_write"
    return "nonidem_write"

def draw_first(rng):
    u = rng.roll(100)
    if u < P_OK: return "ok"
    if u < P_OK + P_PRE_KNOWN: return "pre_known"
    if u < P_OK + P_PRE_KNOWN + P_AMB_APPLIED: return "amb_applied"
    if u < P_OK + P_PRE_KNOWN + P_AMB_APPLIED + P_AMB_NOT_APPLIED: return "amb_not_applied"
    return "clean_err"

def run(policy, verify_acc=100, trials=20000, seed=20261217):
    """verify_acc: P(verification reports the true applied/not-applied state), %"""
    rng = Rng(seed)
    applied = confirmed = dup = calls = 0
    for _ in range(trials):
        op = draw_op(rng); first = draw_first(rng)
        verifiable = rng.roll(100) < P_VERIFIABLE
        effects = 1 if first in ("ok", "amb_applied") else 0
        ack = first == "ok"
        calls += 1

        if first in ("ok", "clean_err"):
            pass
        elif first == "pre_known":
            if policy != "never_retry":
                calls += 1
                if rng.roll(100) < P_RETRY_OK:
                    effects = max(effects, 1); ack = True
        elif policy == "always_retry":
            calls += 1
            if rng.roll(100) < P_RETRY_OK:
                if effects == 0:
                    effects = 1
                elif op not in IDEMPOTENT:
                    effects = 2
                ack = True
        elif policy == "never_retry":
            pass
        elif policy == "retry_if_key":
            if op == "keyed_write":
                calls += 1
                if rng.roll(100) < P_RETRY_OK:
                    effects = max(effects, 1); ack = True
        else:  # matrix
            if op in IDEMPOTENT:
                calls += 1
                if rng.roll(100) < P_RETRY_OK:
                    effects = max(effects, 1); ack = True
            elif verifiable:
                calls += 1  # the verify lookup
                truth_applied = effects == 1
                correct = rng.roll(100) < verify_acc
                reports_applied = truth_applied if correct else (not truth_applied)
                if reports_applied:
                    ack = True  # trusts lookup, stops
                else:
                    calls += 1
                    if rng.roll(100) < P_RETRY_OK:
                        if truth_applied: effects = 2
                        else: effects = 1
                        ack = True
            # else: stop (unverifiable non-idempotent write)

        if effects >= 1: applied += 1
        if effects >= 2: dup += 1
        if ack: confirmed += 1
    return (round(100.0 * applied / trials, 2), round(100.0 * confirmed / trials, 2),
            round(100.0 * dup / trials, 2), round(calls / trials, 3))

if __name__ == "__main__":
    print("verify_acc | policy      | applied% | confirmed% | DUP%  | calls/trial")
    for acc in (100, 95, 90, 75, 50, 25, 10, 2, 0):
        for pol in ("always_retry", "never_retry", "retry_if_key", "matrix"):
            a, c, d, k = run(pol, verify_acc=acc)
            print("%9d%% | %-11s | %7.2f | %10.2f | %5.2f | %6.3f" % (acc, pol, a, c, d, k))
        print("-" * 68)
