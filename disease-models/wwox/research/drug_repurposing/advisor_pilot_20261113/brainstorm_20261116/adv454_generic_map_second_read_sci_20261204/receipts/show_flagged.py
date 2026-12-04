#!/usr/bin/env python3
"""ADV-454: summarise a body-screen TSV: status counts and flagged papers (a drug+route+age sentence AND >=3 OL words)."""
import csv, sys
rows = list(csv.reader(open(sys.argv[1]), delimiter="\t"))[1:]
st = {}
for r in rows:
    st[r[4]] = st.get(r[4], 0) + 1
print("rows", len(rows), "status", st)
fl = [r for r in rows if r[4] == "OK" and r[5] and int(r[7] or 0) >= 3]
print("flagged (sentence + >=3 OL words):", len(fl))
for r in fl:
    print("-", r[0], r[1], r[2], r[3][:90], "| nsent", r[6], "| OL", r[7])
    print("    ", r[5][:320])
