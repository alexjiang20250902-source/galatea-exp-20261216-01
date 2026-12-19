"""营销页实质内容占比统计 · 试点测量脚本（纯 Python，可复算）

数据来源：2026-12-19 用 public_web_fetch 对 3 个公开营销首页的静态抓取回执。
注意：抓取回执中的 text_len 被工具统一截断为 1800 字符，因此本试点
只能做「首屏可见文本构成抽样」，不能当作全页精确占比。
"""

import re

# ---- 真实抓取回执（字节数来自工具返回的 bytes 字段） ----
SAMPLES = {
    "antigravity.google": {
        "bytes": 229505,
        "text_len_capped": 1800,
        "excerpt": "all) --> Copy logo as SVG Copied! Press guidelines Products Use cases Pricing Enterprise Resources Open web app Web app Download Open web app Web app EN English (United States) Bahasa Indonesia (Indonesia) Deutsch (Deutschland) English (Canada) English (United Kingdom) Espa\u00f1ol (Espa\u00f1a) Espa\u00f1ol (M\u00e9xico) Fran\u00e7ais (France) Italiano (Italia) Polski (Polska) Portugu\u00eas (Brasil) \u0939\u093f\u0928\u094d\u0926\u0940 (\u092d\u093e\u0930\u0924) \u0e44\u0e17\u0e22 (\u0e1b\u0e23\u0e30\u0e40\u0e17\u0e28\u0e44\u0e17\u0e22) \u65e5\u672c\u8a9e (\u65e5\u672c) \u7b80\u4f53\u4e2d\u6587 (\u4e2d\u56fd) \u7e41\u9ad4\u4e2d\u6587 (\u53f0\u7063) \ud55c\uad6d\uc5b4 (\ub300\ud55c\ubbfc\uad6d) Explore our next generation produc\u2026",
    },
    "linear.app": {
        "bytes": 780546,
        "text_len_capped": 1800,
        "excerpt": "Linear \u2013 Plan, build, and review software Skip to content \u2192 Introducing the new Linear The new Linear The place where your team builds. See announcement Learn more \u2192 Product Resources Customers Pricing Now Contact Docs Open app Log in Sign up Where your teams plan, build, and review software Get started Contact sales Get started Contact sales New Workbench \u2192 New Workbench \u2192 Home Issues Documents Pulse Favorites Trip summary Staff notes Workspace Home Automations Initiatives\u2026",
    },
    "stripe.com/payments": {
        "bytes": 1231820,
        "text_len_capped": 1800,
        "excerpt": "Stripe Payments | Global Payment Processing Platform 8 sales reps available We're here to discuss your business needs. Chat now with sales Products Solutions Developers Resources Pricing Dashboard Sign in Sign in Contact sales Back Products Solutions Developers Resources Pricing Dashboard Sign in Sign in See all products Explore our full product catalogue Payments Payments Online payments Terminal In-person payments Agentic commerce Buy, sell or build with agents Managed Pay\u2026",
    },
}

# 导航/样板词表（人工标注：出现在页头、页脚、语言切换、行动号召里的词）
BOILERPLATE = set("""
products product solutions resources pricing enterprise customers docs developers dashboard
sign in up log out contact sales get started learn more see all back open app web download
skip to content now home issues documents pulse favorites workspace automations initiatives
new introducing announcement press guidelines copy logo as svg copied
english united states bahasa indonesia deutschland canada kingdom espa\u00f1a m\u00e9xico
fran\u00e7ais france italiano italia polski polska portugu\u00eas brasil
""".split())


def tokens(text):
    return re.findall(r"[A-Za-z][A-Za-z'\u00c0-\u024f]+", text)


def measure(name, row):
    toks = tokens(row["excerpt"])
    lower = [t.lower() for t in toks]
    bp = [t for t in lower if t in BOILERPLATE]
    ratio = len(bp) / len(toks) if toks else 0.0
    print("==", name)
    print("  html_bytes            :", row["bytes"])
    print("  text_chars_capped     :", row["text_len_capped"])
    print("  bytes_per_text_char   :", round(row["bytes"] / row["text_len_capped"], 1))
    print("  excerpt_word_tokens   :", len(toks))
    print("  boilerplate_tokens    :", len(bp), "->", round(ratio * 100, 1), "%")
    print("  content_like_tokens   :", len(toks) - len(bp))
    return {"name": name, "bytes": row["bytes"], "tokens": len(toks),
            "boilerplate_ratio_pct": round(ratio * 100, 1)}


rows = [measure(k, v) for k, v in SAMPLES.items()]
print()
print("SUMMARY")
for r in rows:
    print(r["name"], "| bytes:", r["bytes"], "| 首屏样板词占比:", r["boilerplate_ratio_pct"], "%")
print("avg_boilerplate_ratio_pct =",
      round(sum(r["boilerplate_ratio_pct"] for r in rows) / len(rows), 1))
print("avg_bytes =", round(sum(r["bytes"] for r in rows) / len(rows)))
