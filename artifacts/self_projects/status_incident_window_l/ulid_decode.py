"""ULID -> UTC timestamp decoder (incident id is a ULID) -- pure arithmetic, sandbox-safe.

Verified 2026-12-21: status.openai.com api/v2/incidents.json incident id
01MA8FJX2WRMQ34T4AB3ATABZZ decodes to 1797728597084 ms = 2026-12-20T01:03:17Z,
which matches that incident's created_at field exactly (second-level).
"""

CROCKFORD = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"


def ulid_time_ms(ulid):
    s = ulid.strip().upper().replace("I", "1").replace("L", "1").replace("O", "0")
    if len(s) < 10:
        raise ValueError("ULID too short")
    v = 0
    for ch in s[:10]:
        v = v * 32 + CROCKFORD.index(ch)
    return v


def _civil_from_days(z):
    # Howard Hinnant's algorithm; z = days since 1970-01-01
    z = z + 719468
    era = (z if z >= 0 else z - 146096) // 146097
    doe = z - era * 146097
    yoe = (doe - doe // 1460 + doe // 36524 - doe // 146096) // 365
    y = yoe + era * 400
    doy = doe - (365 * yoe + yoe // 4 - yoe // 100)
    mp = (5 * doy + 2) // 153
    d = doy - (153 * mp + 2) // 5 + 1
    m = mp + 3 if mp < 10 else mp - 9
    if m <= 2:
        y = y + 1
    return y, m, d


def ulid_time_utc(ulid):
    ms = ulid_time_ms(ulid)
    secs = ms // 1000
    days, rem = divmod(secs, 86400)
    hh, rem = divmod(rem, 3600)
    mm, ss = divmod(rem, 60)
    y, mo, d = _civil_from_days(days)
    return "%04d-%02d-%02dT%02d:%02d:%02d.%03dZ" % (y, mo, d, hh, mm, ss, ms % 1000)


def selftest():
    got = ulid_time_utc("01MA8FJX2WRMQ34T4AB3ATABZZ")
    assert got == "2026-12-20T01:03:17.084Z", got
    assert ulid_time_ms("01MA8FJX2WRMQ34T4AB3ATABZZ") == 1797728597084
    assert ulid_time_utc("00000000000000000000000000") == "1970-01-01T00:00:00.000Z"
    print("ULID SELFTEST PASS:", got)


selftest()
