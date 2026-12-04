#!/usr/bin/env python3
"""ADV-450: print the PubMed abstract (efetch, text) of the given PMIDs, cut to WIDTH characters each.

Usage: python3 -I abstracts.py WIDTH PMID [PMID ...]
Only PMIDs are sent to NCBI.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, *([".."] * 8), "framework", "scripts")))
import eutils  # noqa: E402

width = int(sys.argv[1])
for pmid in sys.argv[2:]:
    code, body = eutils.fetch("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=" + pmid)
    txt = body.decode("utf-8", "replace") if isinstance(body, bytes) else body
    print("=== PMID", pmid, "http", code)
    print(" ".join(txt.split())[:width])
