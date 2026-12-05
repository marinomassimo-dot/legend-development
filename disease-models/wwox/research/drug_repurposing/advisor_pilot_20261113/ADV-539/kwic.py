import re, sys
from pathlib import Path
# usage: kwic.py file width pattern [pattern...]  -> prints keyword-in-context hits from tag-stripped text
path, width = sys.argv[1], int(sys.argv[2])
raw = Path(path).read_text(encoding="utf-8", errors="replace")
text = " ".join(re.sub(r"<[^>]+>", " ", raw).split())
for pat in sys.argv[3:]:
    hits = list(re.finditer(pat, text, re.I))
    print(f"## {pat}: {len(hits)} hits")
    for m in hits[:6]:
        print("  ...", text[max(0, m.start() - width): m.end() + width], "...")
