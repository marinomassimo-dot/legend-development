"""ADV-541: strip tags from a held full-text file (xml/html) and print keyword-in-context windows. Read-only.
usage: kwic.py <file> <width> <regex> [<regex> ...]"""
import re, sys, html
from pathlib import Path
raw = Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace")
raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S)
txt = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)))
w = int(sys.argv[2])
print("chars", len(txt))
for pat in sys.argv[3:]:
    ms = list(re.finditer(pat, txt, re.I))
    print("\n#### /%s/ hits %d" % (pat, len(ms)))
    last = -10**9
    for m in ms[:12]:
        if m.start() - last < w: continue
        last = m.start()
        print("...", txt[max(0, m.start() - w): m.end() + w], "...\n")
