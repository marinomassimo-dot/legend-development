#!/usr/bin/env python3
"""ADV-457 independent diff check over the five partner documents (six files; python3 -I).

Independent of the build scripts: it reads each frozen source, its partner copy and its mapping TSV from disk and
checks, without the build's replacement lists,
  (1) numbers: Counter(source) - Counter(mapping 'source_fragment' column) + Counter(mapping 'copy_fragment' column) == Counter(copy);
  (2) outcome labels / capitalised codes: the same arithmetic with the label regex;
  (3) each source file's sha-256 equals the one printed in the build script (sources unedited), and `git status`
      shows no modification of any source (run from the repository root);
  (4) the residual scan of every copy (ADV-n, RP-n, adv-n in file names, 'ruling', bare ADV, 'ticket');
  (5) a table of removed/added tokens per document.
Exit code 0 only if (1) to (3) pass for every document.
"""
import collections
import csv
import hashlib
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from partner_copy_lib_adv457 import LABEL_RE, NUM_RE, RESIDUAL  # noqa: E402

BRAIN = os.path.abspath(os.path.join(HERE, "..", ".."))
FOLDER = os.path.abspath(os.path.join(HERE, ".."))
DOCS = {
    "interference_v1_3": ("adv452_interference_brief_v1_2_sci_20261204/COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST_V1_3_20261204.md",
                          "MAPPING_interference_v1_3_adv457.tsv"),
    "pup_brief": ("adv390_pup_cohort_brief_sci_20261203/COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md", "MAPPING_pup_brief_adv457.tsv"),
    "slice_brief": ("adv373_slice_panel_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md", "MAPPING_slice_brief_adv457.tsv"),
    "rna_brief": ("adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md", "MAPPING_rna_brief_adv457.tsv"),
    "rna_addendum_v2": ("adv434_partner_documents_v2_corrections_applied_sci_20261204/ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md",
                        "MAPPING_rna_addendum_v2_adv457.tsv"),
    "partner_index_v3_3": ("adv448_joint_plan_v1_4_partner_index_v3_3_sci_20261204/PARTNER_INDEX_V3_3_20261204.md",
                           "MAPPING_partner_index_v3_3_adv457.tsv"),
}


def toks(t):
    return collections.Counter(NUM_RE.findall(t)), collections.Counter(LABEL_RE.findall(t))


def main():
    ok_all = True
    # expected shas: parse them out of the build scripts
    shas = {}
    for fn in os.listdir(HERE):
        if fn.startswith("build_") and fn.endswith(".py"):
            for m in re.finditer(r'"([0-9a-f]{64})"', open(os.path.join(HERE, fn), encoding="utf8").read()):
                shas[m.group(1)] = fn
    print("source sha-256 values printed in the build scripts:", len(shas))
    total_repl = 0
    for doc, (rel, mp) in DOCS.items():
        src = os.path.join(BRAIN, rel)
        copy = src.replace(".md", "_PARTNER_COPY.md")
        raw = open(src, "rb").read()
        h = hashlib.sha256(raw).hexdigest()
        sha_ok = h in shas
        s_text = raw.decode("utf8")
        c_text = open(copy, encoding="utf8").read()
        rem_n, add_n, rem_l, add_l = (collections.Counter() for _ in range(4))
        rows = list(csv.DictReader(open(os.path.join(FOLDER, mp), encoding="utf8"), delimiter="\t"))
        total_repl += len(rows)
        for r in rows:
            a, b = toks(r["source_fragment"])
            rem_n.update(a); rem_l.update(b)
            a, b = toks(r["copy_fragment"])
            add_n.update(a); add_l.update(b)
        sn, sl = toks(s_text)
        cn, cl = toks(c_text)
        n_ok = ((sn - rem_n) + add_n) == cn
        l_ok = ((sl - rem_l) + add_l) == cl
        # git: source not modified
        rel_repo = os.path.relpath(src, os.getcwd())
        st = subprocess.run(["git", "status", "--porcelain", "--", rel_repo], capture_output=True, text=True).stdout.strip()
        git_ok = st == ""
        ok = sha_ok and n_ok and l_ok and git_ok
        ok_all &= ok
        print(f"\n== {doc}: {'PASS' if ok else 'FAIL'}  (replacements {len(rows)}; source sha known {sha_ok}; numbers {n_ok}; labels {l_ok}; source unmodified in git {git_ok})")
        print(f"   removed numbers (net) {sum((rem_n - add_n).values())}, removed labels (net) {sum((rem_l - add_l).values())}, added numbers (net) {sum((add_n - rem_n).values())}")
        print("   removed label tokens:", dict(sorted((rem_l - add_l).items())))
        for name, rx in RESIDUAL.items():
            hits = [m.group(0) for m in rx.finditer(c_text)]
            if hits:
                print(f"   residual {name}: {len(hits)} {sorted(set(hits))[:6]}")
    print(f"\nTOTAL replacements across the six files: {total_repl}")
    print("RESULT", "PASS" if ok_all else "FAIL")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
