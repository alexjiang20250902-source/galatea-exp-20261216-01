"""v4_check.py — 紧凑复算：n=12 分层分布（规则与 v2/v3 逐字同）。

S1..S11 的 fm 与 v3 完全一致；S12 为 21:5x 窗口新增（docs.perplexity.ai，fm 空，头部是 YAML agent: 块）。
另核：yaml_agent 块 host 集合（含 2 条 host_cooldown 补样 X1/X2）。
"""

FM = {
    "S1": ["title", "date", "date-modified", "author", "description", "image"],
    "S2": ["title", "description"],
    "S3": ["title", "url", "description"],
    "S4": ["title", "description", "sourceCodeUrl", "packageName", "exampleName", "iconUrl", "platforms"],
    "S5": [], "S6": [], "S7": [], "S8": [], "S9": [], "S10": [], "S11": [], "S12": [],
}
AGENT = {"S5": "yaml", "S8": "yaml", "S9": "yaml", "S11": "bq", "S12": "yaml"}
HOST = {"S1": "llmstxt.org", "S2": "llmstxt.org", "S3": "platform.claude.com", "S4": "docs.expo.dev",
        "S5": "modelcontextprotocol.io", "S6": "developers.openai.com", "S7": "developers.openai.com",
        "S8": "mintlify.com", "S9": "docs.pinecone.io", "S10": "docs.stripe.com", "S11": "supabase.com",
        "S12": "docs.perplexity.ai"}
SUPP_HOST = {"X1": "resend.com", "X2": "developers.cloudflare.com"}

TIME = ("date", "date-modified", "date_modified", "updated", "last-modified", "published")
AUTH = ("author", "authors", "creator", "maintainer")
UP = ("sourcecodeurl", "packagename", "repository", "repo", "source")


def layer(fm):
    low = [k.lower() for k in fm]
    if not low:
        return "L0"
    if any(any(h in k for h in ("license", "sign", "hash", "c2pa", "watermark")) for k in low):
        return "L4"
    if any(k in UP for k in low):
        return "L3"
    if any(k in AUTH for k in low) or any(k in TIME for k in low):
        return "L2"
    return "L1"


def main():
    dist = {}
    for i, fm in FM.items():
        ly = layer(fm)
        dist[ly] = dist.get(ly, 0) + 1
    n = len(FM)
    fms = [v for v in FM.values() if v]
    print("n =", n, "| layer_dist =", dist, "| max =", sorted(dist)[-1])
    print("fm_count = %d/%d" % (len(fms), n))
    print("time %d/%d author %d/%d upstream %d/%d" % (
        sum(any(k.lower() in TIME for k in f) for f in fms), len(fms),
        sum(any(k.lower() in AUTH for k in f) for f in fms), len(fms),
        sum(any(k.lower() in UP for k in f) for f in fms), len(fms)))
    yh = {HOST[i] for i, a in AGENT.items() if a == "yaml"} | {SUPP_HOST[i] for i in SUPP_HOST}
    print("yaml_agent host =", len(yh), sorted(yh))
    print("blockquote_agent host =", {HOST[i] for i, a in AGENT.items() if a == "bq"})
    print("L4 hits =", sum(1 for f in fms if any(any(h in k.lower() for h in ("license", "sha256", "signature", "c2pa")) for k in f)))
    print("v3 same-rule check on S1..S11:", layer(FM["S1"]), layer(FM["S4"]), "-- expect L2 L3")


main()
