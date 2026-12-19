"""web_fetch 正文占比判据（text_len / bytes）· 7 个已抓回执样本的区分度体检

背景：feishu.cn 5840B / text_len 22，`empty_js_shell:false` 却正文近空 —— 说明 empty_js_shell
不是充分判据。本脚本不拍脑袋定阈值，先用 7 个真实回执量出「正文词元/原始字节」占比，
看它能不能把 feishu 这类「假非空壳」与正常页面分开。

关键陷阱（脚本自带对照）：public_web_fetch 的 text_len 被统一截断到 1800 字符。
截断页的 text_len/bytes 被天花板压扁 —— 大站反而显得「正文稀」。
所以本脚本同时算 (A) 朴素阈值 与 (B) 截断感知规则，看 A 会不会误杀。
"""

# 7 条真实回执（来源：measure_pilot.py / measure_phase2_partial.py / 13:5x 中文站复核）
RECEIPTS = [
    # name,                bytes,   text_len, source
    ("antigravity.google", 229505, 1800, "phase_1 pilot"),
    ("linear.app",         780546, 1800, "phase_1 pilot"),
    ("stripe.com/payments",1231820, 1800, "phase_1 pilot"),
    ("vercel.com",         617812, 1800, "phase_2 partial"),
    ("figma.com",          933194, 1800, "phase_2 partial"),
    ("feishu.cn",            5840,   22, "13:5x 中文站（可疑 JS 壳）"),
    ("ruanyifeng.com/blog", 20891,  755, "13:5x 中文站（正常长文）"),
]

TEXT_CAP = 1800


def ratio(text_len, nbytes):
    return text_len / nbytes if nbytes else 0.0


print("== 逐样本读数 ==")
rows = []
for name, nb, tl, src in RECEIPTS:
    capped = (tl >= TEXT_CAP)
    r = ratio(tl, nb)
    rows.append((name, nb, tl, capped, r))
    print(f"{name:<22} bytes={nb:>8}  text_len={tl:>5}  capped={str(capped):<5}  "
          f"text/bytes={r*100:5.2f}%  bytes_per_char={nb/tl:7.1f}  [{src}]")

# ---- (A) 朴素阈值：直接拿 text_len/bytes 卡，不看截断 ----
print("\n== (A) 朴素阈值：text/bytes < 1.0% 判「疑似 JS 壳」 ==")
TH = 0.010
for name, nb, tl, capped, r in rows:
    verdict = "疑似壳" if r < TH else "正常"
    truth = "真壳" if name == "feishu.cn" else "真正常"
    ok = (verdict == "疑似壳") == (name == "feishu.cn")
    print(f"  {name:<22} {r*100:5.2f}% -> {verdict:<6} (真值 {truth}) {'OK' if ok else 'MISCLASSIFIED'}")

# ---- (B) 截断感知：只有 text_len < CAP 的样本才可测占比 ----
print("\n== (B) 截断感知规则：capped 样本不纳判（只有未触顶的才可测占比） ==")
uncapped = [(n, nb, tl, r) for (n, nb, tl, c, r) in rows if not c]
print("未触顶样本数 =", len(uncapped))
for n, nb, tl, r in uncapped:
    print(f"  {n:<22} text/bytes = {r*100:5.2f}%  (bytes/text_char = {nb/tl:.1f})")
if len(uncapped) == 2:
    lo = min(r for *_, r in uncapped)
    hi = max(r for *_, r in uncapped)
    print(f"  可分离区间：壳 {lo*100:.2f}%  vs 正常 {hi*100:.2f}%  → 倍数 {hi/lo:.1f}x")
    print("  可证伪候选阈值（仅对 text_len < 1800 的样本生效）：text/bytes < 1.0% -> 疑似壳")

# ---- (C) 截断页能给出的下界，说明「朴素阈值」为何不可信 ----
print("\n== (C) 截断样本的占比下界（真实占比 >= 此值） ==")
for name, nb, tl, capped, r in rows:
    if capped:
        print(f"  {name:<22} text/bytes >= {ratio(tl, nb)*100:.3f}%  (被 1800 天花板截断，真实未知)")
print("  → 4 个大站的『下界』都低于 feishu 的 0.38%，朴素阈值会把它们错杀成壳。")
print("  → 结论：判据必须写成 (text_len < 1800) AND (text_len/bytes < 阈值) 的合取式。")
