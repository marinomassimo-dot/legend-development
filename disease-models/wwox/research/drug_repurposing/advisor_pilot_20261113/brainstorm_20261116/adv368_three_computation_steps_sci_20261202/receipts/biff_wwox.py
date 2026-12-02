import re, sys, os
os.chdir("/home/desktop/.claude/jobs/e79ea6a5/tmp")
sys.argv = [sys.argv[0], "data/mito/mitocarta3.xls"]
src = open("biff_read.py").read().split("want = sys.argv[2:]")[0]
exec(src)
nmB, posB = [s for s in sheets if s[0].startswith("B ")][0]
cc = cells(posB)
ncol = max(k[1] for k in cc) + 1
rowW = [r for (r, c), v in cc.items() if c == 2 and v == "WWOX"][0]
rows_n = max(r for r, c in cc) + 1
print("sheet B data rows:", rows_n - 1)
for c in list(range(5, 14)) + list(range(17, 24)) + list(range(27, 33)) + [47]:
    print(c, cc.get((0, c)), "=>", repr(cc.get((rowW, c))))
# how many genes in B have MS/MS peptides and how many carry list flag
lst = sum(1 for (r, c), v in cc.items() if c == 5 and v == "MitoCarta3.0")
ms = sum(1 for (r, c), v in cc.items() if c == 28 and isinstance(v, (int, float)) and v > 0)
print("MitoCarta3.0 list members in B:", lst, "| genes with MS/MS unique-peptide count >0:", ms)
