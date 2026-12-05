#!/usr/bin/env python3
"""ADV-537 (D): compare the Compound Analyses cards of two Pages builds. Usage: compare_cards.py <base_build> <new_build>

Prints, for every card whose HTML differs: tag, strand, role and link targets (same or not), then the old and new first block (first sentence and word counts).
A build is the folder written by `repurposing_view.py package --pages-out`. Reads index.html only; writes nothing.
"""
import re
import sys
from html import unescape
from pathlib import Path


def cards(root):
    html = Path(root, "index.html").read_text(encoding="utf-8")
    start = html.index('<section id="compound-analyses"')
    section = html[start:html.index("</section>", start) + len("</section>")]
    return {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', section, re.S)}


def plain(fragment):
    return " ".join(unescape(re.sub(r"<[^>]+>", " ", fragment)).split())


def parts(card):
    return dict(
        tag=plain(re.search(r'<span class="ca-tag">(.*?)</span>', card, re.S).group(1)),
        title=plain(re.search(r"<h4>(.*?)</h4>", card, re.S).group(1)),
        strand=plain((re.search(r'<p class="ca-strand">(.*?)</p>', card, re.S) or [None, ""])[1]),
        role=plain((re.search(r'<p class="ca-role">(.*?)</p>', card, re.S) or [None, ""])[1]),
        hrefs=sorted(re.findall(r'href="([^"]+)"', card)),
        boxes=[(plain(h), plain(v)) for h, v in re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", card, re.S)],
    )


base, new = cards(sys.argv[1]), cards(sys.argv[2])
changed = sorted(k for k in base if k in new and base[k] != new[k])
print("cards", len(base), len(new), "changed", len(changed))
for slug in changed:
    b, n = parts(base[slug]), parts(new[slug])
    same = {k: b[k] == n[k] for k in ("tag", "title", "strand", "role")}
    added = sorted(set(n["hrefs"]) - set(b["hrefs"]))
    dropped = sorted(set(b["hrefs"]) - set(n["hrefs"]))
    print("\n==", slug, "| tag/title/strand/role identical:", all(same.values()), same if not all(same.values()) else "",
          "| links added:", added, "dropped:", dropped)
    for label, p in (("OLD", b), ("NEW", n)):
        first = p["boxes"][0] if p["boxes"] else ("(none)", "")
        words = sum(len(v.split()) for _, v in p["boxes"])
        print(f"  {label} boxes: {[h for h, _ in p['boxes']]} words={words}")
        print(f"  {label} first block: [{first[0]}] {first[1][:260]}")
