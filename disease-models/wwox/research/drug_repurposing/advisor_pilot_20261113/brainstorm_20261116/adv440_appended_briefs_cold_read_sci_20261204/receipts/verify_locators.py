#!/usr/bin/env python3
"""ADV-440 receipt 1: every locator quoted in the result file is checked against the source line.

Usage: verify_locators.py <locators.tsv> <pup_brief> <slice_brief> <ampar_addendum>
Each row: id, file key (PUP / SLICE / ADD), 1-based line number, a verbatim snippet.
Prints OK or MISMATCH per row and exits 1 if any row fails. Read-only on the briefs.
"""
import csv
import sys


def main(argv):
    if len(argv) != 5:
        print(__doc__)
        return 2
    tsv, pup, slc, add = argv[1:]
    files = {}
    for key, path in (("PUP", pup), ("SLICE", slc), ("ADD", add)):
        with open(path, encoding="utf-8") as fh:
            files[key] = fh.read().split("\n")
    bad = 0
    n = 0
    with open(tsv, encoding="utf-8", newline="") as fh:
        rows = csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE)
        for r in rows:
            n += 1
            lines = files[r["file"]]
            ln = int(r["line"])
            text = lines[ln - 1] if 0 < ln <= len(lines) else ""
            ok = r["snippet"] in text
            if not ok:
                bad += 1
            print(("OK       " if ok else "MISMATCH ") + r["id"] + " " + r["file"] + ":" + r["line"])
    print("rows=%d mismatches=%d" % (n, bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
