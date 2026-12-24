"""定价页探针 v2（2026-12-19）· 两个定价页首屏回执，沿用 phase_2 冻结词表 V1/V2。
回执均由 public_web_fetch 实抓，text_len 报告 1800 但实际返回文本约 300~480 字符（工具端截断更短），
因此只作「方向性探针」，不进入 20 页主检验的统计结论。
"""
import re

V1 = set("""products product solutions resources pricing enterprise customers docs developers dashboard
sign in up log out contact sales get started learn more see all back open app web download
skip to content now home issues documents pulse favorites workspace automations initiatives
new introducing announcement press guidelines copy logo as svg copied english united states
bahasa indonesia deutschland canada kingdom espana mexico francais france italiano italia
polski polska portugues brasil""".split())

V2 = set("""how to small businesses startups discover what's new customer stories webinars templates
consultants blog learn academy tours help center request a demo try notion open chatgpt claude
prompt page features platform view your bases build deploy scale security tools open source
about changelog knowledge base marketing sites commerce explore all one place design prototype
code anything imagine workflows imagery video audio more animate designs specs beta capture
intent share context collaborate""".split())

SAMPLES = {
 "anthropic.com/pricing": (1343154,
  "Plans & pricing | Claude by Anthropic Skip to main content Product Products Claude Claude Code "
  "Claude Cowork Claude Duet Claude Platform Claude Tag More from Claude Specialized Capabilities "
  "Extensions Models Product announcement Introducing Claude Duet Claude Duet is now available on Pro, "
  "Max, Ultra, and Team plans in supported countries, with no waitlist. Claude Security Claude Science "
  "Artifacts Connectors Plugins Skills Claude in Chrome Claude for Google Workspace Claude"),
 "openai.com/chatgpt/pricing": (347675,
  "About Features Learn Agent Business Pricing Download Log in Sign up for free ChatGPT Pricing See "
  "pricing for our individual, business, and enterprise plans. Individual Business & Enterprise Free "
  "Intelligence for everyday tasks SGD 0 / month Get Free Unlimited text chats with [frozen-model] Limited "
  "messages with uploads Limited image creation Limited voice chats Limited deep research Limited "
  "memory and context Limited Agent access on desktop Have an existing plan? See billing help"),
}

for site, (nbytes, ex) in SAMPLES.items():
    words = re.findall(r"[a-z']+", ex.lower())
    n = len(words)
    m1 = sum(1 for w in words if w in V1)
    m2 = sum(1 for w in words if w in (V1 | V2))
    print(site, "bytes=", nbytes, "excerpt_chars=", len(ex), "en_words=", n,
          "bp_v1=", round(100.0 * m1 / n, 1), "bp_v2=", round(100.0 * m2 / n, 1))
