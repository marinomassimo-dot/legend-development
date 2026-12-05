#!/usr/bin/env python3
"""ADV-520: list every card whose rendered text carries the parked/defer trial-priority wording.

Usage: extract_cards.py <worktree root> <out.json>
Reads the generator (framework/scripts/repurposing_compound_analyses.py) from the given root and the cards it
builds from that root's register; writes per-card group, tag and every sentence that matches a pattern.
No dose or amount is involved.
"""
import sys, json, re
from pathlib import Path

root = Path(sys.argv[1]).resolve()
dr = root / "disease-models/wwox/research/drug_repurposing"
sys.path.insert(0, str(root / "framework" / "scripts"))
import repurposing_compound_analyses as g

cards = g.load_cards(dr)
GROUP_TAG = {"comparison": "Targeted comparison", "priority": "Targeted comparison", "lower": "Lower-priority follow-up",
             "active": "In progress", "unranked": "Assessment available", "deferred": "Follow-up deferred",
             "pending": "Analysis pending"}
FIELDS = ("result", "why", "limit", "next_step", "question", "role")
SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z\"(\[])")
PAT = re.compile(r"(?i)\b(?:park(?:ed|ing)?|defer(?:red|ring)?)\b[^.!?]{0,60}\bpriorit|\bdefer\s+pediatric\b|\btrial priority\b")
out = {}
for slug, c in sorted(cards.items()):
    hits = []
    for f in FIELDS:
        v = c.get(f) or ""
        for s in SENT.split(v):
            if PAT.search(s):
                hits.append(dict(field=f, sentence=s))
    out[slug] = dict(group=c["group"], tag=GROUP_TAG[c["group"]], hits=hits, result=c.get("result", ""))
json.dump(out, open(sys.argv[2], "w"), indent=1, ensure_ascii=False)
print("cards", len(out), "cards with a pattern hit", sum(1 for v in out.values() if v["hits"]))
