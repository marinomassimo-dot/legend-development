#!/usr/bin/env python3
"""ADV-603: list, from the held JATS XML of PMID 36779245 (Oliver 2023, Epilepsia), Table 2 row
"ASMs trialed (current)", which patient columns name each antiseizure drug. Underlined = current (as printed).
Unit: published patient column (13 individuals, the paper's own numbering). No outcome is attached to any drug in this table.
Usage: python3 -I oliver2023_table2_drug_listing.py <PMC xml path>
"""
import html
import re
import sys

xml = open(sys.argv[1], encoding="utf8").read()
tab = re.findall(r"<table-wrap.*?</table-wrap>", xml, flags=re.S)[1]
row = [r for r in re.findall(r"<tr.*?</tr>", tab, flags=re.S) if "ASMs trialed" in r][0]
cells = re.findall(r"<td.*?</td>", row, flags=re.S)
assert len(cells) == 14, len(cells)  # label + 13 patients
by_drug = {}
for pid, c in enumerate(cells[1:], 1):
    marked = re.sub(r"<underline[^>]*>(.*?)</underline>", r"_\1_", c, flags=re.S)
    text = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", marked)))
    for d in re.split(r"[ ,]+", text):
        d = d.strip()
        if d and d != "_":
            by_drug.setdefault(d.strip("_"), []).append((pid, d.startswith("_")))
print("drug\tpatients_listing\tpatients_marked_current")
for d in sorted(by_drug):
    ps = by_drug[d]
    print(f"{d}\t{','.join(str(p) for p, _ in ps)}\t{','.join(str(p) for p, cur in ps if cur) or '-'}")
