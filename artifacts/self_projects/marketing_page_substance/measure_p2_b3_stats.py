import re, math
V1 = set("products product solutions resources pricing enterprise customers docs developers dashboard sign in up log out contact sales get started learn more see all back open app web download skip to content now home issues documents pulse favorites workspace automations initiatives new introducing announcement press guidelines copy logo as svg copied english united states bahasa indonesia deutschland canada kingdom españa méxico français france italiano italia polski polska português brasil".split())
V2 = set("how to small businesses startups discover what's new customer stories webinars templates consultants blog learn academy tours help center request a demo try notion open chatgpt claude prompt page features platform view your bases build deploy scale security tools open source about changelog knowledge base marketing sites commerce explore all one place design prototype code anything imagine workflows imagery video audio more animate designs specs beta capture intent share context collaborate".split())
OLD = [("antigravity.google",229505,72.6,74.2),("linear.app",780546,56.9,63.9),("stripe.com/payments",1231820,47.1,54.4),("vercel.com",617812,21.7,46.4),("figma.com",933194,15.2,53.2),("notion.com",327483,39.7,93.2),("airtable.com",394193,8.2,35.6),("slack.com",256978,20.3,35.4),("asana.com",901894,17.9,22.4),("zapier.com",580538,6.4,17.9)]
NEW = {
"atlassian.com": (1174333, "Skip to content Products Featured Developers Product managers IT professionals Business teams Leadership teams See all apps Featured apps Jira Flexible project management Confluence Knowledge, all in one place Jira Service Management Deliver service at high velocity Atlassian Collections Supercharge teamwork seamlessly Jira Confluence Loom Optimize strategy and outcomes confidently Focus Talent Align Deliver service at high velocity Jira Service Management Customer Service M…"),
"monday.com": (620175, ". Owner: FLEX --> Skip to main content Skip to footer ONE PLATFORM FOR ANY USE CASE Built for teams and agents working together PMO Projects & delivery Marketing Campaigns & creative Operations Processes & efficiency IT Tickets & support HR Hiring & onboarding Sales Pipeline & deals Legal Contracts & compliance View all use cases PLATFORM capabilities AI agents Agent builder AI assistant Notetaker AI workflows Flexible workspace Vibe coding Dashboards Docs Forms Connectivity…"),
"dropbox.com": (645872, "Dropbox: Secure cloud storage, file sharing, and more Skip to main content Get 3 months free when you buy an annual Dropbox Plus, Standard, or Advanced plan. Offer ends January 1, 2027. Products Dropbox Store, share, and access files across devices Replay Review and approve videos faster Sign Request and add signatures to documents Reclaim.ai Schedule habits, tasks, and meetings with AI Dash Find, organize, and protect company content DocSend Send documents securely and trac…"),
}
WIN = 475
def toks(t):
    return re.findall(r"[A-Za-z][A-Za-z'\u00c0-\u024f]+", t)
def bp(text, vocab):
    ts = [x.lower() for x in toks(text)]
    hit = sum(1 for x in ts if x in vocab)
    return (100.0 * hit / len(ts) if ts else 0.0), len(ts)
def pearson(x, y):
    n = len(x); mx = sum(x)/n; my = sum(y)/n
    num = sum((a-mx)*(b-my) for a, b in zip(x, y))
    dx = math.sqrt(sum((a-mx)**2 for a in x)); dy = math.sqrt(sum((b-my)**2 for b in y))
    return num/(dx*dy) if dx and dy else 0.0
def crit(n):
    tt = {3:3.182,4:2.776,5:2.571,6:2.447,7:2.365,8:2.306,9:2.262,10:2.228,11:2.201,12:2.179,13:2.160,14:2.145,15:2.131}
    df = n-2; t = tt.get(df, 1.96)
    return math.sqrt(t*t/(t*t+df))
new = []
for k, (by, ex) in NEW.items():
    p1, n1 = bp(ex[:WIN], V1); p2, _ = bp(ex[:WIN], V1 | V2)
    new.append((k, by, round(p1,1), round(p2,1)))
    print("%-16s bytes=%8d chars=%3d words=%3d v1=%5.1f v2=%5.1f" % (k, by, len(ex), n1, p1, p2))
allr = OLD + new
bs = [r[1] for r in allr]; b1 = [r[2] for r in allr]; b2 = [r[3] for r in allr]; lb = [math.log(b) for b in bs]
print()
print("n=%d r(bytes,v1)=%+.4f r(bytes,v2)=%+.4f r(logb,v1)=%+.4f r(logb,v2)=%+.4f" % (len(allr), pearson(bs,b1), pearson(bs,b2), pearson(lb,b1), pearson(lb,b2)))
print("crit |r| .05: n=10 %.3f  n=13 %.3f  -> sig? %s %s" % (crit(10), crit(13), abs(pearson(bs,b1))>crit(13), abs(pearson(bs,b2))>crit(13)))
print("n=10 check: %+.4f %+.4f" % (pearson(bs[:10], b1[:10]), pearson(bs[:10], b2[:10])))
print("v1 range %.1f~%.1f mean %.1f | v2 range %.1f~%.1f mean %.1f" % (min(b1), max(b1), sum(b1)/len(b1), min(b2), max(b2), sum(b2)/len(b2)))
for r in sorted(allr, key=lambda x: x[2]):
    print("  %-22s %5.1f bytes=%8d" % (r[0], r[2], r[1]))
