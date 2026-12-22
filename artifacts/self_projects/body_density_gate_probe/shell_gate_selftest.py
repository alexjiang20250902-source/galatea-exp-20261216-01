# 列表壳页判别器 · 饱和感知三态自测（2026-12-22 14:3x）
# 样本：来自工作区真实 public_web_fetch 回执（bytes, text_len, 人工标签）
S = [
    ("billboard_yearend_2025", 152365, 1800, "content"),
    ("simplewiki_billboard", 173157, 1800, "content"),
    ("example_com", 577, 156, "content"),
    ("beautifulpublicdata", 94134, 1800, "content"),
    ("borischerny", 16939, 1799, "content"),
    ("arxiv_2610_15541", 40854, 1800, "content"),
    ("hn_item_50999769", 41869, 1800, "content"),
    ("commontraces_home", 10452, 1532, "content"),
    ("status_incident_01MA8FJX", 518801, 1431, "content"),
    ("status_incident_01MA5BNV", 532870, 1799, "content"),
    ("wb_incident_01M9RNR3", 536132, 1776, "content"),
    ("status_summary_json", 5098, 1800, "content"),
    ("status_incidents_json", 41100, 1800, "content"),
    ("status_history_rss", 105586, 1800, "content"),
    ("wb_components_json", 7521, 1800, "content"),
    ("quanta_moonlabs", 5667, 15, "shell"),
    ("jeffgeerling", 16479, 79, "shell"),
    ("github_blob_agentsmd", 189056, 1800, "shell"),
    ("bbc_archive_article", 367831, 1800, "shell"),
    ("atlassian", 1174333, 1800, "mixed"),
    ("status_home", 1011231, 1800, "mixed"),
]


def naive(by, tl):
    return "shell" if (by and tl / by < 0.01) else "content"


def saturated(by, tl):
    if tl >= 1800:
        return "truncated_undecidable"
    if tl < 200 and by > 2000:
        return "shell_suspect"
    return "content_visible"


fp = 0
for n, by, tl, lab in S:
    if naive(by, tl) == "shell" and lab != "shell":
        fp += 1
print("naive FP =", fp, "/", len(S))

tri = {}
for n, by, tl, lab in S:
    k = saturated(by, tl)
    tri[k] = tri.get(k, 0) + 1
print("saturation-aware:", tri)
