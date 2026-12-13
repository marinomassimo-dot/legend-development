#!/usr/bin/env python3
"""ADV-620: survivor flag by genotype class, per family. Reads ADV-620_families_survivor.tsv only.
Rerun: python3 -I ADV-620_compute.py
Rule fixed in ADV-620_result.md section 0 before any age value was read."""
import csv, math, os, sys
from math import comb
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, "ADV-620_families_survivor.tsv")), delimiter="\t"))

def wilson(k, n, z=1.96):
    if n == 0: return (float("nan"),) * 2
    p = k / n; d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d
    h = z * math.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return c - h, c + h

def fisher2(a, b, c, d):  # two-sided, sum of probs <= observed
    n1, n2, k = a+b, c+d, a+c
    N = n1+n2
    def pr(x): return comb(n1, x)*comb(n2, k-x)/comb(N, k)
    po = pr(a)
    return min(1.0, sum(pr(x) for x in range(max(0, k-n2), min(k, n1)+1) if pr(x) <= po*(1+1e-9)))

def table(rs, flagcol="flag", clsmap=None, label=""):
    clsmap = clsmap or (lambda r: r["cls"])
    out = {}
    for c in "ABC":
        sub = [r for r in rs if clsmap(r) == c]
        y = sum(r[flagcol] == "Y" for r in sub); n = sum(r[flagcol] == "N" for r in sub)
        u = sum(r[flagcol] == "U" for r in sub)
        out[c] = (len(sub), y, n, u)
    a = out["A"]; ky_a, kn_a = a[1], a[1]+a[2]
    ny = out["B"][1]+out["C"][1]; nk = out["B"][1]+out["B"][2]+out["C"][1]+out["C"][2]
    sa = ky_a/kn_a if kn_a else float("nan"); sn = ny/nk if nk else float("nan")
    tot_known = kn_a + nk
    print(f"--- {label}  (families {len(rs)}; known flag {tot_known}; U {len(rs)-tot_known} = {100*(len(rs)-tot_known)/len(rs):.1f}%)")
    print("class\tfamilies\tY\tN\tU\tknown\tY/known\tWilson95")
    names = {"A": "A null/null", "B": "B splice or last-exon stop", "C": "C missense or in-frame"}
    for c in "ABC":
        f, y, n, u = out[c]; kn = y+n
        lo, hi = wilson(y, kn)
        print(f"{names[c]}\t{f}\t{y}\t{n}\t{u}\t{kn}\t{(100*y/kn if kn else float('nan')):.1f}%\t{100*lo:.1f}-{100*hi:.1f}")
    lo, hi = wilson(ny, nk)
    print(f"non-null B+C\t{out['B'][0]+out['C'][0]}\t{ny}\t{nk-ny}\t{out['B'][3]+out['C'][3]}\t{nk}\t{(100*sn if nk else float('nan')):.1f}%\t{100*lo:.1f}-{100*hi:.1f}")
    if tot_known < 25:
        verdict = "STOP: fewer than 25 known-flag families"
    else:
        ratio = (sn/sa) if sa > 0 else (float("inf") if sn > 0 else float("nan"))
        if kn_a >= 10 and nk >= 5:
            if sa == 0 and sn > 0 or ratio >= 2: verdict = "SUPPORTED"
            elif ratio < 1.2: verdict = "NOT SUPPORTED"
            else: verdict = "INDETERMINATE (ratio between 1.2 and 2)"
        else:
            verdict = "INDETERMINATE (A known < 10 or non-null known < 5)"
        p = fisher2(ny, nk-ny, ky_a, kn_a-ky_a)
        print(f"ratio non-null/A = {ratio:.2f}; Fisher two-sided p (index only) = {p:.3f}")
    print("VERDICT:", verdict)
    return out, verdict

if __name__ == "__main__":
    main = [r for r in rows if r["count_status"] == "counted"]
    table(main, label="MAIN: fixed rule, all counted families")
    print("--- sensitivities (reported, not substituted)")
    table([r for r in main if r["merge_candidate"] != "yes"], label="(a) drop merge_candidate")
    table([r for r in main if not r["year"] or int(r["year"]) >= 2015], label="(b) drop sources before 2015")
    table(main, clsmap=lambda r: "X" if r["note_class"] == "noncanonical" else r["cls"], label="(c) non-canonical alleles (P03, P04) left out of the classes")
    implied = {"N14", "P02", "P08", "P15"}  # Y rows whose vital status is implied by an age listed at testing/exam, not stated as 'alive'
    table([dict(r, flag=("U" if r["fam_id"] in implied else r["flag"])) for r in main], label="(d) Y only where vital status is stated, not implied (4 Y rows to U)")
    table(main, flagcol="lived5", label="(e) POST-HOC (added after the main table was seen): 'lived to 5 y or more' (alive or dead) instead of alive at report")
    table(main, clsmap=lambda r: "A" if r["note_class"] == "ifdel_to_A" else ("B" if r["note_class"] == "ifdel_to_B" else r["cls"]), label="(f) POST-HOC (added after the main table was seen) in-frame whole-exon deletions/duplications counted null (A, or B if a splice/last-exon stop allele is also present)")
    sub = [r for r in main if r["set"] == "ADV-616 A"]
    table(sub, label="(g) set A only (the 42 LoF/LoF; class C = in-frame allele)")
    print("--- N breakdown among known: deceased vs alive under 5")
    for c in "ABC":
        s = [r for r in main if r["cls"] == c and r["flag"] == "N"]
        print(c, "N deceased", sum(r["basis"] == "deceased" for r in s), "N alive<5", sum(r["basis"] == "alive_lt5" for r in s))
