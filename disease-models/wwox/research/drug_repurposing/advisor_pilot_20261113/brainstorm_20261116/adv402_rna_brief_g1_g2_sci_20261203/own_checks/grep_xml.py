#!/usr/bin/env python3
"""ADV-402: print sentences of one downloaded Europe PMC full-text XML that match a regex.
Usage: python3 -I grep_xml.py <file.xml> <regex> [max_chars]"""
import re, sys

fn, rx = sys.argv[1], sys.argv[2]
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 700
x = open(fn, encoding="utf-8", errors="replace").read()
x = re.sub(r"<xref[^>]*>.*?</xref>", "", x, flags=re.S)
t = re.sub(r"<[^>]+>", " ", x)
t = re.sub(r"\s+", " ", t)
pat = re.compile(rx, re.I)
n = 0
for s in re.split(r"(?<=[.;!?])\s+(?=[A-Z(])", t):
    if pat.search(s):
        n += 1
        print(f"[{n}] {s[:mx]}\n")
print("matches:", n)
