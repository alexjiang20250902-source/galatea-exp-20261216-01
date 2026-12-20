"""provenance_layer_counter_v5.py — 第五轮复算（2026-12-21 06:4x 窗口，n 12 → 17）终版。

第五轮新增 5 条 200 新样本（全量 payload 回执）：
  S13 docs.cursor.com/en/get-started/quickstart.md  (332000B, sha 0372e0f88fa8) 无 YAML 头 → L0
  S14 docs.temporal.io/workflows.md                  ( 6020B, sha 77ff59176390) fm: title/description/canonical/last-updated → L2
  S15 docs.anthropic.com/en/docs/overview.md          (17263B, sha c3fda211a6ee) fm: title/url/description → L1
  S16 docs.sentry.io/platforms/javascript.md          (19625B, sha c159af56bec8) fm: title/description/url/last_updated → L2
  S17 docs.wandb.ai/quickstart.md                     ( 9905B, sha 920226b64615) YAML agent: 块 → L0
失败回执（只记账）：docs.letta.com/overview.md 404、docs.convex.dev/quickstart.md 404、
docs.expo.dev/versions/latest/sdk/audio.md global_window_cap。

口径变更（一处，不回溯旧样本）：TIME_KEYS 增补 last-updated / last_updated。
"""

FM = {
    "S1": ["title", "date", "date-modified", "author", "description", "image"],
    "S2": ["title", "description"],
    "S3": ["title", "url", "description"],
    "S4": ["title", "description", "sourceCodeUrl", "packageName", "exampleName", "iconUrl", "platforms"],
    "S5": [], "S6": [], "S7": [], "S8": [], "S9": [], "S10": [], "S11": [], "S12": [],
    "S13": [],
    "S14": ["title", "description", "canonical", "last-updated"],
    "S15": ["title", "url", "description"],
    "S16": ["title", "description", "url", "last_updated"],
    "S17": [],
}
HOST = {"S1": "llmstxt.org", "S2": "llmstxt.org", "S3": "platform.claude.com", "S4": "docs.expo.dev",
        "S5": "modelcontextprotocol.io", "S6": "developers.openai.com", "S7": "developers.openai.com",
        "S8": "mintlify.com", "S9": "docs.pinecone.io", "S10": "docs.stripe.com", "S11": "supabase.com",
        "S12": "docs.perplexity.ai", "S13": "docs.cursor.com", "S14": "docs.temporal.io",
        "S15": "docs.anthropic.com", "S16": "docs.sentry.io", "S17": "docs.wandb.ai"}
AGENT = {"S5": "yaml", "S8": "yaml", "S9": "yaml", "S11": "bq", "S12": "yaml", "S17": "yaml"}
SUPP_HOST = {"X1": "resend.com", "X2": "developers.cloudflare.com"}

TIME = ("date", "date-modified", "date_modified", "updated", "last-modified",
        "last-updated", "last_updated", "published")
AUTH = ("author", "authors", "creator", "maintainer")
UP = ("sourcecodeurl", "packagename", "repository", "repo", "source")
L4H = ("license", "sign", "hash", "c2pa", "watermark")


def layer(fm):
    low = [k.lower() for k in fm]
    if not low:
        return "L0"
    if any(any(h in k for h in L4H) for k in low):
        return "L4"
    if any(k in UP for k in low):
        return "L3"
    if any(k in AUTH for k in low) or any(k in TIME for k in low):
        return "L2"
    return "L1"


def main():
    dist = {}
    for fm in FM.values():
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
    print("L4 hits =", sum(1 for f in fms if any(any(h in k.lower() for h in ("license", "sha256", "signature", "c2pa")) for k in f)))
    print("per-sample:", sorted((i, layer(v)) for i, v in FM.items()))


main()
