#!/usr/bin/env python3
"""Compare the delegate D1 first-60 PP.Y positives with the partners the external report names (names only, no numbers).
Usage: python3 -I compare_d1_to_report_adv358.py <TABLE_D1 file>
"""
import sys

rows = [l.split("|") for l in open(sys.argv[1], encoding="utf-8") if l.startswith("| ") and l.split("|")[1].strip().isdigit()]
top = [r for r in rows if int(r[1]) <= 60]
pos = [r[2].strip() for r in top if r[-3].strip() not in ("-", "")]
print("rows", len(rows), "top60", len(top), "top60 PP.Y positives", len(pos))
print(pos)
named = ["ERBB4", "TP73", "DVL1", "DVL2", "AMOT", "WBP1", "WBP2", "VOPP1", "TFAP2C", "SMAD3", "SMARCC1", "RAPGEF2", "SPART", "TNK2"]
print("report-named positives NOT positive in top60 here:", [g for g in named if g not in pos])
neg = ["TP53", "SMAD4", "TARDBP", "ITCH", "MDM2", "PRKN", "ATM", "BRCA1", "HSPA8", "HSPA1B"]
allpos = {r[2].strip() for r in rows if r[-3].strip() not in ("-", "")}
print("report-named negatives that carry PP.Y here (any rank):", [g for g in neg if g in allpos])
print("report-named negatives, rank in the list:", {r[2].strip(): int(r[1]) for r in rows if r[2].strip() in neg})
print("top60 gene list not positives:", [r[2].strip() for r in top if r[2].strip() not in pos])
