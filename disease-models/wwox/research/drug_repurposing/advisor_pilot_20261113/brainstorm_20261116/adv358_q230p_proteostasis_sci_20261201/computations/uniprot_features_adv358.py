#!/usr/bin/env python3
"""Read the UniProt Q9NZC7 JSON (downloaded 2026-12-01, plain request, generic client name) and print the
features and comments ADV-358 needs, with evidence codes. Usage: python3 -I uniprot_features_adv358.py <json>
"""
import json
import sys

d = json.load(open(sys.argv[1]))
print("accession", d["primaryAccession"], "| entry version", d["entryAudit"]["entryVersion"], "| last modified", d["entryAudit"]["lastAnnotationUpdateDate"], "| length", d["sequence"]["length"])
print("-- feature type counts")
from collections import Counter
print(Counter(f["type"] for f in d["features"]))
print("-- selected features")
for f in d["features"]:
    if f["type"] in ("Region", "Signal", "Transmembrane", "Transit peptide", "Modified residue", "Domain", "Mutagenesis", "Natural variant", "Site", "Active site", "Binding site", "Motif"):
        loc = f["location"]
        s, e = loc["start"]["value"], loc["end"]["value"]
        ev = [(x.get("evidenceCode"), x.get("source"), x.get("id")) for x in f.get("evidences", [])]
        keep = f["type"] in ("Region", "Signal", "Transmembrane", "Transit peptide", "Domain", "Motif") or (f["type"] in ("Modified residue", "Mutagenesis", "Natural variant", "Active site", "Site", "Binding site") and (s in (33, 34, 61, 137, 230, 252, 282, 287, 293) or e in (33, 34, 61, 137, 230, 252, 282, 287, 293)))
        if keep:
            print(f["type"], s, e, f.get("description", "")[:240], ev)
print("-- comments of interest")
for c in d.get("comments", []):
    if c["commentType"] in ("SUBCELLULAR LOCATION", "PTM", "FUNCTION", "SUBUNIT", "DOMAIN"):
        if c["commentType"] == "SUBCELLULAR LOCATION":
            for sl in c.get("subcellularLocations", []):
                print("SUBCELLULAR", sl["location"]["value"], [(x.get("evidenceCode"), x.get("source"), x.get("id")) for x in sl["location"].get("evidences", [])])
        else:
            for t in c.get("texts", []):
                print(c["commentType"], "|", t["value"][:700], [(x.get("evidenceCode"), x.get("source"), x.get("id")) for x in t.get("evidences", [])])
print("-- sequence PPxY (PP.Y) matches in Q9NZC7 itself:")
import re
seq = d["sequence"]["value"]
print([m.start() + 1 for m in re.finditer(r"(?=PP.Y)", seq)])
