"""ADV-554: slugs with more than one checkpoint line; does a later line carry a decision phrase that the first line lacks? (read-only)"""
import sys, re
from pathlib import Path
sys.path.insert(0, "framework/scripts")
import repurposing_compound_analyses as g
dr = Path("disease-models/wwox/research/drug_repurposing")
register = (dr / "continuous_compounds/README.md").read_text(encoding="utf-8")
_, _, checkpoint = register.partition("## Current checkpoint")
lines = {}
for n, line in enumerate(checkpoint.splitlines()):
    m = re.match(r"\*\*(.+?)\*\*\s*(.*)", line)
    if not m:
        continue
    links = g.dossier_links(dr, m.group(2), "continuous_compounds/")
    if links:
        lines.setdefault(next(iter(links)).split("/")[1], []).append((n, m.group(1), g.decision_phrase(m.group(1))))
multi = {k: v for k, v in lines.items() if len(v) > 1}
print("slugs with a checkpoint line:", len(lines), "| with more than one line:", len(multi))
for k, v in sorted(multi.items()):
    first = v[0][2]
    later = [x for x in v[1:] if x[2]]
    if later or first:
        print(k, "first phrase:", repr(first), "| later phrases:", [(x[0], x[2]) for x in later])
