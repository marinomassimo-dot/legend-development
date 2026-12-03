# ADV-400 own check of the numbers added in section 15 of the brief. stdlib only; run: python3 -I check_section15.py BRIEF.md ADV376_insert_primers.txt COL4A5_inserts.tsv
import re, sys
brief = open(sys.argv[1]).read()
sec15 = brief[brief.index("## 15. Readings"):]
ok = True
def chk(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and cond
# 1. primer rows of 15.4 equal the ADV-376 receipt and the COL4A5 table
rows = [l.split("\t") for l in open(sys.argv[2]).read().splitlines()[1:7]]
for c, _n, p, gs, _l, _tm, full in rows:
    chk(f"{c} {p} full primer in 15.4", full in sec15 and gs in sec15)
for l in open(sys.argv[3]).read().splitlines()[1:]:
    f = l.split("\t")
    chk(f"{f[0]} {f[10]} full primer in 15.4", f[13] in sec15 and f[11] in sec15)
    chk(f"{f[0]} insert coordinates and length in 15.4", f[3].replace("-", "-") != "" and f"{int(f[3].split('-')[0]):,}-{int(f[3].split('-')[1]):,}" in sec15 and f[4] in sec15)
# 2. sizes
V1, V2 = 222, 109
chk("exon 34 sizes", (V2 + 99, V1 + 99) == (208, 321))
chk("exon 35 sizes", (V2 + 90, V1 + 90) == (199, 312))
chk("insert lengths", (250 + 99 + 250, 250 + 90 + 250) == (599, 590))
chk("exon coordinates 34", 108624334 - 108624236 + 1 == 99 and 108624584 - 108623986 + 1 == 599)
chk("exon coordinates 35", 108625794 - 108625705 + 1 == 90 and 108626044 - 108625455 + 1 == 590)
chk("M2' normal V2 484 / skipped 377 / 2-nt 482", (V2 + 179 + 107 + 89, V2 + 179 + 89, V2 + 179 + 105 + 89) == (484, 377, 482))
chk("M1 216 / 214", (V2 + 107, V2 + 105) == (216, 214))
chk("ex 8 control 374", V2 + 265 == 374)
# 3. plate counts of 15.2
core = 2 + 5 + 2 + 4
chk("13 core constructs", core == 13)
chk("78 preparations, 26 clones", (core * 3 * 2, core * 2) == (78, 26))
chk("160 capillary samples (78+78+4)", 78 + 78 + 4 == 160)
chk("series 72 and curves 45 injections", (2 * 4 * 3 * 3, 3 * 5 * 3) == (72, 45))
chk("optional 24 preparations", 4 * 3 * 2 == 24)
# 4. rule example of 15.1 item 1 (Decimal)
from decimal import Decimal as D
wt = [D("0.02"), D("0.04"), D("0.04")]
mean = sum(wt) / 3
chk("example delta 0.0467 below 0.05", abs((D("0.08") - mean) - D("0.04667")) < D("0.0001") and (D("0.08") - mean) < D("0.05"))
print("ALL PASS" if ok else "SOME FAIL")
