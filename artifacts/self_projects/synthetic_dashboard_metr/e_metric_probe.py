"""e 判据的判别力对照：同一个“合成页”家族上，老 e 判据 vs 修后的 e' 判据能不能把
「链接真被剥」和「锚文本本来就是单词」分开。

背景（2026-12-31 实测，notes/crossline_e0_anchor_classification_2026-12-31.md）：
  arXiv HTML 上 2612.46430 的 e=0（旧判据）并不是“链接被剥”，而是
  74 条外部 <a> 里 44 条是参考文献 bib 链接、17 条是页面 chrome、13 条正文链接的锚文本
  都是 “Project Page / Dataset / Code” 这类**单词** —— URL 只存在 href 里，
  压平文本里本来就不会出现 URL。于是旧 e 的分母（全部外部 <a>）把「不可判别」算成了「丢失」。

本脚本用 4 个合成页做判别力对照：
  S1 干净看板：正文链接锚文本就是 URL 本身且 URL 印在文本里 -> 真·未丢失
  S2 剥离看板：正文链接被剥掉，只剩裸域名文字            -> 真·丢失
  S3 单词锚文本看板：链接完好但锚文本是单词              -> 不可判别（旧 e 却记 0 分）
  S4 = 46430 形状：44 bib + 17 chrome + 13 body(单词锚)   -> 同 S3 的放大版
如果旧 e 对 S2 与 S3/S4 给同样的 0，说明它没有判别力；新 e' 只对“锚文本像 URL”的分母计分。
"""
import re
import html


def flat_text(h):
    h = re.sub(r'(?is)<(script|style|nav|header|footer)[^>]*>.*?</\1>', ' ', h)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'(?s)<[^>]+>', ' ', h))).strip()


def anchors(h):
    """返回 [(href, anchor_text, zone)]，zone in chrome | bib | body"""
    out = []
    for m in re.finditer(r'(?is)<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', h):
        href, inner = m.group(1), m.group(2)
        text = re.sub(r'\s+', ' ', html.unescape(re.sub(r'(?s)<[^>]+>', ' ', inner))).strip()
        pre = h[:m.start()]
        zone = 'body'
        tail = pre[-600:]
        if re.search(r'(?is)<(header|footer|nav)\b', tail) and not re.search(r'(?is)</(header|footer|nav)>', tail):
            zone = 'chrome'
        if 'ltx_bibitem' in pre[-1500:]:
            zone = 'bib'
        out.append((href, text, zone))
    return out


def e_old(h):
    """旧判据：分母 = 全部外部 <a>；分子 = href 去掉 scheme 后在压平文本里出现"""
    f = flat_text(h)
    a = [x for x in anchors(h) if x[0].startswith('http')]
    hit = sum(1 for x in a if x[0].replace('https://', '').replace('http://', '') in f)
    return hit, len(a)


def e_new(h):
    """修后判据：只看 body 区、且锚文本“像 URL”的外部链接（＝这才有判别力）"""
    f = flat_text(h)
    a = [x for x in anchors(h) if x[0].startswith('http') and x[2] == 'body']
    look = [x for x in a if re.search(r'[\w-]+\.[a-z]{2,}/', x[1]) or x[1].startswith('http')]
    hit = sum(1 for x in look if x[0].replace('https://', '').replace('http://', '') in f)
    return hit, len(look), len(a)


def page(chrome, bib, body):
    return ('<html><body><header>' + chrome + '</header><article>' + body +
            '<section class="ltx_bibitem">' + bib + '</section></article><footer>'
            + chrome + '</footer></body></html>')


C = ('<a href="https://info.arxiv.org/why">Why HTML?</a> '
     '<a href="https://arxiv.org/license">License: arXiv.org</a>')
B = '<a href="https://ex.org/ref1">Document</a> <a href="https://ex.org/ref2">Dataset</a>'
cases = {
    'S1_url_anchor_intact': page(C, B,
        '<p>see <a href="https://github.com/x/y">https://github.com/x/y</a> and '
        '<a href="https://huggingface.co/ds">https://huggingface.co/ds</a></p>'),
    'S2_stripped': page(C, B,
        '<p>see github.com/x/y and huggingface.co/ds (link removed)</p>'),
    'S3_word_anchor': page(C, B,
        '<p>see <a href="https://github.com/x/y">Project Page</a> and '
        '<a href="https://huggingface.co/ds">Dataset</a></p>'),
    'S4_46430_shape': page(C, B * 22,
        '<p>' + ' '.join('<a href="https://slai-aitp-team.github.io/p%d">Project Page</a>' % i
                         for i in range(13)) + '</p>'),
}

if __name__ == '__main__':
    for k, h in cases.items():
        ho, no = e_old(h)
        hn, nn, nb = e_new(h)
        print('%-22s e_old=%2d/%2d (%5.1f%%)   e_new=%2d/%2d (body_ext=%2d)'
              % (k, ho, no, 100.0 * ho / max(no, 1), hn, nn, nb))
