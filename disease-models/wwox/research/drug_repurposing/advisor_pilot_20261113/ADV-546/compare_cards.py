"""ADV-546: compare two built card folders written by section_scan.py (usage: compare_cards.py <base cards dir> <new cards dir>)."""
import re
import sys
from pathlib import Path

base, new = Path(sys.argv[1]), Path(sys.argv[2])
slugs = sorted(p.stem for p in base.glob("*.html"))
assert slugs == sorted(p.stem for p in new.glob("*.html")), "card sets differ"


def parts(html):
    return {"tag": re.findall(r'class="ca-tag">([^<]*)<', html), "title": re.findall(r"<h4>([^<]*)</h4>", html),
            "strand": re.findall(r'class="ca-strand">([^<]*)<', html), "role": re.findall(r'class="ca-role">([^<]*)<', html),
            "hrefs": re.findall(r'href="([^"]*)"', html), "labels": re.findall(r"<a [^>]*>([^<]*)</a>", html),
            "boxes": re.findall(r"<dt>([^<]*)</dt>", html)}


def words(html, box=None):
    text = re.sub(r"<[^>]+>", " ", html)
    return len(text.split())


changed = [s for s in slugs if (base / f"{s}.html").read_text(encoding="utf-8") != (new / f"{s}.html").read_text(encoding="utf-8")]
print("cards", len(slugs), "changed", len(changed))
for s in changed:
    b, n = (base / f"{s}.html").read_text(encoding="utf-8"), (new / f"{s}.html").read_text(encoding="utf-8")
    pb, pn = parts(b), parts(n)
    same = {k: pb[k] == pn[k] for k in ("tag", "title", "strand", "role", "hrefs", "labels")}
    print(f"{s}: words {words(b)} -> {words(n)}; identical {[k for k, v in same.items() if v]}; DIFFERENT {[k for k, v in same.items() if not v]}; boxes {pb['boxes']} -> {pn['boxes']}")
