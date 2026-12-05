"""ADV-515: count, from the generator's own card data (not from HTML), the cards that meet the ADV-511 condition.

Condition: no `why` (no comparison-table row) and the register paragraph splits on a 'Reopen for/when/if' sentence.
Also list the cards that have `why` and a non-empty result (the other route to a collapsed paragraph).
Usage: python3 -I count_by_generator.py <repo_root>
"""
import re
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(root / "framework" / "scripts"))
import repurposing_compound_analyses as g  # noqa: E402

dr = root / "disease-models/wwox/research/drug_repurposing"
cards = g.load_cards(dr)
split = re.compile(r"(?<=[.!?])\s+(?=Reopen\s+(?:for|when|if)\s+)", re.I)
no_why_reopen, why_result, reopen_any = [], [], []
for slug, c in cards.items():
    has_reopen = bool(len(re.split(split, c["result"], maxsplit=1)) > 1)
    if has_reopen:
        reopen_any.append(slug)
    if not c.get("why") and has_reopen:
        no_why_reopen.append(slug)
    if c.get("why") and c["result"]:
        why_result.append(slug)
print("cards", len(cards))
print("no why + Reopen sentence (the ADV-511 condition):", len(no_why_reopen))
print("why + non-empty result:", len(why_result))
print("any Reopen sentence:", len(reopen_any))
print("no_why_reopen:", " ".join(sorted(no_why_reopen)))
