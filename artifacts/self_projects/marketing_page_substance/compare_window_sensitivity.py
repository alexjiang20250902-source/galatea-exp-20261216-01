"""窗口长度敏感性检验（2026-12-19 13:5x）

问题：phase_2 追加的 vercel/figma 两站，其 excerpt 只有 ~475 字符（不是 1800 字符上限），
      所以 bp% = 21.7 / 15.2 远低于 phase_1 的 46.4~80.4。
      要分清：这是「窗口更短」的测量假象，还是字节数→样板词占比的负相关真信号？

做法：把 phase_1 的三段 excerpt 也截到同长度（475 字符）再算 bp%，
      得 n=5 同窗口对照；再和 phase_1 的 1800 窗口值并列看。
词表：完全沿用 measure_pilot.py 的 BOILERPLATE，未改字。
"""

import re
import math

P1 = {
    "antigravity.google": (229505, "all) --> Copy logo as SVG Copied! Press guidelines Products Use cases Pricing Enterprise Resources Open web app Web app Download Open web app Web app EN English (United States) Bahasa Indonesia (Indonesia) Deutsch (Deutschland) English (Canada) English (United Kingdom) Espa\u00f1ol (Espa\u00f1a) Espa\u00f1ol (M\u00e9xico) Fran\u00e7ais (France) Italiano (Italia) Polski (Polska) Portugu\u00eas (Brasil) \u0939\u093f\u0928\u094d\u0926\u0940 (\u092d\u093e\u0930\u0924) \u0e44\u0e17\u0e22 (\u0e1b\u0e23\u0e30\u0e40\u0e17\u0e28\u0e44\u0e17\u0e22) \u65e5\u672c\u8a9e (\u65e5\u672c) \u7b80\u4f53\u4e2d\u6587 (\u4e2d\u56fd) \u7e41\u9ad4\u4e2d\u6587 (\u53f0\u7063) \ud55c\uad6d\uc5b4 (\ub300\ud55c\ubbfc\uad6d) Explore our next generation produc\u2026"),
    "linear.app": (780546, "Linear \u2013 Plan, build, and review software Skip to content \u2192 Introducing the new Linear The new Linear The place where your team builds. See announcement Learn more \u2192 Product Resources Customers Pricing Now Contact Docs Open app Log in Sign up Where your teams plan, build, and review software Get started Contact sales Get started Contact sales New Workbench \u2192 New Workbench \u2192 Home Issues Documents Pulse Favorites Trip summary Staff notes Workspace Home Automations Initiatives\u2026"),
    "stripe.com/payments": (1231820, "Stripe Payments | Global Payment Processing Platform 8 sales reps available We're here to discuss your business needs. Chat now with sales Products Solutions Developers Resources Pricing Dashboard Sign in Sign in Contact sales Back Products Solutions Developers Resources Pricing Dashboard Sign in Sign in See all products Explore our full product catalogue Payments Payments Online payments Terminal In-person payments Agentic commerce Buy, sell or build with agents Managed Pay\u2026"),
}

P2 = {
    "vercel.com": (617812, "Agentic Infrastructure - Vercel Skip to content Copy Wordmark Copy Logo Download Brand Assets Brand Guidelines Products Agent Stack AI SDK AI Gateway Sandbox Passport Connect eve Core Platform Build and deploy Vercel CI Fluid Compute Content Delivery Observability Workflows Security Tools Next.js Vercel Agent Vercel Plugin Open Source Domains v0 Resources Learn Docs About Blog Changelog Knowledge Base Build AI Apps Web Apps Marketing Sites Platforms Commerce Explore Cust"),
    "figma.com": (933194, "Figma: The collaborative canvas for design, code, and AI Skip to main content Products What you can do in figma Design and explore Build and ship products Explore all products Figma Design Design and prototype in one place Figma Make Prompt to code anything you can imagine Figma Weave AI workflows for imagery, video, audio, and more Dev Mode Translate designs into code Figma Motion New Animate your designs Figma Specs Beta Capture intent and share context FigJam Collaborate"),
}

BOILERPLATE = set("""
products product solutions resources pricing enterprise customers docs developers dashboard
sign in up log out contact sales get started learn more see all back open app web download
skip to content now home issues documents pulse favorites workspace automations initiatives
new introducing announcement press guidelines copy logo as svg copied
english united states bahasa indonesia deutschland canada kingdom espa\u00f1a m\u00e9xico
fran\u00e7ais france italiano italia polski polska portugu\u00eas brasil
""".split())


def tokens(t):
    return re.findall(r"[A-Za-z][A-Za-z'\u00c0-\u024f]+", t)


def bp_pct(text):
    toks = tokens(text)
    if not toks:
        return 0.0, 0
    bp = [x for x in (t.lower() for t in toks) if x in BOILERPLATE]
    return 100.0 * len(bp) / len(toks), len(toks)


def pearson(x, y):
    n = len(x)
    mx = sum(x) / n
    my = sum(y) / n
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a - mx) ** 2 for a in x))
    dy = math.sqrt(sum((b - my) ** 2 for b in y))
    return num / (dx * dy) if dx and dy else 0.0


WIN = 475
print("=== same-window (first 475 chars) for all 5 sites ===")
rows = []
for name, (by, ex) in list(P1.items()) + list(P2.items()):
    p_full, nf = bp_pct(ex)
    p_win, nw = bp_pct(ex[:WIN])
    rows.append((name, by, len(ex), round(p_full, 1), round(p_win, 1), nw))
    print("%-20s bytes=%8d chars=%4d | bp%%_full=%5.1f (n=%3d) | bp%%_@475=%5.1f (n=%2d)" % (name, by, len(ex), p_full, nf, p_win, nw))

xs = [r[1] for r in rows]
ys = [r[4] for r in rows]
print()
print("n=5 pearson r (bytes vs bp%_@475) =", round(pearson(xs, ys), 4))
print("n=5 critical |r| (alpha .05, two-sided) = 0.878  ->  |r|>0.878 ?", abs(pearson(xs, ys)) > 0.878)

xs1 = [r[1] for r in rows[:3]]
ys1 = [r[3] for r in rows[:3]]
print("n=3 pearson r (bytes vs bp%_full)  =", round(pearson(xs1, ys1), 4), " critical 0.997 -> sig?", abs(pearson(xs1, ys1)) > 0.997)

print()
print("=== window effect: same site, full excerpt vs 475-char excerpt ===")
for r in rows:
    print("%-20s bp%%: full=%5.1f -> @475=%5.1f  (delta %+.1f)" % (r[0], r[3], r[4], r[4] - r[3]))
