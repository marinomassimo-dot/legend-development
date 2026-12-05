"""ADV-544: print the context (one line, trimmed) of each hit of a slug/term in the ADV-4xx/5xx result files and non-LOG, non-script files of their folders.
usage: kwic.py <advisor_pilot dir> term [term ...]   (term matched case-insensitively; slug underscores also tried as space and hyphen)"""
import re, sys
from pathlib import Path
base = Path(sys.argv[1])
EXT = (".md", ".txt", ".tsv", ".json", ".html")
files = [p for p in base.glob("ADV-[45][0-9][0-9]*") if p.is_file() and p.suffix in EXT]
files += [p for d in base.glob("ADV-[45][0-9][0-9]") if d.is_dir() and d.name != "ADV-544" for p in d.rglob("*") if p.is_file() and p.suffix in EXT]
files = [p for p in files if not p.name.startswith(("LOG_", "ADV-544")) and p.name != "changes.tsv"]
for t in sys.argv[2:]:
    forms = {t.lower(), t.lower().replace("_", " "), t.lower().replace("_", "-")}
    print("=====", t)
    n = 0
    for p in sorted(files):
        for i, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            low = line.lower()
            if any(f in low for f in forms):
                j = min(low.find(f) for f in forms if f in low)
                n += 1
                if n <= 6:
                    print(f"{p.relative_to(base)}:{i}: ...{line[max(0, j-90):j+140]}...")
    print("hits:", n)
