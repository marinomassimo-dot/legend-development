import re
import sys

SRC = "/home/desktop/legend-development/files/coordination/adv-codex-loop/mdt_20261129/"
OUT = "/home/desktop/.claude/jobs/b2f62ba4/tmp/adv349/"
pat = re.compile(
    r"(\d\s*(mg|mcg|µg|ug|g)\s*/\s*(kg|day|d|dose)\b)|(\b\d+(\.\d+)?\s*(mg|mcg|µg|ug|IU|mL|ml)\b)|(\b\d+(\.\d+)?\s*(nM|µM|μM|uM|ng/mL|µg/mL|ng/ml|mM)\b)|(\b(twice|once|three times)\s+(daily|a day)\b)|(\b(BID|TID|QID|q\d+h|per day|/day)\b)|(\bmg\b)",
    re.I,
)
for name in sys.argv[1:]:
    lines = open(SRC + name, encoding="utf-8").read().split("\n")
    kept, dropped = [], 0
    for i, l in enumerate(lines, 1):
        if pat.search(l):
            dropped += 1
            kept.append("%d: [LINE WITHHELD: dose, regimen or concentration pattern]" % i)
        else:
            kept.append("%d: %s" % (i, l))
    open(OUT + name.replace(".md", "_filtered.txt"), "w", encoding="utf-8").write("\n".join(kept))
    print(name, "lines", len(lines), "withheld", dropped)
