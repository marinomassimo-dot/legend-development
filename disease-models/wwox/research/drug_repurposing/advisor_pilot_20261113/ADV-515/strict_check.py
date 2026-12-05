"""ADV-515: strict test on the cards without a 'Why it matters' box.

For each: is the collapsed paragraph exactly the 'What the analysis found' text followed by a space and the
'What would move it forward' text (so the two visible boxes together are the whole paragraph, in order)?
Also lists the single 'why' card whose paragraph is partly present elsewhere.
Usage: python3 -I strict_check.py <classify.json>
"""
import json
import sys

r = json.load(open(sys.argv[1]))
strict, loose, other = [], [], []
for slug, v in r.items():
    if v["has_why_box"]:
        if v["kind"] != "not_present_elsewhere":
            print("why card, not 'not_present_elsewhere':", slug, v["kind"], "lost if removed:", v["lost_if_removed"][:1], "...", v["n_sent"], v["n_in_card"])
        continue
    if v["kind"] == "identical":
        strict.append(slug)
    else:
        other.append(slug)
print("no-why cards: identical (every sentence on the card elsewhere):", len(strict), "| not identical:", len(other), sorted(other))
