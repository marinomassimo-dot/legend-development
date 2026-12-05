"""ADV-492: which numbers left the perampanel card, and is each held in the delta or the kainate README?
usage: python3 -I numbers_audit.py OLD_CARD_TXT NEW_CARD_TXT DELTA_MD KAINATE_README_MD   (card text from card_text.py)"""
import re
import sys
from collections import Counter

old, new, delta, kai = (open(p, encoding="utf-8").read() for p in sys.argv[1:5])
tok = lambda t: [m.group(0) for m in re.finditer(r'(?<![A-Za-z0-9])[−+-]?\d+(?:\.\d+)?(?:\s*(?:mV|%|log2|-fold))?', t)]
co, cn = Counter(tok(old)), Counter(tok(new))
norm = lambda t: t.replace("−", "-").replace("+", "")
held = norm(delta + kai)
gone = [t for t in co if t not in cn]
missing = []
for t in gone:
    core = re.match(r'[−+-]?\d+(?:\.\d+)?', t).group(0)
    c = norm(core).lstrip("-") if len(core) > 2 else norm(core)
    if c not in held:
        missing.append(t)
print("numbers on the old card but not on the new:", len(gone))
print("of those, not found as a string in the delta or the kainate README:", missing)
print("numbers on the new card that were not on the old:", [t for t in cn if t not in co])
