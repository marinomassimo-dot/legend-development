#!/usr/bin/env python3
"""ADV-728 one-off measurement (HE, 2026-12-19): where the dose-withdrawal premise family still stands.

Read-only. Prints paths, counts and line numbers; NO text from any file and no amount is written
to the output. Population: every tracked text file up to 8 MB (same population rule as ADV-723). Hyphenated line breaks are NOT
re-joined here (it shifts line numbers); the stems are single words, so the cost is a rare miss.
A hit needs one family pattern AND an Obeid dose-model context within 500 characters (a bare
"threshold" or "HD" is everywhere in this repository; a first run with a looser context returned 463 files, most of them other papers). Hit class by the 260 characters around it:
CORR (a correction, narrowing or hedge is named there) or ASSERT (none is). The output of this
script is a census; whether an ASSERT line is false, superseded or standing text is read by hand.
Run from the repository root:  python3 ADV-728_scan.py > ADV-728_scan_output.tsv
"""
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

DASH = str.maketrans({"‐": "-", "‑": "-", "‒": "-", "–": "-", "—": "-", "−": "-"})
FAMILIES = {
    # F1 the shape claim and its wordings (English, Italian, short forms)
    "F1_shape": r"threshold|soglia|graded continuum|not a continuum|non un continuo|a gradino|gradino|"
                r"step[ -]?like|a step,? not|step not a gradient|all[- ]or[- ]none|cliff|switch[- ]like|"
                r"sliding along a curve|clearing a threshold",
    # F2 the guardrail against interpolation, and its inverse
    "F2_guardrail": r"lower,? safer dose|safer dose|lower dose would|refused by the data|refuses it|"
                    r"dose[- ]sparing|dose[- ]reduc|dose de-?escalat|interpolat|narrow(er)? therapeutic|"
                    r"therapeutic (index|window)|safety margin",
    # F3 the Figure 2 / low-dose outcome statements
    "F3_outcome": r"NO_RESCUE|rescue nothing|rescues nothing|no survivors|not rescued at all|does not rescue survival|"
                  r"low-dose arm does not survive|no rescue",
    # F4 the floor / minimum-effective-dose premise
    "F4_floor": r"\bfloor\b|minimum effective dose|minimal effective dose|fixes the floor|clearing the floor|"
                r"effective dose is known|no ceiling|floor and no ceiling",
    # F5 the numbers the 2026-11-20 note withdrew (no dose): last death ~90 d, plateau ~80 %, untreated end ~20 d
    "F5_numbers": r"~ ?90 ?(d|days)|about 90 days|~ ?80 ?%|approximately 80 ?%|from ~ ?20 to ~ ?90|~ ?20 to ~ ?90",
    # F6 localizing language that presupposes a threshold exists
    # F7 a vector-genome dose written as a number (any value) beside a rescue verdict: the paraphrase class a word list misses
    "F7_dosestring_outcome": r"\d(?:\.\d+)? ?[\u00d7x] ?10 ?(?:\^?1[01]|\u00b9[\u2070\u00b9]) ?(?:vg)?[^.\n]{0,160}(?:NO_RESCUE|NOT_RESCUED|rescue nothing|no survivors|not rescue|does not survive|extinct|dead by)"
                             r"|(?:NO_RESCUE|NOT_RESCUED|rescue nothing|no survivors|not rescue|does not survive|extinct|dead by)[^.\n]{0,160}\d(?:\.\d+)? ?[\u00d7x] ?10 ?(?:\^?1[01]|\u00b9[\u2070\u00b9]) ?(?:vg)?",
    "F6_localize": r"locali[sz]e the threshold|where the threshold|threshold (lies|sits)|just under HD|intermediate[- ]dose arm",
}
CTX = re.compile(r"Obeid|42422765|hSynI|AAV9-?[hH]?[A-Za-z]*WWOX|Wwox-null|CLAIM 011|C01_aav9|dose calibration|"
                 r"(low|high)[- ]dose arm|\bLD\b[^.]{0,120}\bHD\b|\bHD\b[^.]{0,120}\bLD\b|Fig(ure)? 3B|survival plateau", re.I)
CORR = re.compile(r"withdrawn|withdrawal|corrected|narrow|superseded|retract|no longer|cannot (be told|separate|distinguish|locate|tell)|"
                  r"two (dose )?(points|arms|doses) cannot|not supported|occurs (0 times|nowhere)|earlier wording|"
                  r"not established|is not located|unsupported|false of|NOT applied|was wrong|overshoot", re.I)
HIST = re.compile(r"(^|/)(advisor_pilot_\d+|locator_audits|session_evaluations|commit_candidates|checkpoint[^/]*|brainstorm[^/]*|"
                  r"reviews|orchestration_reviews|generation_[^/]*|[^/]*_20\d{6}[^/]*|[^/]*history[^/]*|snapshot[^/]*)(/|$)|20\d{6}", re.I)


def classify_path(p: str) -> str:
    if HIST.search(p):
        return "E_history_or_dated"
    if p.startswith("disease-models/wwox/registries/"):
        return "A_registries"
    if p.startswith("disease-models/wwox/analysis/data/") or "pathograph" in p or p.endswith(("join/cards.json", "join/queries.json")):
        return "C_derived"
    if "/view/" in p:
        return "C_derived"
    if p.startswith(("disease-models/wwox/analysis/", "disease-models/wwox/therapeutics/", "disease-models/wwox/meta/")):
        return "B_live_reasoning"
    if "/cards/" in p or "/needs/" in p or "/packets/" in p:
        return "D_cards_needs"
    if p.startswith(("framework/", "governance/", "roles/", "scripts/", ".claude/", ".github/")):
        return "F_framework_or_tooling"
    return "G_other"


def main() -> int:
    files = subprocess.run(["git", "ls-files", "-z"], capture_output=True, check=True).stdout.split(b"\0")
    comp = {k: re.compile(v, re.I) for k, v in FAMILIES.items()}
    rows = defaultdict(lambda: defaultdict(lambda: [0, 0, [], []]))  # path -> family -> [assert, corr, assert_lines, corr_lines]
    scanned = skipped = 0
    for raw in files:
        if not raw:
            continue
        path = raw.decode("utf-8", "replace")
        fp = Path(path)
        try:
            if fp.stat().st_size > 8_000_000 or fp.suffix.lower() in {".png", ".jpg", ".jpeg", ".pdf", ".zip", ".gz", ".xlsx", ".tif", ".tiff", ".svg", ".woff", ".woff2", ".ico"}:
                skipped += 1
                continue
            text = fp.read_text(encoding="utf-8", errors="strict").translate(DASH)
        except Exception:
            skipped += 1
            continue
        scanned += 1
        for fam, rx in comp.items():
            for m in rx.finditer(text):
                lo, hi = max(0, m.start() - 500), m.end() + 500
                if not CTX.search(text[lo:hi]):
                    continue
                near = text[max(0, m.start() - 260): m.end() + 260]
                line = text.count("\n", 0, m.start()) + 1
                slot = rows[path][fam]
                if CORR.search(near):
                    slot[1] += 1
                    if len(slot[3]) < 40:
                        slot[3].append(line)
                else:
                    slot[0] += 1
                    if len(slot[2]) < 40:
                        slot[2].append(line)
    print("path\tclass\tfamily\tassert\tcorr\tassert_lines\tcorr_lines")
    for path in sorted(rows):
        for fam in sorted(rows[path]):
            a, c, lines, clines = rows[path][fam]
            print(f"{path}\t{classify_path(path)}\t{fam}\t{a}\t{c}\t{','.join(map(str, lines))}\t{','.join(map(str, clines))}")
    print(f"# scanned={scanned} skipped={skipped} files_with_hits={len(rows)}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
