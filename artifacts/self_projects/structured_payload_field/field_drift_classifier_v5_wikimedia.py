"""field_drift_classifier_v5_wikimedia.py — Wikimedia Structured Contents 语义重分桶判据内核 (v5, 2026-12-20 17:5x)

相对 v4 (field_drift_classifier_v4.py, sha c55f57e9) 的变更:
  (1) 分桶从 HN 风格 (id/by/time/score/descendants/kids/topic) 换成
      Wikimedia Structured Contents 字段清单 (13 个已知字段, 来自
      Ambrosio1994/wikipedia_structured_contents README, 第三方派生, 非官方字典)。
      v4 分桶对该 13 字段覆盖率只有 1/13 (url), 12 个落 U 桶 -> 本轮重分桶后 13/13 全覆盖, U=0。
  (2) 新增 M 桶 (语义待定) = ["version"]:
      "version" 的取值语义未知 (修订号? schema 版本?)。这是本项目唯一主问题,
      不能预先归 A 或 B。判决上单列为 VERSION_* 两种:
        - M 变 且 B 变 -> VERSION_CONTENT_COCHANGE (任一解释下都合理, 无判别力)
        - M 变 但 B 不变 -> VERSION_ONLY_DIFF (支持 "schema/格式版本" 假说)
        - M 不变 但 B 变 -> LIVE_DATA_DRIFT (支持 "version 不是内容修订号" 假说)
  (3) 保留 v4 的 same_value_deep / presence_state D1..D5 / rename 检测全部逻辑。

分桶依据 (逐字段, 均标为「候选」, 未经官方字典确认):
  A (身份骨架, 任一差异 = POLLUTION_CANDIDATE):
      identifier, url, name, is_part_of, in_language, license
      * 争议位: license (页面改许可时会动), is_part_of (并入别册时会动),
        in_language (极少有改动) -> 见判决里 A 桶差异一律打 "需人判" 标签。
  B (活数据, 差 = LIVE_DATA_DRIFT):
      description, sections, abstract, main_entity, date_modified, event
  M (语义待定): version
  C (幻影): 无 (该数据集的 13 字段全部在样本中出现)
  U (未知): 13 个已知字段之外的字段 (README 在 main_entity 后被截断, 尾部字段名 unknown)
"""

WM_A = ["identifier", "url", "name", "is_part_of", "in_language", "license"]
WM_B = ["description", "sections", "abstract", "main_entity", "date_modified", "event"]
WM_M = ["version"]
WM_C = []

TRIAL_BUCKETS = {"A": WM_A, "B": WM_B, "M": WM_M, "C": WM_C}

# 已知 13 字段 (README text_len=1384 内逐字可读部分, 顺序原样)
KNOWN_FIELDS_13 = ["name", "identifier", "version", "event", "url", "date_modified",
                   "is_part_of", "in_language", "license", "description", "sections",
                   "abstract", "main_entity"]

A_CONTESTED = ["license", "is_part_of", "in_language"]


def bucket_of(key):
    for name, keys in TRIAL_BUCKETS.items():
        if key in keys:
            return name
    return "U"


def bucket_coverage(fields):
    cnt = {"A": 0, "B": 0, "M": 0, "C": 0, "U": 0}
    for k in fields:
        cnt[bucket_of(k)] += 1
    return cnt


def kind_of(v):
    if isinstance(v, bool):
        return "bool"
    if isinstance(v, int):
        return "int"
    if isinstance(v, float):
        return "float"
    if isinstance(v, str):
        return "str"
    if isinstance(v, list):
        return "list"
    if isinstance(v, dict):
        return "dict"
    if v is None:
        return "null"
    return "other"


def same_value_deep(a, b):
    if kind_of(a) != kind_of(b):
        return False
    if isinstance(a, list):
        return len(a) == len(b) and all(same_value_deep(x, y) for x, y in zip(a, b))
    if isinstance(a, dict):
        if len(a) != len(b):
            return False
        ka = frozenset((kind_of(k), k) for k in a)
        kb = frozenset((kind_of(k), k) for k in b)
        if ka != kb:
            return False
        return all(same_value_deep(a[k], b[k]) for k in a)
    return a == b


def presence_state(rec, key):
    if key not in rec:
        return "D1"
    v = rec[key]
    if v is None:
        return "D2"
    if isinstance(v, list) and len(v) == 0:
        return "D3"
    if isinstance(v, str) and v == "":
        return "D4"
    if isinstance(v, dict) and len(v) == 0:
        return "D5"
    return "V"


def compare(rec1, rec2):
    keys = []
    for k in list(rec1.keys()) + list(rec2.keys()):
        if k not in keys:
            keys.append(k)
    keys.sort()
    out = {"A_diff": [], "B_diff": [], "M_diff": [], "C_phantom": [], "U_diff": [],
           "unclassified": [], "rename_candidates": [], "rename_type_clash": [],
           "states": [], "a_contested_hits": []}
    for k in keys:
        b = bucket_of(k)
        if b == "C":
            out["C_phantom"].append(k)
            continue
        if b == "U":
            out["unclassified"].append(k)
            in1, in2 = k in rec1, k in rec2
            if in1 and in2:
                if not same_value_deep(rec1[k], rec2[k]):
                    out["U_diff"].append((k, rec1[k], rec2[k]))
            elif in1 != in2:
                out["U_diff"].append((k, rec1.get(k), rec2.get(k)))
            continue
        s1, s2 = presence_state(rec1, k), presence_state(rec2, k)
        if s1 == "D1" or s2 == "D1":
            miss = have = None
            if s1 == "D1" and s2 == "V":
                miss, have = rec1, rec2
            elif s2 == "D1" and s1 == "V":
                miss, have = rec2, rec1
            if miss is not None and have.get(k) is not None:
                for uk in miss:
                    if bucket_of(uk) == "U" and uk not in have and same_value_deep(miss[uk], have[k]):
                        out["rename_candidates"].append((k, uk))
                    elif bucket_of(uk) == "U" and uk not in have and miss[uk] == have[k]:
                        out["rename_type_clash"].append((k, uk, kind_of(have[k])))
        if s1 != "V" or s2 != "V":
            out["states"].append((k, s1, s2))
            continue
        if not same_value_deep(rec1[k], rec2[k]):
            out[b + "_diff"].append((k, rec1[k], rec2[k]))
            if b == "A" and k in A_CONTESTED:
                out["a_contested_hits"].append(k)
    if out["A_diff"]:
        verdict = "POLLUTION_CANDIDATE"
    elif out["M_diff"] and out["B_diff"]:
        verdict = "VERSION_CONTENT_COCHANGE"
    elif out["M_diff"]:
        verdict = "VERSION_ONLY_DIFF"
    elif out["B_diff"]:
        verdict = "LIVE_DATA_DRIFT"
    elif out["rename_candidates"]:
        verdict = "SCHEMA_RENAME_CANDIDATE"
    elif out["states"]:
        verdict = "UNDECIDED_PRESENCE_DIFF"
    elif out["U_diff"]:
        verdict = "UNDECIDED_UNCLASSIFIED_DIFF"
    elif out["C_phantom"]:
        verdict = "PHANTOM_FIELD_ONLY"
    else:
        verdict = "IDENTICAL"
    return verdict, out


def base():
    return {
        "name": "Albert_Einstein", "identifier": 12345, "version": "2026-12-14T00:00:00Z",
        "event": "page_change", "url": "https://en.wikipedia.org/wiki/Albert_Einstein",
        "date_modified": "2026-12-14T00:00:00Z", "is_part_of": "enwiki",
        "in_language": "en", "license": "CC-BY-SA-4.0",
        "description": "German-born theoretical physicist",
        "sections": "[{\"name\":\"Life\"}]", "abstract": "Albert Einstein was ...",
        "main_entity": "Q937",
    }


def run_tests():
    b = base()
    r = []
    # 覆盖率: v4 桶对 13 字段只有 1 个命中; v5 应 13/13
    cov = bucket_coverage(KNOWN_FIELDS_13)
    r.append(("T0 coverage_no_U", cov["U"], 0))
    r.append(("T0b coverage_counts", (cov["A"], cov["B"], cov["M"]), (6, 6, 1)))

    # T1 同一次编辑: 内容与 version 都变 -> 无判别力
    c1 = dict(b, abstract="Albert Einstein was a physicist.", version="2026-12-15T00:00:00Z")
    r.append(("T1 cochange", compare(b, c1)[0], "VERSION_CONTENT_COCHANGE"))
    # T2 只有 version 变, 内容不动 -> 支持 schema 版本假说
    c2 = dict(b, version="v2")
    r.append(("T2 version_only", compare(b, c2)[0], "VERSION_ONLY_DIFF"))
    # T3 身份骨架动 -> 污染候选
    c3 = dict(b, identifier=999)
    r.append(("T3 id_changed", compare(b, c3)[0], "POLLUTION_CANDIDATE"))
    # T4 空串 vs 非空 -> 存在性未决
    c4 = dict(b, abstract="")
    r.append(("T4 D4", compare(b, c4)[0], "UNDECIDED_PRESENCE_DIFF"))
    # T5 自身比 -> IDENTICAL
    r.append(("T5 self", compare(b, dict(b))[0], "IDENTICAL"))
    # T6 字段改名: summary(旧, U 桶) -> abstract(新) 同值
    old6 = dict(b)
    old6.pop("abstract")
    old6["summary"] = b["abstract"]
    r.append(("T6 rename", compare(old6, b)[0], "SCHEMA_RENAME_CANDIDATE"))
    # T7 尾部未知字段出现 -> 未决
    c7 = dict(b, image="https://x/y.png")
    r.append(("T7 unknown_tail", compare(b, c7)[0], "UNDECIDED_UNCLASSIFIED_DIFF"))
    # T8 仅 date_modified 变 -> 活数据漂移
    c8 = dict(b, date_modified="2026-12-16T00:00:00Z")
    r.append(("T8 date_only", compare(b, c8)[0], "LIVE_DATA_DRIFT"))
    # T9 嵌套容器异型 (int vs bool)
    c9 = dict(b, sections=[1])
    c9b = dict(b, sections=[True])
    r.append(("T9 deep_int_bool", compare(c9, c9b)[0], "LIVE_DATA_DRIFT"))
    # T10 license 变动 -> A 桶差异, 但打争议标签需人判
    c10 = dict(b, license="CC0-1.0")
    v10, o10 = compare(b, c10)
    r.append(("T10 license_contested", (v10, o10["a_contested_hits"]),
              ("POLLUTION_CANDIDATE", ["license"])))
    # T11 空数组 D3 vs 值
    c11 = dict(b, sections=[])
    r.append(("T11 D3", compare(b, c11)[0], "UNDECIDED_PRESENCE_DIFF"))
    # T12 null D2 vs 值
    c12 = dict(b, main_entity=None)
    r.append(("T12 D2", compare(b, c12)[0], "UNDECIDED_PRESENCE_DIFF"))

    fails = 0
    for name, got, want in r:
        ok = got == want
        fails += 0 if ok else 1
        print(("PASS " if ok else "FAIL ") + name + " -> " + str(got) + " (want " + str(want) + ")")
    print("summary: " + str(len(r) - fails) + "/" + str(len(r)) + " passed")
    return fails


if __name__ == "__main__":
    run_tests()
