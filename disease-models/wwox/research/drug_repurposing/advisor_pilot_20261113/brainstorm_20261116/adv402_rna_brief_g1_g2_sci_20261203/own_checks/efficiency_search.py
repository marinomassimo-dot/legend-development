#!/usr/bin/env python3
"""ADV-402 C15 check: search the fetched full-text XML of the G2 rows for transfection-efficiency phrases.
Usage: python3 -I efficiency_search.py <xml_dir> <out.txt>   (local files only)"""
import os, re, sys

xdir, out = sys.argv[1], sys.argv[2]
rows = [("F1", "PMC8685500"), ("F2", "PMC9595628"), ("F3", "PMC7317903"), ("F4", "PMC12810641"), ("F5", "PMC5339911"),
        ("F6", "PMC3796306"), ("F7", "PMC9772828"), ("F8", "PMC5846454"), ("F9", "PMC3464207"), ("F10", "PMC6326789"),
        ("F11", "PMC6030917"), ("F12", "PMC3805565")]
pat = re.compile(r"transfection efficienc|efficiency of transfection|transfection rate|GFP.positive|transfected cells were|proportion of (the )?cells", re.I)
lines = ["# phrases searched: transfection efficienc*, efficiency of transfection, transfection rate, GFP-positive, 'transfected cells were', proportion of cells; all 12 full-text rows; 2026-12-03"]
for key, pmc in rows:
    fn = os.path.join(xdir, pmc + ".xml")
    x = open(fn, encoding="utf-8", errors="replace").read()
    x = re.sub(r"<xref[^>]*>.*?</xref>", "", x, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", x)
    t = re.sub(r"\s+", " ", t)
    hits = [s[:300] for s in re.split(r"(?<=[.;!?])\s+(?=[A-Z(])", t) if pat.search(s)]
    lines.append(f"== {key} {pmc}: {len(hits)} sentence(s)")
    lines += ["   " + h for h in hits]
open(out, "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
