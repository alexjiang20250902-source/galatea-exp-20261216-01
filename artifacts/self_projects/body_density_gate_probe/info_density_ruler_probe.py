"""正文有效信息密度尺 · 第 1 次探针（2026-12-19 22:0x）
对应自发念头：正文有效信息密度尺（是否有一条不依赖样板词表的"信息密度"尺）。

口径（先写清）
- 样本：marketing_page_substance 的 7 个英文站首屏 475 字符窗口（antigravity / linear /
  stripe / vercel / figma / notion / airtable）。excerpt 为工作区内嵌原文的转写件，
  antigravity 转写与 CSV bp_v1 差 7.8pp（72.6 -> 80.4），说明转写不是原样，口径只可当"探针"。
- 候选尺（全部讨厌词表）：
  R1 word-Hnorm   = 词级香农熵 H / log2(n_tokens)   （0..1）
  R2 TTR          = 不重复词数 / 词数
  R3 char-H       = 字符级香农熵（bits/char）
  R4 repeat-bigram= 1 - 不重复词二元组 / 全部词二元组
- 对照：已有样板词占比 bp_v1（CSV 记录值）。
- 判据：若某候选尺在 7 站上跨度太小（<0.15）则无分辨力；若要当"尺"，先看是否与 bp_v1 同向。
  显著性：n=7, df=5, t.05=2.571 -> |r| 临界 0.754。
"""
import math
import re

# (excerpt_475, csv_bp_v1)
EN = {
    "antigravity.google": ("all) --> Copy logo as SVG Copied! Press guidelines Products Use cases Pricing Enterprise Resources Open web app Web app Download Open web app Web app EN English (United States) Bahasa Indonesia (Indonesia) Deutsch (Deutschland) English (Canada) English (United Kingdom) Espa\u00f1ol (Espa\u00f1a) Espa\u00f1ol (M\u00e9xico) Fran\u00e7ais (France) Italiano (Italia) Polski (Polska) Portugu\u00eas (Brasil) \u0939\u093f\u0928\u094d\u0926\u0940 (\u092d\u093e\u0930\u0924) \u0e44\u0e17\u0e22 (\u0e1b\u0e23\u0e30\u0e40\u0e17\u0e28\u0e44\u0e17\u0e22) \u65e5\u672c\u8a9e (\u65e5\u672c) \u7b80\u4f53\u4e2d\u6587 (\u4e2d\u56fd) \u7e41\u9ad4\u4e2d\u6587 (\u53f0\u7063) \ud55c\uad6d\uc5b4 (\ub300\ud55c\ubbfc\uad6d) Explore our next generation produc", 72.6),
    "linear.app": ("Linear \u2013 Plan, build, and review software Skip to content \u2192 Introducing the new Linear The new Linear The place where your team builds. See announcement Learn more \u2192 Product Resources Customers Pricing Now Contact Docs Open app Log in Sign up Where your teams plan, build, and review software Get started Contact sales Get started Contact sales New Workbench \u2192 New Workbench \u2192 Home Issues Documents Pulse Favorites Trip summary Staff notes Workspace Home Automations Initiatives", 56.9),
    "stripe.com/payments": ("Stripe Payments | Global Payment Processing Platform 8 sales reps available We're here to discuss your business needs. Chat now with sales Products Solutions Developers Resources Pricing Dashboard Sign in Sign in Contact sales Back Products Solutions Developers Resources Pricing Dashboard Sign in Sign in See all products Explore our full product catalogue Payments Payments Online payments Terminal In-person payments Agentic commerce Buy, sell or build with agents Managed Pay", 47.1),
    "vercel.com": ("Agentic Infrastructure - Vercel Skip to content Copy Wordmark Copy Logo Download Brand Assets Brand Guidelines Products Agent Stack AI SDK AI Gateway Sandbox Passport Connect eve Core Platform Build and deploy Vercel CI Fluid Compute Content Delivery Observability Workflows Security Tools Next.js Vercel Agent Vercel Plugin Open Source Domains v0 Resources Learn Docs About Blog Changelog Knowledge Base Build AI Apps Web Apps Marketing Sites Platforms Commerce Explore Cust", 21.7),
    "figma.com": ("Figma: The collaborative canvas for design, code, and AI Skip to main content Products What you can do in figma Design and explore Build and ship products Explore all products Figma Design Design and prototype in one place Figma Make Prompt to code anything you can imagine Figma Weave AI workflows for imagery, video, audio, and more Dev Mode Translate designs into code Figma Motion New Animate your designs Figma Specs Beta Capture intent and share context FigJam Collaborate", 15.2),
    "notion.com": ("Product How to Enterprise Resources Notion for Enterprise Small businesses Startups Developers Discover What's New Customer Stories Webinars Templates Consultants Blog Learn Academy Product tours Help Center New: Agent can build forms. See what's new Download the Notion app Pricing Request a demo Download Try Notion Try Notion Open Notion Open Notion Request a demo Log in Log in Open Notion Request a demo Open in ChatGPT Open in Claude Copy prompt Request a demo New page Not", 39.7),
    "airtable.com": ("Airtable: Build Enterprise-ready AI Workflows, Apps & Agents | Airtable Airtable home or view your bases Platform Platform Platform & Products Airtable Platform Unlock the power of a next-gen app-building platform AI App Building Anyone can build \u2014 and everything stays governed AI Agents Deploy agents that act inside your workflows MCP Work from Claude or ChatGPT; the trail lands in Airtable Scale Build apps on top of massive data sets with 100M records Platform Features Cap", 8.2),
}

WIN = 475


def toks(t):
    return [x.lower() for x in re.findall(r"[A-Za-z][A-Za-z'\u00c0-\u024f]+", t)]


def ent(vals):
    n = len(vals)
    c = {}
    for v in vals:
        c[v] = c.get(v, 0) + 1
    return -sum((v / n) * math.log2(v / n) for v in c.values())


def pearson(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    a = sum((i - mx) * (j - my) for i, j in zip(x, y))
    b = math.sqrt(sum((i - mx) ** 2 for i in x)) * math.sqrt(sum((j - my) ** 2 for j in y))
    return a / b if b else 0.0


def main():
    rows = []
    for name, (ex, bp) in EN.items():
        w = ex[:WIN]
        ts = toks(w)
        n, u = len(ts), len(set(ts))
        hn = ent(ts) / math.log2(n)
        ttr = u / n
        ch = ent(w)
        wd = re.findall(r"[a-z]+", w.lower())
        bg = list(zip(wd, wd[1:]))
        rep = 1 - len(set(bg)) / len(bg) if bg else 0.0
        rows.append((name, n, u, hn, ttr, ch, rep, bp))
    print("site                    ntok  Hnorm   TTR  charH  repeat  bp_v1")
    for r in rows:
        print("%-22s %4d  %.3f  %.3f  %.3f  %.3f  %5.1f" % (r[0], r[1], r[3], r[4], r[5], r[6], r[7]))
    bp = [r[7] for r in rows]
    for idx, lab in ((3, "word-Hnorm"), (4, "TTR"), (5, "char-H"), (6, "repeat-bigram")):
        v = [r[idx] for r in rows]
        print("%-14s span=%.3f  r(with bp_v1)=%+.3f  n=7 crit|r|=0.754 sig=%s"
              % (lab, max(v) - min(v), pearson(v, bp), abs(pearson(v, bp)) > 0.754))
    print("r(ntok, bp_v1)=%+.3f" % pearson([r[1] for r in rows], bp))


main()
