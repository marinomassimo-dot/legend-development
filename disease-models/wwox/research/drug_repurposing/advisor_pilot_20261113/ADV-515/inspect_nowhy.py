"""ADV-515: print the no-'Why it matters' cards whose collapsed paragraph is not fully identical, plus shape counts."""
import collections
import json
import sys

r = json.load(open(sys.argv[1]))
nw = {k: v for k, v in r.items() if not v["has_why_box"]}
for k, v in nw.items():
    if v["kind"] != "identical":
        print(k, "sentences", v["n_sent"], "in card", v["n_in_card"], "| LOST:", v["lost_if_removed"])
print("sentence counts", collections.Counter(v["n_sent"] for v in nw.values()))
print("headings", collections.Counter(tuple(v["headings"]) for v in nw.values()))
print("sentences in visible boxes vs in card", collections.Counter((v["n_in_visible_boxes"] == v["n_sent"], v["n_in_card"] == v["n_sent"]) for v in nw.values()))
