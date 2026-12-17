# contract_lint.py — 引用核验契约的机器可执行准入校验器（contract_lint.v1）
# 2026-12-17 · 纯计算：吃一条「申报记录」dict → 出 (ADMIT|REJECT, fails)。不读盘、不联网。
# 依据：notes/criteria_library_2026-12-17.md §0（五格准入） + notes/reproducible_criteria_field_contract_2026-12-17.md §F（L2 不可自动复验）
# 用途：第二个人把任意一条「待入库判据」写成 record，丢进 lint()，看它是「已入库」还是「口头判据」。

SLOTS = ("input", "decision_fn", "threshold", "recompute_steps", "falsifier")
LAYERS = ("L0_exist", "L1_overlap", "L2_support")
HEX = set("0123456789abcdef")


def is_sha256(x):
    return isinstance(x, str) and len(x) == 64 and all(c in HEX for c in x)


def lint(rec):
    """返回 (verdict, fails). verdict ∈ {ADMIT, REJECT}."""
    fails = []
    layer = rec.get("layer")
    mode = rec.get("recheck_mode")
    if layer not in LAYERS:
        fails.append("R0_BAD_LAYER:" + str(layer))

    slots = rec.get("slots") or {}
    missing = [s for s in SLOTS if not str(slots.get(s, "")).strip()]
    if missing:
        fails.append("R1_NO_SLOT:" + ",".join(missing))

    # §F 硬条款：L2 只走人判通道，不得用 numeric_replay 顶替
    if layer == "L2_support" and mode != "human_readback":
        fails.append("R2_L2_MODE:" + str(mode))

    # numeric_replay 的准入：必须有正数容差 + 指向产出该数字的脚本 sha256
    if mode == "numeric_replay":
        tol = rec.get("tolerance")
        if not isinstance(tol, (int, float)) or isinstance(tol, bool) or tol <= 0:
            fails.append("R3_NO_TOLERANCE")
        if not is_sha256(rec.get("script_sha256")):
            fails.append("R3_BAD_SHA256")

    # human_readback 的准入：证伪条件必须是二值句式（若…则改判/撤销/证伪/相反）
    if mode == "human_readback":
        f = str(slots.get("falsifier", ""))
        if not ("若" in f and any(w in f for w in ("改判", "撤销", "证伪", "相反"))):
            fails.append("R4_FALSIFIER_NOT_BINARY")

    return ("ADMIT" if not fails else "REJECT"), fails


def _base():
    return {
        "claim_id": "x",
        "layer": "L1_overlap",
        "recheck_mode": "numeric_replay",
        "tolerance": 0.05,
        "script_sha256": "ccf36ed6f0088d5e70e697ad84fc62c61452796296b7a92184b6511ca693df59",
        "slots": {
            "input": "claim 核心实体 + 候选 title",
            "decision_fn": "l1_score() 见 l1_score_rule.py",
            "threshold": ">=0.5 PASS, 0.2~0.5 WEAK, <0.2 FAIL",
            "recompute_steps": "1) 读 l1_score_rule.py 2) 传 entities/title 3) 对 score",
            "falsifier": "若复跑 score 差 >0.05 则撤销该判",
        },
    }


def _fix(**kw):
    r = _base()
    for k, v in kw.items():
        if k == "slots":
            r["slots"].update(v)
        else:
            r[k] = v
    return r


FIXTURES = [
    ("F1 L1+numeric_replay 五格齐 容差齐", _fix()),
    ("F2 缺 falsifier 一格", _fix(slots={"falsifier": ""})),
    ("F3 L2 却申报 numeric_replay（影子申报）", _fix(layer="L2_support", recheck_mode="numeric_replay")),
    ("F4 numeric_replay 但无容差", _fix(tolerance=None)),
    ("F5 human_readback 二值证伪句", _fix(layer="L2_support", recheck_mode="human_readback",
                                         slots={"falsifier": "若第二人复读原句得反向结论则改判"})),
    ("F6 human_readback 证伪句非二值", _fix(layer="L2_support", recheck_mode="human_readback",
                                         slots={"falsifier": "重新读一遍原文"})),
    ("F7 sha256 只有 63 位（伪造哈希）", _fix(script_sha256="ccf36ed6f0088d5e70e697ad84fc62c61452796296b7a92184b6511ca693df5")),
]

BACKFILL = {
    "claim_id": "criteria_library_2026-12-17 §1 L1 主题重叠量化规则",
    "layer": "L1_overlap",
    "recheck_mode": "numeric_replay",
    # 原文字面给出的阈值：>=0.5 PASS / 0.2~0.5 WEAK / <0.2 FAIL；未写数值容差
    "slots": {
        "input": "claim 核心实体 entities[] + 候选 title/abstract",
        "decision_fn": "l1_score() 见 self_projects/citation_three_level_aud/l1_score_rule.py",
        "threshold": "score>=0.5 L1-PASS; 0.2~0.5 L1-WEAK; <0.2 L1-FAIL",
        "recompute_steps": "1) 读 l1_score_rule.py 2) 传 entities/title 3) 对 score",
        "falsifier": "若复跑得 X 则撤销该判（原文未给 X 的数值容差）",
    },
    "script_sha256": "ccf36ed6f0088d5e70e697ad84fc62c61452796296b7a92184b6511ca693df59",
}

if __name__ == "__main__":
    v, fails = lint(BACKFILL)
    print("BACKFILL(真实既有 §1 L1 规则按原文回填) ->", v, fails)
    ok = 0
    for name, rec in FIXTURES:
        v, fails = lint(rec)
        if v == "ADMIT":
            ok += 1
        print(name, "->", v, fails)
    print("ADMIT_count=%d/%d" % (ok, len(FIXTURES)))
