import re, html, sys
from pathlib import Path
root = Path(sys.argv[1])
hits = {}
for f in sorted(root.glob("*.html")):
    t = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", f.read_text(encoding="utf-8"))))
    for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", t):
        if re.search(r"(?:-fold|\btimes\b)", s) and re.search(r"\b(?:plasma|serum|CSF|cerebrospinal|brain|blood|exposure|cohort)\b", s, re.I) and re.search(r"\d", s):
            hits.setdefault(f.stem, set()).add(re.sub(r"\d", "#", s)[:230])
print(len(hits), "cards")
for k, v in hits.items():
    for s in sorted(v):
        print(k, "|", s)
