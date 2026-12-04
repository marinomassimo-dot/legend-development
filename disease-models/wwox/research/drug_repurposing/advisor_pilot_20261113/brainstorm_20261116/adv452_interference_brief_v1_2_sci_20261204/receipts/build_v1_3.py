#!/usr/bin/env python3
"""ADV-452B: build brief v1.3 from the unedited v1.2 by asserted replacements (the C4 ruling).
usage: build_v1_3.py <v1.2 path> <v1.3 output path>"""
import sys

src, dst = sys.argv[1], sys.argv[2]
t = open(src, encoding="utf-8").read()
log = []

def rep(old, new, n=1, tag=""):
    global t
    c = t.count(old)
    assert c == n, f"[{tag}] expected {n}, found {c}: {old[:90]!r}"
    t = t.replace(old, new)
    log.append(tag)

rep("**Version 1.2** (version 1.1 repaired after a second cold read, ADV-449; the changes are in Section 15; version 1.1 is kept unedited beside it).",
    "**Version 1.3** (version 1.2 repaired by one clause on the interference positive control, after a ruling by the programme's coordinator; versions 1.1 and 1.2 are kept unedited beside it; the changes are in Section 15).",
    tag="header")
rep("(iii) V3b passed for that domain;",
    "(iii) V3b passed **on that domain's per-molecule Tier-2 signal** (the quantity Q3 tests; a depressor shown only on Tier 1, the amount, or only on the un-normalised Tier-2 signal, which moves with the amount, shows that the amount can fall, not that engagement per molecule can, so it does not count for a GO);",
    tag="gate iii")
rep("**required for any GO on that domain**. If no candidate does after all have been tried,",
    "**required for any GO on that domain, and for a GO the reading must be the one on that domain's per-molecule Tier-2 signal** (GO gate); a reading on Tier 1 alone is still reported as a Tier-1 finding. If no candidate does after all have been tried,",
    tag="V3b")
rep("V3a or V3b failed → no GO (the GO gate); the allele continues.",
    "V3a failed, or V3b not shown on the domain's per-molecule Tier-2 signal → no GO (the GO gate); the allele continues.", tag="step1")
rep("**not demonstrated** (V3a or V3b),",
    "**not demonstrated** (V3a, or V3b on the domain's per-molecule Tier-2 signal),", tag="O7")
rep("an interference positive control (V3b) passed;",
    "an interference positive control passed on the domain's per-molecule Tier-2 signal (V3b);", tag="sec16")
a = t.index("## 16. Validation rule")
note = ("**15c. Version 1.2 to 1.3** (version 1.2 is unedited). A depressor (V3b) shown only on Tier 1 no longer counts for a GO: the GO gate asks for it on the readout domain's per-molecule Tier-2 signal, because a depressor on Tier 1 (amount) or on the un-normalised signal shows that the amount can fall, not that engagement per molecule can. Changed places: the GO gate (iii), V3b (one clause), Section 9 step 1, the O7 row and the minimum useful result of Section 16. V3b's wording for the Tier-1 reading itself is kept (it is still reported). A second independent read added: V3b must be on the per-molecule signal (the quantity Q3 tests); CR (Section 2) no longer includes Q4 per ratio but is void while any Q4 row is NOT SHOWN or ADVERSE; step 1 separates the tag-swap failure (that allele) from other V1(a) failures (every allele); an O4 or O8 result with no CR is O7 for the decisions; SDR readouts are \"not qualifiable today\" in the gate. No count changes.\n\n")
t = t[:a] + note + t[a:]
log.append("15c")

# ---- second independent read (ADV-452B): wording leaks closed
rep("EQUIVALENT at every ratio for every statement, with V3a and V3b passed", "EQUIVALENT at every ratio for every statement, with V3a and V3b passed on the readout concerned", tag="B V3b in INERT counterexample")
rep("(Q1a, Q1b, Q2, Q3, and Q4 where it was run) is EQUIVALENT at that ratio and at every lower nominal ratio; one ratio per allele and domain.",
    "(Q1a, Q1b, Q2 and Q3) is EQUIVALENT at that ratio and at every lower nominal ratio; one ratio per allele and domain. Q4 is not run at the variant ratios (D1, D2 and U have their own conditions): it is a condition on the whole allele and domain, and a CR is void while any Q4 row is NOT SHOWN or ADVERSE.", tag="B CR and Q4")
rep("V1(a) failed for an allele (its statements are UNRESOLVED) → **O6** for that allele, stop; another allele is not affected.",
    "A V1(a) failure of an allele's own tag swap (its statements are UNRESOLVED) → **O6** for that allele, stop; another allele is not affected. Any other V1(a) failure (a qualification check made without a variant) → **O6**, stop, for every allele.", tag="B V1a")
rep("(O7 includes an O4 or O8 result whose GO gate is not met);", "(O7 includes an O4 or O8 result whose GO gate is not met; so does an O4 or O8 result with no CR);", tag="B no CR decision")
rep("an SDR-dependent readout returns no GO unless", "an SDR-dependent readout, not qualifiable today, returns no GO unless", tag="B SDR")
rep("A failure of V3a or V3b, or of V1(b), blocks GO only.", "A failure of V3a, of V3b on the per-molecule Tier-2 signal, or of V1(b) blocks GO only.", tag="B scope para")
rep("**Version 1.3** (version 1.2 repaired by one clause on the interference positive control, after a ruling by the programme's coordinator;", "**Version 1.3** (version 1.2 repaired after a ruling by the programme's coordinator on the interference positive control and after a second independent read of the second-round edits;", tag="B header")

open(dst, "w", encoding="utf-8").write(t)
print("replacements:", len(log), log)
