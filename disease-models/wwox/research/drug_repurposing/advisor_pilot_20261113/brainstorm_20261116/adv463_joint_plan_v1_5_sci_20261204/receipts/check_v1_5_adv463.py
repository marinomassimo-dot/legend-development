#!/usr/bin/env python3
"""ADV-463 independent checks on sheet v1.5 and Tables A, B, C against v1.4 and index v3.4.

1. v1.4 files and index v3.4 are unedited (sha-256 prefixes pinned in the predictions file).
2. Table diff: every v1.4 cell not in the expected-change list is byte-identical in v1.5; the changed cells are exactly
   the expected set; the two new columns exist; ids: v1.4 ids all present, new ids exactly {D26, D27}.
3. Sheet diff: v1.5 is v1.4 with a bounded set of changed or added paragraphs (printed), no v1.4 line removed except the
   ones named.
4. Annex resolution: every code of the index v3.4 package Annex (D1 to D25, L1 to L13 with a/b) is a row id of Table C v1.5;
   PQ1 to PQ8 each appear as a bold key in the sheet's B.2.
5. No dose-like or personal-data strings were introduced (regex on the new text).
Standard library only.
"""
import difflib
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
BS = os.path.dirname(OUT)
V14 = os.path.join(BS, "adv448_joint_plan_v1_4_partner_index_v3_3_sci_20261204")
IDX = os.path.join(BS, "adv462_index_v3_4_pup_remainder_sci_20261204", "PARTNER_INDEX_V3_4_20261204.md")
IDXPKG = os.path.join(BS, "adv462_index_v3_4_pup_remainder_sci_20261204", "partner_package_index", "PARTNER_INDEX_V3_4_20261204.md")

PIN = {
    os.path.join(V14, "JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_4_20261204.md"): "1fe899aa2bffd242",
    os.path.join(V14, "TABLE_A_RESOURCES_V1_4.tsv"): "f9988023182a2de7",
    os.path.join(V14, "TABLE_B_SHARING_V1_4.tsv"): "32a617e4c7142b03",
    os.path.join(V14, "TABLE_C_DECISIONS_V1_4.tsv"): "768366bc73de3c9c",
    IDX: "46a6e6736da5966c",
}
fail = []


def ok(cond, msg):
    print(("PASS  " if cond else "FAIL  ") + msg)
    if not cond:
        fail.append(msg)


for p, pre in PIN.items():
    h = hashlib.sha256(open(p, "rb").read()).hexdigest()
    ok(h.startswith(pre), f"unedited: {os.path.basename(p)} sha256 {h[:16]}")


def rt(p):
    return [l.split("\t") for l in open(p, encoding="utf-8").read().rstrip("\n").split("\n")]


EXPECT = {
    "A": ("TABLE_A_RESOURCES", {("Variant interference test (sixth brief, no rank in the sources read)", c) for c in ("totals_as_stated", "source", "recomputed", "label")}),
    "B": ("TABLE_B_SHARING", {("SC14", "candidate (inference unless a source is cited)"), ("SC14", "rejecting or keeping observation (source)")}),
    "C": ("TABLE_C_DECISIONS", {("D24", "options as the briefs define them (cost in animals, litters, slices, preparations)"), ("D24", "source"),
                                ("L9", "options as the briefs define them (cost in animals, litters, slices, preparations)")}),
}
ids15 = {}
for k, (stem, expected) in EXPECT.items():
    t14 = rt(os.path.join(V14, f"{stem}_V1_4.tsv"))
    t15 = rt(os.path.join(OUT, f"{stem}_V1_5.tsv"))
    h14, h15 = t14[0], t15[0]
    ok(h15[:len(h14)] == h14 and len(h15) == len(h14) + 2, f"Table {k}: all v1.4 columns kept in order, two columns added ({h15[-2]!r}, {h15[-1]!r})")
    r14 = {r[0]: r for r in t14[1:]}
    r15 = {r[0]: r for r in t15[1:]}
    ids15[k] = [r[0] for r in t15[1:]]
    ok(set(r14) <= set(r15), f"Table {k}: every v1.4 row id present in v1.5")
    new_ids = set(r15) - set(r14)
    ok(new_ids == ({"D26", "D27"} if k == "C" else set()), f"Table {k}: new ids {sorted(new_ids)}")
    order14 = [r[0] for r in t14[1:]]
    order15 = [i for i in ids15[k] if i in r14]
    ok(order14 == order15, f"Table {k}: v1.4 row order preserved")
    changed = set()
    for rid, row in r14.items():
        new = r15[rid]
        for ci, name in enumerate(h14):
            if row[ci] != new[ci]:
                changed.add((rid, name))
    ok(changed == expected, f"Table {k}: changed cells exactly the expected set ({len(changed)} cells): {sorted(changed)[:6]}")
    unchanged_cells = sum(len(row) for row in t14[1:]) - len(changed)
    ok(True, f"Table {k}: {unchanged_cells} v1.4 cells byte-identical")
    # comparison column holds the old text of every replaced cell
    cmpi = len(h14) + 1
    for rid, name in changed:
        old = r14[rid][h14.index(name)]
        ok(f"[{name}] {old}" in r15[rid][cmpi], f"Table {k}: {rid} / {name[:30]}: v1.4 text kept in the comparison column")

# ---- sheet -------------------------------------------------------------------------------
s14 = open(os.path.join(V14, "JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_4_20261204.md"), encoding="utf-8").read().split("\n")
s15 = open(os.path.join(OUT, "JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_5_20261204.md"), encoding="utf-8").read().split("\n")
sm = difflib.SequenceMatcher(None, s14, s15, autojunk=False)
kept = sum(b - a for tag, a, b, c, d in sm.get_opcodes() if tag == "equal")
print(f"sheet lines v1.4 {len(s14)}, v1.5 {len(s15)}, identical lines kept {kept}")
removed = []
for tag, a, b, c, d in sm.get_opcodes():
    if tag in ("replace", "delete"):
        for i in range(a, b):
            removed.append((i + 1, s14[i][:70]))
print("v1.4 lines changed or removed (line number, start):")
for x in removed:
    print("   ", x)
ok(len(removed) <= 20, f"sheet: at most 20 v1.4 lines changed ({len(removed)})")

# ---- Annex resolution --------------------------------------------------------------------
annex = open(IDXPKG, encoding="utf-8").read()
codes = re.findall(r"^\| ((?:D|L)\d+[ab]?) \|", annex, flags=re.M)
ok(len(codes) == 40, f"Annex: {len(codes)} codes found in the package copy (expected 40)")
ids = set(ids15["C"])
miss = [c for c in codes if c not in ids]
ok(not miss, f"Annex: every code is a Table C v1.5 row id (missing: {miss})")
sheet_txt = "\n".join(s15)
pq_missing = [f"PQ{i}" for i in range(1, 9) if f"**PQ{i}**" not in sheet_txt]
ok(not pq_missing, f"Annex: PQ1 to PQ8 each appear as a bold key in the sheet (missing: {pq_missing})")

# ---- what the sheet and tables now say about the index questions ------------------------------
idx_q3 = re.search(r"\(3\) (The pup brief's null Stage 2.*?)\[PQ3; L9\]", open(IDX, encoding="utf-8").read(), flags=re.S)
ok(idx_q3 is not None, "index v3.4 question 3 found")
if idx_q3:
    q = idx_q3.group(1)
    ok("hippocampus, cerebellum, rest" in sheet_txt and "does not say whether it is stored whole or split" in sheet_txt,
       "sheet PQ3 carries the pup brief's wording of the remainder that index question 3 carries")
    ok("Which of the five could the laboratory hold frozen and separated by landmark, from the pup brief's own P17 null animals" in q
       and "Which of the five could the laboratory hold frozen and separated by landmark, from the pup brief's own P17 null animals" in sheet_txt,
       "sheet PQ3 (a) asks the identical sentence as index question 3")
ok("stored P17 lysate" not in sheet_txt.replace('"stored P17 lysate"', ''), "sheet: no use of 'stored P17 lysate' other than the two quoted mentions of its withdrawal")
t_c15 = open(os.path.join(OUT, "TABLE_C_DECISIONS_V1_5.tsv"), encoding="utf-8").read()
ok(not re.search(r"\| *stored null lysate", t_c15.split("\n")[0]), "table C header sane")
l9 = [r for r in rt(os.path.join(OUT, "TABLE_C_DECISIONS_V1_5.tsv")) if r[0] == "L9"][0]
ok("stored null lysate" not in l9[5], "Table C L9 options cell no longer says 'stored null lysate'")

# ---- forbidden content in the new text ----------------------------------------------------------
new_text = "\n".join(l for l in s15 if l not in set(s14))
for f in ("TABLE_A_RESOURCES_V1_5.tsv", "TABLE_B_SHARING_V1_5.tsv", "TABLE_C_DECISIONS_V1_5.tsv"):
    new_text += "\n" + open(os.path.join(OUT, f), encoding="utf-8").read()
bad = re.findall(r"\b\d+(?:\.\d+)?\s?(?:mg|µg|ug|ng|mM|µM|uM|nM|mg/kg|ml|mL|IU|vg|gc)\b", new_text)
ok(not bad, f"no dose, concentration or titre unit in the new text ({bad[:3]})")
ok("marinomassimo" not in new_text and "@" not in new_text.replace("@mention", ""), "no e-mail address in the new text")

print("\nRESULT:", "ALL PASS" if not fail else f"{len(fail)} FAIL")
sys.exit(1 if fail else 0)
