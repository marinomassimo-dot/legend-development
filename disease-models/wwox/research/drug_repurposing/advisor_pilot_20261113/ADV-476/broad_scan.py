#!/usr/bin/env python3
"""ADV-476 broad pass: list every context holding a mass/volume unit, a dose word or a schedule word,
so the strict dose_scan patterns can be checked for misses. Digits are masked as '#'.
Usage: broad_scan.py <file_or_dir> [more ...]"""
import sys, re, html
from pathlib import Path

RX = re.compile(r"\b(?:mg|µg|μg|mcg|ug|milligrams?|micrograms?|kg|mL|ml|IU)\b|\bdos(?:e|es|ed|ing|age)\b|\bregimen\b|\bBID\b|\bq\.?d\.?\b|\b(?:twice|once) (?:daily|a day)\b|\bper day\b|\bdaily\b|\bi\.p\.|\bintraperitoneal|\bgavage\b", re.I)
seen = set()
for arg in sys.argv[1:]:
    p = Path(arg)
    files = [p] if p.is_file() else sorted(q for q in p.rglob("*") if q.is_file() and q.suffix in (".html", ".json", ".md", ".tsv", ".js", ".txt", ".jsonl"))
    for f in files:
        raw = html.unescape(re.sub(r"<[^>]+>", " ", f.read_text(encoding="utf-8", errors="replace"))) if f.suffix == ".html" else f.read_text(encoding="utf-8", errors="replace")
        for m in RX.finditer(raw):
            a, b = max(0, m.start() - 70), min(len(raw), m.end() + 50)
            ctx = re.sub(r"\s+", " ", re.sub(r"\d", "#", raw[a:b]))
            key = (f.name, ctx[:60])
            if key in seen:
                continue
            seen.add(key)
            print(f"{f.name}:{raw.count(chr(10), 0, m.start()) + 1}: {m.group(0)} | ...{ctx}...")
