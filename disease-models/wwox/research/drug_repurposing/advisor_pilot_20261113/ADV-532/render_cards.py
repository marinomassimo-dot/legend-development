"""Render the three cards with the build's own generator (render_card), then flatten to text.
Usage (from the repository root): python3 -I -B <this file> <outdir>"""
import sys, re, html
from pathlib import Path
sys.path.insert(0, "framework/scripts")
import repurposing_compound_analyses as ca
dr = Path("disease-models/wwox/research/drug_repurposing")
cards = ca.load_cards(dr)
print("cards:", len(cards))
out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=True)
labels = {g: l for l, g in ca.GROUPS}
for slug in sorted(cards):
    if not re.search(r"tiagabine|lacosamide|rufinamide", slug):
        continue
    c = ca.render_card(slug, cards[slug], labels.get(cards[slug]["group"], cards[slug]["group"]), set())
    t = re.sub(r'<a\b[^>]*href="([^"]*)"[^>]*>(.*?)</a>',
               lambda x: "[%s -> %s]" % (re.sub(r'<[^>]+>', '', x.group(2)).strip(), x.group(1)), c, flags=re.S)
    t = re.sub(r'</(p|div|li|h\d|summary|details|dt|dd|tr)>', '\n', t)
    t = re.sub(r'<(li|br)[^>]*>', '\n- ', t)
    t = re.sub(r'<[^>]+>', '', t)
    t = html.unescape(re.sub(r'\n\s*\n+', '\n', t))
    (out / f"{slug}.txt").write_text(t, encoding="utf-8")
    print(slug, len(t.split()), "words")
