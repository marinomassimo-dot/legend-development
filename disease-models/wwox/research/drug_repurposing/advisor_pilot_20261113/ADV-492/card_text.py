"""ADV-492: extract the visible text of the four cards from a built Pages package and compare two builds.

usage: python3 -I card_text.py BUILD_DIR OUT_DIR            (writes one .txt per card, prints lengths and section hash)
       python3 -I card_text.py --compare BASE_DIR NEW_DIR   (section hash, card count, changed cards)
Same method as ADV-464/section_check.py (article.ca-card inside section#compound-analyses)."""
import hashlib
import re
import sys
from pathlib import Path

CARDS = ("perampanel", "ganaxolone", "tideglusib", "lithium")


def section(root):
    html = Path(root, "index.html").read_text(encoding="utf-8")
    start = html.index('<section id="compound-analyses"')
    end = html.index("</section>", start) + len("</section>")
    return html[start:end]


def cards(sec):
    return {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', sec, re.S)}


def visible(card_html):
    txt = re.sub(r"<[^>]+>", " ", card_html)
    return re.sub(r"\s+", " ", txt).strip()


if sys.argv[1] == "--compare":
    b, n = section(sys.argv[2]), section(sys.argv[3])
    cb, cn = cards(b), cards(n)
    print("base", len(cb), hashlib.sha256(b.encode()).hexdigest(), len(b.encode()))
    print("new ", len(cn), hashlib.sha256(n.encode()).hexdigest(), len(n.encode()))
    print("added", sorted(set(cn) - set(cb)))
    print("removed", sorted(set(cb) - set(cn)))
    print("changed", sorted(k for k in set(cb) & set(cn) if cb[k] != cn[k]))
else:
    sec = section(sys.argv[1])
    cs = cards(sec)
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    print("cards", len(cs), "section sha256", hashlib.sha256(sec.encode()).hexdigest())
    for k in CARDS:
        t = visible(cs[k])
        (out / f"{k}.txt").write_text(t + "\n", encoding="utf-8")
        print(k, len(t))
