"""provenance_layer_counter_v2.py — 第二轮复算（2026-12-20 20:3x 窗口新增样本）。

在首轮 7 条基础上，追加 2 条 200 新样本（S8 mintlify / S9 pinecone），
另记 2 条「被限流但 data 里仍带回 bytes+sha+头部预览」的补样（X1 resend / X2 cloudflare）。
只做纯计数与分层判定，不联网、不读盘。
"""

SAMPLES = [
    # --- 首轮 7 条（2026-12-20 19:5x 窗口）---
    {"id": "S1", "url": "llmstxt.org/index.md", "bytes": 14097, "sha": "d89ead25c419",
     "fm": ["title", "date", "date-modified", "author", "description", "image"],
     "llms_pointer": False, "agent_block": False},
    {"id": "S2", "url": "llmstxt.org/intro.md", "bytes": 3029, "sha": "d5e871ee6f20",
     "fm": ["title", "description"], "llms_pointer": False, "agent_block": False},
    {"id": "S3", "url": "platform.claude.com/docs/en/api/overview.md", "bytes": 16232, "sha": "d7699d9d8c89",
     "fm": ["title", "url", "description"], "llms_pointer": False, "agent_block": False},
    {"id": "S4", "url": "docs.expo.dev/versions/latest/sdk/camera.md", "bytes": 54237, "sha": "8e4e8d5af321",
     "fm": ["title", "description", "sourceCodeUrl", "packageName", "exampleName", "iconUrl", "platforms"],
     "llms_pointer": True, "agent_block": False},
    {"id": "S5", "url": "modelcontextprotocol.io/docs/2026-07-28/getting-started/intro.md", "bytes": 4182,
     "sha": "7ae30b115eb7", "fm": [], "llms_pointer": True, "agent_block": True},
    {"id": "S6", "url": "developers.openai.com/api/docs/quickstart.md", "bytes": 56045, "sha": "d5287968ed03",
     "fm": [], "llms_pointer": True, "agent_block": False},
    {"id": "S7", "url": "developers.openai.com/api/docs/models.md", "bytes": 6376, "sha": "bea6d89bd94c",
     "fm": [], "llms_pointer": True, "agent_block": False},
    # --- 第二轮 2 条 200 新样本（2026-12-20 20:3x 窗口）---
    {"id": "S8", "url": "mintlify.com/docs/introduction.md", "bytes": 6091, "sha": "3cb6d3e74f7a",
     "fm": [], "llms_pointer": True, "agent_block": True},
    {"id": "S9", "url": "docs.pinecone.io/guides/get-started/overview.md", "bytes": 6106, "sha": "fb8ccb2e0f1c",
     "fm": [], "llms_pointer": True, "agent_block": True},
]

# 被限流（host_cooldown）但回执 data 仍带回 bytes/sha/头部预览：只作补样，不计入主 n
SUPPLEMENTARY = [
    {"id": "X1", "url": "resend.com/docs/introduction.md", "bytes": 2730, "sha": "2961d12b381c",
     "agent_block": True, "llms_pointer": True, "note": "error=host_cooldown 但 data 有 payload"},
    {"id": "X2", "url": "developers.cloudflare.com/workers/index.md", "bytes": 7464, "sha": "c17ee24cd253",
     "agent_block": True, "llms_pointer": None, "note": "error=host_cooldown 但 data 有 payload"},
]

TIME_KEYS = ("date", "date-modified", "date_modified", "updated", "last-modified", "published")
AUTHOR_KEYS = ("author", "authors", "creator", "maintainer")
UPSTREAM_KEYS = ("sourcecodeurl", "packagename", "repository", "repo", "source")
L4_KEYS_HINT = ("license", "sha256", "hash", "signature", "c2pa", "watermark", "sign")


def layer(s):
    fm = [k.lower() for k in s["fm"]]
    if not fm:
        return "L0"
    if any(k in fm for k in L4_KEYS_HINT) or any(any(h in k for h in ("license", "sign", "hash", "c2pa")) for k in fm):
        return "L4"
    if any(k.lower() in UPSTREAM_KEYS for k in s["fm"]):
        return "L3"
    if any(k in fm for k in AUTHOR_KEYS) or any(k in fm for k in TIME_KEYS):
        return "L2"
    return "L1"


def main():
    n = len(SAMPLES)
    with_fm = [s for s in SAMPLES if s["fm"]]
    print("n =", n)
    print("with doc front-matter:", len(with_fm), "| no doc front-matter:", n - len(with_fm))

    # L0 细分：a=纯正文（无任何 YAML 头）  b=无文档元数据但顶部是 agent 指令 YAML 块
    l0 = [s for s in SAMPLES if not s["fm"]]
    l0b = [s["id"] for s in l0 if s["agent_block"]]
    l0a = [s["id"] for s in l0 if not s["agent_block"]]
    print("L0a plain (no YAML header at all):", l0a)
    print("L0b agent-instruction YAML header only:", l0b)

    freq = {}
    for s in with_fm:
        for k in s["fm"]:
            freq[k] = freq.get(k, 0) + 1
    print("fm field frequency:", dict(sorted(freq.items(), key=lambda kv: -kv[1])))
    print("title:", freq.get("title", 0), "| description:", freq.get("description", 0))
    print("time-like field:", sum(1 for s in with_fm if any(k.lower() in TIME_KEYS for k in s["fm"])), "/", len(with_fm))
    print("author field:", sum(1 for s in with_fm if any(k.lower() in AUTHOR_KEYS for k in s["fm"])), "/", len(with_fm))
    print("upstream pointer:", sum(1 for s in with_fm if any(k.lower() in UPSTREAM_KEYS for k in s["fm"])), "/", n)

    low = [k.lower() for s in SAMPLES for k in s["fm"]]
    print("license-like:", sum(1 for k in low if "license" in k),
          "| signature/c2pa-like:", sum(1 for k in low if "sign" in k or "c2pa" in k),
          "| hash-like:", sum(1 for k in low if "hash" in k or "sha" in k))

    print("llms.txt pointer:", sum(1 for s in SAMPLES if s["llms_pointer"]), "/", n,
          "| agent block:", sum(1 for s in SAMPLES if s["agent_block"]), "/", n)

    dist = {}
    for s in SAMPLES:
        lv = layer(s)
        dist[lv] = dist.get(lv, 0) + 1
    print("layer distribution:", dict(sorted(dist.items())))
    print("max layer reached:", sorted(dist)[-1] if dist else "none")
    print("L4 count:", dist.get("L4", 0))

    # 补样（不计入主 n）
    print("supplementary (error-flagged payloads): n =", len(SUPPLEMENTARY),
          "| agent_block:", sum(1 for x in SUPPLEMENTARY if x["agent_block"]))
    print("agent-block hosts (main+supp):",
          [s["url"].split("/")[0] for s in SAMPLES if s["agent_block"]]
          + [x["url"].split("/")[0] for x in SUPPLEMENTARY if x["agent_block"]])


if __name__ == "__main__":
    main()
