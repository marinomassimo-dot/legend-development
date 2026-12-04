#!/usr/bin/env python3
"""ADV-465: every use of the token A1 (and A1-INT) in the package documents, with a class, written to MAPPING_NAME_A1_adv465.tsv (python3 -I).
Classes are assigned by context rules written here; any occurrence the rules do not classify is printed as UNCLASSIFIED and fails the run."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.abspath(os.path.join(HERE, ".."))
PKG = os.path.join(FOLDER, "partner_package_v2")

RULES = [
    ("A1-INT (this addendum)", re.compile(r"A1-INT")),
    ("file name of the replacement brief's late-arm addendum", re.compile(r"ADDENDUM_A1_TO_REPLACEMENT")),
    ("file name of the exon-deleted addendum", re.compile(r"ADDENDUM_A1_IN_FRAME")),
    ("the replacement brief's late-arm addendum (index page A1)", re.compile(r"(late arm|addendum A1|\(A1\)|A1: also|raised by A1|optional addendum A1)", re.I)),
    ("pup brief arms A1 and A2", re.compile(r"arms? A1|A1 and A2|A1, A2|A1\b.{0,12}A2|\(A1\b", re.I)),
    ("section A1 of the exon-deleted addendum", re.compile(r"Section A1|## A1\.|\bA1\. Terms|section A1", re.I)),
    ("row A1 of the antibody census", re.compile(r"rows? A1|A1, A2, A6|A1, A2, A5")),
]


def main():
    rows, bad = [], []
    for fn in sorted(os.listdir(PKG)):
        if not fn.endswith(".md"):
            continue
        for i, line in enumerate(open(os.path.join(PKG, fn), encoding="utf8").read().split("\n"), 1):
            for m in re.finditer(r"(?<![A-Za-z0-9])A1(?![0-9])(?:-INT)?", line):
                ctx = line[max(0, m.start() - 60):m.end() + 60].replace("\t", " ")
                cls = None
                for name, rx in RULES:
                    if rx.search(line[max(0, m.start() - 40):m.end() + 40]):
                        cls = name
                        break
                if cls is None and fn == "COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md":
                    cls = "pup brief arms A1 and A2"
                if cls is None and fn.startswith("ADDENDUM_WWOX_c410GA"):
                    cls = "item or section label inside the RNA addendum itself (not a name of an addendum)"
                if cls is None and fn.startswith("ADDENDUM_A1_IN_FRAME"):
                    cls = "section A1 of the exon-deleted addendum (words-with-two-meanings sentence, census rows)"
                if cls is None and fn == "PARTNER_INDEX_V3_5_20261204.md":
                    cls = "the index Terms line that defines A1 and A1-INT"
                if cls is None:
                    bad.append((fn, i, ctx))
                    cls = "UNCLASSIFIED"
                rows.append((fn, i, m.group(0), cls, ctx))
    with open(os.path.join(FOLDER, "MAPPING_NAME_A1_adv465.tsv"), "w", encoding="utf8") as f:
        f.write("file\tline\ttoken\tdenotes\tcontext\n")
        for r in rows:
            f.write("\t".join(map(str, r)) + "\n")
    from collections import Counter
    c = Counter((r[0], r[3]) for r in rows)
    for (fn, cl), n in sorted(c.items()):
        print(f"{n:3d}  {fn}  ->  {cl}")
    print("unclassified:", len(bad))
    for b in bad:
        print("  ", b)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
