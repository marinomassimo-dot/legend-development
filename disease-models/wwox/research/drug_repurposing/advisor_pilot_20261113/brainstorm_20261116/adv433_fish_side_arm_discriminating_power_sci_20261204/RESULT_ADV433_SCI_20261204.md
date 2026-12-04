# RESULT ADV-433: discriminating power of the fish side arm beside Stage 1 (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class and published aggregates only; no individual-level record; no dose, regimen, concentration or exposure figure of any drug in this folder (sources print some; none copied: `[amount omitted]` and `[treatment window omitted]` in the source lines; the only concentration-like string left is the vehicle's, "1% DMSO", in the reader's copy and one source line). Codex dossiers not opened, SCI_CODEX not contacted, no mandate bound or touched, mandate_watch not touched, no outside contact, no spend, no PDF or full text requested from the operator, the held ADV-407 worktree not read or cited, frozen RP-045 and sealed ADV-174/ADV-175 untouched. Order: `assignments/ADV-433.md` (main 285985448). Method was mine. No external report is involved. Duplicate check by content: QUERIES Q14 and the note section 2.

Cost (`session_model_census.py --json --dir <own project folder>`, before this file was written): 69 turns, claude-sonnet-5-5 on every turn, effort label high, peak context 253,612 tokens (over the 250k line at the end; no checkpoint was needed because the work was already in files), cache read 9,887,805, cache creation 242,906, output 71,652. One delegate (legend-delegate, sonnet, effort dispatched medium; it could not read the effort back): 61,664 tokens, 4 tool uses, about 175 s.

Files: `PREDICTIONS_ADV433_FIXED_BEFORE_SEARCH.md` (commit b06c783b1), `NOTE_ADV433_FISH_SIDE_ARM_DISCRIMINATING_POWER.md` (the design note, final), `SOURCE_LINES_ADV433.md`, `QUERIES_ADV433.tsv`, `DELEGATE_BRIEF_BLIND_READER.md`, `delegate_in/` (NOTE.md and SOURCE_LINES.md exactly as the reader saw them, sha-256 132438b2... and 26b31b83...), `delegate_out/READER_REPORT.md` (as delivered), this file.

## Decision first

1. **Drop the fish side arm from the Stage 1 brief.** It would add a measurement, not a discrimination. Reasons (note sections 4, 5, 7): the contrast Stage 1 is built around (receptor against activity, K3) has no fish counterpart in the sources read, because a bath arm has no measured engagement and no activity-matched comparator; the published fish readouts are migration and sheaths, not a stage-specific newly-formed-cell density, so no fish outcome lands on a Stage 1 label; and no Stage 1 design choice (comparator class, exposure window, marker set, Stage 2 trigger) is set by a fish result. The criterion separating DROP from HELD LEAD is written in note section 7.
2. **A premise of ADV-427 is wrong and is corrected here.** The antagonist-in-wild-type-fish experiment is not "to be built": Piller 2021 (PMID 33975920, PMC8221590) treated wild-type zebrafish embryos with NBQX and found fewer dorsally migrated OPCs (p = 0.0305, DMSO n = 31, NBQX n = 30; the legend does not say whether n counts animals or somites), no change in proliferation or death (text only, "data not shown"), and no change in dorsal myelin internode number or length in wild-type and heterozygous larvae (wild-type n = 22 and 25), while NBQX decreased internodes in gria4a mutants (p = 0.0347). ADV-427 and ADV-386 held that paper at abstract depth only (Europe PMC fullTextXML returned HTTP 500; the PubMed tool returned the abstract); the PMC article page returned the full text. Proposed dated line for ADV-427 is in the last section; I did not edit that file (no assignment names it).
3. **The fish literature has nulls and contradictions, and no record of more differentiating cells under reduced activity or glutamate signalling** (records read, mostly abstract depth): Piller internodes unchanged in wild type; Koudelka CoPA axons normal after vesicle-release block; Almeida and Macklin repetitive ensheathment independent of activity; Hines initiation did not require activity; Marisca activity-dependent division belongs to an OPC subgroup distinct from the cells that make oligodendrocytes. Piller's authors hypothesise (not result) that calcium-permeable AMPAR signalling may block differentiation, and say NBQX has an opposite effect in wild type and gria4a mutants; the mutant direction was not read at panel level. Eight AMPAR subunit genes exist in zebrafish and gria2b rises in gria4a mutants: paralogue and within-family compensation are documented in the species, which is the compensation question for any wwox line.
4. **Amphibians:** nothing with an AMPAR antagonist and oligodendrocyte-lineage readout was found (PubMed 0 records; Europe PMC titles screened); Xenopus appears in demyelination, remyelination, imaging and one stimulus-pattern study.
5. **Sleep side (questions only, note section 8):** a wwox germline line could in principle give the first vertebrate sleep datum, but seven questions must be answered by a partner first: stock existence, homozygous viability to tracking age (the only viability observation is the morphant dying within one week), maternal contribution, genetic background and outcrossing, within-family or paralogue compensation, whether the morphant's pericardial oedema recurs, and whether a seizure-like state exists. ADV-427's decision (ii) stands unchanged.

## Predictions against outcomes (failures first)

| # | Prediction | Outcome |
|---|---|---|
| P1 (75 %) | no published fish or amphibian antagonist study counts OL-lineage cells or sheaths | **REFUTED** for fish: Piller 2021 (NBQX, wild-type embryos, OPC and internode counts). Amphibians: holds (none found) |
| P3 (60 %) | OPC glutamate signalling tested only genetically, gria4a loss unfavourable | **Partly refuted**: an antagonist arm exists in the same paper; gria4a loss is unfavourable (fewer dorsal OPCs and internodes) as predicted |
| P5 (70 %) | held lead, not added | **Partly refuted**: the outcome is DROP; the note defines the criterion separating drop from held lead |
| P2 (70 %) | activity dependence present but subtype-dependent, at least one null | holds (four nulls or contradictions, above) |
| P4 (80 %) | age mapping not stated | holds (UNCONFIRMED in note section 4) |
| P6 (65 %) | at least one partner question not in ADV-427's step list | holds: maternal contribution, genetic background and outcrossing, seizure-like state, transcript check in homozygotes |
| P7 | no dose, concentration or amount | holds (grep; the vehicle string noted above) |
| P8 | reader: at least 3 CANNOT | holds (many; below) |

The predictions file was written after the held-file reads and before the first literature query of this window, but it was committed (b06c783b1) only after the queries and the Piller read; the order of events in this session is the only evidence that the text was fixed before the search.

## Blind reader (one sonnet delegate, medium; report as delivered)

67 statements checked against the cited lines only: MATCH about 40, MISMATCH 3, CANNOT about 24 (a statement can carry a mixed verdict); 14 reasoning gaps; no dose or guidance found. Changes made (the reader's copy is kept in `delegate_in/`):
- MISMATCH: "a contrast without engagement is UNRESOLVED" widened a line about a flat result (fixed to "flat result"); "all other fish records about larval spinal cord or hindbrain" (Turan names larvae and adult brain; fixed); "M6 lists one record" cited the wrong line (the sentence is ADV-427 section 1, added as M10).
- CANNOT items turned into added source lines: the three contrasts K1 to K3, the O1 to O7 labels, design size, sentinels, the cell-autonomous wording of the abstract (P1n), the pericardial oedema (M11), the human locus statement (M12), the age and treatment-window statement (P1o, including a discrepancy in Piller's own wording about the internode readout age that I did not resolve), the list of ten papers scanned. Left unsupported by design (a limit of excerpts): absence statements about what Piller lacks.
- Reasoning gaps repaired in the note: "cannot be separated" became "no counterpart in the sources read"; the logic that any outside result fails the rule by definition was replaced by a question about design choices; "repeated, not built" became "an earlier version exists; the arm would add what it lacks"; "favours" defined as literature-level support, not a Stage 1 label; Piller's hypothesis and opposite-effect line added to the "increased" row; the minimum useful result and GO action now name a design choice; "cheap" removed; the "drop" against "held lead" criterion written; the undefined "(investigated only in fish)" restated with K1 to K3.
- Not repaired, stated here: the reader's point that 56 to 72 hpf and 3 dpf are the same age is correct, and the note now says so; the difference that matters is the treatment windows, which the sources give and I omitted as a schedule, so the reader could not check it. Not re-verified by a second read after the repairs.

## Access results (recorded, not worked around)

Europe PMC fullTextXML for PMC8221590: HTTP 500; PubMed tool: abstract only, no full text; the PMC article page (HTML) returned 200 and was read. No refusal, challenge page or classifier event occurred in this window. The Lee 2025 supplement route stays stopped (not touched).

## Absence sentences (strings, corpus, date 2026-12-04)

- An AMPAR antagonist experiment on zebrafish oligodendrocyte-lineage counts or myelin: found once (Piller 2021); not found in nine other zebrafish OL or myelin papers searched by string in their PMC page text, references included (QUERIES Q12), nor by Europe PMC title and abstract (Q9: 2 records, Piller and a review).
- The same in Xenopus, tadpole, axolotl or amphibian: not found after PubMed Q3 (0), Europe PMC Q8 and Q10 (titles of the first 25 of each screened).
- A fish assay with measured engagement and an activity-matched comparator for an AMPAR antagonist: not found in the records read; not "never".
- A wwox germline fish phenotype or sleep datum: unchanged from ADV-427; not re-searched.

## Limits

Abstract-level for most fish records; PMC page text for Piller (figure images not viewed, the mutant direction of NBQX not read at panel level); Li 2024 and Turan 2021 not scanned in full text; the Europe PMC lists were screened by title; one PubMed query (Q4) broke on its OR operator and is recorded as failed; no reading receipt is claimed for any paper in this act; no registry, roadmap, portfolio or card was edited.

## Proposed dated lines (not applied)

- For ADV-427 (owner of its folder): "ADV-433 (2026-12-04, SCI): RESULT_ADV433_SCI_20261204. Correction to the map's rows 'AMPAR-dependent network activity and AMPAR antagonists' and 'Myelin Stage 1' and to decision (i): an NBQX arm on wild-type zebrafish with OPC and myelin-internode counts is published (Piller 2021, PMID 33975920, full text via the PMC page); the arm is not 'to be built'. The same note finds it adds a measurement only and recommends dropping it from the Stage 1 brief."
- For ADV-386 (owner): its Piller row (abstract depth, 'counts not stated') omits the NBQX arm; same source.
- For ADV (RP-017, RP-049): "ADV-433: fish AMPAR side arm to Stage 1 dropped as measurement-only; wwox fish sleep line stays a held lead with seven partner questions."

Lesson candidate (existing home: the memory 'Absent artefact is often misplaced' and 'Access-route failure is not held status'): when Europe PMC fullTextXML returns HTTP 500 and the PubMed tool returns abstract only, the PMC article page itself may still return the body; two prior windows recorded 'abstract depth' where this route worked.
