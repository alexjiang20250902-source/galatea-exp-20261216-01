"""硬上限 vs 真实长度 · 复算脚本（2026-12-19 16:4x）
数据来源：self_projects/cap_vs_real_length/hard_cap_corpus.csv（60 条真实 public_web_fetch 回执，
全部抄自工作区已有笔记，逐条可回溯 id/来源文件）。
本脚本为纯 Python（仅 math），内嵌与 CSV 一致的行，不依赖 open()/import 文件系统。

口径（先写清，未按结果调'):
- CAPPED   : text_len == 1800  → 撞到硬天花板，text_len 只是下界
- NEAR     : text_len == 1799  → 天花板贴边（1799 不是 1800，说明上限是「截到 1800」而非整数取整）
- FREE     : text_len < 1799   → 未触顶，可当近似真实文本长度
"""

import math

# id|label|bytes|text_len|excerpt_chars(0=未记录)
ROWS = """1|antigravity.google|229505|1800|473
2|linear.app|780546|1800|482
3|stripe.com/payments|1231820|1800|479
4|vercel.com|617812|1800|475
5|figma.com|933194|1800|478
6|notion.com|327483|1800|479
7|airtable.com|394193|1800|479
8|aliyun.com|265049|1800|474
9|dingtalk.com|49230|117|117
10|anthropic.com/pricing|1343154|1800|477
11|openai.com/chatgpt/pricing|347675|1800|475
12|slack.com|256978|1800|479
13|asana.com|901894|1800|480
14|zapier.com|580538|1800|480
15|atlassian.com|1174333|1800|480
16|monday.com|620175|1800|480
17|dropbox.com|645872|1800|480
18|intercom.com|1367033|1800|479
19|calendly.com|915789|1799|478
20|canva.com|8016|342|342
21|mailchimp.com|436020|1800|480
22|webflow.com|617744|1800|479
23|shopify.com|694527|1800|480
24|adobe.com|49920|1800|480
25|typeform.com|262144|1799|480
26|wiki.Billboard_Year-End_Hot_100_2025|152365|1800|0
27|wiki.simple.Billboard_Hot_100|173157|1800|0
28|families.google/familylink|154870|1800|0
29|example.com|577|156|0
30|feishu.cn|5840|22|0
31|ruanyifeng.com/blog|20891|755|0
32|jina.gdpr-info.eu/art-13|3774|1800|479
33|jina.policies.google/privacy|59130|1800|0
34|policies.google/terms|598926|1800|0
35|jina.policies.google/terms|36308|1800|0
36|arxiv.org/abs/2111.04224|40781|1800|0
37|arxiv.org/abs/2105.10117|40996|1800|0
38|api.crossref.org/works?select=link|396|396|0
39|aclanthology.org/2024.acl-long.736.bib|889|766|0
40|jina.aclanthology.org/2024.acl-long.736|19950|1800|0
41|jina.api.crossref.org/acl736|3020|1800|0
42|api.openalex.org/acl736|20451|1800|0
43|api.openalex.org/napeanthus|13737|1800|0
44|api.crossref.org/napeanthus|3792|1800|0
45|api.crossref.org/10.14778/2757807.2757813|6645|1800|0
46|api.crossref.org/s41598-026-84342-0|4263|1800|0
47|api.crossref.org/ange.3611565|10109|1800|0
48|jina.api.crossref.org/ange.3611565|10202|1800|0
49|jina.antigravity.google|18806|1800|479
50|hn.firebaseio.com/item/50935665.json|253|253|0
51|hn.firebaseio.com/item/50908568.json|269|269|0
52|news.ycombinator.com/item?id=50935665|1070225|1800|0
53|wayback.policies.google/terms|595255|1800|0
54|policies.google/terms/archive/20240522/zh|610714|1800|0
55|gstatic.pdf/google_terms_20240522|447066|1800|0
56|gstatic.pdf/google_terms_20260730|439952|1800|0
57|api.crossref.org/v1/works/...9450-4_15/transform|25582|1800|0
58|arxiv.org/abs/2604.10390|41095|1800|0
59|raw.githubusercontent.com/CrossRef/rest-api-doc/api_format.md|10677|1800|0
60|jina.crossref.org/documentation/rest-api|5310|1800|0
61|wiki.api.Example(JSON)|1673|1672|478
62|iana.org/help/example-domains|5091|1800|479
63|en.wikipedia.org/wiki/Apple_Inc.|1778349|1800|480
64|www.figma.com|933200|1800|479
65|zh.wikipedia.org/wiki/北京市|1464232|1800|477
66|gutenberg.org/pg1342.txt|732817|1800|480
67|linear.app|780546|1799|479
68|api.crossref.org/works?rows=2|606|606|480"""

CAP = 1800
D = []
for line in ROWS.strip().split("\n"):
    p = line.split("|")
    D.append({"id": int(p[0]), "label": p[1], "bytes": int(p[2]), "text_len": int(p[3]),
              "excerpt": int(p[4]) if p[4] != "0" else None})

n = len(D)
capped = [d for d in D if d["text_len"] == CAP]
near = [d for d in D if d["text_len"] == CAP - 1]
free = [d for d in D if d["text_len"] < CAP - 1]

print("== 1. 三态划分 (n=%d) ==" % n)
print("  CAPPED(==1800): %2d (%.1f%%)" % (len(capped), 100.0 * len(capped) / n))
print("  NEAR  (==1799): %2d" % len(near))
print("  FREE  (<1799) : %2d" % len(free))
print("  max text_len 全样本 = %d ; >1800 的条数 = %d" % (max(d["text_len"] for d in D),
      sum(1 for d in D if d["text_len"] > CAP)))

print("\n== 2. 触顶率按 bytes 分带（删失率） ==")
for lo, hi in [(0, 10000), (10000, 100000), (100000, 500000), (500000, 1000000), (1000000, 10**9)]:
    sub = [d for d in D if lo <= d["bytes"] < hi]
    c = sum(1 for d in sub if d["text_len"] == CAP)
    print("  %8d..%8d  n=%2d  capped=%2d (%3.0f%%)" % (lo, hi, len(sub), c, 100.0 * c / len(sub) if sub else 0))

print("\n== 3. 「密度 = text_len/bytes」是天花板的机械产物 ==")
dens = [100.0 * d["text_len"] / d["bytes"] for d in capped]
print("  capped 组 (n=%d): min=%.3f%%  median=%.3f%%  max=%.3f%%"
      % (len(capped), min(dens), sorted(dens)[len(dens) // 2], max(dens)))
print("  density<1%% 的条数 = %d ; >=1%% = %d" % (sum(1 for x in dens if x < 1), sum(1 for x in dens if x >= 1)))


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
dx_ = [100.0 * d["text_len"] / d["bytes"] for d in capped]
lbx = [math.log(b) for b in bx]
print("  r(bytes, text_len)        = %+.4f   (近乎 0: 因为分子被钉死在 1800)" % pearson(bx, tx))
print("  r(bytes, text_len/bytes)  = %+.4f   <-- 机械伪相关" % pearson(bx, dx_))
print("  r(log bytes, 密度)        = %+.4f   <-- 更强，纯 1/x 曲线" % pearson(lbx, dx_))
top = sorted(capped, key=lambda d: -d["text_len"] / d["bytes"])[:6]
print("  表观密度最高的 6 页 bytes: %s" % [d["bytes"] for d in top])
print("  → 6 页全是 bytes 最小的 6 页 (按 bytes 单调): %s"
      % all(top[i]["bytes"] <= top[i + 1]["bytes"] for i in range(len(top) - 1)))

print("\n== 4. 未触顶样本（FREE，可当真实长度） ==")
for d in sorted(free, key=lambda x: x["bytes"]):
    print("  %-36s bytes=%8d text_len=%4d  tl/b=%6.2f%%" % (d["label"], d["bytes"], d["text_len"],
           100.0 * d["text_len"] / d["bytes"]))

print("\n== 5. 第二层天花板：excerpt_chars ==")
ex_rows = [d for d in D if d["excerpt"] is not None]
ex = [d["excerpt"] for d in ex_rows]
inb = [e for e in ex if 473 <= e <= 482]
print("  有摘录记录 n=%d ; 落在 [473,482] 内的 = %d (%.0f%%)  <- 混合组(含 2 条 NEAR)"
      % (len(ex), len(inb), 100.0 * len(inb) / len(ex)))
exc = [d for d in ex_rows if d["text_len"] == CAP]
print("  仅 CAPPED 有摘录 n=%d ; 落在 [473,482] 内的 = %d (%.0f%%)"
      % (len(exc), sum(1 for d in exc if 473 <= d["excerpt"] <= 482),
         100.0 * sum(1 for d in exc if 473 <= d["excerpt"] <= 482) / len(exc)))
print("  窗外值: %s" % sorted(set(ex) - set(range(473, 483))))
print("  480/1800 = %.1f%% → 你实际看到的只是一扇 1800 窗的 1/4 多一点" % (100.0 * 480 / 1800))

print("\n== 6. 三层天花板后的「可见占比」 ==")
print("  (名义 480 字 = 常数，非逐行实测；仅作名义参照，不是污染源、也不是折减因子)")
for lab, b in [("Billboard 榜单页", 152365), ("stripe.com/payments", 1231820), ("intercom.com", 1367033)]:
    print("  %-20s bytes=%8d  可见 480 字 = %.4f%% of bytes" % (lab, b, 100.0 * 480 / b))

vis = sorted(100.0 * d["excerpt"] / d["bytes"] for d in exc)
win = sorted(100.0 * CAP / d["bytes"] for d in exc)
print("  逐行实测可见密度 (CAPPED+有摘录 n=%d): min=%.4f%%  med=%.4f%%  max=%.4f%%"
      % (len(exc), vis[0], vis[len(vis) // 2], vis[-1]))
print("  窗口密度 text_len/bytes 同组:       med=%.4f%%  -> 可见/窗 中位比 %.2fx"
      % (win[len(win) // 2], win[len(win) // 2] / vis[len(vis) // 2]))
print("  可见密度 <1%% 的条数 = %d/%d ; <0.1%% 的条数 = %d/%d"
      % (sum(1 for v in vis if v < 1), len(vis), sum(1 for v in vis if v < 0.1), len(vis)))
