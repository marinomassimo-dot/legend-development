"""ADV-553: compare the eleven changed cards of two rendered Pages builds.
usage: card_compare.py <base_pages> <new_pages>
Prints per card: text characters before/after, whether the HTML skeleton (tags and attributes, text removed) and the link
targets are identical, whether the Decision block text is identical, and the sentence-level diff of the card text."""
import difflib
import html
import re
import sys
from pathlib import Path

CARDS = ["soticlestat", "fingolimod", "bexicaserin", "relutrigine", "carisbamate", "felbamate", "stiripentol", "fenfluramine", "rufinamide", "lacosamide", "pridopidine"]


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


b = cards(section(sys.argv[1]))
n = cards(section(sys.argv[2]))
for c in CARDS:
    tb, tn = text(b[c]), text(n[c])
    print(f"== {c}: card text chars {len(tb)} -> {len(tn)} (+{len(tn) - len(tb)}); "
          f"skeleton identical {skeleton(b[c]) == skeleton(n[c])}; link targets identical {hrefs(b[c]) == hrefs(n[c])} "
          f"({len(hrefs(n[c]))} links); Decision block identical {decision(b[c]) == decision(n[c])}")
    sb, sn = sentences(tb), sentences(tn)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, sb, sn, autojunk=False).get_opcodes():
        if tag != "equal":
            print("  OLD:", " ".join(sb[i1:i2]) or "(none)")
            print("  NEW:", " ".join(sn[j1:j2]) or "(none)")
