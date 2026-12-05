"""ADV-530 check: group and tag of every card identical between two Pages builds; block structure of the four changed cards.

usage: python3 -I verify_group_tag_blocks.py BASE_PAGES_DIR NEW_PAGES_DIR
Group = the h3 heading that precedes the card inside the compound-analyses section; tag = the card's ca-tag span.
For the four changed cards it also prints, per build, the dt labels with the length of each dd (no dd text is printed).
"""
import re
import sys
from pathlib import Path


def section(root):
    html = Path(root, "index.html").read_text(encoding="utf-8")
    s = html.index('<section id="compound-analyses"')
    e = html.index("</section>", s) + len("</section>")
    return html[s:e]


def group_tag(sec):
    out = {}
    group = None
    pos = 0
    pat = re.compile(r'<h3[^>]*>(.*?)</h3>|<article class="ca-card" id="analysis-([^"]+)">(.*?)</article>', re.S)
    for m in pat.finditer(sec):
        if m.group(1) is not None:
            group = re.sub(r"<[^>]+>", "", m.group(1)).strip()
        else:
            tag = re.search(r'<span class="ca-tag">(.*?)</span>', m.group(3), re.S)
            out[m.group(2)] = (group, tag.group(1) if tag else None)
    return out


def blocks(sec, slug):
    m = re.search(r'<article class="ca-card" id="analysis-%s">(.*?)</article>' % slug, sec, re.S)
    body = m.group(1)
    return [(re.sub(r"<[^>]+>", "", dt).strip(), len(re.sub(r"<[^>]+>", "", dd)))
            for dt, dd in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", body, re.S)]


base, new = (section(a) for a in sys.argv[1:3])
gb, gn = group_tag(base), group_tag(new)
diff = sorted(k for k in set(gb) | set(gn) if gb.get(k) != gn.get(k))
print("cards base/new:", len(gb), len(gn), "| group+tag differing:", diff)
print("groups:", sorted({g for g, _ in gn.values() if g}))
for slug in ("bexicaserin", "soticlestat", "carisbamate", "felbamate"):
    print(slug, "group/tag:", gn[slug])
    print("   base blocks (label, chars):", blocks(base, slug))
    print("   new  blocks (label, chars):", blocks(new, slug))
print("RESULT", "PASS" if not diff and len(gb) == len(gn) == 242 else "FAIL")
