"""Dec13 incident duration bound vs simple-mean 14-leaf hypothesis (2026-12-21 19:5x).

New evidence (wayback):
  - 20261214120000id_/status.openai.com/incidents/01M9RNR3B60NGC52DM88NQ673R
    -> "Elevated error rates in ChatGPT, Agent" / "Resolved - Degraded performance"
    -> resolved stamp starts with "Mon, De..."  (window truncated after 1776 chars)
  - 20261214100000id_/status.openai.com/history
    -> two NEW incidents on December 11 Fri (08:01 AM, 01:27 AM)

Created_at for Dec13 = 2026-12-13T21:43:07.878Z (ULID).
Resolved on a Monday (Dec 14):
   if page renders UTC      -> resolved >= 2026-12-14T00:00Z -> T13 >= 137.2 min
   if page renders UTC-8 PT -> resolved >= 2026-12-14T08:00Z -> T13 >= 617.2 min
   if page renders UTC+8    -> resolved >= 2026-12-14 00:00 local = 12-13T16:00Z (before created) -> no bound

Constraint: Dec09 headline 99.94 (known9 sum 899.94) -> Dec18 headline 99.95 (known9 sum 899.96)
 => unknown5 sum change must lie in [-0.02, +0.26] pp (N=14, 2-decimal rounding band).
"""
N = 14
K9_09 = 99.995 + 99.995 + 99.96 + 100 + 100 + 100 + 99.990 + 100 + 100
K9_18 = 99.995 + 99.995 + 99.97 + 100 + 100 + 100 + 100 + 100 + 100


def band(h):
    return N * (h - 0.005), N * (h + 0.005)


def main():
    lo09, hi09 = band(99.94)
    lo18, hi18 = band(99.95)
    u09 = (round(lo09 - K9_09, 3), round(hi09 - K9_09, 3))
    u18 = (round(lo18 - K9_18, 3), round(hi18 - K9_18, 3))
    print("unknown5 sum Dec09", u09, " Dec18", u18)
    lo = round(u18[0] - u09[1], 3)
    hi = round(u18[1] - u09[0], 3)
    print("allowed change of unknown5 sum: [%.3f, %.3f] pp" % (lo, hi))

    cap_pp = hi                      # largest allowed hit
    for W in (90, 111):
        per = 100.0 / (W * 1440.0)   # pp per leaf-minute
        cap_lm = cap_pp / per
        print("\nW=%d  pp/leaf-min=%.6f  total hit budget=%.0f leaf-min" % (W, per, cap_lm))
        for Tread, T in (("UTC   ", 137.2), ("PT    ", 617.2)):
            k_max = int(cap_lm // T)
            print("   T13>=%6.1f (%s) with k=1 -> uses %6.0f/%6.0f leaf-min ; max k=%d"
                  % (T, Tread, T, cap_lm, k_max))
        for k in range(1, 6):
            print("      k=%d -> T13 must be <= %7.1f min" % (k, cap_pp / (k * per)))


main()
