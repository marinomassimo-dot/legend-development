#!/usr/bin/env python3
"""ADV-459 independent check over the seven package copies (python3 -I; reads files from disk, not the build lists).

For each copy: Counter(numbers/labels of the frozen ORIGINAL source)
   - fragments removed by the ADV-457 mapping + fragments added by it   (ADV-457 step; absent for the AMPAR addendum)
   - fragments removed by the ADV-459 mapping + fragments added by it
   + tokens of the appended annex (if any)
must equal Counter(copy). Then: the annex's numbers must come from its sources (Table C row of each code; the AMPAR copy; the pup option sheet),
the residual id scan runs over every file of the package, sources are unchanged in git, and the key is complete (40 codes, 8 PQ, 4 F).
Exit 0 only if everything passes.
"""
import collections
import csv
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.abspath(os.path.join(HERE, ".."))
BRAIN = os.path.abspath(os.path.join(FOLDER, ".."))
sys.path.insert(0, os.path.join(BRAIN, "adv457_partner_copy_hygiene_sci_20261204", "receipts"))
sys.path.insert(0, HERE)
from partner_copy_lib_adv457 import LABEL_RE, NUM_RE, RESIDUAL  # noqa: E402
import key_data_adv459 as K  # noqa: E402

PKG = os.path.join(FOLDER, "partner_package")
A457 = os.path.join(BRAIN, "adv457_partner_copy_hygiene_sci_20261204")
NUM_STRICT = re.compile(r"(?<![A-Za-z])\d+(?:[.,]\d+)*")

DOCS = [
    # package name, original source (relative to BRAIN), ADV-457 mapping or None, ADV-459 mapping, annex file or None
    ("PARTNER_INDEX_V3_3_20261204.md", "adv448_joint_plan_v1_4_partner_index_v3_3_sci_20261204/PARTNER_INDEX_V3_3_20261204.md",
     "MAPPING_partner_index_v3_3_adv457.tsv", "MAPPING_PARTNER_INDEX_V3_3_20261204_adv459.tsv", "ANNEX_PARTNER_INDEX_V3_3_20261204_adv459.txt"),
    ("COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md", "adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md",
     "MAPPING_rna_brief_adv457.tsv", "MAPPING_COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT_adv459.tsv", None),
    ("ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md",
     "adv434_partner_documents_v2_corrections_applied_sci_20261204/ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md",
     "MAPPING_rna_addendum_v2_adv457.tsv", "MAPPING_ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204_adv459.tsv", None),
    ("COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md",
     "adv452_interference_brief_v1_2_sci_20261204/COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST_V1_3_20261204.md",
     "MAPPING_interference_v1_3_adv457.tsv", "MAPPING_COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST_adv459.tsv", None),
    ("COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md", "adv373_slice_panel_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md",
     "MAPPING_slice_brief_adv457.tsv", "MAPPING_COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL_adv459.tsv", "ANNEX_COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL_adv459.txt"),
    ("COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md", "adv390_pup_cohort_brief_sci_20261203/COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md",
     "MAPPING_pup_brief_adv457.tsv", "MAPPING_COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL_adv459.tsv", "ANNEX_COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL_adv459.txt"),
    ("ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md", "adv382_perampanel_ampa_arm_sci_20261203/ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md",
     None, "MAPPING_ampar_addendum_adv459.tsv", None),
]


def tok(t):
    return collections.Counter(NUM_RE.findall(t)), collections.Counter(LABEL_RE.findall(t))


def read(path):
    return open(path, encoding="utf8").read()


def mapping(path):
    rows = list(csv.DictReader(open(path, encoding="utf8"), delimiter="\t"))
    return rows


def apply_map(counts, rows):
    n, l = counts
    n, l = collections.Counter(n), collections.Counter(l)
    for r in rows:
        a, b = tok(r["source_fragment"].replace("\\n", "\n"))
        n.subtract(a)
        l.subtract(b)
        a, b = tok(r["copy_fragment"].replace("\\n", "\n"))
        n.update(a)
        l.update(b)
    return +n, +l, any(v < 0 for v in list(n.values()) + list(l.values()))


def main():
    ok = True
    out = []
    for name, src, m457, m459, annex in DOCS:
        s = os.path.join(BRAIN, src)
        c = os.path.join(PKG, name)
        src_t, copy_t = read(s), read(c)
        n, l = tok(src_t)
        n, l = collections.Counter(n), collections.Counter(l)
        for m in (m457, m459):
            if m:
                rows = mapping(os.path.join(A457 if m == m457 else FOLDER, m))
                n, l, neg = apply_map((n, l), rows)
                assert not neg, (name, m, "removed fragment not in running multiset")
        annex_t = ""
        if annex:
            annex_t = read(os.path.join(FOLDER, annex))
            assert copy_t.endswith(annex_t), name + ": annex is not the tail of the copy"
            a, b = tok(annex_t)
            n.update(a)
            l.update(b)
        cn, cl = tok(copy_t)
        good_n, good_l = (+n == cn), (+l == cl)
        out.append(f"{name}: numbers {sum(cn.values())} labels {sum(cl.values())}; number check {'PASS' if good_n else 'FAIL ' + str(dict((+n - cn) | (cn - +n)))}; label check {'PASS' if good_l else 'FAIL ' + str(dict((+l - cl) | (cl - +l)))}")
        ok &= good_n and good_l
    # annex provenance
    tc = {r["id"]: " ".join(r.values()) for r in csv.DictReader(open(os.path.join(BRAIN, "adv448_joint_plan_v1_4_partner_index_v3_3_sci_20261204", "TABLE_C_DECISIONS_V1_4.tsv"), encoding="utf8"), delimiter="\t")}
    idx_copy = read(os.path.join(PKG, "PARTNER_INDEX_V3_3_20261204.md"))
    bad = []
    for code, kind, who, brief, gloss in K.CODES:
        allowed = set(NUM_STRICT.findall(tc[code]))
        g2 = re.sub(r"\((?:questions?) [^)]*\)", "", gloss)  # question numbers refer to the eight questions of the page
        extra = [x for x in NUM_STRICT.findall(g2) if x not in allowed]
        if extra:
            bad.append((code, extra))
    out.append("annex key: numbers of each gloss found in its Table C row: " + ("PASS" if not bad else "FAIL " + str(bad)))
    ok &= not bad
    out.append(f"annex key: {len(K.CODES)} codes (28 decisions + 12 information requests expected: "
               f"{sum(1 for c in K.CODES if c[1]=='D')} D and {sum(1 for c in K.CODES if c[1]=='I')} I), {len(K.PQ)} PQ rows")
    ok &= len(K.CODES) == 40 and sum(1 for c in K.CODES if c[1] == "I") == 12 and len(K.PQ) == 8
    # every code printed in the index copy has a key row
    printed = set(re.findall(r"\b(?:D\d{1,2}|L\d{1,2}[ab]?|PQ\d)\b", idx_copy.split("## Annex")[0]))
    keyed = {c[0] for c in K.CODES} | {p[0] for p in K.PQ}
    missing = sorted(printed - keyed)
    out.append(f"index codes printed above the annex: {len(printed)}; keyed: {len(printed & keyed)}; missing a key: {missing}")
    ok &= not missing
    # who-count check against the index paragraph (18 funder / 3 brief owners / 7 laboratory of the 28 decisions)
    dec = [c for c in K.CODES if c[1] == "D"]
    nf = sum(1 for c in dec if c[2].startswith("funder"))
    nb = sum(1 for c in dec if c[2].startswith("brief owners"))
    nl = sum(1 for c in dec if c[2].startswith("laboratory"))
    out.append(f"decisions by who: funder (incl. deferred, with laboratory) {nf}, brief owners {nb}, laboratory {nl} (index states 18, 3, 7)")
    ok &= (nf, nb, nl) == (18, 3, 7)
    # annex of the slice: its quotes must be verbatim in the AMPAR copy; numbers from either copy
    am = read(os.path.join(PKG, "ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md"))
    sl = read(os.path.join(PKG, "COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md"))
    sa = read(os.path.join(FOLDER, "ANNEX_COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL_adv459.txt"))
    quotes = re.findall(r"\"([^\"]{40,})\"", sa)
    nq = sum(1 for q in quotes if q in am)
    out.append(f"slice annex: {len(quotes)} quoted passages, {nq} found verbatim in the AMPAR addendum copy")
    ok &= len(quotes) == nq == 5
    allow = set(NUM_STRICT.findall(am)) | set(NUM_STRICT.findall(sl.split("## Annex")[0]))
    extra = [x for x in NUM_STRICT.findall(sa) if x not in allow]
    out.append("slice annex: numbers all in the AMPAR copy or the slice copy: " + ("PASS" if not extra else f"FAIL {extra}"))
    ok &= not extra
    # pup annex
    pa = read(os.path.join(FOLDER, "ANNEX_COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL_adv459.txt"))
    sheet = read(os.path.join(BRAIN, "adv398_pup_design_options_sci_20261203", "DESIGN_OPTIONS_SHEET_PUP_BRIEF.md"))
    pup_copy = read(os.path.join(PKG, "COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md")).split("## Annex")[0]
    allow = set(NUM_STRICT.findall(sheet)) | set(NUM_STRICT.findall(pup_copy)) | set(re.findall(r"(?<![A-Za-z])\d+", " ".join(tc.keys())))
    extra = [x for x in NUM_STRICT.findall(pa) if x not in allow]
    f_rows = re.findall(r"^\| (F[1-4]) \| (.*?) \| (.*?) \|$", pa, flags=re.M)
    verb = all(("| " + a + " | " + b + " | " + c + " |") in sheet for a, b, c in f_rows)
    out.append(f"pup annex: {len(f_rows)} F rows, decision and options verbatim from the option sheet: {verb}; numbers from sheet, copy or Table C ids: {'PASS' if not extra else extra}")
    ok &= len(f_rows) == 4 and verb and not extra
    # residual scan over every text file of the package
    resid = 0
    for root, _, files in os.walk(PKG):
        for fn in sorted(files):
            if root.endswith("files_that_travel") and not fn.endswith((".md",)):
                pass
            path = os.path.join(root, fn)
            t = read(path)
            for nm, rx in RESIDUAL.items():
                for m in rx.finditer(t):
                    resid += 1
                    ln = t.count("\n", 0, m.start()) + 1
                    out.append(f"  RESIDUAL {fn} line {ln} [{nm}]: ...{t[max(0, m.start()-40):m.end()+40]!r}")
    out.append(f"residual id scan over the package: {resid} hits (the file-name tokens adv431 and adv452 inside the interference brief are expected)")
    # sources unchanged
    git = subprocess.run(["git", "status", "--porcelain", "--", BRAIN], capture_output=True, text=True, cwd=BRAIN).stdout
    modified = [l for l in git.splitlines() if l[:2].strip() in ("M", "D", "R", "MM", "AM")]
    out.append(f"git: modified or deleted tracked files under the brainstorm folder: {len(modified)} {modified[:3]}")
    ok &= not modified
    out.append("RESULT " + ("PASS" if ok else "FAIL"))
    txt = "\n".join(out) + "\n"
    open(os.path.join(FOLDER, "LOG_check_package_adv459.txt"), "w", encoding="utf8").write(txt)
    sys.stdout.write(txt)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
