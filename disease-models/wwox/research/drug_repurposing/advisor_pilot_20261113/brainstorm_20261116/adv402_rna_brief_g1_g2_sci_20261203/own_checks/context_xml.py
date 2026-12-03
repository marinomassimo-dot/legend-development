#!/usr/bin/env python3
"""ADV-402: print the sentences around each match of a regex in a downloaded Europe PMC full-text XML.
Usage: python3 -I context_xml.py <file.xml> <regex> [before] [after] [max_matches]"""
import re, sys

fn, rx = sys.argv[1], sys.argv[2]
b = int(sys.argv[3]) if len(sys.argv) > 3 else 2
a = int(sys.argv[4]) if len(sys.argv) > 4 else 3
mm = int(sys.argv[5]) if len(sys.argv) > 5 else 3
x = open(fn, encoding="utf-8", errors="replace").read()
x = re.sub(r"<xref[^>]*>.*?</xref>", "", x, flags=re.S)
t = re.sub(r"<[^>]+>", " ", x)
t = re.sub(r"\s+", " ", t)
t = t.replace("&gt;", ">").replace("&lt;", "<")
S = re.split(r"(?<=[.;!?])\s+(?=[A-Z(])", t)
pat = re.compile(rx, re.I)
n = 0
for i, s in enumerate(S):
    if pat.search(s):
        n += 1
        if n > mm:
            break
        print(f"--- match {n} (sentence {i}) ---")
        for j in range(max(0, i - b), min(len(S), i + a + 1)):
            print(("> " if j == i else "  ") + S[j][:500])
        print()
