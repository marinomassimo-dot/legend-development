#!/usr/bin/env python3
"""ADV-603: cross-check the ADV-599 A2 rule against ADV-602's drug_counts.

Rule text (ADV-599 README section 1, axis A): "A2 human WWOX case/cohort listing the drug, or a
WWOX-tissue datum on the drug's target with direction".
Reads (read only): ADV-599 scorecard.tsv and ADV-602 drug_counts.tsv. Unit: case rows (published), not persons.
Usage: python3 -I a2_rule_crosscheck.py <scorecard.tsv> <drug_counts.tsv>
"""
import csv
import re
import sys

csv.field_size_limit(10 ** 7)
score = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
counts = list(csv.DictReader(open(sys.argv[2]), delimiter="\t"))

KEYS = {
    "levetiracetam": "levetir", "vigabatrin": "vigabatr", "phenobarbital": "phenobarb",
    "valproate": "valpro", "topiramate": "topiram", "clobazam": "clobaz",
    "cannabidiol": "cannabid", "clonazepam": "clonazep", "lamotrigine": "lamotrig",
    "carbamazepine": "carbamaz", "phenytoin": "phenyto", "zonisamide": "zonisam",
    "lacosamide": "lacosam", "midazolam": "midazol", "oxcarbazepine": "oxcarbaz",
    "perampanel": "perampan", "rufinamide": "rufinam", "pyridoxine": "pyridox",
    "diazepam": "diazep", "ethosuximide": "ethosux", "nitrazepam": "nitrazep",
    "brivaracetam": "brivarac", "fenfluramine": "fenflur",
}
print("drug\tcase_rows\tpublications\tscorecard_compound\tA_tier\tmeets_A2_by_listing\tcurrent_tier_below_A2")
for d in counts:
    k = KEYS.get(d["drug"])
    if not k:
        continue
    hits = [(r["compound"], r["A_tier"]) for r in score if re.search(k, r["compound"], re.I)]
    if not hits:
        print(f'{d["drug"]}\t{d["case_rows"]}\t{d["publications"]}\t(no scorecard row)\t-\tyes\t-')
        continue
    for name, tier in hits:
        below = tier in ("A0", "A1", "A1m", "A0n")
        print(f'{d["drug"]}\t{d["case_rows"]}\t{d["publications"]}\t{name}\t{tier}\tyes\t{"YES" if below else "no"}')
