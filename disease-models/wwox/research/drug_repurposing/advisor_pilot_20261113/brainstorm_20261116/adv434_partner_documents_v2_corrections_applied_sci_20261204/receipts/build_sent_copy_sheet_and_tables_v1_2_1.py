#!/usr/bin/env python3
"""ADV-434, IDX-W14: build the sent copies of the sheet and Tables A and C (v1.2.1) from the v1.2 originals.

The originals are read, never written. Every replacement is named and asserted to hit exactly the
stated number of times; every other cell and line is copied verbatim. Table B has no listed item and
is copied as it is (version label only in the file name).
Usage: build_sent_copy_sheet_and_tables_v1_2_1.py <v1_2_dir> <out_dir>
"""
import os
import sys

SRC, OUT = sys.argv[1], sys.argv[2]


def rd(name):
    with open(os.path.join(SRC, name), encoding="utf-8") as f:
        return f.read()


def wr(name, text):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(text)


def rep(text, old, new, times=1):
    n = text.count(old)
    assert n == times, (old[:60], n, times)
    return text.replace(old, new)


log = []

# Table A
a = rd("TABLE_A_RESOURCES_V1_2.tsv")
a = rep(a, "not one of the four briefs;", "not one of the five briefs;")
log.append("TABLE A: 'not one of the four briefs' -> 'five briefs'")
a = rep(a, "v1.1 (ADV-402, R402:7-8, RNA:145): six open routes did not reach the vector sequence",
        "six open routes (R402:7-8) did not reach the vector sequence (the login is stated at RNA:145)")
log.append("TABLE A: 'six open routes' now cites R402:7-8 for the count and RNA:145 only for the login")
a = rep(a, " (receipts/recompute_v1_2_affected_totals.tsv, C5)", " (recomputed by script)")
log.append("TABLE A: internal receipt path removed")
wr("TABLE_A_RESOURCES_V1_2_1.tsv", a)

# Table B copied verbatim
wr("TABLE_B_SHARING_V1_2_1.tsv", rd("TABLE_B_SHARING_V1_2.tsv"))
log.append("TABLE B: copied verbatim")

# Table C
c = rd("TABLE_C_DECISIONS_V1_2.tsv")
c = rep(c, "\tblocks B1, B2, S2\t", "\tblocks the pup brief's Stage 2 groups B1, B2 and S2\t")
log.append("TABLE C: D7 'blocks B1, B2, S2' defined")
wr("TABLE_C_DECISIONS_V1_2_1.tsv", c)

# Sheet
s = rd("JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_2.md")
lines = s.split("\n")
assert lines[0].startswith("# Joint resource plan and funder decision sheet, version 1.2:")
lines[0] = "# Joint resource plan and funder decision sheet, version 1.2.1 (sent copy of version 1.2): five collaborator briefs (2026-12-04)"
assert lines[2].startswith("Hypothesis level. Mouse-line, allele-class")
lines[2] = ("Hypothesis level. Mouse-line, allele-class and cell-culture questions; nothing here is medical advice; no individual-level detail; "
            "no dose, regimen, titre, concentration or exposure figure of any compound or vector. This is the sent copy (version 1.2.1) of "
            "version 1.2 of the programme's joint resource plan: every number and decision is that of version 1.2; internal file paths, "
            "receipts and prediction files were removed and the terms below defined. Source keys: RNA, SLC, ADD, PUP, MYE, REP, S398 and S403 "
            "are the briefs, addendum and design-options sheets named in the partner index (`KEY:n` is line n of that file; REP is the "
            "replacement brief, sha-256 `5ff62b83c16e1edd460527d6bbc1b5867217cadbb9db207dd79a5cde8647f1de`); R393, R402 and R405 are three "
            "programme notes available on request; labels of the form ADV-nnn, here and in the tables, number the programme's internal notes "
            "and may be ignored. **Recomputed** means a script re-derived the total from the briefs' planning values; "
            "anything not so marked is **inference**. Tables: Table A (resources), Table B (sharing) and Table C (decisions), sent with this sheet "
            "as `TABLE_A_RESOURCES_V1_2_1.tsv`, `TABLE_B_SHARING_V1_2_1.tsv` and `TABLE_C_DECISIONS_V1_2_1.tsv`. Partner-facing page: "
            "`PARTNER_INDEX_V3_1_20261204.md`.")
log.append("SHEET: title and header paragraph replaced (internal paths, receipts, prediction files, other versions removed)")
s = "\n".join(lines)
s = rep(s, "## 0. What changed from v1.1 (read first)",
        "## 0. What changed from earlier internal versions (may be skipped: the sheet is complete without it)")
log.append("SHEET: section 0 heading says it may be skipped")
s = rep(s, "As v1.1 (class L and H; mode G and R; Q1 to Q6, O1 to O7; counted, scheduled and spare; terminal), plus:",
        "Viral vector class L and H (two vector preparations, H about twice L, ratio only); mode G and R (genotype known or not known before injection); "
        "Q1 to Q6 and O1 to O7 (the questions and outcomes numbered in the replacement brief); counted, scheduled and spare animals (counted are analysed, "
        "scheduled are picked before any result, a spare is one extra that is analysed if harvested alive); terminal (every animal is harvested); plus:")
log.append("SHEET: B.3 vocabulary defined in place of 'as v1.1'")
# remove section B.4 (internal blind-read record) and the internal Validation rule
i4 = s.index("## B.4 Blind read of the partner index (version 3)")
iv = s.index("## Validation rule (research decision only)")
il = s.index("## Limits")
assert i4 < iv < il
s = s[:i4] + s[il:]
log.append("SHEET: sections B.4 and Validation rule removed from the sent copy (internal records)")
wr("JOINT_RESOURCE_PLAN_AND_DECISION_SHEET_V1_2_1.md", s)

wr("build_sent_copy_log.txt", "\n".join(log) + "\n")
print("\n".join(log))
