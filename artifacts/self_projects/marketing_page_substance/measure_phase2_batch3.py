"""营销页实质内容占比 · phase_2 追加批次 3 + 「可见文本有效性闸门」回算（2026-12-19 14:5x）

本轮 public_web_fetch 实抓 3 个新英文站：atlassian.com / monday.com / dropbox.com
（canva.com 第 4 次被 global_window_cap 拦下，未入样本）。

两件事都在本脚本里一次做完：
1) 「可见文本有效性闸门」写成脚本内规则，回算历史 10 站 + 本轮 3 站 + hubspot 作废样本；
   invalid 该被标出的必须被标出（hubspot），valid 该放的必须放行（不误杀）。
2) 冻结词表 V1 / V2、同窗口 475 字符口径，并表 n=13 复算 r(bytes, bp@475)。

闸门规则（对窗口 min(1800, len(text)) 生效，先验设定，未按结果调阈值）：
   G1  含 'data:image' 或 'background-image' → CSS/内联资源污染 → invalid
   G2  '{' + '}' 字符密度 > 1.5% → 样式表污染 → invalid
   G3  英文 token 数 + CJK 字符数 < 20 → 无可测正文 → invalid
   G4  ';' 密度 > 4% 且英文 token 数 < 40 → 疑似 CSS 串 → invalid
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

SAMPLES = {
    # 历史 7 站（phase_1 + phase_2 partial + batch1）
    "antigravity.google": (229505, "all) --> Copy logo as SVG Copied! Press guidelines Products Use cases Pricing Enterprise Resources Open web app Web app Download Open web app Web app EN English (United States) Bahasa Indonesia (Indonesia) Deutsch (Deutschland) English (Canada) English (United Kingdom) Español (España) Español (México) Français (France) Italiano (Italia) Polski (Polska) Português (Brasil) हिन्दी (भारत) ไทย (ประเทศไทย) 日本語 (日本) 简体中文 (中国) 繁體中文 (台灣) 한국어 (대한민국) Explore our next generation produc…"),
    "linear.app": (780546, "Linear – Plan, build, and review software Skip to content → Introducing the new Linear The new Linear The place where your team builds. See announcement Learn more → Product Resources Customers Pricing Now Contact Docs Open app Log in Sign up Where your teams plan, build, and review software Get started Contact sales Get started Contact sales New Workbench → New Workbench → Home Issues Documents Pulse Favorites Trip summary Staff notes Workspace Home Automations Initiatives…"),
    "stripe.com/payments": (1231820, "Stripe Payments | Global Payment Processing Platform 8 sales reps available We're here to discuss your business needs. Chat now with sales Products Solutions Developers Resources Pricing Dashboard Sign in Sign in Contact sales Back Products Solutions Developers Resources Pricing Dashboard Sign in Sign in See all products Explore our full product catalogue Payments Payments Online payments Terminal In-person payments Agentic commerce Buy, sell or build with agents Managed Pay…"),
    "vercel.com": (617812, "Agentic Infrastructure - Vercel Skip to content Copy Wordmark Copy Logo Download Brand Assets Brand Guidelines Products Agent Stack AI SDK AI Gateway Sandbox Passport Connect eve Core Platform Build and deploy Vercel CI Fluid Compute Content Delivery Observability Workflows Security Tools Next.js Vercel Agent Vercel Plugin Open Source Domains v0 Resources Learn Docs About Blog Changelog Knowledge Base Build AI Apps Web Apps Marketing Sites Platforms Commerce Explore Cust"),
    "figma.com": (933194, "Figma: The collaborative canvas for design, code, and AI Skip to main content Products What you can do in figma Design and explore Build and ship products Explore all products Figma Design Design and prototype in one place Figma Make Prompt to code anything you can imagine Figma Weave AI workflows for imagery, video, audio, and more Dev Mode Translate designs into code Figma Motion New Animate your designs Figma Specs Beta Capture intent and share context FigJam Collaborate"),
    "notion.com": (327483, "Product How to Enterprise Resources Notion for Enterprise Small businesses Startups Developers Discover What's New Customer stories Webinars Templates Consultants Blog Learn Academy Product tours Help Center New: Agent can build forms. See what's new Download the Notion app Pricing Request a demo Download Try Notion Try Notion Open Notion Open Notion Request a demo Log in Log in Open Notion Request a demo Open in ChatGPT Open in Claude Copy prompt Request a demo New page Not…"),
    "airtable.com": (394193, "Airtable: Build Enterprise-ready AI Workflows, Apps & Agents | Airtable Airtable home or view your bases Platform Platform Platform & Products Airtable Platform Unlock the power of a next-gen app-building platform AI App Building Anyone can build — and everything stays governed AI Agents Deploy agents that act inside your workflows MCP Work from Claude or ChatGPT; the trail lands in Airtable Scale Build apps on top of massive data sets with 100M records Platform Features Cap…"),
    # batch 2（3 站有效）
    "slack.com": (256978, "Slack | AI work platform and productivity tools Skip to main content Search Sign in Request a demo Get started Get started Back Product COLLABORATE Channels Chat and work together Slack Connect Work with external partners Meetings & video Video chat with your team Canvas Create, edit and share docs Lists Manage projects in Slack WORK WITH AI Slackbot Meet your new AI teammate Slack Code New Build with people and agents Native AI Save time with built-in AI Agentforce Team up…"),
    "asana.com": (901894, "Asana: AI Project Management Software & Agentic Workflows Products Solutions Learning & support Pricing Choose your preferred language Log in Contact sales Get started Launch Asana Upgrade Contact sales Products Agentic Work Management For cross-functional teams Asana Service Management For service teams Asana Client Management For teams delivering client work Command by Asana For developer teams StackAI by Asana For every critical workflow AI Platform AI Teammates Ready-to-…"),
    "zapier.com": (580538, "Zapier: Automate AI Workflows, Agents, and Apps Platform Zapier automation platform AI-powered automation across 10,000+ apps. On Zapier, or in your AI agent. On every plan Zaps Automated workflows Zapier MCP Zapier in any AI tool Integrations 10,000+ app connections Tables Built-in data storage What you can do Build with your agent Your agent reaches your whole stack, 10,000+ apps Run it on Zapier Zaps start on an app event or a schedule and run on their own Maintain your w…"),
    # batch 3（本轮 3 站）
    "atlassian.com": (1174333, "Skip to content Products Featured Developers Product managers IT professionals Business teams Leadership teams See all apps Featured apps Jira Flexible project management Confluence Knowledge, all in one place Jira Service Management Deliver service at high velocity Atlassian Collections Supercharge teamwork seamlessly Jira Confluence Loom Optimize strategy and outcomes confidently Focus Talent Align Deliver service at high velocity Jira Service Management Customer Service M…"),
    "monday.com": (620175, ". Owner: FLEX --> Skip to main content Skip to footer ONE PLATFORM FOR ANY USE CASE Built for teams and agents working together PMO Projects & delivery Marketing Campaigns & creative Operations Processes & efficiency IT Tickets & support HR Hiring & onboarding Sales Pipeline & deals Legal Contracts & compliance View all use cases PLATFORM capabilities AI agents Agent builder AI assistant Notetaker AI workflows Flexible workspace Vibe coding Dashboards Docs Forms Connectivity…"),
    "dropbox.com": (645872, "Dropbox: Secure cloud storage, file sharing, and more Skip to main content Get 3 months free when you buy an annual Dropbox Plus, Standard, or Advanced plan. Offer ends January 1, 2027. Products Dropbox Store, share, and access files across devices Replay Review and approve videos faster Sign Request and add signatures to documents Reclaim.ai Schedule habits, tasks, and meetings with AI Dash Find, organize, and protect company content DocSend Send documents securely and trac…"),
}

INVALID_CANDIDATES = {
    "hubspot.com": (688973, "HubSpot | Software & Tools for your Business - Homepage \");background-repeat:no-repeat}[data-cl-brand=hubspot-2025] .cl-input-input::-webkit-resizer{background-image:url(\"data:image/svg+xml, \")}[data-cl-theme=dark] .cl-input-input::-webkit-resizer{background-image:url(\"data:image/svg+xml, \")}[data-cl-brand=hubspot-2025] [data-cl-theme=dark] .cl-input-input::-webkit-resizer{background-image:url(\"data:image/svg+xml, \")}.cl-input-input:is(select){cursor:pointer;appearance:none;…"),
}

WIN = 475
GATE_WIN = 1800


def toks(t):
    return re.findall(r"[A-Za-z][A-Za-z'\u00c0-\u024f]+", t)


def bp_pct(text, vocab):
    ts = [x.lower() for x in toks(text)]
    if not ts:
        return 0.0, 0
    hit = sum(1 for x in ts if x in vocab)
    return 100.0 * hit / len(ts), len(ts)


def gate(text):
    """可见文本有效性闸门 -> (valid: bool, reasons: list, feats: dict)"""
    w = text[:GATE_WIN]
    n = max(len(w), 1)
    low = w.lower()
    en_words = len(toks(w))
    cjk = len(re.findall(r"[\u4e00-\u9fff]", w))
    braces = w.count("{") + w.count("}")
    semis = w.count(";")
    feats = {"chars": len(w), "en_words": en_words, "cjk": cjk,
             "brace_density_pct": round(100.0 * braces / n, 2),
             "semi_density_pct": round(100.0 * semis / n, 2),
             "data_image_hits": low.count("data:image"),
             "background_image_hits": low.count("background-image")}
    reasons = []
    if feats["data_image_hits"] > 0 or feats["background_image_hits"] > 0:
        reasons.append("G1_css_asset_uri")
    if feats["brace_density_pct"] > 1.5:
        reasons.append("G2_brace_density")
    if en_words + cjk < 20:
        reasons.append("G3_too_few_tokens")
    if feats["semi_density_pct"] > 4.0 and en_words < 40:
        reasons.append("G4_semicolon_css")
    return (len(reasons) == 0), reasons, feats


def pearson(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a - mx) ** 2 for a in x))
    dy = math.sqrt(sum((b - my) ** 2 for b in y))
    return num / (dx * dy) if dx and dy else 0.0


def crit_r(n):
    ttab = {3: 3.182, 4: 2.776, 5: 2.571, 6: 2.447, 7: 2.365, 8: 2.306, 9: 2.262,
            10: 2.228, 11: 2.201, 12: 2.179, 13: 2.160, 14: 2.145, 15: 2.131}
    df = n - 2
    t = ttab.get(df, 1.96)
    return math.sqrt(t * t / (t * t + df))


print("=== A. 闸门回算：历史 10 站 + 本轮 3 站 ===")
rows = []
for name, (by, ex) in SAMPLES.items():
    ok, why, f = gate(ex)
    p1, n1 = bp_pct(ex[:WIN], V1)
    p2, _ = bp_pct(ex[:WIN], V1 | V2)
    rows.append((name, by, p1, p2, n1, ok, why))
    print("%-22s %8d chars=%4d en_words=%3d cjk=%3d brace%%=%5.2f data:image=%d -> %s %s | v1=%5.1f v2=%5.1f"
          % (name, by, f["chars"], f["en_words"], f["cjk"], f["brace_density_pct"],
             f["data_image_hits"], "VALID" if ok else "INVALID", ",".join(why), p1, p2))

print()
print("=== B. 闸门对作废样本的识别（必须 INVALID）===")
for name, (by, ex) in INVALID_CANDIDATES.items():
    ok, why, f = gate(ex)
    print("%-16s %8d chars=%4d en_words=%3d brace%%=%5.2f data:image=%d -> %s [%s]"
          % (name, by, f["chars"], f["en_words"], f["brace_density_pct"],
             f["data_image_hits"], "VALID(误放行!)" if ok else "INVALID", ",".join(why)))

valid_rows = [r for r in rows if r[5]]
print()
print("闸门后有效英文样本 n = %d / %d" % (len(valid_rows), len(rows)))

bs = [r[1] for r in valid_rows]
b1 = [r[2] for r in valid_rows]
b2 = [r[3] for r in valid_rows]
lb = [math.log(b) for b in bs]

print()
print("=== C. n=%d 并表复算（同窗口 475 字符，冻结词表）===" % len(valid_rows))
print("r(bytes, v1@475)      = %+.4f   |r|>%.3f ? %s"
      % (pearson(bs, b1), crit_r(len(valid_rows)), abs(pearson(bs, b1)) > crit_r(len(valid_rows))))
print("r(bytes, v2@475)      = %+.4f   |r|>%.3f ? %s"
      % (pearson(bs, b2), crit_r(len(valid_rows)), abs(pearson(bs, b2)) > crit_r(len(valid_rows))))
print("r(log bytes, v1@475)  = %+.4f" % pearson(lb, b1))
print("r(log bytes, v2@475)  = %+.4f" % pearson(lb, b2))
print("临界 |r| (双侧 .05): n=10 -> %.3f ; n=13 -> %.3f" % (crit_r(10), crit_r(13)))

if len(valid_rows) >= 14:
    pass

# 与上一轮 n=10 的对照（前 10 条）
first10 = [r for r in valid_rows[:10]]
print()
print("=== D. 上轮 n=10 复算（复现性检查） ===")
print("n=10 r(bytes, v1)=%+.4f  r(bytes, v2)=%+.4f"
      % (pearson([r[1] for r in first10], [r[2] for r in first10]),
         pearson([r[1] for r in first10], [r[3] for r in first10])))

print()
print("=== E. 排名（v1@475，升序） ===")
for r in sorted(valid_rows, key=lambda x: x[2]):
    print("  %-22s %5.1f  bytes=%8d" % (r[0], r[2], r[1]))
print()
print("v1 范围 %.1f ~ %.1f ; 均值 %.1f" % (min(b1), max(b1), sum(b1) / len(b1)))
print("v2 范围 %.1f ~ %.1f ; 均值 %.1f" % (min(b2), max(b2), sum(b2) / len(b2)))
