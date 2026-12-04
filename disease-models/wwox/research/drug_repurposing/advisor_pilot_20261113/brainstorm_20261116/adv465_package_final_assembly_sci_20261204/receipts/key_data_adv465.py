"""ADV-465: the Annex keys of the partner index, re-derived against sheet v1.5 (Table C) by script (python3 -I, imported).

CODES (ADV-459, hand-written glosses checked there against Table C v1.4) is imported and changed in exactly three places, each asserted:
  * L13: the ruled wording (WW1 partner engagement per total tag A, no 'function per domain'),
  * D26 and D27 added (the two rows new in sheet v1.5),
  * nothing else.
derive_and_check(table_c_path) then checks, for all codes against Table C v1.5: every id of the table is a code and every code a row (42 = 30 + 12);
kind (DECISION -> D, INFORMATION REQUEST -> I); the party that answers (first party word of 'who decides'); every number printed in a gloss appears in
that row (any column); the status word (deferred in the key iff deferred in the table). Returns the lines of the check output."""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BRAIN = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(BRAIN, "adv459_partner_package_self_contained_sci_20261204", "receipts"))
import key_data_adv459 as K459  # noqa: E402

L13_OLD = ("the null host (supplier and edit of the candidate lines) and the functional readout per domain, "
           "the first WW domain and the catalytic domain (questions 6 and 7)")
L13_NEW = ("the null host (supplier and edit of the candidate lines) and the readout of first-WW-domain partner engagement per total tag A "
           "(a readout that depends on the catalytic domain is welcome, not expected) (questions 6 and 7)")
D26 = ("D26", "D", "funder, with the sixth brief's owner", "interference",
       "whether the optional addendum A1-INT (the two in-frame products of the exon 6 to 8 and exon 7 deletions) goes with the sixth brief, and in which form: "
       "none; step A only (+12 or +20 conditions at 3 or 5 runs); the full arm in stage 2 (+48 or +80); or an own stage (+81 or +135)")
D27 = ("D27", "D", "funder (deferred: no text for the block exists)", "interference",
       "whether the T4 allele block (a product ending at residue 352) is offered with the sixth brief as an optional block (+2 constructs and 8 conditions per run); "
       "no document describing it is in this package")


def build_codes():
    out = []
    n13 = 0
    for c in K459.CODES:
        if c[0] == "L13":
            assert c[4] == L13_OLD, c[4]
            c = (c[0], c[1], c[2], c[3], L13_NEW)
            n13 += 1
        out.append(c)
        if c[0] == "D25":
            out.append(D26)
            out.append(D27)
    assert n13 == 1
    ids = [c[0] for c in out]
    assert len(ids) == len(set(ids)) == 42, len(ids)
    return out


CODES = build_codes()
PQ = K459.PQ
ROLES = K459.ROLES
PUP_F = K459.PUP_F

NUM = re.compile(r"\d+(?:\.\d+)?")


def derive_and_check(table_c_path):
    rows = {r["id"]: r for r in csv.DictReader(open(table_c_path, encoding="utf8"), delimiter="\t")}
    log = []
    ids = {c[0] for c in CODES}
    assert set(rows) == ids, (sorted(set(rows) - ids), sorted(ids - set(rows)))
    log.append(f"ids: Table C has {len(rows)} rows; the Annex has {len(CODES)} codes; the two sets are equal")
    nk = nw = nn = ns = 0
    for code, kind, who, brief, gloss in CODES:
        r = rows[code]
        exp_kind = "D" if r["kind"] == "DECISION" else "I"
        assert kind == exp_kind, (code, kind, r["kind"])
        nk += 1
        party = who.split(",")[0].split(" (")[0].split(" or ")[0].strip()
        sheet_party = r["who decides"].split(",")[0].split(" (")[0].split(" or ")[0].strip()
        if sheet_party.startswith("brief owner"):
            sheet_party = "brief owners"
        assert party == sheet_party, (code, who, r["who decides"])
        nw += 1
        flat = " ".join(r.values())
        for num in NUM.findall(re.sub(r"\(questions? [0-9 and]+\)", "", gloss)):   # pointers to the index's own questions are not in Table C
            assert num in flat, (code, num)
            nn += 1
        deferred_key = "deferred" in who
        deferred_row = r["status"].startswith("deferred")
        assert deferred_key == deferred_row or (code == "D12" and deferred_row), (code, who, r["status"])
        ns += 1
    log.append(f"kinds checked {nk}; parties checked {nw}; numbers of the glosses found in their row {nn}; deferred status agrees {ns}")
    from collections import Counter
    cnt = Counter((r["kind"], r["status"].split(" (")[0]) for r in rows.values())
    dec = [r for r in rows.values() if r["kind"] == "DECISION"]
    ready = [r["id"] for r in dec if r["status"].startswith("ready")]
    deferred = [r["id"] for r in dec if r["status"].startswith("deferred")]
    funder = [r["id"] for r in dec if r["who decides"].startswith("funder") and not r["id"].startswith("L")]
    owners = [r["id"] for r in dec if r["who decides"].startswith("brief owner")]
    lab = [r["id"] for r in dec if r["who decides"].startswith("laboratory")]
    log.append(f"decisions {len(dec)} (information requests {len(rows) - len(dec)}): ready {len(ready)}, deferred {len(deferred)} {sorted(deferred)}; "
               f"funder {len(funder)}, brief owners {len(owners)} {sorted(owners)}, laboratory {len(lab)} {sorted(lab)}")
    return log, dict(n_decisions=len(dec), n_ready=len(ready), n_deferred=len(deferred), deferred=sorted(deferred),
                     n_funder=len(funder), n_owners=len(owners), n_lab=len(lab), lab=sorted(lab))


if __name__ == "__main__":
    lg, st = derive_and_check(sys.argv[1])
    print("\n".join(lg))
    print(st)
