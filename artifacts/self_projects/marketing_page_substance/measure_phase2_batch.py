"""营销页实质内容占比统计 · phase_2 批量追加测量（2026-12-19 14:0x）

本轮 public_web_fetch 实抓 4 个新样本（notion.com / aliyun.com / airtable.com / dingtalk.com），
与 phase_1 三站 + phase_2 partial 两站合并为 n=9 的同尺对照。

诚实前提（先写清楚）：
1. 所有回执 text_len 天花板 = 1800 字符（截断）；vercel / figma 两站回执只有 ~475 字符，
   所以「同窗口对照」统一取每段 excerpt 的前 475 字符；「1800 窗口」只用 6 个满窗样本。
2. 词表：v1 = phase_1 的 BOILERPLATE（约 60 词，未改一字）；v2 = v1 + 本轮肉眼可见的
   新样板词（Request a demo / Learn / Academy / Help Center / Copy prompt ...），已显式列出。
3. 中文页：英文词表抓不到中文样板词，故中文样本单列，用「CJK 字符数」当分母、
   中文样板短语命中字符数当分子；不与英文 bp% 混算 r。
4. dingtalk.com 的 text_len=117 < 1800（未触顶）→ 可用来检验 phase_1 派生的
   「text_len<1800 且 text/bytes<1% → 疑似 JS 壳」合取规则（新样本，非拟合内样本）。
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

V2_EXTRA = set("""
how to small businesses startups discover what's new customer stories webinars templates
consultants blog learn academy tours help center request a demo try notion open chatgpt
claude prompt page features platform products' home view your bases build deploy scale
security tools open source about changelog knowledge base marketing sites commerce explore
all one place design prototype code anything imagine workflows imagery video audio more
animate designs specs beta capture intent share context collaborate
""".split())

EN = {
    # name: (bytes, text_len, excerpt)
    "antigravity.google": (229505, 1800, "all) --> Copy logo as SVG Copied! Press guidelines Products Use cases Pricing Enterprise Resources Open web app Web app Download Open web app Web app EN English (United States) Bahasa Indonesia (Indonesia) Deutsch (Deutschland) English (Canada) English (United Kingdom) Español (España) Español (México) Français (France) Italiano (Italia) Polski (Polska) Português (Brasil) हिन्दी (भारत) ไทย (ประเทศไทย) 日本語 (日本) 简体中文 (中国) 繁體中文 (台灣) 한국어 (대한민국) Explore our next generation produc…"),
    "linear.app": (780546, 1800, "Linear – Plan, build, and review software Skip to content → Introducing the new Linear The new Linear The place where your team builds. See announcement Learn more → Product Resources Customers Pricing Now Contact Docs Open app Log in Sign up Where your teams plan, build, and review software Get started Contact sales Get started Contact sales New Workbench → New Workbench → Home Issues Documents Pulse Favorites Trip summary Staff notes Workspace Home Automations Initiatives…"),
    "stripe.com/payments": (1231820, 1800, "Stripe Payments | Global Payment Processing Platform 8 sales reps available We're here to discuss your business needs. Chat now with sales Products Solutions Developers Resources Pricing Dashboard Sign in Sign in Contact sales Back Products Solutions Developers Resources Pricing Dashboard Sign in Sign in See all products Explore our full product catalogue Payments Payments Online payments Terminal In-person payments Agentic commerce Buy, sell or build with agents Managed Pay…"),
    "vercel.com": (617812, 1800, "Agentic Infrastructure - Vercel Skip to content Copy Wordmark Copy Logo Download Brand Assets Brand Guidelines Products Agent Stack AI SDK AI Gateway Sandbox Passport Connect eve Core Platform Build and deploy Vercel CI Fluid Compute Content Delivery Observability Workflows Security Tools Next.js Vercel Agent Vercel Plugin Open Source Domains v0 Resources Learn Docs About Blog Changelog Knowledge Base Build AI Apps Web Apps Marketing Sites Platforms Commerce Explore Cust"),
    "figma.com": (933194, 1800, "Figma: The collaborative canvas for design, code, and AI Skip to main content Products What you can do in figma Design and explore Build and ship products Explore all products Figma Design Design and prototype in one place Figma Make Prompt to code anything you can imagine Figma Weave AI workflows for imagery, video, audio, and more Dev Mode Translate designs into code Figma Motion New Animate your designs Figma Specs Beta Capture intent and share context FigJam Collaborate"),
    "notion.com": (327483, 1800, "Product How to Enterprise Resources Notion for Enterprise Small businesses Startups Developers Discover What's New Customer stories Webinars Templates Consultants Blog Learn Academy Product tours Help Center New: Agent can build forms. See what's new Download the Notion app Pricing Request a demo Download Try Notion Try Notion Open Notion Open Notion Request a demo Log in Log in Open Notion Request a demo Open in ChatGPT Open in Claude Copy prompt Request a demo New page Not…"),
    "airtable.com": (394193, 1800, "Airtable: Build Enterprise-ready AI Workflows, Apps & Agents | Airtable Airtable home or view your bases Platform Platform Platform & Products Airtable Platform Unlock the power of a next-gen app-building platform AI App Building Anyone can build — and everything stays governed AI Agents Deploy agents that act inside your workflows MCP Work from Claude or ChatGPT; the trail lands in Airtable Scale Build apps on top of massive data sets with 100M records Platform Features Cap…"),
}

# 中文页：单独口径（CJK 字符），不与英文 bp% 混算
CN = {
    "aliyun.com": (265049, 1800, "大模型 产品 解决方案 权益 定价 AI 应用市场 伙伴 服务 了解阿里云 查看 全部搜索结果 AI 助理 文档 备案 控制台 HappyWan 重磅发布 45 秒视频一次性直出，最多支持 70 个参考输入，创作更精准可控，同步上线 Token Plan 低至 5 折 立即抢购 了解详情 千问办公 29.9 元，前沿模型限免 从手头资料，到拿得出手的成果，省去繁琐工作，让想法轻松落地 15 元 AI 建站，9.9 元建小程序 能力更稳，价格更省：限时送.CN 域名 + ICP 备案 + 2000 灵感值 云服务器 99 元/年，续费不涨价 2 核 2G 3M不限流量，一口价锁至 2029 年，送安全防护与备份 Token Plan 订阅方案，加量不加价 限时优惠，\"模型 + Agent 工具\"一次配齐，满足不同 AI 生产力场景 更强模型、更新能力、 热门 AI 应用免费体验 立即免费体验 大语言模型 千问大模型 | 达到领域SOTA水平 最新千问系列原生多模态大模型，Vibe Coding更强，多模态识别更准 视频生成 HappyHor…"),
    "dingtalk.com": (49230, 117, "钉钉，AI时代工作方式 AI 时代的新 工作 方式 从这里 开始 2700万+企业组织的选择 · 7亿用户使用钉钉 · 等保三级数据全链路加密 下载钉钉 下载千问办公 钉钉9.0 千问办公 AI 听记 AI 表格 AI 会议 立即下载"),
}

CN_BP = ["产品", "解决方案", "权益", "定价", "应用市场", "伙伴", "服务", "了解阿里云",
         "查看", "搜索", "助理", "文档", "备案", "控制台", "立即抢购", "了解详情",
         "立即免费体验", "下载钉钉", "下载千问办公", "立即下载", "立即", "下载", "首页", "登录"]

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


print("=== A. 英文样本：同窗口(475字符) v1 词表 ===")
rows = []
for name, (by, tl, ex) in EN.items():
    p1, n1 = bp_pct(ex[:WIN], V1)
    p2, _ = bp_pct(ex[:WIN], V1 | V2_EXTRA)
    pf, nf = bp_pct(ex, V1)
    rows.append((name, by, tl, p1, p2, pf))
    print("%-20s bytes=%8d text_len=%4d | v1@475=%5.1f (n=%2d) | v2@475=%5.1f | v1@full=%5.1f (n=%3d)"
          % (name, by, tl, p1, n1, p2, pf, nf))

xs = [r[1] for r in rows]
y1 = [r[3] for r in rows]
y2 = [r[4] for r in rows]
print()
print("n=9  r(bytes, v1@475) = %+.4f   |r|>0.602 (df=7, .05) ? %s" % (pearson(xs, y1), abs(pearson(xs, y1)) > 0.602))
print("n=9  r(bytes, v2@475) = %+.4f   |r|>0.602 (df=7, .05) ? %s" % (pearson(xs, y2), abs(pearson(xs, y2)) > 0.602))
print("n=9  r(log bytes, v1@475) = %+.4f" % pearson([math.log(x) for x in xs], y1))

full6 = [r for r in rows if r[2] >= 1800 and len(EN[r[0]][2]) >= 1500]
print("\n=== B. 满窗(1800字符) 6 站 v1 词表 ===")
for r in full6:
    print("%-20s bytes=%8d v1@full=%5.1f" % (r[0], r[1], r[5]))
if len(full6) >= 4:
    print("n=%d r(bytes, v1@full) = %+.4f" % (len(full6), pearson([r[1] for r in full6], [r[5] for r in full6])))

print("\n=== C. 中文样本（CJK 字符口径） ===")
for name, (by, tl, ex) in CN.items():
    cjk = len(re.findall(r"[\u4e00-\u9fff]", ex))
    hit = sum(ex.count(w) * len(w) for w in CN_BP)
    print("%-14s bytes=%7d text_len=%4d | CJK字符=%4d | 中文样板词命中字符≈%4d -> %5.1f%% | text/bytes=%.2f%%"
          % (name, by, tl, cjk, hit, 100.0 * hit / cjk if cjk else 0, 100.0 * tl / by))

print("\n=== D. 合取规则新样本检验（text_len<1800 且 text/bytes<1% → 疑似JS壳） ===")
UNCAPPED = [("feishu.cn", 5840, 22, "壳"), ("ruanyifeng.com/blog", 20891, 755, "正常"),
            ("dingtalk.com", 49230, 117, "待判"), ("aliyun.com", 265049, 1800, "截断不可判")]
for name, by, tl, truth in UNCAPPED:
    if tl >= 1800:
        print("%-22s 截断(>=1800) -> 不可判" % name)
        continue
    r = tl / by
    verdict = "疑似壳" if r < 0.01 else "正常"
    print("%-22s text/bytes=%6.2f%% -> %s (原标注 %s)" % (name, r * 100, verdict, truth))
