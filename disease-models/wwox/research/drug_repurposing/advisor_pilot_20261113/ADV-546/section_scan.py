"""ADV-546: hash of the built Compound Analyses section and the internal-reference scan (usage: section_scan.py <pages dir> [<cards out dir>])."""
import hashlib
import re
import sys
from pathlib import Path

html = Path(sys.argv[1], "index.html").read_text(encoding="utf-8")
start = html.index('<section id="compound-analyses"')
end = html.index("</section>", start) + len("</section>")
sec = html[start:end]
cards = {m.group(1): m.group(0) for m in re.finditer(r'<article class="ca-card" id="analysis-([^"]+)">.*?</article>', sec, re.S)}
print("section sha256", hashlib.sha256(sec.encode()).hexdigest(), len(sec.encode()), "bytes; cards", len(cards))
PATTERN = re.compile(r"ADV-\d+|\bIT\d\d|\bSCI\d\d|\bHE\d\d|research slot|portfolio reconciliation|repository record|not included in this package|codex|mandate", re.I)
total = 0
for slug, card in cards.items():
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", card))
    hits = sorted({m.group(0) for m in PATTERN.finditer(text)})
    if hits:
        total += 1
        print("HIT", slug, hits)
print("cards with hits:", total)
if len(sys.argv) > 2:
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    for slug, card in cards.items():
        (out / f"{slug}.txt").write_text(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", card)), encoding="utf-8")
        (out / f"{slug}.html").write_text(card, encoding="utf-8")
