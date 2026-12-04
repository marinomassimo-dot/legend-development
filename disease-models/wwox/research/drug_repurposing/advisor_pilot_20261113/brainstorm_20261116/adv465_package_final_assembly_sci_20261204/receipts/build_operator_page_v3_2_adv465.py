#!/usr/bin/env python3
"""ADV-465 (c): operator page v3.2 from v3.1 by asserted replacements (python3 -I build_operator_page_v3_2_adv465.py).

The two additions the ADV host ruled (ADV-463 foot): the qualification range 48 to 56 (v3.1 prints 48 only) and k = 7 (v3.1 prints k = 3 and k = 5 only),
plus what those two make arithmetically necessary on the same page (the totals 'in all' that contain the qualification, one place in choice 3), and the version label.
Numbers are checked against sheet v1.5 (A.1 sixth row, D24, A.5): k = 3, 5, 7 after qualification 138, 230, 322; in all +48 to +56.
Nothing else on the page changes (the stale pointers named in the result are listed there, not edited)."""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.abspath(os.path.join(HERE, ".."))
BRAIN = os.path.abspath(os.path.join(FOLDER, ".."))
SRC = os.path.join(BRAIN, "adv460_operator_page_v3_sci_20261204", "OPERATOR_PAGE_V3_1_ADV460B_20261204.md")
OUT = os.path.join(FOLDER, "OPERATOR_PAGE_V3_2_ADV465_20261204.md")

# arithmetic from the sheet (checked below): per-stage conditions after qualification by k; qualification 48 to 56
AFTER = {3: 138, 4: 184, 5: 230, 6: 276, 7: 322, 8: 368}
QLO, QHI = 48, 56
assert all(AFTER[k] == AFTER[3] + (k - 3) * 46 for k in AFTER)
assert (AFTER[3] + QLO, AFTER[3] + QHI) == (186, 194) and (AFTER[5] + QLO, AFTER[5] + QHI) == (278, 286) and (AFTER[7] + QLO, AFTER[7] + QHI) == (370, 378)
assert 186 + 48 == 234 and 310 + 48 == 358 and 242 == 234 + 8 and 366 == 358 + 8

REPS = [
    ("P-ver", "version label", "# What is put to you, and what you may rely on (v3.1, 2026-12-04)", "# What is put to you, and what you may rely on (v3.2, 2026-12-04)", 1),
    ("P-qual-range-and-k7", "addition 1 (48 to 56) and addition 2 (k = 7)",
     "the interference test, 138 conditions after 48 of qualification at 3 independent runs per stage (186 in all), or 230 at 5 (278); a run is one full repeat of the cell experiment.",
     "the interference test, 138 conditions after 48 to 56 of qualification (12 to 14 per run, by the number of candidate interference controls) at 3 independent runs per stage (186 to 194 in all), "
     "or 230 at 5 (278 to 286), or 322 at 7 (370 to 378); a run is one full repeat of the cell experiment.", 1),
    ("P-choice3-total", "consequence of addition 1 on the page's own total in choice 3",
     "(234 / 358 in all with qualification)", "(234 / 358 in all at 48 of qualification, 8 more at 56)", 1),
]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    text = open(SRC, encoding="utf8").read()
    assert sha(open(SRC, "rb").read()) == sha(text.encode("utf8"))
    spans = []
    for rid, why, old, new, n in REPS:
        assert text.count(old) == n, (rid, text.count(old))
        spans.append((text.find(old), old, new, rid))
    spans.sort()
    out, cur = [], 0
    for s, old, new, _ in spans:
        out.append(text[cur:s])
        out.append(new)
        cur = s + len(old)
    out.append(text[cur:])
    res = "".join(out)
    assert not os.path.exists(OUT)
    open(OUT, "w", encoding="utf8").write(res)
    with open(os.path.join(FOLDER, "LOG_build_operator_page_adv465.txt"), "w", encoding="utf8") as f:
        f.write(f"source {os.path.basename(SRC)} sha256 {sha(open(SRC, 'rb').read())}\noutput {os.path.basename(OUT)} sha256 {sha(res.encode('utf8'))}\n")
        for rid, why, old, new, n in REPS:
            f.write(f"{rid}\t{why}\tcount {n}\n")
        f.write(f"body words v3.1 {len(text.split())}, v3.2 {len(res.split())}, difference {len(res.split()) - len(text.split())}\n")
    print("built", OUT, "words", len(text.split()), "->", len(res.split()))


if __name__ == "__main__":
    sys.exit(main())
