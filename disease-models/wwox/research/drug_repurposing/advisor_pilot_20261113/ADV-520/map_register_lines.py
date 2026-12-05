#!/usr/bin/env python3
"""ADV-520: map every checkpoint line of continuous_compounds/README.md that carries the parked/defer
trial-priority wording to the card it feeds, and say whether the phrase is in the lead the card shows.

Usage: map_register_lines.py <worktree root> <out.tsv>
Mirrors repurposing_compound_analyses.programme_cards (first line per slug feeds the card; later lines of the
same slug only add links). No dose or amount is read or written.
"""
import sys, re, json
from pathlib import Path

root = Path(sys.argv[1]).resolve()
dr = root / "disease-models/wwox/research/drug_repurposing"
sys.path.insert(0, str(root / "framework" / "scripts"))
import repurposing_compound_analyses as g

lines = (dr / "continuous_compounds/README.md").read_text(encoding="utf-8").split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("## Current checkpoint"))
PAT = re.compile(r"(?i)\b(?:park(?:ed|ing)?|defer(?:red|ring)?)\b[^.!?]{0,60}\bpriorit|\bdefer\s+pediatric\b|\btrial priority\b")
seen = {}
rows = []
for i in range(start + 1, len(lines)):
    line = lines[i]
    m = re.match(r"\*\*(.+?)\*\*\s*(.*)", line)
    if not m:
        continue
    label, body = m.groups()
    links = g.dossier_links(dr, body, "continuous_compounds/")
    if not links:
        continue
    slug = next(iter(links)).split("/")[1]
    feeds = slug not in seen
    seen.setdefault(slug, i + 1)
    lead = re.split(r"\s+\[", body, maxsplit=1)[0]
    in_label = bool(PAT.search(label))
    in_lead = bool(PAT.search(lead))
    in_rest = bool(PAT.search(body[len(lead):]))
    if in_label or in_lead or in_rest:
        rows.append((i + 1, slug, "feeds" if feeds else "later_line", int(in_label), int(in_lead), int(in_rest)))
with open(sys.argv[2], "w") as f:
    f.write("line\tslug\trole\tin_label\tin_lead\tin_after_lead\n")
    for r in rows:
        f.write("\t".join(map(str, r)) + "\n")
print(len(rows), "register lines with the wording;",
      sum(1 for r in rows if r[2] == "feeds"), "feed a card;",
      sum(1 for r in rows if r[2] == "feeds" and r[4]) , "of them carry it in the lead;",
      sum(1 for r in rows if r[2] == "feeds" and r[3]), "carry it in the label;",
      sum(1 for r in rows if r[2] == "later_line"), "are later lines of a card")
