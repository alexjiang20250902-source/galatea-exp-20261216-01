"""provenance_layer_counter_v3.py — 第三轮复算（2026-12-20 21:1x 窗口新增 2 条 200 样本）。

在第二轮 n=9 基础上追加：
  S10 docs.stripe.com/payments/accept-a-payment.md  (200, 854B, text_len 839 未截断)
  S11 supabase.com/docs/guides/api.md              (200, 3003B, text_len 1800 截断)
新发现：S11 头部是「> Note for AI agents: …」引用块（第 3 种非溯源头部形态），
不是 YAML `agent:` 块，也不是文档 front-matter。
只做纯计数与分层判定，不联网、不读盘。
"""

SAMPLES = [
    # --- 首轮 7 条（2026-12-20 19:5x 窗口）---
    {"id": "S1", "url": "llmstxt.org/index.md", "bytes": 14097, "sha": "d89ead25c419",
     "fm": ["title", "date", "date-modified", "author", "description", "image"],
     "llms_pointer": False, "agent_block": None},
    {"id": "S2", "url": "llmstxt.org/intro.md", "bytes": 3029, "sha": "d5e871ee6f20",
     "fm": ["title", "description"], "llms_pointer": False, "agent_block": None},
    {"id": "S3", "url": "platform.claude.com/docs/en/api/overview.md", "bytes": 16232, "sha": "d7699d9d8c89",
     "fm": ["title", "url", "description"], "llms_pointer": False, "agent_block": None},
    {"id": "S4", "url": "docs.expo.dev/versions/latest/sdk/camera.md", "bytes": 54237, "sha": "8e4e8d5af321",
     "fm": ["title", "description", "sourceCodeUrl", "packageName", "exampleName", "iconUrl", "platforms"],
     "llms_pointer": True, "agent_block": None},
    {"id": "S5", "url": "modelcontextprotocol.io/docs/2026-07-28/getting-started/intro.md", "bytes": 4182,
     "sha": "7ae30b115eb7", "fm": [], "llms_pointer": True, "agent_block": "yaml_agent_block"},
    {"id": "S6", "url": "developers.openai.com/api/docs/quickstart.md", "bytes": 56045, "sha": "d5287968ed03",
     "fm": [], "llms_pointer": True, "agent_block": None},
    {"id": "S7", "url": "developers.openai.com/api/docs/models.md", "bytes": 6376, "sha": "bea6d89bd94c",
     "fm": [], "llms_pointer": True, "agent_block": None},
    # --- 第二轮 2 条 200 新样本（2026-12-20 20:3x 窗口）---
    {"id": "S8", "url": "mintlify.com/docs/introduction.md", "bytes": 6091, "sha": "3cb6d3e74f7a",
     "fm": [], "llms_pointer": True, "agent_block": "yaml_agent_block"},
    {"id": "S9", "url": "docs.pinecone.io/guides/get-started/overview.md", "bytes": 6106, "sha": "fb8ccb2e0f1c",
     "fm": [], "llms_pointer": True, "agent_block": "yaml_agent_block"},
    # --- 第三轮 2 条 200 新样本（2026-12-20 21:1x 窗口）---
    {"id": "S10", "url": "docs.stripe.com/payments/accept-a-payment.md", "bytes": 854, "sha": "ba731e36c7f9",
     "fm": [], "llms_pointer": None, "agent_block": None,
     "note": "854B 极短 stub：正文首字即 '# Accept a payment'，无 YAML 头；text_len 839 < 1800 未截断"},
    {"id": "S11", "url": "supabase.com/docs/guides/api.md", "bytes": 3003, "sha": "5ac456ec8a57",
     "fm": [], "llms_pointer": None, "agent_block": "blockquote_agent_note",
     "note": "头部为 '> Note for AI agents: …' 引用块（含 agent-feedback.md 链接）；1800 字截断处为 '[ll…' 疑似 llms.txt 链接，未读全"},
]

# 被限流（host_cooldown）但回执 data 仍带回 bytes/sha/头部预览：只作补样，不计入主 n
SUPPLEMENTARY = [
    {"id": "X1", "url": "resend.com/docs/introduction.md", "bytes": 2730, "sha": "2961d12b381c",
     "agent_block": "yaml_agent_block", "note": "error=host_cooldown 但 data 有 payload"},
    {"id": "X2", "url": "developers.cloudflare.com/workers/index.md", "bytes": 7464, "sha": "c17ee24cd253",
     "agent_block": "yaml_agent_block", "note": "error=host_cooldown 但 data 有 payload"},
]

TIME_KEYS = ("date", "date-modified", "date_modified", "updated", "last-modified", "published")
AUTHOR_KEYS = ("author", "authors", "creator", "maintainer")
UPSTREAM_KEYS = ("sourcecodeurl", "packagename", "repository", "repo", "source")
L4_KEYS_HINT = ("license", "sha256", "hash", "signature", "c2pa", "watermark", "sign")


def layer_of(s):
    """与 provenance_layer_counter_v2.py 的 layer() 同一套规则，保证 n=11 与 n=9 可比。"""
    low = [k.lower() for k in s["fm"]]
    if not low:
        return "L0"
    if any(k in low for k in L4_KEYS_HINT) or any(any(h in k for h in ("license", "sign", "hash", "c2pa")) for k in low):
        return "L4"
    if any(k in UPSTREAM_KEYS for k in low):
        return "L3"
    if any(k in AUTHOR_KEYS for k in low) or any(k in TIME_KEYS for k in low):
        return "L2"
    return "L1"


def main():
    dist = {}
    layers = []
    for s in SAMPLES:
        ly = layer_of(s)
        layers.append((s["id"], ly))
        dist[ly] = dist.get(ly, 0) + 1
    n = len(SAMPLES)
    fm_cnt = sum(1 for s in SAMPLES if s["fm"])
    fm_s = [s for s in SAMPLES if s["fm"]]
    field_freq = {}
    for s in fm_s:
        for k in s["fm"]:
            field_freq[k] = field_freq.get(k, 0) + 1
    time_cnt = sum(1 for s in fm_s if any(k.lower() in TIME_KEYS for k in s["fm"]))
    author_cnt = sum(1 for s in fm_s if any(k.lower() in AUTHOR_KEYS for k in s["fm"]))
    up_cnt = sum(1 for s in fm_s if any(k.lower() in UPSTREAM_KEYS for k in s["fm"]))
    null_agent = sum(1 for s in SAMPLES if s["agent_block"] == "yaml_agent_block")
    bq_agent = sum(1 for s in SAMPLES if s["agent_block"] == "blockquote_agent_note")
    llms_true = sum(1 for s in SAMPLES if s["llms_pointer"] is True)
    llms_none = sum(1 for s in SAMPLES if s["llms_pointer"] is None)
    lic = sum(1 for s in SAMPLES if any(k in " ".join(s["fm"]).lower()
                                        for k in ("license", "sha256", "signature", "c2pa")))
    print("n =", n)
    print("layer_dist =", dist, "| max =", max(dist))
    print("per-sample:", layers)
    print("fm_with_doc_meta = %d/%d" % (fm_cnt, n))
    print("field_freq =", field_freq)
    print("time_keys %d/%d | author_keys %d/%d | upstream_keys %d/%d" %
          (time_cnt, fm_cnt, author_cnt, fm_cnt, up_cnt, fm_cnt))
    print("yaml_agent_block = %d/%d | blockquote_agent_note = %d/%d | llms_pointer_true = %d | unknown %d"
          % (null_agent, n, bq_agent, n, llms_true, llms_none))
    print("license/sha256/signature/c2pa in fm =", lic)


if __name__ == "__main__":
    main()
