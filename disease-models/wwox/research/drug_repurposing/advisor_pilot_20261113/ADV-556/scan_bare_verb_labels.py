"""ADV-556: which programme cards have a bare-verb register label, and what would rule (a) do to each. Read-only.
usage: scan_bare_verb_labels.py <repo root>"""
import sys, re
from pathlib import Path
root = Path(sys.argv[1])
sys.path.insert(0, str(root / "framework/scripts"))
import repurposing_compound_analyses as r
dr = root / "disease-models/wwox/research/drug_repurposing"
cards = r.programme_cards(dr)
reg = r.read_register(dr, "continuous_compounds/README.md").partition("## Current checkpoint")[2]
rows = []
for line in reg.splitlines():
    m = re.match(r"\*\*(.+?)\*\*\s*(.*)", line)
    if not m: continue
    label, body = m.groups()
    links = r.dossier_links(dr, body, "continuous_compounds/")
    if not links: continue
    slug = next(iter(links)).split("/")[1]
    pub = r.public_text(label.split(": ", 1)[-1])
    verb = r.DECISION_VERB.search(pub)
    bare = bool(verb) and len(verb.group(1).rstrip(". ").split()) <= 1
    rows.append((slug, label, bare, cards[slug]["group"] if slug in cards else None, r.first_sentence(r.lead_sentence(body))))
print("checkpoint lines with links:", len(rows), "| distinct slugs:", len({x[0] for x in rows}))
print("bare-verb labels (parked/deferred + at most one more word):")
for slug, label, bare, group, first in rows:
    if bare: print(f"  {slug} | group={group} | label={label!r} | first sentence={first[:110]!r}")
