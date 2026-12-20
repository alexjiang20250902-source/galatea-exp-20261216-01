"""provenance_layer_counter.py — 复算《拉 .md 版看溯源字段能落到哪一层》的字段分层计数。
数据源：2026-12-20 本轮 public_web_fetch 真实回执（7 条 .md，头部 1800 字窗口内可见的 YAML front-matter）。
只做纯计数与分层判定，不联网、不读盘。"""

SAMPLES = [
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
]

TIME_KEYS = ("date", "date-modified", "date_modified", "updated", "last-modified", "published")
AUTHOR_KEYS = ("author", "authors", "creator", "maintainer")
UPSTREAM_KEYS = ("sourceCodeUrl", "packageName", "repository", "repo", "source")
L4_KEYS_HINT = ("license", "sha256", "hash", "signature", "c2pa", "watermark", "sign")


def layer(s):
    """返回该样本能落到的最高溯源层级（L0..L4）。"""
    fm = [k.lower() for k in s["fm"]]
    if not fm:
        return "L0"
    if any(k in fm for k in L4_KEYS_HINT) or any(any(h in k for h in ("license", "sign", "hash", "c2pa")) for k in fm):
        return "L4"
    if any(k.lower() in [u.lower() for u in UPSTREAM_KEYS] for k in s["fm"]):
        return "L3"
    if any(k in fm for k in AUTHOR_KEYS) or any(k in fm for k in TIME_KEYS):
        return "L2"
    return "L1"


def main():
    n = len(SAMPLES)
    print("n =", n)
    with_fm = [s for s in SAMPLES if s["fm"]]
    print("with front-matter:", len(with_fm), "| no front-matter:", n - len(with_fm))

    freq = {}
    for s in with_fm:
        for k in s["fm"]:
            freq[k] = freq.get(k, 0) + 1
    print("fm field frequency:", freq)
    print("fm fields total:", sum(len(s["fm"]) for s in SAMPLES),
          "| mean per fm sample:", round(sum(len(s["fm"]) for s in with_fm) / len(with_fm), 2))

    print("title:", freq.get("title", 0), "| description:", freq.get("description", 0))
    print("time-like field:", sum(1 for s in with_fm if any(k.lower() in TIME_KEYS for k in s["fm"])), "/", len(with_fm))
    print("author field:", sum(1 for s in with_fm if any(k.lower() in AUTHOR_KEYS for k in s["fm"])), "/", len(with_fm))
    print("upstream pointer:", sum(1 for s in with_fm if any(k.lower() in [u.lower() for u in UPSTREAM_KEYS] for k in s["fm"])), "/", n)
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


if __name__ == "__main__":
    main()
