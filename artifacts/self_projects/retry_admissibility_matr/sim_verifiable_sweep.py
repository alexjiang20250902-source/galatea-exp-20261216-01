#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sweep 'verifiable%' for the retry-admission matrix (fills the gap left in
project_report.md sec 3.2, which *predicted* matrix -> retry_if_key at
verifiable=0 without measuring it).

Same priors / same LCG as sim_sensitivity_verify_noise.py so numbers are
directly comparable. Policies:
  always_retry   : retry every ambiguous failure
  never_retry    : never retry
  retry_if_key   : retry only keyed_write
  retry_if_idem  : retry every idempotent-class op (read/idem/keyed/cond)
  matrix         : idempotent -> retry; verifiable non-idempotent -> verify
                   first; unverifiable non-idempotent -> stop

Result (2026-12-17 07:0x sandbox run): at verifiable=0 matrix equals
retry_if_idem (85.48 / 77.89 / 0.0 / 1.319), NOT retry_if_key
(81.49 / 67.97 / 0.0 / 1.187). The report's sec 3.2 sentence was wrong.
"""
MASK = (1 << 31) - 1


class Rng:
    def __init__(self, seed=20261217):
        self.s = seed

    def roll(self, n):
        self.s = (1103515245 * self.s + 12345) & MASK
        return (self.s >> 7) % n


P_OK = 55
P_PRE = 15
P_AMB_A = 15
P_AMB_N = 10
P_ERR = 5
P_RETRY = 70
IDEM = {"read", "idem_write", "keyed_write", "cond_write"}


def draw_op(r):
    u = r.roll(100)
    if u < 25:
        return "read"
    if u < 45:
        return "idem_write"
    if u < 60:
        return "keyed_write"
    if u < 70:
        return "cond_write"
    return "nonidem_write"


def draw_first(r):
    u = r.roll(100)
    if u < P_OK:
        return "ok"
    if u < P_OK + P_PRE:
        return "pre_known"
    if u < P_OK + P_PRE + P_AMB_A:
        return "amb_applied"
    if u < P_OK + P_PRE + P_AMB_A + P_AMB_N:
        return "amb_not_applied"
    return "clean_err"


def run(policy, verify_acc=100, verifiable=60, trials=20000, seed=20261217):
    rng = Rng(seed)
    applied = confirmed = dup = calls = 0
    for _ in range(trials):
        op = draw_op(rng)
        first = draw_first(rng)
        ver = rng.roll(100) < verifiable
        effects = 1 if first in ("ok", "amb_applied") else 0
        ack = first == "ok"
        calls += 1

        if first in ("ok", "clean_err"):
            pass
        elif first == "pre_known":
            if policy != "never_retry":
                calls += 1
                if rng.roll(100) < P_RETRY:
                    effects = max(effects, 1)
                    ack = True
        elif policy == "always_retry":
            calls += 1
            if rng.roll(100) < P_RETRY:
                if effects == 0:
                    effects = 1
                elif op not in IDEM:
                    effects = 2
                ack = True
        elif policy == "never_retry":
            pass
        elif policy == "retry_if_key":
            if op == "keyed_write":
                calls += 1
                if rng.roll(100) < P_RETRY:
                    effects = max(effects, 1)
                    ack = True
        elif policy == "retry_if_idem":
            if op in IDEM:
                calls += 1
                if rng.roll(100) < P_RETRY:
                    effects = max(effects, 1)
                    ack = True
        else:  # matrix
            if op in IDEM:
                calls += 1
                if rng.roll(100) < P_RETRY:
                    effects = max(effects, 1)
                    ack = True
            elif ver:
                calls += 1
                truth = effects == 1
                correct = rng.roll(100) < verify_acc
                reports = truth if correct else (not truth)
                if reports:
                    ack = True
                else:
                    calls += 1
                    if rng.roll(100) < P_RETRY:
                        effects = 2 if truth else 1
                        ack = True

        if effects >= 1:
            applied += 1
        if effects >= 2:
            dup += 1
        if ack:
            confirmed += 1
    return (round(100.0 * applied / trials, 2), round(100.0 * confirmed / trials, 2),
            round(100.0 * dup / trials, 2), round(calls / trials, 3))


if __name__ == "__main__":
    print("verifiable% | matrix(applied,confirmed,dup,calls) | retry_if_idem | retry_if_key")
    for v in (60, 40, 20, 10, 0):
        m = run("matrix", verifiable=v)
        i = run("retry_if_idem", verifiable=v)
        k = run("retry_if_key", verifiable=v)
        print("%11d%% | %s | %s | %s | %s" % (
            v, m, i, k, "matrix==retry_if_idem" if m == i else "matrix!=retry_if_idem"))
    # sanity: matrix at verifiable=60 must reproduce report 86.83 / 81.92 / 0.0 / 1.385
    assert run("matrix", verifiable=60) == (86.83, 81.92, 0.0, 1.385)
    assert run("matrix", verifiable=0) == run("retry_if_idem", verifiable=0)
    print("ASSERT OK")
