import math

# batch4 (2026-12-19 15:1x): intercom.com / calendly.com VALID; miro.com INVALID(G2);
# canva.com VALID 但 bytes=8016, text_len=342 (<475) → 单列不入主表
OLD = [("antigravity.google",229505,72.6,74.2),("linear.app",780546,56.9,63.9),
       ("stripe.com/payments",1231820,47.1,54.4),("vercel.com",617812,21.7,46.4),
       ("figma.com",933194,15.2,53.2),("notion.com",327483,39.7,93.2),
       ("airtable.com",394193,8.2,35.6),("slack.com",256978,20.3,35.4),
       ("asana.com",901894,17.9,22.4),("zapier.com",580538,6.4,17.9),
       ("atlassian.com",1174333,15.9,22.2),("monday.com",620175,13.6,22.7),
       ("dropbox.com",645872,15.3,18.1)]
NEW = [("intercom.com",1367033,24.6,36.9),("calendly.com",915789,26.1,33.3)]
EXTRA = [("canva.com",8016,12.5,17.9)]

def pearson(x, y):
    n = len(x); mx = sum(x)/n; my = sum(y)/n
    num = sum((a-mx)*(b-my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a-mx)**2 for a in x)); dy = math.sqrt(sum((b-my)**2 for b in y))
    return num/(dx*dy) if dx and dy else 0.0

def crit(n):
    tt = {13:2.160,14:2.145,15:2.131,16:2.120,17:2.110,18:2.101,19:2.093,20:2.086}
    df = n-2; t = tt.get(df, 1.96)
    return math.sqrt(t*t/(t*t+df))

for label, data in [("n=15 (13+2 VALID)", OLD+NEW), ("n=16 (+canva)", OLD+NEW+EXTRA)]:
    bs = [r[1] for r in data]; b1 = [r[2] for r in data]; b2 = [r[3] for r in data]
    lb = [math.log(b) for b in bs]; n = len(data)
    print("%s  n=%d" % (label, n))
    print("  r(bytes,v1)=%+.4f r(bytes,v2)=%+.4f r(logb,v1)=%+.4f r(logb,v2)=%+.4f | crit=%.3f"
          % (pearson(bs,b1), pearson(bs,b2), pearson(lb,b1), pearson(lb,b2), crit(n)))

print("v1 mean n=15: %.1f | v2 mean n=15: %.1f"
      % (sum(r[2] for r in OLD+NEW)/15, sum(r[3] for r in OLD+NEW)/15))
for r in sorted(OLD+NEW, key=lambda x: x[2]):
    print("  %-22s v1=%5.1f bytes=%8d" % (r[0], r[2], r[1]))
