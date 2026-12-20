"""provenance_layer_counter_v4.py — 第四轮复算（2026-12-20 21:5x 窗口新增 1 条 200 样本）。

在 v3（n=11）基础上追加：
  S12 docs.perplexity.ai/guides/getting-started.md (200, 5889B, text_len 1799 截断)
      头部 = YAML `agent:` 块（instructions + endpoint + method: GET，指向 cloudflare ai-search），
      随后是 `> ## Documentation Index` 引用块 —— 同一条 .md 里两种非溯源头部形态并存。
      无文档 front-matter → L0。

本轮另有 4 次「无 payload 的失败回执」（只记账，不入 n）：
  docs.railway.com/guides/introduction.md  → proxy_http_error:404（该站此路径不存在）
  docs.letta.com/overview.md               → public_sandbox_rate_limited:host_cooldown
  docs.cursor.com/en/get-started/quickstart.md → public_sandbox_rate_limited:host_cooldown
  docs.temporal.io/workflows.md            → public_sandbox_rate_limited:global_window_cap
  docs.anthropic.com/en/docs/overview.md   → public_sandbox_rate_limited:global_window_cap

另有 2 个 llms.txt 索引页 200（非 .md 样本，仅作观察，不入 n）：
  docs.letta.com/llms.txt   (27621B, sha 98946bfae06b) 头部是 `--- applies_to: backends: [cloud, local] ... ---`
  docs.cursor.com/llms.txt  (332000B, sha be226e1d65da) 无 YAML 头，正文从导航文字起

只做纯计数与分层判定，不联网、不读盘；layer_of() 与 v2/v3 逐字同规则，保证跨轮可比。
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
     "note": "头部为 '> Note for AI agents: …' 引用块；1800 字截断处为 '[ll…' 疑似 llms.txt 链接，未读全"},
    # --- 第四轮 1 条 200 新样本（2026-12-20 21:5x 窗口）---
    {"id": "S12", "url": "docs.perplexity.ai/guides/getting-started.md", "bytes": 5889, "sha": "0ea4bcfb25bc",
     "fm": [], "llms_pointer": True, "agent_block": "yaml_agent_block",
     "note": "头部 YAML `agent:` 块（instructions/endpoint/method: GET → cloudflare ai-search），"
             "紧跟 '> ## Documentation Index' 引用块；1800 字截断，正文尾部未知"},
]

# 被限流（host_cooldown）但回执 data 仍带回 bytes/sha/头部预览：只作补样，不计入主 n
SUPPLEMENTARY = [
    {"id": "X1", "url": "resend.com/docs/introduction.md", "bytes": 2730, "sha": "2961d12b381c",
     "agent_block": "yaml_agent_block", "note": "error=host_cooldown 但 data 有 payload"},
    {"id": "X2", "url": "developers.cloudflare.com/workers/index.md", "bytes": 7464, "sha": "c17ee24cd253",
     "agent_block": "yaml_agent_block", "note": "error=host_cooldown 但 data 有 payload"},
]

# 无 payload 的失败回执（只记账）
FAILED_NO_PAYLOAD = [
    {"url": "docs.railway.com/guides/introduction.md", "error": "proxy_http_error:404"},
    {"url": "docs.letta.com/overview.md", "error": "host_cooldown"},
    {"url": "docs.cursor.com/en/get-started/quickstart.md", "error": "host_cooldown"},
    {"url": "docs.temporal.io/workflows.md", "error": "global_window_cap"},
    {"url": "docs.anthropic.com/en/docs/overview.md", "error": "global_window_cap"},
]

TIME_KEYS = ("date", "date-modified", "date_modified", "updated", "last-modified", "published")
AUTHOR_KEYS = ("author", "authors", "creator", "maintainer")
UPSTREAM_KEYS = ("sourcecodeurl", "packagename", "repository", "repo", "source")
L4_KEYS_HINT = ("license", "sha256", "hash", "signature", "c2pa", "watermark", "sign")


def layer_of(s):
    """与 provenance_layer_counter_v2.py / v3 同一套规则，保证 n=12 与 n=11/n=9 可比。"""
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
    yaml_hosts = sorted({s["url"].split("/")[0] for s in SAMPLES if s["agent_block"] == "yaml_agent_block"}
                        | {s["url"].split("/")[0] for s in SUPPLEMENTARY if s["agent_block"] == "yaml_agent_block"})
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
    print("yaml_agent_hosts(n=%d) =" % len(yaml_hosts), yaml_hosts)
    print("failed_no_payload =", len(FAILED_NO_PAYLOAD), "| supplementary_payload =", len(SUPPLEMENTARY))


if __name__ == "__main__":
    main()
