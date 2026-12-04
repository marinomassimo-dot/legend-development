#!/usr/bin/env python3
"""ADV-457 inventory scan: where do internal ids and scaffolding phrases sit in a source?

Usage: python3 -I scan_ids_adv457.py FILE [FILE ...]
Prints, per file, the number of hits and distinct lines for each pattern class.
Read-only; used before the predictions were scored and again after the build.
"""
import collections
import re
import sys

PATTERNS = {
    "ADV-n": r"\bADV[- ]?\d+[A-Za-z]?\b",
    "RP-n": r"\bRP-\d+\b",
    "other ticket (IT/HE/SCI/CC/OV/IDX/ADD n)": r"\b(?:IT|HE|SCI|CC|OV|IDX|ADD)[-_]?[A-Z]?\d+[A-Za-z]?\b",
    "bare ADV": r"\bADV\b(?!-)",
    "ruling": r"(?i)\bruling",
    "programme": r"(?i)\bprogramme\b",
    "dated line/ruling/note": r"(?i)\bdated (?:line|ruling|note|foot)",
    "Codex/SCI_CODEX": r"SCI_CODEX|Codex",
    "ADV-407/174/175": r"ADV-407|ADV-17[45]",
}


def main(paths):
    for path in paths:
        lines = open(path, encoding="utf8").read().split("\n")
        print("==", path.split("/")[-1], len(lines), "lines")
        for name, pat in PATTERNS.items():
            hits = [(i + 1, m.group(0)) for i, l in enumerate(lines) for m in re.finditer(pat, l)]
            cnt = collections.Counter(h[1] for h in hits)
            print(f"  {name}: {len(hits)} hits on {len(set(h[0] for h in hits))} lines", dict(cnt.most_common(8)))


if __name__ == "__main__":
    main(sys.argv[1:])
