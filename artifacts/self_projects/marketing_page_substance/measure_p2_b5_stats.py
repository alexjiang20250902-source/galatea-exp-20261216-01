import math

# batch5 (2026-12-19 15:2x): 5 new VALID English sites -> n=20 (final, closing sample)
# mailchimp / webflow / shopify / adobe / typeform
# note: adobe.com first-1800 chars are ACOM "mas-field" template placeholders (repeated 5x) -> flagged as
# template-shell-looking but still VALID by material gate (brace 0.0, en 58). Kept in main table AND
# reported in a sensitivity row without it.
B4 = [("antigravity.google",229505,72.6,74.2),("linear.app",780546,56.9,63.9),
      ("stripe.com/payments",1231820,47.1,54.4),("vercel.com",617812,21.7,46.4),
      ("figma.com",933194,15.2,53.2),("notion.com",327483,39.7,93.2),
      ("airtable.com",394193,8.2,35.6),("slack.com",256978,20.3,35.4),
      ("asana.com",901894,17.9,22.4),("zapier.com",580538,6.4,17.9),
      ("atlassian.com",1174333,15.9,22.2),("monday.com",620175,13.6,22.7),
      ("dropbox.com",645872,15.3,18.1),("intercom.com",1367033,24.6,36.9),
      ("calendly.com",915789,26.1,33.3)]
NEW = [("mailchimp.com",436020,22.5,25.4),("webflow.com",617744,16.7,31.9),
       ("shopify.com",694527,25.0,38.9),("adobe.com",49920,1.8,1.8),
       ("typeform.com",262144,13.7,34.2)]
ALL = B4 + NEW

def pearson(x, y):
    n = len(x); mx = sum(x)/n; my = sum(y)/n
    num = sum((a-mx)*(b-my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a-mx)**2 for a in x)); dy = math.sqrt(sum((b-my)**2 for b in y))
    return num/(dx*dy) if dx and dy else 0.0

TT = {16:2.120,17:2.110,18:2.101,19:2.093,20:2.086}
def crit(n):
    df = n-2; t = TT.get(df, 1.96); return math.sqrt(t*t/(t*t+df))

def report(label, data):
    bs = [r[1] for r in data]; b1 = [r[2] for r in data]; b2 = [r[3] for r in data]
    lb = [math.log(b) for b in bs]; n = len(data)
    c = crit(n)
    print("%s n=%d" % (label, n))
    print("  r(bytes,v1)=%+.3f r(bytes,v2)=%+.3f r(logb,v1)=%+.3f r(logb,v2)=%+.3f | crit=%.3f"
          % (pearson(bs,b1), pearson(bs,b2), pearson(lb,b1), pearson(lb,b2), c))
    print("  |r|<0.4 on all four? %s ; any significant at .05? %s"
          % (all(abs(v) < 0.4 for v in [pearson(bs,b1),pearson(bs,b2),pearson(lb,b1),pearson(lb,b2)]),
             any(abs(v) > c for v in [pearson(bs,b1),pearson(bs,b2),pearson(lb,b1),pearson(lb,b2)])))

report("FINAL all", ALL)
report("sensitivity no-adobe", [r for r in ALL if r[0] != "adobe.com"])
report("sensitivity no-adobe,no-canva(absent)", [r for r in ALL if r[0] != "adobe.com"])
report("n=15 prior", B4)

v1 = sorted(r[2] for r in ALL)
print("v1 mean %.1f median %.1f min %.1f max %.1f" % (sum(v1)/20, (v1[9]+v1[10])/2, v1[0], v1[-1]))
print("v2 mean %.1f" % (sum(r[3] for r in ALL)/20))
for r in sorted(ALL, key=lambda x: x[2]):
    print("  %-22s v1=%5.1f v2=%5.1f bytes=%8d" % (r[0], r[2], r[3], r[1]))
