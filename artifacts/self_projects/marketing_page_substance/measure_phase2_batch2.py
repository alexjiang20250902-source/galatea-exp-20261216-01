"""营销页实质内容占比统计 · phase_2 追加批次 2（2026-12-19 14:4x）

本轮 public_web_fetch 实抓 4 个新样本：slack.com / asana.com / zapier.com / hubspot.com。
沿用 phase_2 冻结词表 V1 / V2（一字未改），同窗口 475 字符口径，与既有 7 个英文站并表。
诚实前提：
1. hubspot.com 回执 text_len=1800 但前 1800 字符是内联 CSS（background-image data URI），
   属「回执被样式表污染」，不构成可测正文 → 标记无效，不入统计。
2. 其余 3 站为正常可见文本回执，text_len=1800（触顶）。
3. 全量 EN 11 站（7 旧 + 3 新有效 + 1 无效另列）并表复算 r(bytes, bp_v1@475) 与 r(bytes, bp_v2@475)。
"""

import re
import math

V1 = set("""
products product solutions resources pricing enterprise customers docs developers dashboard
sign in up log out contact sales get started learn more see all back open app web download
skip to content now home issues documents pulse favorites workspace automations initiatives
new introducing announcement press guidelines copy logo as svg copied
english united states bahasa indonesia deutschland canada kingdom españa méxico
français france italiano italia polski polska português brasil
""".split())

V2 = set("""
how to small businesses startups discover what's new customer stories webinars templates
consultants blog learn academy tours help center request a demo try notion open chatgpt
claude prompt page features platform view your bases build deploy scale security tools open source
about changelog knowledge base marketing sites commerce explore all one place design prototype
code anything imagine workflows imagery video audio more animate designs specs beta capture
intent share context collaborate
""".split())

OLD = {
    "antigravity.google": (229505, 72.6, 74.2),
    "linear.app": (780546, 56.9, 63.9),
    "stripe.com/payments": (1231820, 47.1, 54.4),
    "vercel.com": (617812, 21.7, 46.4),
    "figma.com": (933194, 15.2, 53.2),
    "notion.com": (327483, 39.7, 93.2),
    "airtable.com": (394193, 8.2, 35.6),
}

NEW = {
    "slack.com": (256978, "Slack | AI work platform and productivity tools Skip to main content Search Sign in Request a demo Get started Get started Back Product COLLABORATE Channels Chat and work together Slack Connect Work with external partners Meetings & video Video chat with your team Canvas Create, edit and share docs Lists Manage projects in Slack WORK WITH AI Slackbot Meet your new AI teammate Slack Code New Build with people and agents Native AI Save time with built-in AI Agentforce Team up…"),
    "asana.com": (901894, "Asana: AI Project Management Software & Agentic Workflows Products Solutions Learning & support Pricing Choose your preferred language Log in Contact sales Get started Launch Asana Upgrade Contact sales Products Agentic Work Management For cross-functional teams Asana Service Management For service teams Asana Client Management For teams delivering client work Command by Asana For developer teams StackAI by Asana For every critical workflow AI Platform AI Teammates Ready-to-…"),
    "zapier.com": (580538, "Zapier: Automate AI Workflows, Agents, and Apps Platform Zapier automation platform AI-powered automation across 10,000+ apps. On Zapier, or in your AI agent. On every plan Zaps Automated workflows Zapier MCP Zapier in any AI tool Integrations 10,000+ app connections Tables Built-in data storage What you can do Build with your agent Your agent reaches your whole stack, 10,000+ apps Run it on Zapier Zaps start on an app event or a schedule and run on their own Maintain your w…"),
}

INVALID = {
    "hubspot.com": (688973, "回执前 1800 字符为内联 CSS（data:image/svg+xml background-image 规则），非可见文本，作废不入统计"),
}

WIN = 475


def toks(t):
    return re.findall(r"[A-Za-z][A-Za-z'\u00c0-\u024f]+", t)


def bp_pct(text, vocab):
    ts = [x.lower() for x in toks(text)]
    if not ts:
        return 0.0, 0
    hit = sum(1 for x in ts if x in vocab)
    return 100.0 * hit / len(ts), len(ts)


def pearson(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a - mx) ** 2 for a in x))
    dy = math.sqrt(sum((b - my) ** 2 for b in y))
    return num / (dx * dy) if dx and dy else 0.0


print("=== 新批次 3 站（同窗口 475 字符，冻结词表） ===")
newrows = []
for name, (by, ex) in NEW.items():
    p1, n1 = bp_pct(ex[:WIN], V1)
    p2, n2 = bp_pct(ex[:WIN], V1 | V2)
    newrows.append((name, by, round(p1, 1), round(p2, 1), n1))
    print("%-16s bytes=%8d excerpt_chars=%3d en_words=%3d | bp_v1=%5.1f | bp_v2=%5.1f"
          % (name, by, len(ex), n1, p1, p2))

print()
print("=== 无效回执 ===")
for k, (by, why) in INVALID.items():
    print("%-16s bytes=%8d INVALID: %s" % (k, by, why))

print()
print("=== 并表：英文 10 站（7 旧 + 3 新） ===")
allrows = [(k, v[0], v[1], v[2]) for k, v in OLD.items()] + [(r[0], r[1], r[2], r[3]) for r in newrows]
for r in allrows:
    print("%-22s %9d  v1=%5.1f  v2=%5.1f" % r)

bs = [r[1] for r in allrows]
b1 = [r[2] for r in allrows]
b2 = [r[3] for r in allrows]
lb = [math.log(b) for b in bs]
print()
print("n=%d  r(bytes, v1@475)=%.4f  r(bytes, v2@475)=%.4f  r(logbytes, v1)=%.4f  r(logbytes, v2)=%.4f"
      % (len(allrows), pearson(bs, b1), pearson(bs, b2), pearson(lb, b1), pearson(lb, b2)))
print("均值 bp_v1=%.1f  bp_v2=%.1f" % (sum(b1) / len(b1), sum(b2) / len(b2)))

print()
print("=== 旧 7 站基线（复核，应与历史一致） ===")
o = list(OLD.items())
print("n=7  r(bytes, v1)=%.4f  r(bytes, v2)=%.4f"
      % (pearson([x[1][0] for x in o], [x[1][1] for x in o]),
         pearson([x[1][0] for x in o], [x[1][2] for x in o])))

# 临界值：双侧 alpha=.05 的 r 临界 = sqrt(t^2/(t^2+df)), df=n-2, t 用近似表
def crit_r(n):
    df = n - 2
    # 双侧 .05 t 临界近似（df 较小用查表近似）
    ttab = {3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262, 10: 2.228}
    t = ttab.get(df, 1.96)
    return math.sqrt(t * t / (t * t + df))


print()
print("临界 |r| (双侧 .05): n=7 -> %.3f ; n=10 -> %.3f" % (crit_r(7), crit_r(10)))

print()
print("=== 逐站排名 v1@475（升序） ===")
for r in sorted(allrows, key=lambda x: x[2]):
    tag = "旧" if r[0] in OLD else "新"
    print("  %-22s %5.1f  [%s]" % (r[0], r[2], tag))
