import datetime as dt


def d(a, b):
    return (dt.date(*b) - dt.date(*a)).days


def band(n):
    if n is None:
        return "unknown"
    if n < 0:
        return "B-"
    if n <= 30:
        return "B0"
    if n <= 180:
        return "B1"
    if n <= 365:
        return "B2"
    if n <= 1825:
        return "B3"
    return "B4"


anchors = [0, 30, 31, 180, 181, 365, 366, 1825, 1826, -1]
print("anchors:", [(a, band(a)) for a in anchors])

# OpenAlex W1588519568 (10.1108/09504120310503845): pub 2003-08-01, created 2016-06-24
w1 = d((2003, 8, 1), (2016, 6, 24))
print("W1588519568 created-pub:", w1, band(w1))

# OpenAlex W4281769787 (10.3390/rel13060522): pub 2022-06-06, created 2022-06-13
w2 = d((2022, 6, 6), (2022, 6, 13))
print("W4281769787 created-pub:", w2, band(w2))

print("W1588 age to 2026-11-14:", d((2016, 6, 24), (2026, 11, 14)))
print("W4281 age to 2026-12-11:", d((2022, 6, 13), (2026, 12, 11)))

# Crossref sample 10.1108/09504120310503845: print 2003-08-01, created 2003-12-13, indexed 2026-06-03
c = d((2003, 8, 1), (2003, 12, 13))
print("CR sample deposit_lag:", c, band(c))
print("CR sample record_age:", d((2003, 12, 13), (2026, 6, 3)))
print("CR sample total_span:", d((2003, 8, 1), (2026, 6, 3)))
