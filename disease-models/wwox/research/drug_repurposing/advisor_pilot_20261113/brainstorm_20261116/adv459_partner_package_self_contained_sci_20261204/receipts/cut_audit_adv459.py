#!/usr/bin/env python3
"""ADV-459 cut audit (python3 -I): for each revision-log or sender-only section of the package, list the numbers and
capitalised labels that occur ONLY inside that section (not anywhere else in the same document, annex included).
A section with no unique number or label could be cut without losing a figure; a section with some cannot be cut
before those figures are folded into the body. Dates (YYYY-MM-DD) and section numbers are ignored. Nothing is cut.
"""
import collections
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.abspath(os.path.join(HERE, "..", "partner_package"))
NUM = re.compile(r"(?<![A-Za-z])\d+(?:[.,]\d+)*")
LAB = re.compile(r"\b(?:[A-Z]{2,}[A-Z0-9]*(?:-[A-Z0-9]+)*|[A-Z]\d+[a-z]?)\b")
DATE = re.compile(r"\b20\d\d-\d\d-\d\d\b")

TARGETS = {
    "COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md": [r"## 12\."],
    "ADDENDUM_WWOX_c410GA_ENDOGENOUS_ALLELE_NMD_ARM_V2_20261204.md": [r"> \*\*Dated note"],
    "COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md": [r"## 15\."],
    "COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md": [r"## 9\.", r"## 10\.", r"## 11\.", r"## 12\.", r"## 13\."],
    "ADDENDUM_AMPAR_ARM_TO_P13_P17_SLICE_PANEL_BRIEF.md": [r"## 9\."],
    "COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md": [r"## 14\.", r"## 16\.", r"## 17\.", r"## 18\.", r"## 19\."],
}


def clean(t):
    t = DATE.sub(" ", t)
    return t


def toks(t):
    t = clean(t)
    return collections.Counter(NUM.findall(t)), collections.Counter(LAB.findall(t))


def span(lines, pat):
    for i, l in enumerate(lines):
        if re.match(pat, l):
            j = i + 1
            if pat.startswith("> "):
                while j < len(lines) and lines[j].startswith(">"):
                    j += 1
                return i, j
            while j < len(lines) and not re.match(r"## ", lines[j]):
                j += 1
            return i, j
    raise KeyError(pat)


def main():
    out = ["doc\tsection\tlines\tnumbers_in_section\tunique_numbers\tunique_number_list\tunique_labels"]
    for name, pats in TARGETS.items():
        lines = open(os.path.join(PKG, name), encoding="utf8").read().split("\n")
        for pat in pats:
            a, b = span(lines, pat)
            inside = "\n".join(lines[a:b])
            outside = "\n".join(lines[:a] + lines[b:])
            ni, li = toks(inside)
            no, lo = toks(outside)
            un = sorted(x for x in ni if x not in no)
            ul = sorted(x for x in li if x not in lo)
            out.append("\t".join([name[:48], lines[a][:50], f"{a+1}-{b}", str(sum(ni.values())), str(len(un)), " ".join(un)[:140], " ".join(ul)[:100]]))
    txt = "\n".join(out) + "\n"
    open(os.path.join(HERE, "..", "CUT_AUDIT_adv459.tsv"), "w", encoding="utf8").write(txt)
    sys.stdout.write(txt)


if __name__ == "__main__":
    main()
