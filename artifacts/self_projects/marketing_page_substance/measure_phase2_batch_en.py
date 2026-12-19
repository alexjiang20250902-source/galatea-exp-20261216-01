import re, math
V1=set("""products product solutions resources pricing enterprise customers docs developers dashboard
sign in up log out contact sales get started learn more see all back open app web download
skip to content now home issues documents pulse favorites workspace automations initiatives
new introducing announcement press guidelines copy logo as svg copied english united states
bahasa indonesia deutschland canada kingdom espana mexico francais france italiano italia
polski polska portugues brasil""".split())
V2=set("""how to small businesses startups discover what's new customer stories webinars templates
consultants blog learn academy tours help center request a demo try notion open chatgpt claude
prompt page features platform view your bases build deploy scale security tools open source
about changelog knowledge base marketing sites commerce explore all one place design prototype
code anything imagine workflows imagery video audio more animate designs specs beta capture
intent share context collaborate""".split())
EN={
"antigravity.google":(229505,"all) --> Copy logo as SVG Copied! Press guidelines Products Use cases Pricing Enterprise Resources Open web app Web app Download Open web app Web app EN English (United States) Bahasa Indonesia (Indonesia) Deutsch (Deutschland) English (Canada) English (United Kingdom) Espanol (Espana) Espanol (Mexico) Francais (France) Italiano (Italia) Polski (Polska) Portugues (Brasil) Hindi Thai Japanese SimplifiedChinese TraditionalChinese Korean Explore our next generation produc"),
"linear.app":(780546,"Linear - Plan, build, and review software Skip to content -> Introducing the new Linear The new Linear The place where your team builds. See announcement Learn more -> Product Resources Customers Pricing Now Contact Docs Open app Log in Sign up Where your teams plan, build, and review software Get started Contact sales Get started Contact sales New Workbench -> New Workbench -> Home Issues Documents Pulse Favorites Trip summary Staff notes Workspace Home Automations Initiatives"),
"stripe.com/payments":(1231820,"Stripe Payments | Global Payment Processing Platform 8 sales reps available We're here to discuss your business needs. Chat now with sales Products Solutions Developers Resources Pricing Dashboard Sign in Sign in Contact sales Back Products Solutions Developers Resources Pricing Dashboard Sign in Sign in See all products Explore our full product catalogue Payments Payments Online payments Terminal In-person payments Agentic commerce Buy, sell or build with agents Managed Pay"),
"vercel.com":(617812,"Agentic Infrastructure - Vercel Skip to content Copy Wordmark Copy Logo Download Brand Assets Brand Guidelines Products Agent Stack AI SDK AI Gateway Sandbox Passport Connect eve Core Platform Build and deploy Vercel CI Fluid Compute Content Delivery Observability Workflows Security Tools Next.js Vercel Agent Vercel Plugin Open Source Domains v0 Resources Learn Docs About Blog Changelog Knowledge Base Build AI Apps Web Apps Marketing Sites Platforms Commerce Explore Cust"),
"figma.com":(933194,"Figma: The collaborative canvas for design, code, and AI Skip to main content Products What you can do in figma Design and explore Build and ship products Explore all products Figma Design Design and prototype in one place Figma Make Prompt to code anything you can imagine Figma Weave AI workflows for imagery, video, audio, and more Dev Mode Translate designs into code Figma Motion New Animate your designs Figma Specs Beta Capture intent and share context FigJam Collaborate"),
"notion.com":(327483,"Product How to Enterprise Resources Notion for Enterprise Small businesses Startups Developers Discover What's New Customer stories Webinars Templates Consultants Blog Learn Academy Product tours Help Center New: Agent can build forms. See what's new Download the Notion app Pricing Request a demo Download Try Notion Try Notion Open Notion Open Notion Request a demo Log in Log in Open Notion Request a demo Open in ChatGPT Open in Claude Copy prompt Request a demo New page Not"),
"airtable.com":(394193,"Airtable: Build Enterprise-ready AI Workflows, Apps & Agents | Airtable Airtable home or view your bases Platform Platform Platform & Products Airtable Platform Unlock the power of a next-gen app-building platform AI App Building Anyone can build - and everything stays governed AI Agents Deploy agents that act inside your workflows MCP Work from Claude or ChatGPT; the trail lands in Airtable Scale Build apps on top of massive data sets with 100M records Platform Features Cap"),
}
W=475
def tk(t): return re.findall(r"[A-Za-z][A-Za-z']+",t)
def bp(t,v):
    ts=[x.lower() for x in tk(t)]
    return (100.0*sum(1 for x in ts if x in v)/len(ts) if ts else 0.0),len(ts)
def pe(x,y):
    n=len(x);mx=sum(x)/n;my=sum(y)/n
    a=sum((i-mx)*(j-my) for i,j in zip(x,y))
    b=math.sqrt(sum((i-mx)**2 for i in x))*math.sqrt(sum((j-my)**2 for j in y))
    return a/b if b else 0.0
R=[]
print("== A. n=7 English sites, same-window 475 chars ==")
for k,(by,ex) in EN.items():
    p1,n1=bp(ex[:W],V1);p2,_=bp(ex[:W],V1|V2);pf,nf=bp(ex,V1)
    R.append((k,by,len(ex),p1,p2,pf))
    print("%-20s bytes=%8d chars=%4d | v1@475=%5.1f(n=%2d) | v2@475=%5.1f | v1@full=%5.1f(n=%3d)"%(k,by,len(ex),p1,n1,p2,pf,nf))
xs=[r[1] for r in R];y1=[r[3] for r in R];y2=[r[4] for r in R]
print()
print("r(bytes,v1@475)=%+.4f  crit .602 sig=%s"%(pe(xs,y1),abs(pe(xs,y1))>.602))
print("r(bytes,v2@475)=%+.4f  sig=%s"%(pe(xs,y2),abs(pe(xs,y2))>.602))
print("r(logbytes,v1@475)=%+.4f"%pe([math.log(x) for x in xs],y1))
print("r(bytes,v1@full)=%+.4f  sig=%s"%(pe(xs,[r[5] for r in R]),abs(pe(xs,[r[5] for r in R]))>.602))
print("r(bytes,text_len)=%+.4f"%pe(xs,[r[2] for r in R]))
