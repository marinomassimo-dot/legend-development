#!/usr/bin/env python3
"""Build TABLE_A / TABLE_B / TABLE_C v1.3 from the v1.2.1 tables (left unedited) and the recompute output.

Run after recompute_adv441.py (reads recompute_output_adv441.json). Sent-copy style: no internal paths in
the cells. Usage: python3 -I build_tables_v1_3.py
"""
import csv
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
SRC = os.path.join(os.path.dirname(OUT), "adv434_partner_documents_v2_corrections_applied_sci_20261204")
rc = json.load(open(os.path.join(HERE, "recompute_output_adv441.json")))


def read(name):
    with open(os.path.join(SRC, name), newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def write(name, rows, cols):
    with open(os.path.join(OUT, name), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", lineterminator="\n", extrasaction="raise")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})


R0 = rc["replacement"]["R0 brief as printed"]
R1 = rc["replacement"]["R1 + T-H-late, two harvests, P20 null group counted (A on grid)"]
R2 = rc["replacement"]["R2 + T-H-late, one harvest, no P20 null group"]
R3 = rc["replacement"]["R3 + T-H-late, one harvest, P20 null group kept"]
R4 = rc["replacement"]["R4 + T-H-late, two harvests off the age grid (two new ages)"]
R5 = rc["replacement"]["R5 = R1 + optional vehicle-injected null group at A (4 + 1 spare)"]
INT = rc["interference"]
SH0 = rc["shared_null_line_modeG"]["replacement without arm (53 nulls)"]
SH1 = rc["shared_null_line_modeG"]["replacement with arm R1 (66 nulls)"]
RNA4, RNA5 = rc["rna_addendum"]["4 lines"], rc["rna_addendum"]["5 lines"]

# ------------------------------------------------------------------ TABLE A
A = read("TABLE_A_RESOURCES_V1_2_1.tsv")
cols_a = list(A[0].keys()) + ["v1.2.1 value (comparison)", "v1.3 change"]
for r in A:
    r["v1.2.1 value (comparison)"] = "as in v1.2.1"
    r["v1.3 change"] = "none"

for r in A:
    if r["brief"].startswith("RNA rank 1"):
        r["v1.2.1 value (comparison)"] = ("78 preparations at two hosts (39 at one host); the optional addendum appeared only in the index "
                                           "(51 or 63, at most 99 or 111)")
        r["totals_as_stated"] += (
            "; OPTIONAL ADDENDUM (the endogenous allele in an edited neural line, with a decay arm; a separate text, version 2 with dated rulings, "
            f"not needed for the 13 constructs): {RNA4['with_gate0']} preparations with four lines or {RNA5['with_gate0']} with five (lines x two routes x "
            "two conditions x 3 preparations, plus 3 preparations of the untreated parent: gate 0, included); up to "
            f"{RNA4['with_extension_up_to']} or {RNA5['with_extension_up_to']} if undecided calls are extended (the largest extension, 48, assumes no shared new parent set; "
            f"36 if one is shared: {RNA4['with_extension_shared_sets']} or {RNA5['with_extension_shared_sets']}); MORE if an added clone is needed: a third clone and a second "
            f"mock-edited clone add up to 48 (five lines {RNA5['plus_third_and_second_mock_clone']}, the addendum's 159), and a third clone that itself needs an extension adds up to 24 more "
            f"(five lines {RNA5['plus_third_clone_also_extended']}; the four-line values {RNA4['plus_third_and_second_mock_clone']} and {RNA4['plus_third_clone_also_extended']} are inference by the same arithmetic). "
            "159 and 'at most 99 or 111' are NOT ceilings (dated ruling of 2026-12-04 on the addendum and on the index)"
        )
        r["source"] += "; addendum v2 and its second reader's recount (the addendum is a separate document, sent on request)"
        r["recomputed"] += ("; addendum structure re-derived by script (3 + 2 x lines x 6; extension 48 or 36; clones 24 + 24): every stated value reproduced, "
                            "the four-line extrapolations are inference")
        r["v1.3 change"] = "addendum row added; ceiling language replaced (159 and 'at most 99 or 111' are not upper bounds)"
    if r["brief"].startswith("Replacement time course"):
        r["v1.2.1 value (comparison)"] = ("64 counted (70 with Sham); 53 scheduled nulls, 68 scheduled animals (15 wild types); 31 litters mode G, 34 mode R; "
                                           "34 or 38 litters at 10 or 20 percent loss in mode G")
        r["preparation"] += ("; ADDENDUM A1 (optional, gated): arm T-H-late, class H only, same bilateral ICV route, injected at a laboratory-chosen age A after "
                             "the first sign documented in its own untreated nulls, harvested 5 and 10 days after injection (4 counted + 1 spare per group); gate G0 "
                             "fixes the label (POST-ONSET, LATE or GATE FAILED); the delivery route is a recorded field of every arm (R1 to R4 are questions to the laboratory)")
        r["totals_as_stated"] = (
            f"WITHOUT the arm (the brief as printed; also the result if G0 fails or ICV is not feasible at A): {R0['counted']} counted animals "
            f"({R0['counted_with_sham']} with the optional Sham arm), {R0['sched_null']} scheduled nulls, {R0['scheduled_plan_convention']} scheduled animals "
            f"(counted plus the 4 spares, which are analysed if harvested alive), {R0['litters_G']} litters in mode G or {R0['litters_R']} in mode R at one quarter null at P0-P1 "
            f"({R0['G_loss10']} or {R0['G_loss20']} litters at 10 or 20 percent loss in mode G). WITH the arm (two harvests, A on the brief's age grid, the P20 null group counted): "
            f"**{R1['counted']} counted** ({R1['counted_with_sham']} with Sham), **{R1['sched_null']} scheduled nulls, {R1['scheduled_plan_convention']} scheduled**, "
            f"**{R1['litters_G']} litters in mode G and {R1['litters_R']} in mode R** ({R1['G_loss10']} and {R1['G_loss20']} at 10 and 20 percent loss, mode G). "
            f"Variants: one harvest without the P20 null group {R2['counted']} / {R2['sched_null']} nulls / {R2['scheduled_plan_convention']} scheduled / {R2['litters_G']} and {R2['litters_R']} litters; "
            f"one harvest with the P20 null group {R3['counted']} / {R3['sched_null']} / {R3['scheduled_plan_convention']} / {R3['litters_G']} and {R3['litters_R']}; two harvests off the age grid "
            f"{R4['counted']} / {R4['sched_null']} / {R4['scheduled_plan_convention']} / {R4['litters_G']} and {R4['litters_R']}; the optional vehicle-injected null group at A (4 + 1 spare) adds "
            f"{R5['counted'] - R1['counted']} counted, {R5['sched_null'] - R1['sched_null']} scheduled nulls ({R5['counted']} / {R5['sched_null']} / {R5['scheduled_plan_convention']} / {R5['litters_G']} and {R5['litters_R']} litters). "
            "Litters scale with 1 over the null share. The late-arm nulls are left uninjected at birth (an extension of mode G); in mode R the uninjected pool grows from 60 to 88 pups. "
            f"If the laboratory has no untreated-null record, an observation step of 6 untreated nulls followed daily is outside the counted animals ({rc['gate_outcomes']['observation step if no untreated-null record (outside the counted animals)']['litters_G']} litters; "
            f"{rc['gate_outcomes']['observation step if no untreated-null record (outside the counted animals)']['litters_G_loss20']} at 20 percent loss). Pilot first fill 16 animals; extension to 6 per group 84 counted / 42 or 46 litters, to 8 per group 104 / 54 or 57 "
            "(brief rows, with the arm not extended); class-finding animals are outside the counts; no variance of the preparation is held"
        )
        r["source"] += "; A1:15,17,25-31,82-85,116,134-143"
        r["recomputed"] = ("MATCH to the brief's printed rows (one printed 0.65 is 0.6551). v1.3: every number above re-derived by script from the brief's rules and the addendum's "
                           "design, before the earlier scripts were read; the addendum's delta rows (75, 66, 38, 38; 68, 58, 34, 34; 71, 61, 35, 35; 84, 69, 40, 40; 42 and 48 at loss; 81 scheduled) reproduced with 0 differences")
        r["earliest_time_as_stated"] += ("; the arm adds a gate: G0 (sign day and survival from the laboratory's own untreated nulls, injection age A, route at A) is closed before the first late-arm animal; "
                                         "the whole-body null may have no post-onset window (the gate decides; GATE FAILED is a possible result, then the brief goes without the arm)")
        r["label"] = ("UNCONFIRMED (structure only); the arm is optional and gated (feasibility UNCONFIRMED; no laboratory committed); "
                      "no live null strain is stated for the catalogue allele; breeding capacity for 31 to 38 litters UNCONFIRMED")
        r["v1.3 change"] = "arm and route record added; counted 64 to 75, scheduled 68 to 81, litters G 31 to 38 and R 34 to 38 if carried; unchanged if the gate fails"

A.append(dict(
    brief="Variant interference test (sixth brief, no rank in the sources read)",
    preparation=("human cells only: a WWOX-null human host (candidates not verified), a wild-type species with tag A and a variant species with tag B (P47T first, then G372R and "
                 "Q230P), dual-tag calibrator, controls (catalytic-dead construct D, unrelated protein U, reduction series, candidate interference controls); variant-to-wild-type ratios 1:8, 1:2, 1:1, 3:1 read in the lysate"),
    totals_as_stated=("0 animals; unit = independent run (wells are never replicates); about 16 constructs. Qualification with no variant: 4 runs x 12 conditions = 48 conditions, "
                      "after a one-off titration (5 wild-type input levels x 3 harvest times, not in the sums). P47T stage: 19 conditions per run x k runs; second stage (G372R and Q230P together): 27 per run x k; "
                      "k fixed per stage after qualification from the measured spread (floor 3). Conditions after qualification / with qualification / independent runs / wells at two per condition: "
                      + "; ".join(f"k = {INT[f'k={k}']['k']}: {INT[f'k={k}']['after_qualification']} / {INT[f'k={k}']['total_conditions']} / {INT[f'k={k}']['independent_runs']} / {INT[f'k={k}']['wells_at_two_per_condition']}" for k in (3, 4, 5, 6, 8))
                      + ". A whole-allele EQUIVALENT (20 rows) at M = 0.80 is likely only from k = 4 (planning SD 0.08) or 5 (0.10) or 8 (0.12); at k = 3 a GO is unlikely (product of row reaches 0.70 at SD 0.06, 0.13 at 0.08; independence assumed)"),
    source="INT:75-79,139-149,194,198,222",
    recomputed=("counts re-derived by script from the brief's version 1.1 (conditions per run 11 shared + 8 per allele; qualification 12 x 4). An earlier placement note counted on version 1 "
                "(3 x 7 + 13 + 18 per run; 114 at k = 3) and is superseded: 186 at k = 3. Table 1 and 2b values are the brief's, not re-run"),
    earliest_time_as_stated="none stated; the funder's order sheet and the null host gate the first run",
    label="UNCONFIRMED (structure only); no variance of any WWOX cell-line readout of this design is held; the function readout per domain is not built",
))
A[-1]["v1.2.1 value (comparison)"] = "row absent in v1.2.1 (five briefs)"
A[-1]["v1.3 change"] = "new row; no animal, litter or slice enters any sum"
for r in A:
    if r["brief"].startswith("Slice rank 2"):
        r["v1.3 change"] = ("numbers unchanged; BASIS PROVISIONAL (ADV-440, unresolved): 'Stage 1' has four definitions in the brief and addendum, 33 slices / 19 animals "
                            "results from two of them, and the 57 slices / 33 animals sizing has no printed derivation (it equals 3 arms x 19 slices). Carried here as printed, with the alternative definitions as the comparison column")
    if r["brief"].startswith("Pup rank 3"):
        r["v1.3 change"] = ("numbers unchanged (76 and 44 animals, equivalence chances 0.25 / 0.47 / 0.63 / 0.74 / 0.82 are the pup brief's section 16 values); BASIS PROVISIONAL (ADV-440, unresolved): "
                            "(1) the per-arm numbers for power 0.80 are 32 / 18 / 9 at margins 0.75 / 1.0 / 1.5 SD on the known-SD basis and 41 / 24 / 11 on the pilot basis (one reader's check); "
                            "(2) the control classes (36 controls rest on three non-knockout classes of the 1/4 cross) are not settled against a Cre-positive wild-type class that cross cannot give")
write("TABLE_A_RESOURCES_V1_3.tsv", A, cols_a)

# ------------------------------------------------------------------ TABLE B
B = read("TABLE_B_SHARING_V1_2_1.tsv")
cols_b = list(B[0].keys())
cols_b[cols_b.index("counts_as (v1.2)")] = "counts_as (v1.3)"
cols_b += ["v1.2.1 verdict and value (comparison)", "v1.3 re-test (replacement brief and sixth brief only)"]
retest = {
    "SC9": "RE-TESTED, UNCHANGED: the protein follow-on stays gated; SC21 shares construct work with the sixth brief without running any cells ungated",
    "SC12": "RE-TESTED, UNCHANGED: the late arm harvests at P15 and P20 (grid) and adds no P8 animal; wild types are 15 counted of 54 available (mode G)",
    "SC13": (f"RE-TESTED, VERDICT UNCHANGED (coordination note, a net cost in litters), NUMBERS CHANGED if the arm is carried: with ONE null frequency for the shared line the two briefs need "
             f"{SH1['1/4']['together']} litters at 1/4, {SH1['19.5 percent']['together']} at 19.5 percent, {SH1['6.5 percent']['together']} at 6.5 percent, {SH1['5.1 percent']['together']} at 5.1 percent "
             f"(pup {SH1['1/4']['pup']}, {SH1['19.5 percent']['pup']}, {SH1['6.5 percent']['pup']}, {SH1['5.1 percent']['pup']} plus replacement {SH1['1/4']['replacement']}, {SH1['19.5 percent']['replacement']}, {SH1['6.5 percent']['replacement']}, {SH1['5.1 percent']['replacement']}; mode G, each brief rounded up); "
             f"without the arm {SH0['1/4']['together']}, {SH0['19.5 percent']['together']}, {SH0['6.5 percent']['together']}, {SH0['5.1 percent']['together']} as in v1.2.1"),
    "SC14": ("RE-TESTED, CONDITION ADDED: KEEP stays conditional on D7 and PQ3 and now also on D22: if the late arm is carried and the gate shows untreated nulls alive at P20, the brief's own P20 null group "
             "(3 animals, counted) reads the P20 floor directly and the stored P17 pup lysate adds nothing at P20, nor at P30 (13 days away); the share keeps its v1.2.1 value (two days older than the P15 nulls) "
             "only when the arm is not carried, the gate fails, or no P20 null group is run"),
    "SC15": "RE-TESTED, UNCHANGED: the late arm reads the brief's own markers in the same laboratory; thresholds stay separate; no animal counted twice",
    "SC16": "RE-TESTED, UNCHANGED; extended to the sixth brief as a written list only (SC22)",
    "SC17": "RE-TESTED, UNCHANGED: late-arm animals are the same whole-body nulls injected later and are terminal; same reason",
    "SC18": "RE-TESTED, UNCHANGED",
    "SC19": "RE-TESTED, UNCHANGED: late-arm harvests (P15, P20) and the P20 null group coincide with no pup null age (P7, P17); the late-arm nulls are kept uninjected until A, not pooled with the pup nulls",
    "SC20": "RE-TESTED, UNCHANGED; the sixth brief's human protein is no substitute either (SC23)",
}
for r in B:
    r["v1.2.1 verdict and value (comparison)"] = r["verdict"] + " | " + r["counts_as (v1.2)"]
    r["v1.3 re-test (replacement brief and sixth brief only)"] = retest.get(r["id"], "not touched by the replacement addendum or the sixth brief; unchanged")
    r["counts_as (v1.3)"] = r.pop("counts_as (v1.2)")
    if r["id"] == "SC13":
        r["rejecting or keeping observation (source)"] += (
            f"; v1.3 numbers with the arm (66 scheduled nulls): {SH1['1/4']['together']}, {SH1['19.5 percent']['together']}, {SH1['6.5 percent']['together']}, {SH1['5.1 percent']['together']} litters at 1/4, 19.5, 6.5, 5.1 percent (v1.2.1: 45, 57, 170, 217)")
    if r["id"] == "SC14":
        r["verdict"] = "KEEP, CONDITIONAL on D7, on PQ3 and on D22 (no saving if the arm is carried and the P20 null group is run)"
        r["rejecting or keeping observation (source)"] += " v1.3: see the re-test column (the arm's P20 null group supersedes the saving at P20)."

new_b = [
    dict(id="SC21",
         **{"candidate (inference unless a source is cited)": "The RNA brief's optional protein follow-on (wild type, G137E, Q230P, P252A, P282A, one host class) and the sixth brief share construct work and host verification for wild type and Q230P, and the null-host question (HAP1 WWOX(-) entries, supplier and edit not verified)",
            "what it would save": "one host verification and two constructs; no cells, no tissue; one written answer to 'which null host'",
            "what it risks": "the RNA follow-on is released only after NORMAL for every construct in both hosts with every control passed (RNA:264), expresses one species per well and has no tag-B/tag-A pairing; the sixth brief needs two tags and a different set; the tag choice must be common to be shared",
            "verdict": "KEEP (no tissue), CONDITIONAL on the null-host answer; not a shared preparation (SC9's rejection of running the follow-on cells before the gate stands)",
            "rejecting or keeping observation (source)": "RNA:103,129,264; INT:59,222; row SC9",
            "counts_as (v1.3)": "share that saves something (conditional)",
            "v1.2.1 verdict and value (comparison)": "absent (five briefs)",
            "v1.3 re-test (replacement brief and sixth brief only)": "NEW"}),
    dict(id="SC22",
         **{"candidate (inference unless a source is cited)": "One written epitope list and one null-host check with two anti-WWOX antibodies of different epitope, shared with the antibody panel of the replacement, pup and slice briefs (extends SC16 to a fourth brief)",
            "what it would save": "one written epitope list instead of four",
            "what it risks": "the sixth brief reads human protein in a human null line by tag; the other briefs read mouse tissue by blot or section; each format is validated on its own (SC16's own caveat)",
            "verdict": "KEEP (no tissue), the list only",
            "rejecting or keeping observation (source)": "row SC16; REP:121-124; INT:59",
            "counts_as (v1.3)": "counted with SC16 (one panel and list, extended)",
            "v1.2.1 verdict and value (comparison)": "absent",
            "v1.3 re-test (replacement brief and sixth brief only)": "NEW"}),
    dict(id="SC23",
         **{"candidate (inference unless a source is cited)": "The sixth brief's tagged human wild-type lysate as the human protein source for the replacement brief's control A3 (equal detection of human and mouse protein)",
            "what it would save": "a human WWOX protein source for A3",
            "what it risks": "REP:123 asks for recombinant human and mouse WWOX at equal measured amounts or identical epitopes; the sixth brief makes human protein only, tagged, at no measured amount and with no mouse counterpart; the tag changes the epitope situation",
            "verdict": "REJECT",
            "rejecting or keeping observation (source)": "REP:123; row SC20 (same reason: no ungated measured human source)",
            "counts_as (v1.3)": "rejected",
            "v1.2.1 verdict and value (comparison)": "absent",
            "v1.3 re-test (replacement brief and sixth brief only)": "NEW"}),
    dict(id="SC24",
         **{"candidate (inference unless a source is cited)": "The neural-lineage host of the RNA brief (SH-SY5Y preferred) reused for the sixth brief's neural-host stage, which is not requested",
            "what it would save": "one culture set-up and one culture-state record",
            "what it risks": "only if the same laboratory takes both; the RNA host's culture state is for splicing, the sixth brief's for protein fate; the neural stage is not requested",
            "verdict": "KEEP, CONDITIONAL on the same laboratory and on that stage being requested; no saving now",
            "rejecting or keeping observation (source)": "RNA:14.2 (row 1 of Table A); INT:220-222",
            "counts_as (v1.3)": "conditional, no saving now",
            "v1.2.1 verdict and value (comparison)": "absent",
            "v1.3 re-test (replacement brief and sixth brief only)": "NEW"}),
    dict(id="SC25",
         **{"candidate (inference unless a source is cited)": "The pup brief's germline-null satellite S2 (video-EEG, 8 knockouts and 4 controls, P4 to P17, no tissue) supplies the record that the replacement addendum's gate G0 item 1 asks for (the earliest day a defined sign is documented in at least 3 untreated nulls observed daily), in place of the addendum's observation step",
            "what it would save": "the sign-day half of the observation step: up to 6 untreated nulls and 4 litters at one quarter (only if the laboratory has no colony record; the observation step is outside the counted animals)",
            "what it risks": "S2 exists only if D7 is bought and is run first (PUP:60); the pup null line and the replacement line must be one line (D21); S2 animals are implanted and end at P17, so they give no survival to A + 10 (G0 item 2 is not covered); the event definition of S2 must be accepted as G0's sign criterion by the laboratory; G0 would wait for S2",
            "verdict": "KEEP, CONDITIONAL on D7, D21 and the laboratory's acceptance of the sign definition; the survival half of G0 is not shared",
            "rejecting or keeping observation (source)": "A1:25-31 (gate G0, observation step); PUP:60,105",
            "counts_as (v1.3)": "share that saves something (conditional; no animal counted twice; the observation animals are outside the counts)",
            "v1.2.1 verdict and value (comparison)": "absent",
            "v1.3 re-test (replacement brief and sixth brief only)": "NEW (found by re-testing the late arm against the pup brief)"}),
]
B.extend(new_b)
write("TABLE_B_SHARING_V1_3.tsv", B, cols_b)

# ------------------------------------------------------------------ TABLE C
C = read("TABLE_C_DECISIONS_V1_2_1.tsv")
cols_c = list(C[0].keys()) + ["v1.3 change"]
for r in C:
    r["v1.3 change"] = ""
idx = {r["id"]: r for r in C}
OPT = "options as the briefs define them (cost in animals, litters, slices, preparations)"

idx["D21"][OPT] = (
    "litters at ONE frequency for both (mode G, each brief rounded up), pup null Stage 2 plus replacement: WITHOUT the late arm 45 at 1/4, 57 at 19.5 percent, 170 at 6.5 percent, 217 at 5.1 percent "
    f"(the replacement brief alone {R0['litters_G']}; {R0['G_loss10']} at 10 percent loss, {R0['G_loss20']} at 20); WITH the late arm (D22) {SH1['1/4']['together']}, {SH1['19.5 percent']['together']}, "
    f"{SH1['6.5 percent']['together']}, {SH1['5.1 percent']['together']} (the replacement brief alone {R1['litters_G']}; {R1['G_loss10']} and {R1['G_loss20']} at 10 and 20 percent loss); the replacement brief's line is named only by its order sheet. "
    "The v1.1 range '84 to 102' is withdrawn; the sheet's two planning bases are not additive until one frequency is stated. If the 5.1 to 6.5 percent is a survivor share at P5-P12 and the share at birth is 1/4, "
    "74 to 80 percent of nulls are lost before P5, against the 10 to 20 percent loss before harvest the replacement brief prices (inference, premise 'same line' open: PQ1)")
idx["D21"]["v1.3 change"] = "numbers: litters with the arm (D22) added beside the v1.2.1 values"
idx["L10a"][OPT] = (f"WITHOUT the late arm {R0['litters_G']} litters (mode G) against {R0['litters_R']} (mode R); WITH the late arm (D22) {R1['litters_G']} against {R1['litters_R']}: "
                    "the litter difference is gone, so the choice then rests on genotype handling and the uninjected pool, not on litters")
idx["L10a"]["v1.3 change"] = "litter difference vanishes if D22 carries the arm (38 against 38)"
idx["L9"][OPT] += ("; v1.3: if the late arm is carried (D22) and the gate shows untreated nulls alive at P20, the brief's P20 null group is a direct floor at P20 and the stored lysate adds nothing there "
                   "(SC14); at P30 no null lives either way")
idx["L9"]["v1.3 change"] = "option from SC14 now depends on D22"
idx["L10b"][OPT] += f"; with the late arm {R1['counted_with_sham']} counted with Sham ({R1['counted']} without); the arm's own optional vehicle-injected null group at A (D22) is a different group"
idx["L10b"]["v1.3 change"] = "Sham count with the arm added"
idx["D20"]["v1.3 change"] = "unchanged: the late arm stays at 4 counted + 1 spare per group in every extension; the extension rows are the brief's, not recomputed with the arm"
idx["D13"][OPT] += (f"; the optional endogenous-allele addendum is separate: {RNA4['with_gate0']} or {RNA5['with_gate0']} preparations (3 of them the untreated parent), up to {RNA4['with_extension_up_to']} or {RNA5['with_extension_up_to']} with extended calls, "
                    "more if an added clone is needed (not a ceiling)")
idx["D4"]["v1.3 change"] = ("basis comparison added (ADV-440, unresolved): n per arm for power 0.80 at margins 1.5 / 1.0 / 0.75 SD is 9 / 18 / 32 on the known-SD basis (as stated here) and 11 / 24 / 41 "
                           "on the basis in which the margin is taken from the 10-animal pilot (one reader's check); the chances 0.25 to 0.82 are on the pilot basis")
idx["D6"]["v1.3 change"] = "control-class basis provisional (the 36 controls of Stage 1 rest on three non-knockout classes; ADV-440 cell 2)"
idx["D8"]["v1.3 change"] = "slice Stage 1 sizing provisional: four definitions, 57 slices / 33 animals has no printed derivation (ADV-440 cell 3); tiers carried as printed"
idx["D13"]["v1.3 change"] = "addendum counts and ceiling wording added (dated ruling)"
idx["D17"]["v1.3 change"] = "if D22 carries the arm the order sheet adds nothing: A, G0 and the route are the laboratory's statements (L12)"
idx["D7"]["v1.3 change"] = "no number changes; a second reason to run S2 first appears (SC25: the sign-day record for G0), conditional on D21"

new_c = [
    dict(id="D22", kind="DECISION", status="ready to decide", **{"who decides": "funder, with the replacement brief's owner"},
         decision="carry the optional late arm T-H-late (class H injected after the laboratory's own first documented sign, harvested 5 and 10 days later) in the replacement brief that goes to a laboratory, and whether to add its optional vehicle-injected null group at A",
         **{OPT: (f"WITHOUT the arm: {R0['counted']} counted, {R0['sched_null']} scheduled nulls, {R0['scheduled_plan_convention']} scheduled, {R0['litters_G']} litters (G) or {R0['litters_R']} (R). "
                  f"WITH the arm, two harvests and the P20 null group: {R1['counted']} counted (+{R1['counted'] - R0['counted']}), {R1['sched_null']} nulls (+{R1['sched_null'] - R0['sched_null']}), {R1['scheduled_plan_convention']} scheduled, "
                  f"{R1['litters_G']} litters (G) or {R1['litters_R']} (R); one harvest {R2['counted']} / {R2['sched_null']} / {R2['scheduled_plan_convention']} / {R2['litters_G']} and {R2['litters_R']}; off the age grid {R4['counted']} / {R4['sched_null']} / {R4['scheduled_plan_convention']} / {R4['litters_G']} and {R4['litters_R']}; "
                  f"with the vehicle group {R5['counted']} / {R5['sched_null']} / {R5['scheduled_plan_convention']} / {R5['litters_G']} and {R5['litters_R']}. The arm runs only if the laboratory's gate G0 passes and ICV is feasible at A (L12); "
                  "if G0 fails, the brief stands as printed and the post-onset question goes to a model decision. Without a vehicle group the procedure cannot be separated from the vector at A (a labelled lead)")},
         source="A1:15,17,25-31,116,134-143", **{"blocks which first experiment": "does not block the brief's own arms; decides the count and what the partner is sent"},
         **{"v1.2 note": "new in v1.3 (ADV-435)", "v1.3 change": "new decision"}),
    dict(id="D23", kind="DECISION", status="ready to decide", **{"who decides": "funder (the laboratory proposes, the funder acknowledges in writing)"},
         decision="equivalence margin M of the sixth brief (the shortfall of the added wild-type copy that the brief calls a difference)",
         **{OPT: "M = 0.80 as written (a 20 percent shortfall, a convention with no biological justification held; the largest run-to-run SD at which a true ratio of 1.00 is shown equivalent is 0.132 at k = 3, 0.190 at k = 4, 0.271 at k = 6), or a wider M proposed by the laboratory before the first variant well and never below 0.67 (0.238 at k = 3); a wider M is reported as the limit of the claim"},
         source="INT:21,122,141", **{"blocks which first experiment": "blocks the first variant well, not qualification"},
         **{"v1.2 note": "new in v1.3 (ADV-431 proposal D-INT1)", "v1.3 change": "new decision"}),
    dict(id="D24", kind="DECISION", status="ready to decide", **{"who decides": "funder"},
         decision="runs per variant stage in the sixth brief: accept the floor of 3, or buy the k that the qualification's planning SD requires",
         **{OPT: ("k = 3 (186 conditions in all, 10 independent runs): a GO for a whole allele is unlikely and a likely outcome is O8; k = 4 (232, 12 runs): enough at planning SD 0.08; k = 5 (278, 14): at 0.10; k = 8 (416, 20): at 0.12; "
                  "k is set from the measured spread before each stage and never extended (INT:122,145)")},
         source="INT:122,139-149", **{"blocks which first experiment": "does not block qualification"},
         **{"v1.2 note": "new in v1.3 (ADV-431 proposal D-INT2)", "v1.3 change": "new decision"}),
    dict(id="D25", kind="INFORMATION REQUEST", status="information to report", **{"who decides": "funder"},
         decision="order sheet of the sixth brief: coding sequences by species and identifier for wild type, the three variants and the catalytic-dead construct D with its residue, the host named with what is known of its supplier and edit, tag types and end, the order of the three alleles (P47T first), a contact",
         **{OPT: "five items, no amount; without it no work starts (INT:194)"}, source="INT:194", **{"blocks which first experiment": "blocks qualification"},
         **{"v1.2 note": "new in v1.3", "v1.3 change": "an order-sheet content list, no two live options"}),
    dict(id="L12", kind="INFORMATION REQUEST", status="information to report", **{"who decides": "laboratory"},
         decision="replacement late arm, only if D22 carries it: gate G0 (the sign criterion and the earliest day it was documented in at least 3 untreated nulls; untreated-null survival from at least 6 nulls; the injection age A) and R1 to R4 (the oldest age of bilateral ICV and whether it holds ICV at A; other routes held; whether the five regions can be read by the same landmarks; any reflux or misplacement recorded per animal)",
         **{OPT: "the laboratory's own colony records, or an observation step of 6 untreated nulls outside the counted animals (4 litters); if G0 fails or ICV is not feasible at A the arm is not run"},
         source="A1:25-31,82-85", **{"blocks which first experiment": "blocks the late arm only"},
         **{"v1.2 note": "new in v1.3", "v1.3 change": "a list of statements the laboratory makes before the first animal"}),
    dict(id="L13", kind="INFORMATION REQUEST", status="information to report", **{"who decides": "laboratory"},
         decision="sixth brief: the null host (supplier and edit of the candidate lines, or a line made null with absence shown by two antibodies of different epitope) and the functional readout per domain (first WW domain, SDR), with whether any candidate interference control depresses it",
         **{OPT: "none (a statement the laboratory makes)"}, source="INT:59,222", **{"blocks which first experiment": "blocks qualification (null host); blocks a GO (function readout)"},
         **{"v1.2 note": "new in v1.3 (ADV-431 proposal D-INT3)", "v1.3 change": "an information the laboratory reports"}),
]
for r in new_c:
    C.append(r)
write("TABLE_C_DECISIONS_V1_3.tsv", C, cols_c)

# ------------------------------------------------------------------ counts
dec = [r for r in C if r["kind"] == "DECISION"]
info = [r for r in C if r["kind"] != "DECISION"]
ready = [r for r in dec if r["status"].startswith("ready")]
deferred = [r for r in dec if r["status"].startswith("deferred")]
print("TABLE C: rows", len(C), "decisions", len(dec), "ready", len(ready), "deferred", len(deferred), [r["id"] for r in deferred], "info", len(info), [r["id"] for r in info])
owners = {}
for r in dec:
    o = r["who decides"].split(",")[0].split(" (")[0]
    owners[o] = owners.get(o, 0) + 1
print("owners (first word group)", owners)
kept = [r for r in B if r["verdict"].upper().startswith("KEEP")]
rej = [r for r in B if r["verdict"].upper().startswith("REJECT")]
print("TABLE B: candidates", len(B), "rejected", len(rej), "kept", len(kept), [r["id"] for r in kept])
print("TABLE A rows", len(A))
