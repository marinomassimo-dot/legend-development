#!/usr/bin/env python3
"""ADV-462 independent check of the index v3.4 partner copy (python3 -I check_index_v3_4_adv462.py; reads files from disk, not the build lists).

Only the definition of "a number" and "a label" is shared with the build (the ADV-457 regular expressions, so that results are comparable with ADV-457/459);
the arithmetic, the file reading and the comparisons are written again here.
  A. v3.4 source (pinned) vs v3.3 source (pinned): the token and line differences are exactly the intended ones (title version, "64", the order-sheet gloss, question 3, the duplicate "(4)").
  B. Counter(tokens of v3.4 source) - removed fragments + added fragments of mapping 1 and mapping 2 + tokens of the Annex == Counter(tokens of the final copy), numbers and labels.
  C. Final copy vs the ADV-459 package copy of v3.3 (pinned, unedited): the only differing lines are the title, the row-6 sentence and question 3; the Annex is byte-identical; no code of the Annex changes.
  D. Question 3 of the final copy: no "undissected", no "stores"; names hippocampus and cerebellum and the quoted pup-brief phrase; keeps 17, 15, 20, 30 and "two days".
  E. Residual internal-id scan of the final copy (ADV-n, RP-n, adv-n file names, bare ADV, ruling, ticket): 0.
  F. v3.3 source and the ADV-459 package copy unchanged (sha-256).
Exit 0 only if every item passes.
"""
import collections
import csv
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.abspath(os.path.join(HERE, ".."))
BRAIN = os.path.abspath(os.path.join(FOLDER, ".."))
sys.path.insert(0, os.path.join(BRAIN, "adv457_partner_copy_hygiene_sci_20261204", "receipts"))
from partner_copy_lib_adv457 import LABEL_RE, NUM_RE, RESIDUAL  # noqa: E402

V33 = os.path.join(BRAIN, "adv448_joint_plan_v1_4_partner_index_v3_3_sci_20261204", "PARTNER_INDEX_V3_3_20261204.md")
V33_SHA = "64a7675b31b8fe027f7e5d81d208363d8f3cd2b6870a236baec124aed3bed905"
P459 = os.path.join(BRAIN, "adv459_partner_package_self_contained_sci_20261204", "partner_package", "PARTNER_INDEX_V3_3_20261204.md")
P459_SHA = "949747f05d282757af9755c051555d91e2454f1820890f0699265eb470ec6cc2"
A459 = os.path.join(BRAIN, "adv459_partner_package_self_contained_sci_20261204", "ANNEX_PARTNER_INDEX_V3_3_20261204_adv459.txt")
A459_SHA = "50de38646f4e4915027cad51f01faf6230a5249baebb0c75bc485066b332aec1"
V34 = os.path.join(FOLDER, "PARTNER_INDEX_V3_4_20261204.md")
STEP1 = os.path.join(FOLDER, "PARTNER_INDEX_V3_4_20261204_PARTNER_COPY.md")
FINAL = os.path.join(FOLDER, "partner_package_index", "PARTNER_INDEX_V3_4_20261204.md")
ANNEX = os.path.join(FOLDER, "ANNEX_PARTNER_INDEX_V3_4_20261204_adv462.txt")
M1 = os.path.join(FOLDER, "MAPPING_partner_index_v3_4_step1_adv457method_adv462.tsv")
M2 = os.path.join(FOLDER, "MAPPING_partner_index_v3_4_step2_adv459method_adv462.tsv")


def rd(p):
    return open(p, encoding="utf8").read()


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def tok(t):
    return collections.Counter(NUM_RE.findall(t)), collections.Counter(LABEL_RE.findall(t))


def fragments(path, col):
    return [r[col].replace("\\n", "\n") for r in csv.DictReader(open(path, encoding="utf8"), delimiter="\t")]


def main():
    ok = True
    out = []

    def say(s, good=True):
        nonlocal ok
        ok = ok and good
        out.append(("PASS " if good else "FAIL ") + s)

    # F
    say("F1 v3.3 source unchanged (sha-256)", sha(V33) == V33_SHA)
    say("F2 ADV-459 package index copy unchanged (sha-256)", sha(P459) == P459_SHA)
    say("F3 ADV-459 annex file unchanged (sha-256)", sha(A459) == A459_SHA)

    # A
    a, b = rd(V33).split("\n"), rd(V34).split("\n")
    say("A1 same number of lines v3.3 / v3.4", len(a) == len(b))
    diff_lines = [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y]
    say(f"A2 changed lines v3.3 -> v3.4 = {diff_lines} (expected [1, 5, 7, 18])", diff_lines == [1, 5, 7, 18], )
    n33, l33 = tok(rd(V33))
    n34, l34 = tok(rd(V34))
    add_n, rem_n = n34 - n33, n33 - n34
    add_l, rem_l = l34 - l33, l33 - l34
    out.append(f"     numbers added by v3.4: {dict(add_n)}; removed: {dict(rem_n)}")
    out.append(f"     labels added by v3.4: {dict(add_l)}; removed: {dict(rem_l)}")
    # expected: "(4) (4)" -> one 4 leaves; "64" added; "4" in "(4)" duplicates removed; the removed gloss words carry no number;
    # question 3 old/new text: old has 17, 15, 20, 30 once each; new has the same
    say("A3 numbers: added 3.4 (title), 64 (row 6), 1/17/25 (digits of D1, D17, D25) and one more 17 (the second 'P17' of question 3); removed 3.3 (title) and one 4 (the duplicate)",
        dict(add_n) == {"3.4": 1, "64": 1, "1": 1, "25": 1, "17": 2} and dict(rem_n) == {"3.3": 1, "4": 1})
    say("A4 labels: added D1, D17, D25 (order-sheet gloss) and one P17 (second mention in question 3); nothing removed",
        dict(add_l) == {"D1": 1, "D17": 1, "D25": 1, "P17": 1} and not rem_l)

    # B
    n, l = tok(rd(V34))
    n, l = collections.Counter(n), collections.Counter(l)
    for mp in (M1, M2):
        for frag in fragments(mp, "source_fragment"):
            x, y = tok(frag)
            n.subtract(x)
            l.subtract(y)
        for frag in fragments(mp, "copy_fragment"):
            x, y = tok(frag)
            n.update(x)
            l.update(y)
    ax, ay = tok(rd(ANNEX))
    n.update(ax)
    l.update(ay)
    fn, fl = tok(rd(FINAL))
    neg = [k for k, v in list(n.items()) + list(l.items()) if v < 0]
    say("B1 no negative count while applying the mappings", not neg)
    say("B2 numbers: source - removed + added + annex == final copy", +n == fn)
    say("B3 labels: source - removed + added + annex == final copy", +l == fl)
    if +n != fn:
        out.append(f"     numbers differ: missing {dict(+n - fn)} extra {dict(fn - +n)}")
    if +l != fl:
        out.append(f"     labels differ: missing {dict(+l - fl)} extra {dict(fl - +l)}")
    say("B4 the final copy ends with the annex, byte for byte", rd(FINAL).endswith(rd(ANNEX)))

    # C
    f_lines, p_lines = rd(FINAL).split("\n"), rd(P459).split("\n")
    say("C1 same number of lines final / ADV-459 copy", len(f_lines) == len(p_lines))
    dl = [i + 1 for i, (x, y) in enumerate(zip(f_lines, p_lines)) if x != y]
    say(f"C2 lines differing from the ADV-459 v3.3 package copy = {dl} (expected [1, 5, 7, 18]: title, row 6, the order-sheet gloss sentence, question 3)", dl == [1, 5, 7, 18])
    say("C3 annex identical to the ADV-459 annex (keys unchanged: 40 codes, PQ1-PQ8)", rd(ANNEX) == rd(A459))
    codes = re.findall(r"^\| ((?:D|L)\d+[ab]?) \|", rd(ANNEX), flags=re.M)
    say(f"C4 {len(codes)} code rows in the annex (expected 40)", len(codes) == 40)
    say("C5 PQ3 row of the annex unchanged: '| PQ3 | question 3 above | L9 |'", "| PQ3 | question 3 above | L9 |" in rd(ANNEX))

    # D
    q3 = re.search(r"\(3\) (.*?) \[PQ3; L9\]", rd(FINAL), flags=re.S)
    q3t = q3.group(1) if q3 else ""
    say("D1 question 3 found", bool(q3t))
    say("D2 no 'undissected' and no 'stores' in question 3", "undissected" not in q3t and "stores" not in q3t)
    say("D3 question 3 names 'hippocampus, cerebellum, rest' as the pup brief's words", '"hippocampus, cerebellum, rest"' in q3t)
    say("D4 question 3 keeps P17, P15, P20, P30 and 'two days'", all(s in q3t for s in ("P17", "P15", "P20", "P30", "two days")))
    say("D5 question 3 says the cortex block goes to the pup brief's own aliquots", "fronto-parietal cortex block" in q3t and "two assay aliquots" in q3t)
    say("D6 question 3 asks which of the five regions, not 'can the remainder be dissected'", "Which of the five" in q3t and "own P17 null animals" in q3t and "Can the remainder" not in q3t)
    say("D7 the duplicate '(4) (4)' is gone", "(4) (4)" not in rd(FINAL) and "(4) (4)" not in rd(V34))

    # E
    res = []
    for name, rx in RESIDUAL.items():
        for m in rx.finditer(rd(FINAL)):
            res.append((name, m.group(0)))
    say(f"E1 residual internal ids in the final copy: {res}", not res)
    # no dose or concentration figure: simple token scan
    say("E2 no mg, mg/kg, mM, uM, nM, ug token in the final copy", not re.search(r"\b\d+(?:\.\d+)?\s?(?:mg|mg/kg|mM|uM|µM|nM|ug|µg|ng|mL|ml)\b", rd(FINAL)))

    sys.stdout.write("\n".join(out) + "\n")
    print("RESULT", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
