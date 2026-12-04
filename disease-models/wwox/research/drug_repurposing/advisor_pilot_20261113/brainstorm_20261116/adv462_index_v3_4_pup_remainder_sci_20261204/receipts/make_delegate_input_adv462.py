#!/usr/bin/env python3
"""ADV-462: build the diff-only input for the one delegate (python3 -I make_delegate_input_adv462.py).

Writes ../delegate_input/: (1) word-level diff of the index v3.3 -> v3.4 (removed [-...-], added {+...+}), changed lines only; (2) the quoted source lines the
changed text refers to, verbatim with their line numbers; (3) the three dated lines appended to sources, each with the source line(s) it points to; (4) the
line-level diff of the final partner copy against the ADV-459 package copy. No conclusion of the producer is included.
"""
import difflib
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.abspath(os.path.join(HERE, ".."))
BRAIN = os.path.abspath(os.path.join(FOLDER, ".."))
OUT = os.path.join(FOLDER, "delegate_input")
os.makedirs(OUT, exist_ok=True)


def lines(p):
    return open(p, encoding="utf8").read().split("\n")


def wdiff(a, b):
    ta, tb = re.findall(r"\S+|\s+", a), re.findall(r"\S+|\s+", b)
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, ta, tb, autojunk=False).get_opcodes():
        if tag == "equal":
            seg = "".join(ta[i1:i2])
            out.append(seg if len(seg) < 160 else seg[:70] + " ... " + seg[-70:])
        else:
            if i2 > i1:
                out.append("[-" + "".join(ta[i1:i2]) + "-]")
            if j2 > j1:
                out.append("{+" + "".join(tb[j1:j2]) + "+}")
    return "".join(out)


def write(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf8") as f:
        f.write(text)


v33 = lines(os.path.join(BRAIN, "adv448_joint_plan_v1_4_partner_index_v3_3_sci_20261204", "PARTNER_INDEX_V3_3_20261204.md"))
v34 = lines(os.path.join(FOLDER, "PARTNER_INDEX_V3_4_20261204.md"))
t = ["# Word-level diff, partner index v3.3 -> v3.4 (changed lines only; unchanged stretches inside a line are shortened with ...)", ""]
for i, (x, y) in enumerate(zip(v33, v34)):
    if x != y:
        t.append(f"## line {i + 1}")
        t.append(wdiff(x, y))
        t.append("")
write("1_DIFF_INDEX_V3_3_TO_V3_4.md", "\n".join(t))

pup = lines(os.path.join(BRAIN, "adv390_pup_cohort_brief_sci_20261203", "COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md"))
rep = lines(os.path.join(BRAIN, "adv414_replacement_time_course_brief_sci_20261204", "COLLABORATOR_BRIEF_REPLACEMENT_EXPRESSION_TIME_COURSE.md"))
slc = lines(os.path.join(BRAIN, "adv373_slice_panel_brief_sci_20261202", "COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md"))
rna = lines(os.path.join(BRAIN, "adv434_partner_documents_v2_corrections_applied_sci_20261204", "ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md"))
q = ["# Source lines quoted verbatim (file, line number, text). These are the only source texts you are given.", ""]


def quote(label, arr, nums):
    for n in nums:
        q.append(f"**{label}, line {n}:** {arr[n - 1]}")
        q.append("")


quote("pup brief (what the null Stage 2 keeps), Section 5 tissue map", pup, [77, 78])
quote("pup brief, Section 4 (arms B1, B2 of the null Stage 2)", pup, [58, 59])
quote("replacement brief (the five regions)", rep, [94])
quote("replacement brief (the null floor needs older stored null material)", rep, [241])
l15 = v33[14]
k = l15.find("64 counted animals")
q.append("**index v3.3, table row of the replacement brief (line 15), the stretch that holds the animal count:** ..." + l15[k - 80:k + 120] + "...")
q.append("")
rl = lines(os.path.join(BRAIN, "adv459_partner_package_self_contained_sci_20261204", "REPAIR_LIST_FOR_OWNERS_20261204.md"))
for n, r in ((10, 4), (12, 6), (15, 9)):
    q.append(f"**repair list of the previous window, row {r} (the defect that was reported):** {rl[n - 1]}")
    q.append("")
write("2_QUOTED_SOURCE_LINES.md", "\n".join(q))

n_pup, n_slc, n_rna = len(pup), len(slc), len(rna)
d = ["# The three dated lines appended at the foot of three sources, each with the source line(s) it points to", ""]
d.append("## Appended to the pup brief (last line of the file)")
d.append(pup[-2] if pup[-1] == "" else pup[-1])
d.append("")
d.append("Pointed-to lines of the pup brief:")
for n in (214, 273, 295):
    d.append(f"- line {n}: {pup[n - 1][:900]}")
d.append("")
d.append("## Appended to the slice brief")
d.append(slc[-2] if slc[-1] == "" else slc[-1])
d.append("")
d.append("Pointed-to text of the slice brief (line 206 last sentence, and Section 13.2 first paragraph):")
d.append("- " + slc[205][-500:])
d.append("- 13.2: " + slc[209])
d.append("")
d.append("## Appended to the RNA addendum V2")
d.append(rna[-2] if rna[-1] == "" else rna[-1])
d.append("")
d.append("Pointed-to text of the RNA addendum V2 (line 145 sentence fragment, and the dated ruling that is line 147):")
i = rna[144].find("whether 63 preparations")
d.append("- 145: ..." + rna[144][i:i + 400])
d.append("- 147: " + rna[146])
write("3_DATED_LINES_AND_WHAT_THEY_POINT_TO.md", "\n".join(d))

fin = lines(os.path.join(FOLDER, "partner_package_index", "PARTNER_INDEX_V3_4_20261204.md"))
p459 = lines(os.path.join(BRAIN, "adv459_partner_package_self_contained_sci_20261204", "partner_package", "PARTNER_INDEX_V3_3_20261204.md"))
t = ["# Word-level diff, ADV-459 package copy of index v3.3 -> new package copy of index v3.4 (changed lines only; the Annex after the last page line is byte-identical and not shown)", ""]
for i, (x, y) in enumerate(zip(p459, fin)):
    if x != y:
        t.append(f"## line {i + 1}")
        t.append(wdiff(x, y))
        t.append("")
write("4_DIFF_PACKAGE_COPY_V3_3_TO_V3_4.md", "\n".join(t))
print("wrote", sorted(os.listdir(OUT)))
