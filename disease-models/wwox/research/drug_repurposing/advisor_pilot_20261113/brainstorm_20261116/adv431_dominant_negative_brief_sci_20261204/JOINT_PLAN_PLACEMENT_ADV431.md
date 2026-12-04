# Should the interference brief join the joint plan as a sixth brief? (ADV-431, SCI, 2026-12-04)

Hypothesis level; research decisions only; no individual-level detail; no amount of anything. v1.2 (`adv426_joint_plan_v1_2_partner_index_v3_sci_20261204/`) is **not edited**; this note is a proposal for whoever owns the next version. Line references: RNA = `adv369.../COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md`; REP = `adv414.../COLLABORATOR_BRIEF_REPLACEMENT_EXPRESSION_TIME_COURSE.md`; TB = `adv426.../TABLE_B_SHARING_V1_2.tsv` (rows SC9, SC15, SC16, SC20); the new brief = INT (`COLLABORATOR_BRIEF_WWOX_VARIANT_INTERFERENCE_TEST.md`).

## Answer

**Yes, join it, as a sixth row that adds no animal.** Reason: the joint plan is a resource and decision sheet over the briefs that a partner could take; INT is the only one that is cells-only, has the same decision owner as the replacement brief (REP) and tests the premise REP's own design leaves out (REP line 9: it does not study "a mutant other than the null"). It enters **no animal, litter or slice sum** (zero animals; its unit is the **independent run**, Section 7 of INT; units are never converted into animals, litters or slices, the plan's own rule). Its row sits with the RNA row (the other cells-only brief) and, like RNA, has no calendar stated (UNCONFIRMED).

**Proposed row for the partner index (same columns as index v3; to be copied into v1.3 by its owner):**

| Brief, file | What it asks | First full stage | Size, unit named | Calendar given in the brief | What blocks the first counted unit |
|---|---|---|---|---|---|
| **Variant interference test**, no rank (adv431) | Does a patient-class WWOX variant protein lower the amount, solubility or per-molecule function of an added wild-type copy in a WWOX-null human cell line? | Qualification with no variant (3 runs × 7 conditions), then the abundant-protein allele P47T (13 conditions per run), then G372R and Q230P (18 conditions per run) | 0 animals; independent runs: 3 for qualification and k ≥ 3 per variant stage (k fixed after qualification; Table 1 of the brief gives k = 3 needs run-to-run SD ≤ 0.13); 21 + 39 + 54 = 114 conditions at k = 3, two wells each | none stated: UNCONFIRMED | funder's order sheet (sequences, host); the laboratory's functional readout per domain (the held ledger readout `-05` is itself unbuilt); a null host (supplier and edit of the candidate lines not verified) |

## Sharing candidates, from sources only (new ids; none counts a unit twice; none changes a v1.2 verdict)

| id | candidate | what it would save | what it risks | verdict | observation (source) |
|---|---|---|---|---|---|
| SC21 | RNA brief's optional protein follow-on (RNA section 9: wild type, G137E, Q230P, P252A, P282A in one host class) and INT share **construct work and host verification** for wild type and Q230P, and the null-host question (HAP1 WWOX(-) entries, supplier and edit not verified) | one host verification and two constructs, **no cells, no tissue**; one written answer to "which null host" | RNA's follow-on is released only after NORMAL for every construct in both hosts with every control passed (RNA:264, TB SC9), expresses **one species per well**, and has no tag-B/tag-A pairing; INT needs two tags and a different set (P47T, G372R, D, U); the tag choice must be common to be shared | **KEEP (no tissue), CONDITIONAL on the null-host answer**; **not** a shared preparation (SC9's rejection of running the follow-on cells before the gate stands) | RNA:103,129,264; TB SC9 |
| SC22 | One written epitope list and one null-host check with two anti-WWOX antibodies of different epitope, shared with the antibody panel of the replacement, pup and slice briefs (extends SC16 to a fourth brief) | one written epitope list instead of four; the held census found 0 of 17 reagents wholly beyond residue 230 | INT reads **human** protein in a human null line; the other briefs read **mouse** tissue; formats are blot against section, each validated on its own (SC16's own caveat); INT's primary reading is by tag | **KEEP (no tissue), the list only** | TB SC16; REP:121-124; analysis `wwox_antibody_epitope_census_20260922.md` (via INT S7) |
| SC23 | INT's tagged human wild-type lysate as the **human protein source** for REP's control A3 (equal detection of human and mouse protein) | a human WWOX protein source for A3 | REP:123 asks for recombinant human **and** mouse WWOX at equal **measured** amounts or identical epitopes; INT makes human protein only, tagged, at no measured amount and no mouse counterpart; the tag changes the epitope situation | **REJECT** | REP:123; TB SC20 (the same reason: no ungated measured human source) |
| SC24 | The neural-lineage host named in the RNA brief (14.2; SH-SY5Y preferred per Table A) reused for INT's **unrequested** neural-host stage (INT Section 14 item 1) | one culture set-up and one culture-state record | only if the **same laboratory** takes both; INT's neural stage is not requested; the RNA host's culture state is for splicing, INT's for protein fate | **KEEP, CONDITIONAL on the same laboratory and on that stage being requested; no saving now** | RNA:14.2 as listed in Table A (rank 1 row); INT Section 14 |
| — | Any animal, litter or tissue share | — | INT has none | **No candidate** (zero animals) | INT Section 8 |

Net: 4 new candidates, 2 KEEP (no tissue; one conditional on a null-host answer), 1 KEEP conditional on a stage nobody has asked for, 1 REJECT. **None saves an animal; the plan's animal sums are unchanged by adding INT.**

## Decision rows the sixth brief would add to Table C (proposals for the v1.3 owner; wording only)

| id | kind | who decides | decision | options as INT defines them | blocks |
|---|---|---|---|---|---|
| D-INT1 | DECISION | funder | the equivalence margin M | 0.80 (a 20 percent shortfall, a convention, UNCONFIRMED) as written; or a wider M after qualification, reported as the limit of the claim | blocks the first variant well (not qualification) |
| D-INT2 | DECISION | funder | how many runs for the variant stages | k = 3 (needs SD ≤ 0.13), 4 (≤ 0.19), 6 (≤ 0.27); fixed after qualification, never extended | does not block qualification |
| D-INT3 | INFORMATION REQUEST | partner | the null host and its supplier and edit; the functional readout per domain (first WW domain, SDR) and whether any candidate interference control depresses it | — | blocks qualification |
| D-INT4 | DECISION | funder | whether the replacement line is held "reaches on paper" until INT or its result exists, as a **wording** decision | as ADV-428 section 6 decision named | does not block anything |

**Why not edit v1.2:** the order forbids it, and the plan's counts are recomputed by their own script; adding a row without re-running that recompute would break the "recomputed" label.
