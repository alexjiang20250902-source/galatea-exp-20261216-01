# paste_ingest.py — 把「伙伴浏览器回贴的原文」解析成 resolve_when_inputs_arrive.evaluate 可直接吃的 INPUT
# 用法：from paste_ingest import parse_paste, to_resolver_input
# 说明：纯字符串方法，不用 re（hand.run_sandbox 的 AST 沙箱禁 re.compile）。
#      吃不下就返回空 dict + leaks 列表，绝不猜数。

_BAD_TAIL = set("0123456789.%:-+ ")


def _is_name_char(ch):
    return ch.isalpha() or ch.isdigit() or ch in " /&-._"


def _parse_leaf_line(line):
    """'Chat Completions 99.995%' -> ('Chat Completions', 99.995) 或 None。"""
    s = line.strip()
    if not s.endswith("%") or len(s) < 6:
        return None
    body = s[:-1].strip()
    # 尾部数字（可带小数点）
    j = len(body)
    while j > 0 and (body[j - 1].isdigit() or body[j - 1] == "."):
        j -= 1
    num, name = body[j:].strip(), body[:j].strip()
    if not num or not name or "." in num and num.count(".") > 1:
        return None
    if not name[0].isalpha():
        return None
    ok = True
    for ch in name:
        if not _is_name_char(ch):
            ok = False
            break
    if not ok:
        return None
    try:
        v = float(num)
    except ValueError:
        return None
    if not (0.0 < v <= 100.0):
        return None
    return name, v


def _json_names(text):
    """抓 'name': '...' 形态的字符串（兼容 "name": "..." 与转义引号）。"""
    out = []
    key = '"name"'
    i = 0
    while True:
        k = text.find(key, i)
        if k < 0:
            break
        j = text.find(":", k + len(key))
        if j < 0:
            break
        q = text.find('"', j + 1)
        if q < 0:
            break
        e = text.find('"', q + 1)
        if e < 0:
            break
        nm = text[q + 1:e].strip()
        if nm and nm not in out:
            out.append(nm)
        i = e + 1
    return out


def parse_paste(text):
    """返回 {'leaves': {name: uptime}, 'names': [..], 'lines_seen': n, 'leaks': [..]}"""
    if not isinstance(text, str) or not text:
        return {"leaves": {}, "names": [], "lines_seen": 0, "leaks": []}
    leaves, leaks = {}, []
    lines = text.splitlines()
    for ln in lines:
        r = _parse_leaf_line(ln)
        if r:
            leaves.setdefault(r[0], r[1])
    for m in text.split('"name"')[1:]:
        pass
    names = _json_names(text)
    return {"leaves": leaves, "names": names, "lines_seen": len(lines), "leaks": leaks}


def to_resolver_input(parsed, affected=None, t18_min=None, head=99.92, W=90, t20_min=162.55):
    """套成 evaluate(INPUT) 的形状；缺的留空，不补造。
    v20 修正：必须把 parsed['names'] 透传给 evaluate 的 names 槽——
    v19 只修了 evaluate，这里丢掉 names 会让 names-only 回贴仍卡在 WAITING_INPUTS。"""
    leaves = dict(parsed.get("leaves") or {})
    names = list(parsed.get("names") or [])
    aff = list(affected) if affected else []
    return {"leaves": leaves, "names": names, "affected": aff, "t18_min": t18_min,
            "t20_min": t20_min, "W": W, "head": head}


def _selftest():
    # A：JSON 片段（只 name，无 uptime）
    ja = '{"components":[{"id":"01J","name":"Chat Completions","status":"operational"},' \
         '{"id":"02J","name":"Responses","status":"operational"}]}'
    pa = parse_paste(ja)
    assert pa["names"][:2] == ["Chat Completions", "Responses"], pa
    assert pa["leaves"] == {}, pa

    # B：页头叶值文本行（9 已知叶 + 1 虚构叶）
    tb = "\n".join([
        "Chat Completions 99.995%", "Responses 99.99%", "Agents 99.97%",
        "Embeddings 99.99%", "Fine-tuning 100%", "Audio 100%",
        "Images 100%", "Batch 100%", "Decisions 100%", "Made-up Leaf 99.784%",
    ])
    pb = parse_paste(tb)
    assert len(pb["leaves"]) == 10, pb["leaves"]
    assert pb["leaves"]["Made-up Leaf"] == 99.784

    # C：垃圾行不该被吞成叶
    pc = parse_paste("Score: 100% done\n  ... loading ...")
    assert pc["leaves"] == {}, pc

    # D：空输入
    assert parse_paste("")["leaves"] == {}

    # E：names 必须透传到 resolver INPUT（v20：不然 names-only 回贴永远 WAITING_INPUTS）
    pe = parse_paste(ja)
    ie = to_resolver_input(pe, affected=["Responses"])
    assert ie["names"] == ["Chat Completions", "Responses"], ie
    assert ie["leaves"] == {}, ie
    return "PASTE_INGEST SELFTEST PASS"


if __name__ == "__main__":
    print(_selftest())
