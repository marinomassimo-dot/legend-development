#!/usr/bin/env python3
"""ADV-426 (SCI, 2026-12-04): build TABLE_A/B/C v1.2 from the v1.1 tables by named edits.
Usage: python3 -I build_tables_v1_2.py <adv418_folder> <out_folder>
Every cell not named below is copied verbatim from v1.1 (v1.1 files stay unedited). Each edit asserts that
its anchor text exists, so a changed v1.1 file stops the build instead of passing silently."""
import csv
import sys
from pathlib import Path

src, out = Path(sys.argv[1]), Path(sys.argv[2])


def load(name):
    with open(src / name, newline="") as f:
        r = list(csv.reader(f, delimiter="\t"))
    return r[0], r[1:]


def save(name, header, rows):
    with open(out / name, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def sub(cell, old, new):
    assert old in cell, f"anchor missing: {old[:60]}"
    return cell.replace(old, new, 1)


# ============================== TABLE A ==========================================================
h, rows = load("TABLE_A_RESOURCES_V1_1.tsv")
col = {c: i for i, c in enumerate(h)}
for r in rows:
    key = r[0]
    t = col["totals_as_stated"]
    if key.startswith("Slice rank 2"):
        r[t] = sub(r[t], "v1.1 correction: 19 is not the reference size once the AMPAR arm is sized by the rate rule (S403:30-32).",
                   "v1.1 correction kept: 19 is the E1-only sizing (existing budget), not the reference size once the AMPAR arm is sized by the rate rule (S403:30-32).")
        r[t] = sub(r[t], "Counts are knockout slices only; control animals are not in any table (inference)",
                   "Counts are knockout slices only; wild-type control slices are not priced in any brief or sheet (inference; partner question PQ2). v1.2: the 33 assumes a within-animal correlation of 0.5 (27 animals at 0); 43 and 58 carry that and an assumed-normal verified share. "
                   "Litters (knockouts only; mouse): 19, 33, 43, 58 animals need 11, 19, 25, 34 litters at the 1/4 cross and 22, 38, 50, 67 at the 1/8 cross (receipts/recompute_v1_2_affected_totals.tsv, C5). 1.75 slices per animal (SLC:149) and 1.75 knockouts per litter (PUP:62) are two different quantities that happen to coincide")
    if key.startswith("Pup rank 3"):
        r[t] = sub(r[t], "is 0.25, 0.47, 0.63, 0.74, 0.82 at 8, 12, 16, 20, 24 per arm (not 0.86 at 20)",
                   "is 0.25, 0.47, 0.63, 0.74, 0.82 at 8, 12, 16, 20, 24 per arm if the pilot SD is independent of the final sample (the ADV-398 model; 0.16, 0.47, 0.65, 0.77, 0.84 with the 10 pilot animals inside the final sample, as PUP:116 designs it; ADV-420 Monte Carlo) (not 0.86 at 20; the superseded figures stand at PUP:123 and PUP:195)")
        r[t] = sub(r[t], "Stage 2 (null): 24 knockouts + 20 controls = 44 animals, 53-68 litters at 6.5-5.1 percent knockout frequency, 18 at 19.5 percent.",
                   "Stage 2 (null): 24 knockouts + 20 controls = 44 animals, 53-68 litters at 6.5-5.1 percent knockout frequency (pups genotyped at P5-P12), 18 at 19.5 percent (a different null line, genotyped at day 3); these are the pup brief's own ranges and are not to be added to another brief's litters unless one frequency is stated for the shared line (D21).")
    if key.startswith("Myelin Stage 1"):
        r[t] = sub(r[t], "24 counted animals from 8 litters, +8 sentinels = 32 (new sum)",
                   "24 counted animals from 8 litters, +8 sentinels (not counted) = 32 scheduled (new sum)")
    if key.startswith("Replacement time course"):
        r[t] = sub(r[t], "64 counted animals (T-L 20, T-H 20, W 15, N 9; 70 with the optional Sham arm), 53 scheduled nulls (68 scheduled animals with the 15 wild types)",
                   "64 counted animals (T-L 20, T-H 20, W 15, N 9; 70 with the optional Sham arm), 53 scheduled nulls (68 scheduled animals with the 15 wild types; the 4 spares are analysed if harvested alive, REP:160, so 64 is the minimum counted)")
        r[t] = sub(r[t], "31 litters if the genotype is known before injection (mode G) or 34 (mode R);",
                   "31 litters if the genotype is known before injection (mode G) or 34 (mode R), both at the planning value of one quarter null at P0-P1 (at another null frequency the litters scale with 1 over that frequency);")
save("TABLE_A_RESOURCES_V1_2.tsv", h, rows)

# ============================== TABLE B ==========================================================
h, rows = load("TABLE_B_SHARING_V1_1.tsv")
h = h + ["counts_as (v1.2)"]
col = {c: i for i, c in enumerate(h)}
V, O, K = col["verdict"], col["rejecting or keeping observation (source)"], col["what it risks"]
saves = col["what it would save"]
counts = {}
for r in rows:
    r.append("")
    i = r[0]
    if i in ("SC4b", "SC5", "SC6", "SC8b", "SC16"):
        r[-1] = "share that saves something"
    elif i == "SC15":
        r[-1] = "same share as SC4b (extended to a third brief)"
    elif i == "SC13":
        r[-1] = "coordination note (net cost in litters)"
    elif i == "SC14":
        r[-1] = "share that saves something (conditional)"
    else:
        r[-1] = "rejected"
    if i == "SC5":
        r[K] = sub(r[K], "so pup Stage 1 litters double from 23 to 46 (new number)",
                   "so pup Stage 1 litters double from 23 to 46 (new number) and the slice side adds its own litters: 19, 33, 43, 58 animals need 11, 19, 25, 34 litters at the 1/4 cross and 22, 38, 50, 67 at the 1/8 cross, so a shared colony at the 1/8 cross needs 68 to 113 litters (34 to 57 at the 1/4 cross); 1.75 is slices per animal in the slice brief and knockouts per litter in the pup brief, two different quantities")
    if i == "SC13":
        r[K] = sub(r[K], "53 to 68 litters (PUP:62) plus 31 to 34 (REP:161) is 84 to 102 litters, a sum and not a saving;",
                   "litters add and nothing is saved: with ONE null frequency for both lines the two briefs need 45 litters at 1/4, 170 at 6.5 percent, 217 at 5.1 percent and 57 at 19.5 percent (mode G; the v1.1 range of 84 to 102 added two frequencies, 6.5 or 5.1 percent for the pup line and 1/4 for the replacement line, and is withdrawn);")
        r[V] = "KEEP as a coordination note, CONDITIONAL (D21); not counted as a saving"
        r[O] = sub(r[O], "exists only if the null Stage 2 is bought (D7) and the two order sheets name one line and background;",
                   "exists only if the null Stage 2 is bought (D7) and the two order sheets name one line and background and one null frequency (returned question 1: partner question PQ1, not answerable from the briefs);")
    if i == "SC14":
        r[V] = "KEEP, CONDITIONAL on D7 (and on PQ3)"
        r[O] = ("REP:241 says the P20 and P30 floor 'rests on stored null material of an earlier age' and the pup archive is the only older null material in the programme (PUP:78: right-hemisphere remnant, hippocampus and cerebellum, priority 4, P7 and P17 nulls; two of the five replacement regions). "
                "Limits: the replacement brief's own N arm already holds untreated nulls to P15 (REP:78-81), so P17 adds two days, not P20 or P30; the remnant is stored undissected ('hippocampus, cerebellum, rest', PUP:78) while REP:92-103 reads landmark-dissected regions on a standard curve; harvest rules differ (PUP:97 against REP:96-101). Frozen tissue, no animal added or counted twice. If D7 is bought, add 'stored null lysate of the nearest older age' to L9 as an option; whether the remnant can serve is partner question PQ3. (ADV-420 C2 accepted with these limits.)")
        r[K] = r[K]
    if i == "SC15":
        r[O] = sub(r[O], "extends SC4b to a third brief", "extends SC4b to a third brief: counted once with SC4b")
save("TABLE_B_SHARING_V1_2.tsv", h, rows)
assert sum(1 for r in rows if r[-1] == "rejected") == 14
assert sum(1 for r in rows if r[-1] != "rejected") == 8

# ============================== TABLE C ==========================================================
h, rows = load("TABLE_C_DECISIONS_V1_1.tsv")
col = {c: i for i, c in enumerate(h)}
byid = {r[0]: r for r in rows}
WHO, DEC, OPT, SRC, BLK = (col["who decides"], col["decision"], col["options as the briefs define them (cost in animals, litters, slices, preparations)"], col["source"], col["blocks which first experiment"])
new_h = ["id", "kind", "status", "who decides", "decision", "options as the briefs define them (cost in animals, litters, slices, preparations)", "source", "blocks which first experiment", "v1.2 note"]

INFO = {"D1": "an order-sheet content list, no two live options", "D17": "an order-sheet content list, no two live options",
        "L1": "a parameter the laboratory reports", "L3": "a measurement the laboratory reports", "L4": "duplicate of D5 (cross-reference only)",
        "L5": "a work list", "L6": "a pointer to the myelin laboratory items (MYE:175); the one real choice inside it, pup or dam route (8 against 24 litters), is part of the options of the first myelin decision D2 and of the laboratory's order of work",
        "L8": "a number the laboratory reports", "L11": "a to-do list"}
DEFERRED = {"D9": "decidable only after the block-curve pilot", "D12": "optional, blocks nothing, ADV fallback keeps it optional", "D15": "later stages, read only after Stage 1"}
notes = {}
# edits to cell text
r = byid["D3"]; r[OPT] = sub(r[OPT], "8 per arm = 76 animals / 23 litters (brief)", "A1 and A2 only (D6 prices the block-table cells): 8 per arm = 76 animals / 23 litters (brief)")
r = byid["D4"]; r[OPT] = sub(r[OPT], "the realised power at a margin of 1.0 SD is 0.74 at 20 per arm and 24 per arm are needed for 0.80",
                             "the realised chance of showing equivalence at a margin of 1.0 SD and zero true difference is 0.25, 0.47, 0.63, 0.74, 0.82 at 8, 12, 16, 20, 24 per arm if the pilot SD is independent of the final sample (the ADV-398 model; 0.16, 0.47, 0.65, 0.77, 0.84 with the 10 pilot animals inside the final sample, PUP:116), and 24 per arm are needed for 0.80 in both")
r[SRC] = r[SRC] + "; PUP:116,123,195,220 (superseded figures at PUP:123 and PUP:195)"
r = byid["D5"]; r[OPT] = sub(r[OPT], "These 16 animals are inside the 76 of Stage 1 (inference: not additional)", "These 16 animals are inside the 76 of Stage 1 (CONFIRMED, PUP:62: Stage 1 is A1 to A4 plus S1; the sizing sheet's 'extra animals' means beyond A1 to A3)")
r = byid["D6"]; r[OPT] = sub(r[OPT], "rows 3 and 5 reachable at 20 to 24 per cell",
                             "rows 3 and 5 reachable at 20 to 24 per cell; cost (mouse, 1/4 cross): at 20 per cell 148 animals, 76 knockouts, 44 litters; at 24 per cell 172 animals, 88 knockouts, 51 litters (the cells need A1, A2 and A4, PUP:128; A3 16 and S1 12 unchanged; D3 prices A1 and A2 only)")
r[SRC] = r[SRC] + "; PUP:62,128"
r = byid["D7"]; r[OPT] = sub(r[OPT], "18 to 68 litters;", "18 to 68 litters at the pup line's own printed frequencies (19.5 to 5.1 percent; one frequency decides which, and the same frequency decides D21);")
r = byid["D8"]; r[OPT] = sub(r[OPT], "v1.1: tier 1 is 19 animals only under the existing E1 rule, 33 with the rate rule, 43 at verified share 0.68",
                             "v1.1: tier 1 is 19 animals only under the existing E1 rule (the E1-only sizing), 33 with the rate rule (assumes a within-animal correlation of 0.5; 27 at 0), 43 at verified share 0.68 and 58 at 0.45 (both also at 0.5, share assumed normal)")
r = byid["D14"]; r[OPT] = sub(r[OPT], "46 litters for pup Stage 1, new number); or two separate colonies",
                              "46 litters for pup Stage 1, new number; slice side 11, 19, 25, 34 litters for 19, 33, 43, 58 animals at the 1/4 cross and 22, 38, 50, 67 at the 1/8 cross; shared colony 68 to 113 litters at the 1/8 cross, 34 to 57 at the 1/4 cross; at the 1/8 cross Cre-positive wild-type littermates are as frequent as knockouts, so no extra litters are needed for wild-type slices up to the knockout number: inference; whether the slice Stage 1 needs wild-type slices at all is PQ2); or two separate colonies")
r = byid["D21"]
r[DEC] = "one null line, background and null frequency for the replacement brief and the pup null Stage 2, if both run (SC13): source, background, the null share the laboratory reports at P0-P1 and at P5-P12, and breeding capacity"
r[OPT] = ("litters at ONE frequency for both (mode G): 45 at 1/4, 57 at 19.5 percent, 170 at 6.5 percent, 217 at 5.1 percent; the replacement brief alone 31 (34 at 10 percent loss before harvest, 38 at 20 percent, REP:161); the replacement brief's line is named only by its order sheet. "
          "The v1.1 range '84 to 102' added two null frequencies and is withdrawn; the sheet's two planning bases are not additive until one frequency is stated. If the 5.1 to 6.5 percent is a survivor share at P5-P12 and the share at birth is 1/4, 74 to 80 percent of nulls are lost before P5, against the 10 to 20 percent loss before harvest the replacement brief prices (inference, premise 'same line' open: PQ1)")
r = byid["L9"]; r[OPT] = "option added by SC14 if D7 is bought: a stored null lysate of the nearest older age (PQ3)"
# splits
L2, L10 = byid["L2"], byid["L10"]
L2a = ["L2a", "laboratory", "slice: last step against group plateau for B in non-washable arms (window length and stabilisation time are parameters, folded here)", "last step costs rig time only (+17 percent for Stage 1, no extra slice or animal) and keeps the same-slice definition; the group plateau saves the window and loses that definition", L2[SRC], "design of every non-washable slice arm"]
L2b = ["L2b", "laboratory", "slice: slices per animal per arm", "several slices per animal per arm (clustering, the design effect) or one slice per animal per arm (no clustering term, 24 to 45 animals instead of 14 to 26)", L2[SRC], "animal count of every slice arm"]
L10a = ["L10a", "laboratory", "replacement: mode G (genotype known before injection) or mode R", "31 litters (mode G) against 34 (mode R)", L10[SRC], "blocks the first injected pup"]
L10b = ["L10b", "laboratory", "replacement: the optional Sham arm (the P20 null group, the cerebellar split, antibodies and blot format are laboratory format choices, folded here)", "6 more animals with Sham (70 counted); the P20 null group is extra and not counted", L10[SRC], "none for the pilot"]
rows = [r for r in rows if r[0] not in ("L2", "L10")] + [L2a, L2b, L10a, L10b]

out_rows = []
for r in rows:
    i = r[0]
    # normalise to the 6 original columns
    base = r[:6]
    kind = "INFORMATION REQUEST" if i in INFO else "DECISION"
    status = "information to report" if i in INFO else ("deferred: " + DEFERRED[i] if i in DEFERRED else "ready to decide")
    note = INFO.get(i, "")
    if i in ("L2a", "L2b"):
        note = "split from L2 (ADV-420 C9)"
    if i in ("L10a", "L10b"):
        note = "split from L10 (ADV-420 C9)"
    if i == "D6":
        note = "cost added (ADV-420 C4)"
    if i == "D21":
        note = "rewritten (ADV-420 C1)"
    if i == "D14":
        note = "slice litters added (ADV-420 C5)"
    if i in ("D4", "D8", "D5"):
        note = "label or model added (ADV-420 C8, C7, C11)"
    who = base[1]
    out_rows.append([i, kind, status, who, base[2], base[3], base[4], base[5], note])


def group(w):
    return 0 if w.startswith("funder") else (1 if w.startswith("brief owner") else 2)


def num(i):
    import re
    m = re.match(r"([DL])(\d+)([a-z]?)", i)
    return (m.group(1), int(m.group(2)), m.group(3))


out_rows.sort(key=lambda r: (group(r[3]), 0 if r[1] == "DECISION" else 1, num(r[0])[0], num(r[0])[1], num(r[0])[2]))
save("TABLE_C_DECISIONS_V1_2.tsv", new_h, out_rows)
dec = [r for r in out_rows if r[1] == "DECISION"]
print("decisions", len(dec), "information requests", len(out_rows) - len(dec))
from collections import Counter
print("decisions by owner", Counter(group(r[3]) for r in dec), "ready to decide", sum(1 for r in dec if r[2] == "ready to decide"))
print("info by owner", Counter(group(r[3]) for r in out_rows if r[1] != "DECISION"))
