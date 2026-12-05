"""ADV-554: which cards would carry a Decision phrase if decision_phrase(label) were applied to every group (read-only, no file written)."""
import sys, re
from pathlib import Path
sys.path.insert(0, "framework/scripts")
import repurposing_compound_analyses as g
dr = Path("disease-models/wwox/research/drug_repurposing")
cards = g.load_cards(dr)
register = (dr / "continuous_compounds/README.md").read_text(encoding="utf-8")
_, _, checkpoint = register.partition("## Current checkpoint")
labels = {}
for line in checkpoint.splitlines():
    m = re.match(r"\*\*(.+?)\*\*\s*(.*)", line)
    if not m:
        continue
    links = g.dossier_links(dr, m.group(2), "continuous_compounds/")
    if links:
        labels.setdefault(next(iter(links)).split("/")[1], m.group(1))
for slug, c in sorted(cards.items()):
    lab = labels.get(slug)
    if lab is None:
        continue
    ph = g.decision_phrase(lab)
    if ph and c["group"] != "deferred":
        rat = c.get("why") or re.split(r"(?<=[.!?])\s+(?=Reopen\s+\w)", c["result"], maxsplit=1, flags=re.I)[0]
        print(f"{slug:28} group={c['group']:11} repeated={g.decision_is_repeated(ph, rat)!s:5} | label={lab[:90]!r} | phrase={ph!r}")
        print(f"{'':28} first={g.first_sentence(rat)[:110]!r}")
