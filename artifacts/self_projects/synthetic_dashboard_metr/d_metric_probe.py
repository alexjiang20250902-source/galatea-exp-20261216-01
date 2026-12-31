"""d 判据（「公式双写」）的判别力对照 —— 合成对照页家族。

背景（2026-12-31 17:0x 实测，notes/arxiv_html_formula_double_write_refuted_annotation_artifact_2026-12-31.md）：
  v2 报告 §0 的 ②「公式双写 0–90%」被拆穿：d16 判定
      L = len(textContent(<math>)) >= 1.6 * A,  A = len(<annotation> TeX 源)
  量到的其实是 MathML 里 <annotation> 的 TeX 源串 —— textContent 把不可见的 TeX 注释也算进长度。
  删掉 <annotation> 再量：d16 从 1180/2973 掉到 1/2973（A）、2384/7620 → 0/7620（B）。

本脚本问一个 v2 没问过的问题：d 有没有判别力？
  合成对照页（4 个）：
    D1 single_intact : 单写完好（arXiv 正常形态）—— 1 个 <math>，字形流 + annotation，正文只出现 1 次
    D2 true_double   : 真双写 —— 同一公式在正文里真的出现 2 遍（两枚同样的 <math>）
    D3 no_annotation : 无 annotation 的 <math>（旧 d 的分母 A=0 → 直接跳过）
    D4 tex_dump      : 单写完好，但另外还可见地印了一行 TeX 源码（文本层真重复）

判据：
  d_old(h)   : 逐 <math>，L / A >= 1.6 → dup   （v2 §0 的原始判据）
  d_new(h)   : 逐 <math>，取字形流 G（去 annotation 的 textContent），
               若 len(G) >= 6 且 flat_text 中 G 出现次数 >= 2 → dup（真正的「重复出现」检测）
  fid(h)     : 字形流 G 是否出现在 flat_text 里（保真，不是重复）

预期：d_old 对 D1（完好）与 D2（真双写）给同样的高比例 → 无判别力；
      d_new 对 D1 判 0、对 D2 判 dup → 有判别力（但有短串假阳性边界）。
"""
import re

_ENT = {'&lt;': '<', '&gt;': '>', '&amp;': '&', '&quot;': '"', '&#39;': "'"}


def unesc(x):
    for k, v in _ENT.items():
        x = x.replace(k, v)
    return x


def flat_text(h):
    h = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', h)
    return re.sub(r'\s+', ' ', unesc(re.sub(r'(?s)<[^>]+>', ' ', h))).strip()


def maths(h):
    return re.findall(r'(?is)<math\b[^>]*>(.*?)</math>', h)


def strip_ann(inner):
    return re.sub(r'(?is)<annotation\b[^>]*>.*?</annotation>', '', inner)


def txt(inner):
    return re.sub(r'\s+', ' ', unesc(re.sub(r'(?s)<[^>]+>', ' ', inner))).strip()


def ann(inner):
    m = re.search(r'(?is)<annotation\b[^>]*>(.*?)</annotation>', inner)
    return txt(m.group(1)) if m else ''


ANN = '<annotation encoding="application/x-tex">\\frac{a+b}{c}</annotation>'
GLY = ('<mrow><mi>alpha</mi><mo>+</mo><mi>beta</mi></mrow><mo>/</mo><mi>gamma</mi>')
MATH = '<math alttext="frac"><semantics>' + GLY + ANN + '</semantics></math>'


def d_old(h):
    """v2 §0 ② 的原始判据：L=textContent(math) 长度，A=annotation 长度，L/A>=1.6 记 dup。"""
    n = dup = 0
    for inner in maths(h):
        a = ann(inner)
        if not a:
            continue
        L = len(txt(inner))
        n += 1
        if L >= 1.6 * len(a):
            dup += 1
    return dup, n


def d_new(h):
    """真的「重复出现」检测：字形流 G 在 flat_text 里出现 >=2 次。"""
    f = flat_text(h)
    n = dup = 0
    for inner in maths(h):
        g = txt(strip_ann(inner))
        if len(g) < 6:
            continue
        n += 1
        if f.count(g) >= 2:
            dup += 1
    return dup, n


def fid(h):
    """保真（不是重复）：字形流 G 是否出现在 flat_text 里（>=1 次）。"""
    f = flat_text(h)
    n = hit = 0
    for inner in maths(h):
        g = txt(strip_ann(inner))
        if len(g) < 6:
            continue
        n += 1
        if f.count(g) >= 1:
            hit += 1
    return hit, n


CASES = {
    'D1_single_intact': '<p>We derive ' + MATH + ' for the metric.</p>',
    'D2_true_double': '<p>We derive ' + MATH + ' and again ' + MATH + ' for the metric.</p>',
    'D3_no_annotation': '<p>We derive <math><mi>alpha</mi><mo>+</mo><mi>beta</mi></math> for the metric.</p>',
    'D4_tex_dump': ('<p>We derive ' + MATH + ' for the metric.</p>'
                    '<pre class="tex-dump">\\frac{\\alpha+\\beta}{\\gamma}</pre>'),
}

if __name__ == '__main__':
    for k, h in CASES.items():
        o, n1 = d_old(h)
        p, n2 = d_new(h)
        f, n3 = fid(h)
        print('%-20s d_old=%d/%d   d_new=%d/%d   fidelity=%d/%d' % (k, o, n1, p, n2, f, n3))
