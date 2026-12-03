"""Count the classes in CLASSIFICATION.tsv (stdlib; run: python3 -I count_classes.py CLASSIFICATION.tsv)."""
import collections
import csv
import sys

rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
by_class = collections.Counter((r["brief"], r["class"]) for r in rows)
total = collections.Counter(r["brief"] for r in rows)
lists = collections.Counter((r["brief"], r["list"]) for r in rows)
for b in sorted(total):
    d = {k: by_class[(b, k)] for k in ["TEXT_REPAIR", "DESIGN_GAP", "LAB_ONLY", "NOT_DEFECT"]}
    print("brief", b, "items", total[b], d, "text-repair share %.0f%%" % (100 * d["TEXT_REPAIR"] / total[b]))
    print("  per list", {k[1]: v for k, v in lists.items() if k[0] == b})
    gaps = sorted({r["link"] for r in rows if r["brief"] == b and r["class"] == "DESIGN_GAP"})
    reps = sorted({r["link"] for r in rows if r["brief"] == b and r["class"] == "TEXT_REPAIR"})
    print("  design gaps", gaps, "| repair ids", reps)
