#!/usr/bin/env python3
"""Does a queue entry's "still open" text agree with the receipt ledger? Print only; refuses nothing.

ADV-822, 2026-12-22. `manifest_queue_id_crosscheck.py` asks whether an `FT-NNN` identifier resolves and belongs
to the paper. This asks the other question: an entry whose heading or status line says the paper is not read,
or the work is open, while the ledger holds an ACTIVE complete read for the paper it is about. FT-067 headed
"NOT READ" over its own "READ AND CLOSED" and three receipts; FT-072 said "open" and "retrieve Table S8" after
a complete read with the supplement read. Both were found by someone reading for another purpose.

What it does: for each `## FT-NNN` entry, (1) take the subject PMIDs (the heading, else the `Paper:` or
`Papers:` line, else the first PMID in the entry, marked "inferred"); (2) collect "open" text from the heading
and from `Current status` / `Status` lines (not `Next action`, which says what to do, not what is true); (3) look up active complete receipts for the subject; (4) skip
an entry that already carries a SUPERSEDED pointer in its first lines. What it prints is a list to look at.

What it does NOT do, and the list is why it prints and does not block:
- It cannot tell that an entry's "open" is about something other than the paper. `FT-175` and `FT-176` are
  about "the eight gene-direct references left open", a paper that IS read, and they are listed.
- An entry about several papers is judged on its first; an entry that names no PMID in its head is "inferred".
- It checks no date, so a receipt written after the entry (the usual case) and one written before are the same.
- The words are a list, in two languages; an entry saying it another way is not seen.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

QUEUE = "disease-models/{disease}/research/full_text_queue_current.md"
LEDGER = "disease-models/{disease}/registries/fulltext_read_receipts.jsonl"
ENTRY = re.compile(r"(?m)^## (FT-\d+)\b[^\n]*")
PMID = re.compile(r"\bPMID\s*[:#]?\s*(\d{6,9})\b")
OPEN = re.compile(r"⬜|not read|never read|non letto|\bopen\b|\baperto\b|not started|to be read|da leggere", re.I)
STATUS_LINE = re.compile(r"(?im)^.*(?:current status|\*\*status)[^\n]*$")
PAPER_LINE = re.compile(r"(?im)^\*\*Papers?:\*\*[^\n]*(?:\n(?!\n)[^\n]*)?")
POINTER_WINDOW = 1200


def split_entries(text: str) -> list[tuple[str, str]]:
    marks = [(m.group(1), m.start()) for m in ENTRY.finditer(text)]
    out = []
    for index, (name, start) in enumerate(marks):
        end = marks[index + 1][1] if index + 1 < len(marks) else len(text)
        nxt = re.search(r"(?m)^## (?!FT-)", text[start + 5:end])
        out.append((name, text[start:start + 5 + nxt.start()] if nxt else text[start:end]))
    return out


def subject(body: str) -> tuple[list[str], bool]:
    head = body.splitlines()[0]
    found = PMID.findall(head)
    if found:
        # The first PMID is the entry's own paper; a later one in the heading is its parent or a comparator
        # (FT-075: "PMID 18931939 ... multi-hop debt from PMID 20530675").
        return found[:1], False
    line = PAPER_LINE.search(body)
    if line and PMID.findall(line.group(0)):
        return PMID.findall(line.group(0)), False
    inferred = PMID.findall(body)
    return inferred[:1], True


def open_text(body: str) -> list[str]:
    heading = body.splitlines()[0]
    lines = [heading] + STATUS_LINE.findall(body)
    return [line.strip()[:200] for line in lines if OPEN.search(line)]


def examine(text: str, complete_by_pmid: dict[str, list[str]]) -> list[dict]:
    rows = []
    for name, body in split_entries(text):
        if "SUPERSEDED" in body[:POINTER_WINDOW]:
            continue
        pmids, inferred = subject(body)
        said = open_text(body)
        hits = [(p, complete_by_pmid[p]) for p in pmids if p in complete_by_pmid]
        if said and hits:
            rows.append({"entry": name, "pmid": hits[0][0], "receipts": hits[0][1], "inferred": inferred,
                         "said": said[:2], "others": [p for p in pmids if p != hits[0][0]]})
    return rows


def complete_reads(root: Path, disease: str) -> dict[str, list[str]]:
    import fulltext_receipts as ft
    events = ft.load_ledger(root / LEDGER.format(disease=disease))
    out: dict[str, list[str]] = {}
    for receipt in ft.active_receipts(events):
        if receipt.get("evidence_depth") == "complete_fulltext_read":
            out.setdefault(str((receipt.get("study_id") or {}).get("pmid") or ""), []).append(receipt["event_id"])
    out.pop("", None)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=str(HERE.parent.parent))
    parser.add_argument("--disease", default="wwox")
    args = parser.parse_args()
    root = Path(args.root)
    queue = root / QUEUE.format(disease=args.disease)
    text = queue.read_text(encoding="utf-8")
    rows = examine(text, complete_reads(root, args.disease))
    total = len(split_entries(text))
    for row in rows:
        mark = " (PMID inferred)" if row["inferred"] else ""
        more = f"; also names {', '.join(row['others'])}" if row["others"] else ""
        print(f"[QUEUE STATUS] {row['entry']} PMID {row['pmid']}{mark}: says {row['said'][0]!r}; "
              f"active complete read: {', '.join(row['receipts'][:3])}{more}")
    print(f"[QUEUE STATUS] {len(rows)} of {total} entries to look at. Print only: an entry may be open about "
          "something else (references, a supplement), and one that carries a SUPERSEDED pointer is skipped.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
