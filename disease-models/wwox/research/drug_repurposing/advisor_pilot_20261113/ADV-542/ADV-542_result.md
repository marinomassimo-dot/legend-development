# ADV-542 result: repair round on the riboflavin, citicoline, tocopheryl acetate and levocarnitine cards

Date 2026-12-05. Window SCI (ACTOR_ID orchestrator by stated assumption), no mandate bound, own worktree `worktree-sci-adv542`, no delegate, no outside contact (public literature records read-only), SCI_CODEX not contacted, ADV-407 worktree not read.
Cost line (session_model_census.py) is given in the message to ADV.
Scope as ordered: wording only, in the register checkpoint cells of `continuous_compounds/README.md` (lines 642, 688, 690, 696) and in the two programme-table questions that feed the move-forward boxes (rows 11 and 12), plus a dated delta file per compound (`<compound>/reviewed_delta_20261205.md`; none existed for these four, so each is new and no history was edited). Bold lead sentences (Decision boxes), links, tags, strands, titles: untouched.

## Headline

All four cards are repaired and rebuilt: **242 cards, only these four differ, section sha256 `b35970c77896ff6ebf2279e2a50739773c1dcc9a6ec9b3ae9af85ee727d5d04a` (484,570 bytes) against the build of landed main a219a1502, `0bd121f54fb1...` (482,639 bytes; the live deploy `ccadac4061db...` is older, ADV-540 landed in between); 0 unreviewed dosing hits; tag, strand, role, title, Decision box, card link, detail summary and every detail link (label and target) identical.**
**The ADV-541 templates were not used as written: on re-opening, 8 template clauses needed a change** (one of them the riboflavin fix itself), against my prediction that at least one would. The rule "a clause that cannot be verified is dropped" removed 2 of the template's assertions. The corrections change the reading in three places: (1) the riboflavin FAD pool was measured in **three** FLAD1-variant fibroblast lines, "within the control range" for the child only; (2) citicoline in the cuprizone mouse **accelerated early remyelination (gone by week 6)**, which is not "remyelination" without qualification; (3) the Raju trial is "43 patients", not "43 adults".

## 1 · Predictions (`predictions_before_reading.md`, fixed before any source was opened) against what was found

| prediction | found |
|---|---|
| E1 (templates faithful) for most clauses; E2 for at least one of: "a fifth to a third" of the neurite gap, "65 adults", "middle of the cuprizone period", the two Mehvari P values | **E2 confirmed in all four named places and in four more**: 17% is one-sixth, not a fifth (R3); 65 is the number analysed of 66 assessed (T1); the schedule rule is "covered weeks 4 to 5", and the full-length schedule gave an early acceleration that vanished by week 6 (C1); the baseline malondialdehyde P is 0.01 in Table 2, the 0.001 is the after-treatment comparison (T2); "43 adults" unsupported (T1); "one child" in the FAD table is three lines (R1); "rather than from more lipid supply" has no experiment behind it (C2); the "blood and brain need not agree" clause is not in the abstract and the body is unreachable (L3). |
| Olsen's FAD is from fibroblasts, not WWOX | confirmed; and three lines, not one. |
| the riboflavin question box is outside the checkpoint line | confirmed (programme table, `README.md` row 11); the citicoline word "precursor" sits in row 12 as well, so the box was fixed too. |
| paragraphs lengthen; closing sentences removed keep them near or above the median | **they lengthen much more than predicted** (section 4): 2.2 to 3.2 times the 262.5-character median. |
| counterexample (every template clause exact) | not met: refuted E1 as a general rule. |

## 2 · Every sentence added or reworded: old / new / source locator

Full text of each row, with replicate unit, species, depth and the correction to the template, is in the four delta files; this table is the diff in short. "A" = abstract only, "V" = body read (held file or read-only fetch of the public record).

### Riboflavin (`riboflavin/reviewed_delta_20261205.md`)

| # | old | new | locator and depth |
|---|---|---|---|
| R1 (question box) | "...reversible bottleneck despite normal whole-cell FAD?" | "...even when whole-cell FAD sits within the control range, as in fibroblasts from a child with FLAD1 variants (PMID 27259049, Table 3)?" | Olsen et al. 2016 (PMC4908180), Results paragraph on flavin content, Table 3, Discussion "within or slightly below the control range in all investigated subjects" (V). Cellular FAD of the three lines: about 63%, 65%, 86% (the child) of the control mean; **template said one child**. FAD was not measured in WWOX by any source of the card. |
| R2 | "The RNA signal failed independent adult transfer" | "The lower RNA of the riboflavin transporter SLC52A2 and of RFK and FLAD1, the enzymes that turn riboflavin into FAD, seen in juvenile Wwox-deficient mouse hippocampus and cortex and in a human knockout organoid, did not reproduce in adult Wwox P47T mouse hippocampus (GSE215425, five against five animals; two of the three rose)." | Own re-runs, 2026-12-05: juvenile (GSE158681 hippocampus 2 against 3, GSE158682 cortex 4 against 3, GSE156243 organoid 2 against 4 libraries; all nine log2 differences negative, leave-one-out stays negative; `LOG_recompute_flavin_discovery.tsv`) and adult (GSE215425, 5 against 5; SLC52A2 +0.089, RFK +0.114, FLAD1 -0.132; `LOG_recompute_flavin_adult_rerun.txt`) (V, raw tables) |
| R3 | "compound-specific neural rescue was limited even in the positive-control disorder" | "In motor neurons from two people with a riboflavin-transporter disorder (PMID 33468503), riboflavin alone closed about one-sixth to one-third of the neurite-length gap (our reading of Fig. 6C); the paper's calcium response was to ionomycin, not evoked activity." | Niceforo et al. 2021 (PMC7927654), Fig. 6C and legend (mean +/- s.e.m. of three experiments), Fig. 7, Results, Discussion (V). The percentages are the dossier's digitisation (`neurites.tsv`: about 32% and 17%); the paper says "partially reversed". **Template said "a fifth to a third"; 17% is one-sixth.** |
| R4 | "Direct WWOX cofactor formation and neural recovery remain open." | removed | duplicates the question box |

### Citicoline (`citicoline/reviewed_delta_20261205.md`)

| # | old | new | locator and depth |
|---|---|---|---|
| C1 | "Mouse evidence supports remyelination in defined non-WWOX settings." | "In cuprizone-fed mice (PMID 25524711; six per group), citicoline given from the start accelerated early remyelination, with no difference by week 6; of five shorter schedules, only the three that covered weeks 4 to 5 of the five weeks of cuprizone raised myelin staining and mature oligodendrocytes, with more dividing oligodendrocyte precursor cells." | Skripuletz et al. 2015, Methods, Results ("at Week 5.5 ... At Week 6 ... no significant difference"), Fig. 2 title and legend, "time window" Results, Figs 3E-F and 4 legends (V: PDF of the German National Library copy named in `tracer.md`, read-only). **Template said an effect "only when given in the middle of the cuprizone period (three of five)" without the full-length schedule or the week-6 fate.** |
| C2 | "Precursor proliferation can also raise myelin markers." | folded into C1; "precursor" now names cells only; row 12 question reads "...the supply of choline-derived lipid building blocks..." instead of "precursor availability" | abstract and Figs 3E-F (V). "rather than from more lipid supply" **dropped**: phosphatidylcholine itself did not change proliferation in culture (Discussion), but nothing there separates the two sources |
| C3 | (same sentence) | "In Slc44a1 conditional-knockout mice, citicoline improved developmental myelination (PMID 41317319; three to four mice per panel); neither is a WWOX model." | Chen et al. 2025, Fig. 7 caption (ZFIN page, caption level) and abstract (A). **"choline transporter" gloss dropped**: no source opened here states it |
| C4 | "A fixed cohort of mature WWOX cells with simultaneous flux, new sheaths and conduction would reopen the question." | "Reopen if, at a fixed number of oligodendrocytes and matched firing, restoring lipid synthesis in WWOX cells is followed by a functional gain (new sheaths, evoked conduction)." | `citicoline/tracer.md` "Reopening test" (the dossier's own condition). **Template "... all recover" is stronger than that paragraph.** Kept: the box is a question, not this condition |

### RRR-alpha-tocopheryl acetate (`tocopheryl_acetate/reviewed_delta_20261205.md`)

| # | old | new | locator and depth |
|---|---|---|---|
| T1 | "Small epilepsy trials differ by age, formulation and endpoint." | "Three small add-on epilepsy trials of vitamin E: positive in 24 children (the only one using this acetate; PMID 2643513), no difference from placebo in 43 patients (D-alpha-tocopherol, crossover; PMID 8156959), and improved seizures and EEG in 65 adults (ester not stated; PMID 27099849)." | Ogunmekan 1989 and Raju 1994: PubMed abstracts (A); Mehvari 2016 (PMC4815530): body and Table 2 image (V). **Template said "43 adults"** (abstract: "patients"). 65 = analysed (33 + 33 randomised, 32 + 33 analysed). Result direction as the authors state it |
| T2 | "The adult study reports discrepant lipid-marker analyses" | "In the 65-adult trial the blood lipid-peroxidation marker (malondialdehyde) changed by P = 0.07 in the text and Table 2 but P = 0.003 in the Fig. 2 caption, and was already lower in the vitamin E arm at baseline (P = 0.01)." | Mehvari Results, Table 2 image, Fig. 2 caption (V). **Template's baseline P = 0.001 is the after-treatment row; baseline is P = 0.01.** Also found, not on the card: EEG P = 0.001 in the text and abstract, 0.002 in Table 2 |
| T3 | "the transport-deficient mouse separates spinal inflammatory RNA from detectable lipid injury" | "In 10-month-old male mice lacking the alpha-tocopherol transfer protein (PMID 33733036), spinal Tnf RNA rose on a vitamin-E-deficient diet (P = 0.02 in the text, a trend in the figure legend) and was normalised by alpha-tocopherol, while the spinal lipid-peroxidation marker did not differ (the mice may have been too young)." | Ranard et al. 2021 (PMC7947595), Methods, Results, Fig. 4 legend, Discussion (V). **Not in the template: the Fig. 4 legend calls the Tnf change a trend while the text calls it increased (P = 0.02)** |

### Levocarnitine (`levocarnitine/reviewed_delta_20261205.md`)

| # | old | new | locator and depth |
|---|---|---|---|
| L1 | "A randomized pediatric valproate study supports a short-term difference in ammonia." | "In a randomized, double-blind, placebo-controlled trial in children on long-term valproate (Sidiartha et al., Mol Cell Biomed Sci 2021; 38 randomised, 32 analysed), 30 days of oral carnitine (form not specified) was followed by lower blood ammonia at one end-of-study measurement, with no baseline value." | Sidiartha 2021 (no PubMed record: title-word search, 2026-12-05, zero hits; PDF at the journal link in `decision.md`, read-only): Methods, Results, Table 2 (V). Direction, drug tested, arm sizes, single time point, no baseline: all from the paper. The paper's mass-per-volume unit differs between abstract and table (not quoted) |
| L2 | "CNS substrate-specific functional rescue in WWOX remains unmeasured." | removed | duplicates the question box |
| L3 | "Three reported WWOX profiles and a CNS-specific control constrain how peripheral measures can be interpreted." | "Three published WWOX case descriptions (PMIDs 30361190 and 42092735) list a normal acylcarnitine screen without values; in a brain-only Cpt2 knockout mouse, long-chain acylcarnitines accumulated in the brain with little influence on peripheral tissues (PMID 32123009, abstract only)." | Shaukat 2018 (two cases) and Serce Pehlevan 2026 (one case), held full texts (V); Cpt2 mouse: abstract (A; PMC sent no full text). **Template's "blood and brain ... need not agree" dropped** (not in the abstract; body unreachable) |

## 3 · Removed closing sentences (ADV decision 2), per card

| card | sentence removed | where the box already says it |
|---|---|---|
| riboflavin | "Direct WWOX cofactor formation and neural recovery remain open." | question box: cofactor synthesis and functional recovery |
| levocarnitine | "CNS substrate-specific functional rescue in WWOX remains unmeasured." | question box: restoring free carnitine and flux in untreated WWOX cells |
| citicoline | none removed: the reopen sentence states a condition the question box does not (the box is a question); ADV-541 expected it to duplicate | not duplicated |
| tocopheryl acetate | none: it has no closing "remains open" sentence; the "Reopen for ..." sentence is the move-forward box itself | n/a |

## 4 · Length (unit: characters of the "What the analysis found" paragraph; comparator: median 262.5, ADV-531, 166 cards)

| card | before | now | now against median | box before to now |
|---|---|---|---|---|
| riboflavin | 196 | 591 | 2.3 times | 112 to 214 |
| citicoline | 236 | 683 | 2.6 times | 87 to 116 |
| tocopheryl acetate | 218 | 845 | 3.2 times | 98 (unchanged) |
| levocarnitine | 262 | 588 | 2.2 times | 177 (unchanged) |

This is more than the 15 to 30 words ADV-541 foresaw (here +65, +68, +110, +49 words) because every re-opened claim now carries its species, comparator and PMID as ordered. **Not shortened, as decided.** If ADV wants less, the least-loss move is the one ADV-541 named for tocopheryl acetate: take the Ranard mouse sentence (T3, about 330 characters) into the fold; it is a second-order result and `epilepsy.md` already carries its spinal Tnf finding. Not done here (outside the order).

## 5 · Rebuild from the landed main (step 4)

| check | result |
|---|---|
| base (first pass) | `repurposing_view.py package --pages-out` on this worktree before any edit (main acf908ae8 merged): 242 cards, section sha256 `ccadac4061db...`, 482,868 bytes = the live hash; same four cards changed, new hash then `1225bd57dfa7...` |
| base (final) | after merging main a219a1502 (ADV-540 landed): the same command with the register README restored to main's version: 242 cards, `0bd121f54fb18d969a827bfc9c0ea60e830e16ca88be4be197ff9c5d04cab8f1`, 482,639 bytes |
| new (final) | same command with my edits on the merged tree: 242 cards, `b35970c77896ff6ebf2279e2a50739773c1dcc9a6ec9b3ae9af85ee727d5d04a`, 484,570 bytes |
| ADV-464/section_check.py | added [], removed [], **changed ['citicoline', 'levocarnitine', 'riboflavin', 'tocopheryl_acetate']** (`LOG_section_check_base_vs_new.txt`) |
| ADV-476/dose_scan.py --reviewed | `TOTAL unreviewed dosing hits: 0 | reviewed non-dosing hits: 5 | files scanned: 42`, same as the base (`LOG_dose_scan_new.txt`) |
| tag / strand / role / title / Decision / links | `diff` of the rendered boxes outside the two edited ones: identical (`cards_as_rendered_base.txt`, `cards_as_rendered_new.txt`) |
| repurposing_view.py check --lang all | all ten lines "current" (full and shareable; en it fr es de) |
| test_repurposing_view.py (complete run, no timeout) | `Ran 241 tests in 946.075s` then `OK` (`LOG_test_repurposing_view.txt`) |

## 6 · Retrieval and negatives (dated 2026-12-05)

| item | route and depth |
|---|---|
| Olsen (PMC4908180, PMID 27259049), Niceforo (PMC7927654, PMID 33468503), Mehvari (PMC4815530, PMID 27099849; Table 2 image), Ranard (PMC7947595, PMID 33733036), Shaukat (PMID 30361190), Serce Pehlevan (PMC13378201, PMID 42092735) | held files, body (V); identifiers resolved with the PubMed converter before any statement |
| Skripuletz (PMID 25524711, no PMC), Sidiartha 2021 (no PMID) | read-only PDF fetches of the links the dossiers name, body (V); no 403 or challenge met |
| Chen 2025 (PMID 41317319) | abstract (PubMed) and the Fig. 7 caption (held ZFIN page); body not read |
| Ogunmekan 1989 (2643513), Raju 1994 (8156959), Cpt2 mouse (32123009 / PMC7189099) | abstracts only (A) |
| negatives | Sidiartha: no PubMed record (title-word search, 2026-12-05). No absence sentence was entered on any card; the two removed ones (R4, L2) were not replaced. ADV-541's two "not found after" statements (riboflavin and levocarnitine) were not re-run and are not relied on here |
| not done | juvenile single-nucleus and sex-split contrasts of riboflavin (already in `flavins.md`); Chen body; Ogunmekan and Raju bodies; Cpt2 body (blood claims of `compartments.md` not re-opened) |

## 7 · For ADV (decisions and observations outside the order)

1. **The four deltas are not linked from the cards** (links had to stay identical). Other cards link "Reviewed additions of 2026-12-05"; adding that link to these four is a one-line edit per register cell if ADV wants it.
2. **Decision boxes untouched** ("Parked for WWOX trial prioritization" / "an unselected WWOX trial" / "trial prioritization"): ADV-540.
3. `research_portfolio.tsv` row RP-046 still quotes the ADV-541 finding with "one child with FLAD1 variants"; the corrected statement is three lines, within range for the child only (R1). Not edited (not my row).
4. Text-versus-table or text-versus-legend disagreements found in the sources themselves: Mehvari malondialdehyde P (text and Table 2 0.07, Fig. 2 caption 0.003, abstract "< 0.07"), Mehvari EEG P (0.001 against 0.002), Ranard Tnf (text significant, Fig. 4 legend trend). These are facts about the papers, now in the deltas.

## 8 · Validation rule

- **Decision named:** whether the four live cards are deployed again with the repaired wording.
- **Minimum useful result:** the riboflavin question no longer attributes a normal FAD pool to WWOX, and every result named on the four cards carries species or system, comparator and, where it exists, the PMID; achieved for all four.
- **GO action:** deploy the landed build (section hash above) to Pages as the next step ADV chooses; the four cards change, nothing else.
- **NO-GO consequence:** the live cards keep one unsupported phrase (riboflavin), a double meaning (citicoline) and two omissions that change the reading (tocopheryl, levocarnitine); the repaired text stays in the repository and can be deployed later.
- **Inconclusive use:** if ADV judges the paragraphs too long to deploy (section 4), deploy the riboflavin and levocarnitine cards as repaired (2.2 to 2.3 times the median, one fault each fixed) and send the citicoline and tocopheryl paragraphs back for the fold move named in section 4; the unsupported riboflavin phrase is fixed either way by its box alone.
