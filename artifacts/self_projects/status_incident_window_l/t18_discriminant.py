"""Dec18 incident duration T18 -> simple-mean 14-leaf feasibility grid.

Finding (2026-12-21 17:2x): the Dec-18 incident id was found via Brave search
(01MA5BNV2RZZF6BR4WXDGV5ECD) and decoded as a ULID -> created 2026-12-18T19:57:15.736Z.
Resolved 2026-12-18T20:47:00Z (live page: 19 Sat 4:47 AM UTC+8; wayback: Dec 18 Fri 12:47 PM)
=> T18 = 49.738 min.  Validated method: Dec20 id 01MA8FJ... decodes to 01:03:17.084Z == created_at.

Constraints used:
  A) Dec 19 22:02 snapshot headline still 99.95 => drop from Dec18 incident <= 0.14 (14-leaf sum units)
  B) Dec 21 headline 99.92 => total drop from Dec18+Dec20 in [0.28, 0.56]
ASCII only, pure stdlib.
"""

CROCKFORD = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"


def ulid_ms(u):
    v = 0
    for ch in u[:10]:
        v = v * 32 + CROCKFORD.index(ch)
    return v


def civil(days):
    z = days + 719468
    era = z // 146097
    doe = z - era * 146097
    yoe = (doe - doe // 1460 + doe // 36524 - doe // 146096) // 365
    y = yoe + era * 400
    doy = doe - (365 * yoe + yoe // 4 - yoe // 100)
    mp = (5 * doy + 2) // 153
    d = doy - (153 * mp + 2) // 5 + 1
    m = mp + 3 if mp < 10 else mp - 9
    if m <= 2:
        y += 1
    return y, m, d


def utc(u):
    t = ulid_ms(u)
    secs = t // 1000
    days, rem = divmod(secs, 86400)
    hh, rem = divmod(rem, 3600)
    mm, ss = divmod(rem, 60)
    y, mo, d = civil(days)
    return "%04d-%02d-%02dT%02d:%02d:%02d.%03dZ" % (y, mo, d, hh, mm, ss, t % 1000)


ID18 = "01MA5BNV2RZZF6BR4WXDGV5ECD"
ID20 = "01MA8FJX2WRMQ34T4AB3ATABZZ"
T20 = 162.55
N = 14


def t18_minutes():
    # anchor: Dec20 created_at from incidents.json = 2026-12-20T01:03:17Z (matches ULID .084Z)
    anchor = ulid_ms(ID20) - ulid_ms(ID20) % 1000
    # Dec 18 20:47:00Z is anchor minus 1d 4h16m17s
    res18 = anchor - (86400 + 4 * 3600 + 16 * 60 + 17) * 1000
    return (res18 - ulid_ms(ID18)) / 60000.0


def band(h):
    return round(N * (h - 0.005), 2), round(N * (h + 0.005), 2)


def grid(T18):
    b95, b92 = band(99.95), band(99.92)
    cap = round(b95[1] - b95[0], 4)
    lo = round(b95[0] - b92[1], 4)
    hi = round(b95[1] - b92[0], 4)
    out = {}
    for W in (80, 90, 111, 115):
        Wmin = W * 1440.0
        d18 = T18 * 100.0 / Wmin
        d20 = T20 * 100.0 / Wmin
        k18max = int(cap // d18)
        ok = [(k18, k20) for k18 in range(0, 6) for k20 in range(0, 6)
              if k18 * d18 <= cap and lo <= k18 * d18 + k20 * d20 <= hi]
        out[W] = (d18, d20, k18max, ok)
    return cap, lo, hi, out


if __name__ == "__main__":
    T18 = t18_minutes()
    print("ID18", ID18, utc(ID18))
    print("T18 = %.3f min" % T18)
    cap, lo, hi, g = grid(T18)
    print("cap(A)=%.2f total drop band=[%.2f, %.2f]" % (cap, lo, hi))
    for W, (d18, d20, k18max, ok) in g.items():
        print("W=%d d18=%.5f d20=%.5f k18max=%d n=%d k20=%s"
              % (W, d18, d20, k18max, len(ok), sorted({k[1] for k in ok})))
        print("   combos:", ok)
    # old conditional prediction from report v5: W=90, k18=5 => needs T18<36.3 else simple mean "excluded"
    print("old conditional: T18<36.3 -> self-consistent (with k18=5);  T18=%.1f" % T18)
