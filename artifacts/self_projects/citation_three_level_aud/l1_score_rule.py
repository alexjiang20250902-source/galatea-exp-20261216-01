# L1 主题重叠 · 量化规则参考实现（2026-12-17）
# 用法：把 claim 的核心实体列表 entities 与候选记录 title/abstract 传入 l1_score()。
# 规则文本见 notes/criteria_library_2026-12-17.md 第 1 条。

def norm(s):
    return s.lower().replace("\u2019", "'")


def l1_score(entities, title, abstract=""):
    """entities: [{'name': str, 'aliases': [str, ...]}, ...]
    返回 (score, label, rows)。score = Σ w_i / k，title 命中=1.0，abstract 命中=0.5，未命中=0。
    阈值：>=0.5 L1-PASS；0.2~0.5 L1-WEAK；<0.2 L1-FAIL。
    """
    T = norm(title)
    A = norm(abstract)
    rows = []
    total = 0.0
    for e in entities:
        hit = None
        for al in e["aliases"]:
            a = norm(al)
            if a in T:
                hit = ("title", a)
                break
            if A and a in A:
                hit = ("abstract", a)
        w = 1.0 if (hit and hit[0] == "title") else (0.5 if hit else 0.0)
        total += w
        rows.append((e["name"], w, hit))
    k = len(entities)
    score = total / k if k else 0.0
    if score >= 0.5:
        lab = "L1-PASS"
    elif score >= 0.2:
        lab = "L1-WEAK"
    else:
        lab = "L1-FAIL"
    return score, lab, rows


if __name__ == "__main__":
    TITLE = "Microparticles are the basic storage units for different proteins in platelet granules"
    ABST = "Here we show that platelet microparticles store proteins."
    e1 = [{"name": "血小板颗粒蛋白", "aliases": ["platelet granule", "platelet granules", "platelet granule protein"]},
          {"name": "微颗粒储存", "aliases": ["microparticle", "microparticles", "storage unit"]}]
    e2 = [{"name": "深度学习", "aliases": ["deep learning", "neural network"]},
          {"name": "医学影像", "aliases": ["medical imaging", "radiology"]}]
    e3 = [{"name": "血小板颗粒蛋白", "aliases": ["platelet granule", "platelet granules"]},
          {"name": "随机对照试验", "aliases": ["randomized controlled trial", "RCT"]},
          {"name": "死亡率", "aliases": ["mortality", "death rate"]}]
    e4 = [{"name": "血小板微颗粒", "aliases": ["platelet microparticles"]},
          {"name": "蛋白储存", "aliases": ["store proteins", "storage"]}]
    for name, ents, t, a in [("T1", e1, TITLE, ""), ("T2", e2, TITLE, ""),
                             ("T3", e3, TITLE, ""), ("T4", e4, TITLE, ABST)]:
        s, lab, rows = l1_score(ents, t, a)
        print(name, "score=%.3f" % s, lab, "|", rows)
    s, lab, _ = l1_score(e4, TITLE, "")
    print("T4-titleonly score=%.3f" % s, lab)
