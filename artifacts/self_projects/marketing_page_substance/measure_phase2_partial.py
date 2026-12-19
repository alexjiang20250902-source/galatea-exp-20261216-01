"""营销页实质内容占比 · phase_2 追加样本测量（2026-12-19 13:5x）

数据来源：2026-12-19 13:5x 本轮 public_web_fetch 实抓回执（此前被 global_window_cap 拦下的两站）。
注意（诚实局限）：
- 本脚本内嵌的 excerpt 是 tool 回执在对话中显示给我的可见片段，
  字符数 < 1800（见 text_chars_in_script 字段），与 phase_1 的 1800 字符上限**不同量**，
  因此与 phase_1 的样板词占比不可直接纵比，只能作为「同一词表的追加观测」。
- 词表完全沿用 measure_pilot.py 的 BOILERPLATE（约 60 词），未改一个字，保证同尺。
"""

import re

SAMPLES = {
    "vercel.com": {
        "bytes": 617812,
        "excerpt": "Agentic Infrastructure - Vercel Skip to content Copy Wordmark Copy Logo Download Brand Assets Brand Guidelines Products Agent Stack AI SDK AI Gateway Sandbox Passport Connect eve Core Platform Build and deploy Vercel CI Fluid Compute Content Delivery Observability Workflows Security Tools Next.js Vercel Agent Vercel Plugin Open Source Domains v0 Resources Learn Docs About Blog Changelog Knowledge Base Build AI Apps Web Apps Marketing Sites Platforms Commerce Explore Cust",
    },
    "figma.com": {
        "bytes": 933194,
        "excerpt": "Figma: The collaborative canvas for design, code, and AI Skip to main content Products What you can do in figma Design and explore Build and ship products Explore all products Figma Design Design and prototype in one place Figma Make Prompt to code anything you can imagine Figma Weave AI workflows for imagery, video, audio, and more Dev Mode Translate designs into code Figma Motion New Animate your designs Figma Specs Beta Capture intent and share context FigJam Collaborate",
    },
}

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
    print("  html_bytes          :", row["bytes"])
    print("  text_chars_in_script:", len(row["excerpt"]))
    print("  excerpt_word_tokens :", len(toks))
    print("  boilerplate_tokens  :", len(bp), "->", round(ratio * 100, 1), "%")
    print("  top_boilerplate_hits:", sorted(set(bp))[:12])
    return {"name": name, "bytes": row["bytes"], "chars": len(row["excerpt"]),
            "tokens": len(toks), "bp_pct": round(ratio * 100, 1)}


rows = [measure(k, v) for k, v in SAMPLES.items()]

print()
print("SUMMARY (n=2 new, smaller excerpt window than phase_1 -> NOT directly comparable)")
for r in rows:
    print(r["name"], "| bytes:", r["bytes"], "| chars:", r["chars"],
          "| tokens:", r["tokens"], "| bp%:", r["bp_pct"])
print("avg bp% (new 2) =", round(sum(r["bp_pct"] for r in rows) / 2, 1))

# 同尺对照：把 phase_1 的三站缩到与本轮可比的「词表命中率」口径下做一次量级检查
p1 = {"antigravity": 80.4, "linear": 58.3, "stripe": 46.4}
print("phase_1 bp% range:", min(p1.values()), "-", max(p1.values()))
print("new bp% range:", min(r["bp_pct"] for r in rows), "-", max(r["bp_pct"] for r in rows))
