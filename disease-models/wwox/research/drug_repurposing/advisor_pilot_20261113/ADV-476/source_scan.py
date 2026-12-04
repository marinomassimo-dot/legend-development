#!/usr/bin/env python3
"""ADV-476 source scan (read only). Usage: source_scan.py <dr_dir> <subpath> [<subpath> ...]
Counts, per file, the STRICT dosing kinds of dose_scan (amount given per body weight / per day or dose / amount
with an administration verb / 'dose of' + amount). The broad 'amount_any' kind is counted apart because it also
catches molar masses, tissue levels and concentrations. Digits are masked in every printed context."""
import sys, re, importlib.util
from pathlib import Path
from collections import Counter

here = Path(__file__).parent
spec = importlib.util.spec_from_file_location("ds", here / "dose_scan.py"); ds = importlib.util.module_from_spec(spec); spec.loader.exec_module(ds)
STRICT = {"per_body_weight", "per_day_or_dose", "amount_given", "dose_of_amount", "schedule"}
dr = Path(sys.argv[1])
tot = Counter(); files = {}
for sub in sys.argv[2:]:
    base = dr / sub
    for p in sorted([base] if base.is_file() else base.rglob("*")):
        if not p.is_file() or p.suffix not in (".md", ".tsv", ".json", ".jsonl", ".py"):
            continue
        t = re.sub(r"\s+", " ", p.read_text(encoding="utf-8", errors="replace"))
        hits = ds.find_hits(t)
        c = Counter(k for _, _, k, _ in hits)
        strict = sum(v for k, v in c.items() if k in STRICT)
        tot["files"] += 1; tot["strict"] += strict; tot["amount_any"] += c.get("amount_any", 0)
        if strict:
            files[str(p.relative_to(dr))] = [(k, ctx) for _, _, k, ctx in hits if k in STRICT]
print("files scanned:", tot["files"], "| strict dosing hits:", tot["strict"], "| broad amount_any hits (not dosing-specific):", tot["amount_any"])
print("files with a strict hit:", len(files))
for f, hs in files.items():
    print(f"- {f}: {len(hs)}")
    for k, ctx in hs[:3]:
        print(f"    {k}: ...{ctx[40:200]}...")
