#!/usr/bin/env python3
"""ADV-450: print sentences of one PMC open-access full text that match a regular expression.

Usage: python3 -I grep_pmc.py PMCID MAXHITS WIDTH REGEX [REGEX ...]
Each REGEX is searched separately (case-sensitive unless it starts with (?i)); up to MAXHITS
sentences per regex are printed, cut to WIDTH characters. Only the PMC id is sent to NCBI.
"""
import os
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, *([".."] * 8), "framework", "scripts")))
import eutils  # noqa: E402

pmcid, maxhits, width, regexes = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&retmode=xml&id=" + urllib.parse.quote(pmcid.replace("PMC", ""))
code, body = eutils.fetch(url)
if code != 200 or not body:
    print(pmcid, "fetch failed", code)
    sys.exit(0)
root = ET.fromstring(body)
b = root.find(".//body")
if b is None:
    print(pmcid, "no body text")
    sys.exit(0)
title = "".join(root.find(".//article-title").itertext()) if root.find(".//article-title") is not None else ""
text = re.sub(r"\s+", " ", " ".join("".join(p.itertext()) for p in b.iter("p")))
sents = re.split(r"(?<=[.;])\s+(?=[A-Z(])", text)
print("#####", pmcid, title[:120])
for rx in regexes:
    pat = re.compile(rx)
    hits = [s for s in sents if pat.search(s)]
    print("--- /%s/ : %d hits" % (rx, len(hits)))
    for s in hits[:maxhits]:
        print("   *", s[:width])
