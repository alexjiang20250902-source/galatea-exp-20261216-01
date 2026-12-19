import re
HUB = 'HubSpot | Software & Tools for your Business - Homepage ");background-repeat:no-repeat}[data-cl-brand=hubspot-2025] .cl-input-input::-webkit-resizer{background-image:url("data:image/svg+xml, ")}[data-cl-theme=dark] .cl-input-input::-webkit-resizer{background-image:url("data:image/svg+xml, ")}[data-cl-brand=hubspot-2025] [data-cl-theme=dark] .cl-input-input::-webkit-resizer{background-image:url("data:image/svg+xml, ")}.cl-input-input:is(select){cursor:pointer;appearance:none;…'
ATL = "Skip to content Products Featured Developers Product managers IT professionals Business teams Leadership teams See all apps Featured apps Jira Flexible project management Confluence Knowledge, all in one place Jira Service Management Deliver service at high velocity Atlassian Collections Supercharge teamwork seamlessly Jira Confluence Loom Optimize strategy and outcomes confidently Focus Talent Align Deliver service at high velocity Jira Service Management Customer Service M…"
MON = ". Owner: FLEX --> Skip to main content Skip to footer ONE PLATFORM FOR ANY USE CASE Built for teams and agents working together PMO Projects & delivery Marketing Campaigns & creative Operations Processes & efficiency IT Tickets & support HR Hiring & onboarding Sales Pipeline & deals Legal Contracts & compliance View all use cases PLATFORM capabilities AI agents Agent builder AI assistant Notetaker AI workflows Flexible workspace Vibe coding Dashboards Docs Forms Connectivity…"
DRP = "Dropbox: Secure cloud storage, file sharing, and more Skip to main content Get 3 months free when you buy an annual Dropbox Plus, Standard, or Advanced plan. Offer ends January 1, 2027. Products Dropbox Store, share, and access files across devices Replay Review and approve videos faster Sign Request and add signatures to documents Reclaim.ai Schedule habits, tasks, and meetings with AI Dash Find, organize, and protect company content DocSend Send documents securely and trac…"
def gate(t):
    w = t[:1800]; n = max(len(w), 1); low = w.lower()
    en = len(re.findall(r"[A-Za-z][A-Za-z'\u00c0-\u024f]+", w))
    cjk = len(re.findall(r"[\u4e00-\u9fff]", w))
    br = round(100.0*(w.count("{")+w.count("}"))/n, 2)
    sm = round(100.0*w.count(";")/n, 2)
    di = low.count("data:image"); bi = low.count("background-image")
    rs = []
    if di or bi: rs.append("G1_css_asset_uri")
    if br > 1.5: rs.append("G2_brace_density")
    if en + cjk < 20: rs.append("G3_too_few_tokens")
    if sm > 4.0 and en < 40: rs.append("G4_semicolon_css")
    return ("VALID" if not rs else "INVALID"), rs, dict(chars=len(w), en=en, cjk=cjk, brace=br, semi=sm, di=di, bi=bi)
for name, t in [("hubspot.com", HUB), ("atlassian.com", ATL), ("monday.com", MON), ("dropbox.com", DRP)]:
    v, rs, f = gate(t)
    print("%-14s %-7s %s %s" % (name, v, f, ",".join(rs)))
