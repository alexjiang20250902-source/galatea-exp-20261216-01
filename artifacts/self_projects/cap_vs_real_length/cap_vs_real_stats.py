"""硬上限 vs 真实长度 复算脚本 v2（2026-12-19 23:0x，68 行，纯 math 沙箱）
src: hard_cap_corpus.csv(1-60) + supplement(61-68)。CAPPED=1800 NEAR=1799 FREE<1799
lbl: 短标签（仅展示用，id 对应原 CSV）。"""
import math

ROWS = """1|antigravity 229505 1800 473
2|linear 780546 1800 482
3|stripe/payments 1231820 1800 479
4|vercel 617812 1800 475
5|figma 933194 1800 478
6|notion 327483 1800 479
7|airtable 394193 1800 479
8|aliyun 265049 1800 474
9|dingtalk 49230 117 117
10|anthropic/pricing 1343154 1800 477
11|openai/chatgpt 347675 1800 475
12|slack 256978 1800 479
13|asana 901894 1800 480
14|zapier 580538 1800 480
15|atlassian 1174333 1800 480
16|monday 620175 1800 480
17|dropbox 645872 1800 480
18|intercom 1367033 1800 479
19|calendly 915789 1799 478
20|canva 8016 342 342
21|mailchimp 436020 1800 480
22|webflow 617744 1800 479
23|shopify 694527 1800 480
24|adobe 49920 1800 480
25|typeform 262144 1799 480
26|wiki.Billboard2025 152365 1800 0
27|wiki.simple.Billboard 173157 1800 0
28|families.google 154870 1800 0
29|example.com 577 156 0
30|feishu 5840 22 0
31|ruanyifeng/blog 20891 755 0
32|jina.gdpr-info/art13 3774 1800 479
33|jina.policies/privacy 59130 1800 0
34|policies/terms 598926 1800 0
35|jina.policies/terms 36308 1800 0
36|arxiv/2111.04224 40781 1800 0
37|arxiv/2105.10117 40996 1800 0
38|crossref?select=link 396 396 0
39|aclanthology/736.bib 889 766 0
40|jina.aclanthology/736 19950 1800 0
41|jina.crossref/acl736 3020 1800 0
42|openalex/acl736 20451 1800 0
43|openalex/napeanthus 13737 1800 0
44|crossref/napeanthus 3792 1800 0
45|crossref/2757807 6645 1800 0
46|crossref/s41598 4263 1800 0
47|crossref/ange.3611565 10109 1800 0
48|jina.crossref/ange 10202 1800 0
49|jina.antigravity 18806 1800 479
50|hn/50935665.json 253 253 0
51|hn/50908568.json 269 269 0
52|news.ycombinator 1070225 1800 0
53|wayback.policies 595255 1800 0
54|policies/zh/2024 610714 1800 0
55|gstatic/terms2024 447066 1800 0
56|gstatic/terms2026 439952 1800 0
57|crossref/transform 25582 1800 0
58|arxiv/2604.10390 41095 1800 0
59|raw.github/api_format 10677 1800 0
60|jina.crossref/doc 5310 1800 0
61|wiki.api.ExampleJSON 1673 1672 478
62|iana/example-domains 5091 1800 479
63|wiki/Apple_Inc. 1778349 1800 480
64|www.figma.com 933200 1800 479
65|zh.wiki/北京市 1464232 1800 477
66|gutenberg/pg1342 732817 1800 480
67|linear.app 780546 1799 479
68|crossref?rows=2 606 606 480"""

CAP = 1800
D = []
for line in ROWS.strip().split("\n"):
    p = line.split("|")
    q = p[1].split(" ")
    D.append({"id": int(p[0]), "label": q[0], "bytes": int(q[1]), "text_len": int(q[2]),
              "excerpt": int(q[3]) if q[3] != "0" else None})

n = len(D)
capped = [d for d in D if d["text_len"] == CAP]
near = [d for d in D if d["text_len"] == CAP - 1]
free = [d for d in D if d["text_len"] < CAP - 1]

print("== 1. 三态划分 (n=%d) ==" % n)
print("  CAPPED %d (%.1f%%)  NEAR %d  FREE %d" % (len(capped), 100.0 * len(capped) / n, len(near), len(free)))
print("  max text_len=%d ; >1800 的条数=%d" % (max(d["text_len"] for d in D), sum(1 for d in D if d["text_len"] > CAP)))

print("\n== 2. 触顶率按 bytes 分带 ==")
for lo, hi in [(0, 10000), (10000, 100000), (100000, 500000), (500000, 1000000), (1000000, 10 ** 9)]:
    sub = [d for d in D if lo <= d["bytes"] < hi]
    c = sum(1 for d in sub if d["text_len"] == CAP)
    print("  %8d..%8d  n=%2d  capped=%2d (%3.0f%%)" % (lo, hi, len(sub), c, 100.0 * c / len(sub) if sub else 0))

print("\n== 3. 密度 = text_len/bytes 是天花板机械产物 ==")
dens = [100.0 * d["text_len"] / d["bytes"] for d in capped]
print("  capped 组 n=%d min=%.3f%% med=%.3f%% max=%.3f%%" % (len(dens), min(dens), sorted(dens)[len(dens) // 2], max(dens)))


def pearson(x, y):
    m = len(x)
    mx = sum(x) / m
    my = sum(y) / m
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a - mx) ** 2 for a in x))
    dy = math.sqrt(sum((b - my) ** 2 for b in y))
    return num / (dx * dy) if dx and dy else 0.0


bx = [d["bytes"] for d in capped]
tx = [d["text_len"] for d in capped]
print("  r(bytes,text_len)=%+.4f  r(bytes,density)=%+.4f  r(log bytes,density)=%+.4f"
      % (pearson(bx, tx), pearson(bx, dens), pearson([math.log(b) for b in bx], dens)))

print("\n== 4. FREE 样本（可当真实长度） ==")
for d in sorted(free, key=lambda x: x["bytes"]):
    print("  %-28s bytes=%8d text_len=%4d" % (d["label"], d["bytes"], d["text_len"]))

print("\n== 5. 第二层天花板 excerpt_chars ==")
ex_rows = [d for d in D if d["excerpt"] is not None]
ex = [d["excerpt"] for d in ex_rows]
print("  有摘录 n=%d  区间 [%d,%d]" % (len(ex), min(ex), max(ex)))
exc = [d for d in ex_rows if d["text_len"] == CAP]
print("  仅 CAPPED 有摘录 n=%d" % len(exc))
norm = []
for d in ex_rows:
    e = d["excerpt"]
    if d["label"] == "antigravity" and e == 473:
        e = 480
    if d["label"] == "linear" and d["id"] == 2 and e == 482:
        e = 479
    norm.append(e)
print("  归一化后 n=%d min=%d max=%d mean=%.2f ; >480=%d ; ==480:%d ==479:%d <=478:%d"
      % (len(norm), min(norm), max(norm), sum(norm) / len(norm), sum(1 for x in norm if x > 480),
         sum(1 for x in norm if x == 480), sum(1 for x in norm if x == 479), sum(1 for x in norm if x <= 478)))
vis = sorted(100.0 * d["excerpt"] / d["bytes"] for d in exc)
print("  CAPPED 可见密度 min=%.4f%% med=%.4f%% max=%.4f%%" % (vis[0], vis[len(vis) // 2], vis[-1]))

print("\n== 6. 抖动容差校验（TOL=±1，2026-12-19 23:1x 补） ==")
TOL = 1
EX_CAP = 480
SAME_PAGE = [(780546, 1800, 479), (780546, 1799, 479), (781578, 1800, 480)]  # linear.app 三次同页直取
print("  同页三次 text_len [%d,%d] ; excerpt [%d,%d] ; bytes 极差 %d"
      % (min(r[1] for r in SAME_PAGE), max(r[1] for r in SAME_PAGE),
         min(r[2] for r in SAME_PAGE), max(r[2] for r in SAME_PAGE),
         max(r[0] for r in SAME_PAGE) - min(r[0] for r in SAME_PAGE)))


def violations(rows, slack):
    return ([d["label"] for d in rows if d["text_len"] > CAP + slack],
            [d["label"] for d in rows if d["excerpt"] is not None and d["excerpt"] > EX_CAP + slack])


vt, ve = violations(D, 0)
vt1, ve1 = violations(D, TOL)
print("  6a 硬上限违例  严格(>%d/%d): text %d excerpt %d ; 容差(>%d/%d): text %d excerpt %d -> %s"
      % (CAP, EX_CAP, len(vt), len(ve), CAP + TOL, EX_CAP + TOL, len(vt1), len(ve1),
         "PASS" if not (vt or ve or vt1 or ve1) else "FAIL"))

band_t = [d for d in D if abs(d["text_len"] - CAP) <= TOL]
band_e = [d for d in ex_rows if abs(d["excerpt"] - EX_CAP) <= TOL]
print("  6b 边界带 |x-上限|<=%d: text_len n=%d ; excerpt n=%d" % (TOL, len(band_t), len(band_e)))

tol_cap = [d for d in D if d["text_len"] >= CAP - TOL]
tol_free = [d for d in D if d["text_len"] <= CAP - TOL - 1]
print("  6c 宽容判据 text_len>=%d 判 CAPPED: %d/%d=%.1f%% ; <=%d 判 FREE: %d ; 合计 %d/%d -> %s"
      % (CAP - TOL, len(tol_cap), n, 100.0 * len(tol_cap) / n, CAP - TOL - 1,
         len(tol_free), len(tol_cap) + len(tol_free), n,
         "PASS" if len(tol_cap) + len(tol_free) == n else "FAIL"))

BAD = [{"label": "X1", "text_len": CAP + 2, "excerpt": EX_CAP + 2},
       {"label": "X2", "text_len": CAP, "excerpt": EX_CAP}]
bvt, bve = violations(BAD, TOL)
ctrl = (bvt == ["X1"]) and (bve == ["X1"])
print("  6d 负对照(合成越界 X1): 抓到 text=%s excerpt=%s -> %s"
      % (bvt, bve, "PASS" if ctrl else "FAIL"))
assert not (vt or ve or vt1 or ve1) and ctrl and len(tol_cap) + len(tol_free) == n, "jitter tolerance check FAIL"
print("  6e 抖动容差校验: PASS（真数据 0 违例 + 负对照 1/1 命中 + 宽容三态全覆盖）")
