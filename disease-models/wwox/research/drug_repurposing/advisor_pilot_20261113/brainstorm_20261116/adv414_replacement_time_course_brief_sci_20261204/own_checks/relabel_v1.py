#!/usr/bin/env python3
"""ADV-414: relabel pass on the brief before the cold read (statements S1-S6 -> Q1-Q6, explanations, sham arm).
Run with: python3 -I relabel_v1.py <brief path>   (rewrites in place; prints the counts of each replacement)."""
import re
import sys

path = sys.argv[1]
t = open(path, encoding="utf-8").read()
counts = {}


def rep(old, new, count=None):
    global t
    n = t.count(old)
    if count is not None and n != count:
        print(f"WARNING: expected {count} of {old!r}, found {n}")
    counts[old] = n
    t = t.replace(old, new)


# 1. statements S1..S6 -> Q1..Q6 only inside sections 6 to 11 (before '## 12.')
i6 = t.index("## 6. ")
i12 = t.index("## 12. ")
mid = t[i6:i12]
mid = mid.replace("[P:S2, S5]", "[P:@@A@@]")
mid = re.sub(r"\bS([1-6])\b", r"Q\1", mid)
mid = mid.replace("[P:@@A@@]", "[P:S2, S5]")
t = t[:i6] + mid + t[i12:]
# 2. section 6 title
rep("## 6. The two explanations about class L and H, as decision statements (the statements are fixed here, before data)",
    "## 6. Decision statements and validity conditions (fixed here, before data)", 1)
# 3. cross references
rep("(Section 9, condition V2)", "(Section 6, condition V2)", 1)
rep("validity condition V2, Section 9", "validity condition V2, Section 6", 1)
# 4. explanation labels in section 3
rep("| **S, share (cell-level distribution)**", "| **SH, share (cell-level distribution)**", 1)
rep("| **V, per-cell level**", "| **LV, per-cell level**", 1)
rep("| **C-share, cerebellar reach is a share limit**", "| **CS, cerebellar reach is a share limit**", 1)
rep("| **C-level, cerebellar reach is a per-cell property**", "| **CL, cerebellar reach is a per-cell property**", 1)
rep("| **C-early, early cerebellar peak**", "| **CE, early cerebellar peak**", 1)
rep("Protein level by region and age separates K from S and V (S and V predict a constant L / H ratio). Share and per-cell level separate S from V and C-share from C-level.",
    "Protein level by region and age separates K from SH and LV (SH and LV predict a constant L / H ratio). Share and per-cell level separate SH from LV and CS from CL.", 1)
rep("| Favours | Would show |", "| Favours | Would show |")
# 5. outcome table favours labels (inside section 9)
rep("| C-level: cerebellar reach is a per-cell level property [N] |", "| CL: cerebellar reach is a per-cell level property [N] |", 1)
rep("| C-share [P:S2, S5] |", "| CS [P:S2, S5] |", 1)
rep("| C-early [N] |", "| CE [N] |", 1)
rep("| S or V [N] |", "| SH or LV [N] |", 1)
rep("| K [N] |", "| K [N] |")
# 6. sham arm
rep("**S** (optional: wild type injected with vehicle, the procedure control)", "**Sham** (optional: wild type injected with vehicle, the procedure control)", 1)
rep("| (optional) S | wild type, vehicle injected as T |", "| (optional) Sham | wild type, vehicle injected as T |", 1)
rep("(70 with S)", "(70 with Sham)", 1)
rep("plus 6 if the optional arm S is run", "plus 6 if the optional arm Sham is run", 1)
rep("whether to run arm S and the P20 null cell", "whether to run arm Sham and the P20 null cell", 1)
rep("**Arms**: T-L and T-H", "**Arms**: T-L and T-H", None)
open(path, "w", encoding="utf-8").write(t)
for k, v in counts.items():
    print(v, repr(k)[:70])
