"""ADV-574: the same scan over the source files of the page and the report PDFs, split by whether the matched passage is
published. usage: source_rows.py <package pages dir, without atlante> <source dir> [...]   Prints TSV: file, hits, published."""
import sys
from pathlib import Path

import variant_scan as v

published = " ".join(v.normalise(raw, f.suffix) for f, _ in v.files_of([sys.argv[1]], set()) if (raw := v.read(f)) is not None)
print("source_file\thits\tpassage_published")
total = shown = 0
for root in sys.argv[2:]:
    for f, rel in v.files_of([root], set()):
        raw = v.read(f)
        if raw is None or f.suffix in (".py", ".pdf"):
            continue
        text = v.normalise(raw, f.suffix)
        hits = v.scan(text)
        if hits:
            n = sum(text[max(0, s - 30): e + 15] in published for s, e, _ in hits)
            total, shown = total + len(hits), shown + n
            print(f"{Path(root).name}/{rel}\t{len(hits)}\t{n}")
print(f"TOTAL\t{total}\t{shown}")
