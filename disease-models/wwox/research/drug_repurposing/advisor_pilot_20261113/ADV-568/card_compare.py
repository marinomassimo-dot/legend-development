"""ADV-568 (adapted from ADV-559 card_compare.py): compare every card of two rendered Pages builds.
usage: card_compare.py <base_pages> <new_pages>
Per changed card: text characters before and after, whether the HTML skeleton (tags and attributes, text removed) and the link
targets are identical, whether the Decision block text is identical, and the sentence-level diff with every digit masked as '#'
(so that the log carries no figure; old sentences are shown masked, new sentences are shown masked too, the true new text is in
the README source diff)."""
import difflib
import html
import re
import sys
from pathlib import Path


def section(root):
    h = Path(root, "index.html").read_text(encoding="utf-8")
    s = h.index('<section id="compound-analyses"')
    return h[s:h.index("</section>", s) + len("</section>")]


def cards(sec):
    return {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', sec, re.S)}


def text(frag):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", frag))).strip()


def skeleton(frag):
    return re.sub(r">[^<]*<", "><", frag)


def hrefs(frag):
    return re.findall(r'href="([^"]*)"', frag)


def decision(frag):
    m = re.search(r"Decision.*?(?=What the analysis found)", frag, re.S)
    return text(m.group(0)) if m else None


def sentences(t):
    return [s.strip() for s in re.split(r"(?<=[.;?!])\s+(?=[A-Z(\[])", t) if s.strip()]


def mask(s):
    return re.sub(r"\d", "#", s)


b = cards(section(sys.argv[1]))
n = cards(section(sys.argv[2]))
changed = [c for c in sorted(b) if c in n and b[c] != n[c]]
print("changed cards", len(changed), "| cards only in base", sorted(set(b) - set(n)), "| only in new", sorted(set(n) - set(b)))
allok = True
for c in changed:
    tb, tn = text(b[c]), text(n[c])
    sk = skeleton(b[c]) == skeleton(n[c])
    hr = hrefs(b[c]) == hrefs(n[c])
    de = decision(b[c]) == decision(n[c])
    allok &= sk and hr and de
    print(f"== {c}: card text chars {len(tb)} -> {len(tn)} ({len(tn) - len(tb):+d}); skeleton identical {sk}; link targets identical {hr}; Decision block identical {de}")
    sb, sn = sentences(tb), sentences(tn)
    for line in difflib.unified_diff(sb, sn, lineterm="", n=0):
        if line.startswith(("---", "+++", "@@")):
            continue
        print("   ", mask(line)[:420])
print("ALL changed cards: skeleton, link targets and Decision block identical:", allok)
