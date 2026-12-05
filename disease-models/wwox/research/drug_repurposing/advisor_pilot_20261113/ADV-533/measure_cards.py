#!/usr/bin/env python3
"""ADV-533: compare two built Pages packages card by card. Usage: measure_cards.py <base_pages_dir> <new_pages_dir>

Prints: identical outside the compound-analyses section; card ids; cards that differ at all and outside the
"What the analysis found" paragraph; tag, strand, role (the class of the article's non-paragraph parts) and link
targets; paragraph length statistics and the length of the three changed cards before and after.
Read-only; writes nothing.
"""
import re
import sys
import html as H
from pathlib import Path
from statistics import median


def split(root):
    h = Path(root, "index.html").read_text(encoding="utf-8")
    a = h.index('<section id="compound-analyses"')
    b = h.index("</section>", a) + len("</section>")
    return h[:a] + h[b:], h[a:b]


def cards(sec):
    return {m.group(1): m.group(0)
            for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', sec, re.S)}


PARA = re.compile(r"(<dt>What the analysis found</dt><dd>)(.*?)(</dd>)", re.S)


def para(card):
    m = PARA.search(card)
    return H.unescape(re.sub(r"<[^>]+>", "", m.group(2))) if m else None


def without_para(card):
    return PARA.sub(r"\1\3", card)


def tag(c):
    return re.search(r'<span class="ca-tag">(.*?)</span>', c).group(1)


def strand(c):
    m = re.search(r'<p class="ca-strand">(.*?)</p>', c)
    return m.group(1) if m else None


def links(c):
    return re.findall(r'href="([^"]+)"', c)


base_out, base_sec = split(sys.argv[1])
new_out, new_sec = split(sys.argv[2])
print("index.html outside the compound-analyses section identical:", base_out == new_out)
cb, cn = cards(base_sec), cards(new_sec)
print("cards base/new:", len(cb), len(cn), "same ids:", set(cb) == set(cn))
diff_any = sorted(k for k in cb if cb[k] != cn.get(k))
diff_outside = sorted(k for k in cb if without_para(cb[k]) != without_para(cn[k]))
print('cards that differ anywhere outside the "What the analysis found" paragraph:', diff_outside)
print("cards that differ at all:", diff_any)
print("tag identical for all:", all(tag(cb[k]) == tag(cn[k]) for k in cb),
      "| strand identical:", all(strand(cb[k]) == strand(cn[k]) for k in cb))
print("link targets identical for all:", all(links(cb[k]) == links(cn[k]) for k in cb))
lens = {k: len(para(cn[k])) for k in cn if para(cn[k])}
vals = sorted(lens.values())
print("cards with a paragraph:", len(vals), "| median", median(vals), "| max", max(vals))
for k in diff_any:
    b, n = len(para(cb[k])), len(para(cn[k]))
    print(f"{k} paragraph characters before {b} after {n} (change {n - b}); x median {n / median(vals):.2f}")
rank = sorted(lens, key=lambda k: -lens[k])
print("rank among cards with the paragraph (after):", [(k, rank.index(k) + 1) for k in diff_any])
