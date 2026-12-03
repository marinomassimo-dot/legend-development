# ADV-397: open routes to the Methods of PMID 33914858 (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Reference genotype class only; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug anywhere. No mandate bound; no outside contact, no spend, no authentication; no frozen or sealed item touched (RP-045 untouched); no SCI_CODEX file opened. External-contribution intake: none. Cost: last section.

## Decision first

1. **The Methods of PMID 33914858 were not reached.** No PMC id, no open-access licence ("All rights reserved"), no preprint, and the one "free" publisher link that Europe PMC lists returned a Cloudflare challenge page (403) on 2026-12-03, as the held note did on 2026-09-11. Challenge recorded, route stopped. Route log: `ROUTE_LOG.md`.
2. **Of the three gaps (G3) of the pup brief, one closes at a lower rung, two stay open.**
   - *Line identity*: **closed at "open co-published Methods" depth, not at primary depth.** The neuron-targeted line is a Synapsin I Cre (stated as repository stock #003966) crossed with a floxed Wwox allele whose loxP sites flank exon 1, documented in Abdeen et al. 2013 (open); the cross is "male mice possessing one floxed allele of Wwox and Synapsin I Cre" × "mice carrying single or both floxed allele" (Breton et al. 2021, Methods, Animals). All three analysed genotype groups are Cre-positive. **The genetic background of the S-KO colony is still not stated anywhere open** (the only C57BL/6J statement is the founding of the floxed allele in 2013).
   - *Event definitions behind "beginning at P9"*: **open.** The only recording Methods sentence available is the held one ("recorded using a mobile camera, when monitoring the mice at the animal facility"). No open paper restates a camera schedule, a scale or a scoring rule for this line.
   - *P17 to P18 counts*: **open at primary level; held at supplement-legend level** (see section 3), and one open count set exists for the same line at P13 to P17 (slices, not animals).
3. **Predictions** (fixed before any route, `PREDICTIONS_ADV397_FIXED_BEFORE_ANY_ROUTE.md`): P1 (a PMC body exists) **missed**; the publisher 403 **hit**; P3 (Cre stock named by repository) **hit, but from a co-published paper**; P3 background named: **missed** (not named for the colony); P4 (no scoring scale, no scheduled video) **consistent but not tested** (the primary Methods were not reached; no open paper contradicts it); P5 (small n per panel) **consistent** with the held legends (n = 3 against 3). Explanation E2 (line identity yes, onset opportunistic) stands as the better-supported reading of what is available; the counterexample (a sentence with a scheduled observation window or a stage scale) was searched for and **was not found**. Not found after: pattern search (video, camera, racine, tonic, "spontaneous seizure", monitoring) on 2026-12-03 in the full-text XML of PMC8649866 and PMC13343157, and (video, seizure, P9, P17, P18, genotyp, Cre) in PMC8609180; the review PMC8623516 and the allele paper PMC3943428 were searched for line and allele words only. This is a negative over those papers and those strings, not over the primary.
4. **Blind reader** (one delegate, sonnet, medium, given only the extracted passages and 12 claims): 3 SUPPORTED as drawn, 1 SUPPORTED by chaining two passages, 4 PARTLY, 3 NOT SUPPORTED, 0 CANNOT TELL (table in section 4). Two of my claims were corrected by it (C3 sex of the partners; C12 one of two Introductions does not attach the promoter to the deletion), and the report adds ten ambiguities inside the passages, of which five matter to a laboratory (section 5).

## 1. Identity checks before writing "not held"

PMID 33914858; DOI 10.1093/brain/awab174; PMC id none (Europe PMC `inPMC` N; PubMed tool: `found_in_pmc` 0). Tracked files searched by PMID, DOI and "Repudi 2021" first author with the title fragment "Neuronal deletion of Wwox": held ingestion `analysis/repudi2021_complete_bundle_ingestion_20260923.md` (publisher HTML metadata, supplement PDF and figure legends, supplement spreadsheets, video containers; the Methods body is absent, stated there). Not found after: the strings above, 2026-12-03, open sources listed in `ROUTE_LOG.md`.

## 2. What the open papers give (depth labels)

Depth label key: **PRIMARY** = Methods of PMID 33914858 (not reached); **OPEN CO-PUBLISHED METHODS** = Methods of another paper of the same consortium that used the line; **RESTATEMENT** = a later paper's one-sentence description; **HELD, SUPPLEMENT LEGEND** = quoted in the held ingestion from the primary's supplement; **HELD, MAIN-TEXT SENTENCE**.

| Item | Statement | Species, unit | Depth | Locator |
|---|---|---|---|---|
| Floxed allele | two loxP sites flanking exon 1 of Wwox; Cre-mediated deletion removes exon 1 | mouse, allele | OPEN CO-PUBLISHED METHODS (the allele's own paper) | Abdeen 2013, J Cell Physiol, PMID 23254685 / PMC3943428, Results "Generation of mice with targeted flexed-Wwox allele" (passage P2.13); and Breton 2021 Methods, Animals (P1.43) |
| Floxed allele founding | clones injected into C57BL/6J blastocysts; chimeras mated to C57BL/6J females | mouse, founders only | OPEN CO-PUBLISHED METHODS | Abdeen 2013, Materials and Methods, "Electroporation of ES cells and generation of chimeras" (P2.8). **Does not give the S-KO colony background** |
| Driver | Synapsin I Cre, repository stock #003966 | mouse | OPEN CO-PUBLISHED METHODS | Breton 2021, PMID 34634460 / PMC8609180, Methods, Animals (P1.43) |
| Cross | male with one floxed allele and Synapsin I Cre × mice carrying one or two floxed alleles (sex and Cre status of the partners not given) | mouse | OPEN CO-PUBLISHED METHODS | same (P1.43) |
| Groups | S-KO (fl/fl, Cre+), S-HT (fl/+, Cre+), S-WT (Wwox +/+, Cre+); all Cre-positive | mouse, genotype | OPEN CO-PUBLISHED METHODS | same (P1.43); legend of Fig. 1 of Breton |
| Link to the primary | the review states that the cell-type-specific lines used the conditional null mice of reference 43 (Abdeen 2013) | mouse | RESTATEMENT | Steinberg and Aqeilan 2021, Cells, PMID 34831305 / PMC8623516, section 2.2 (P3.24) and reference-list entry 43 |
| Same line, same lab | later papers restate that neuronal deletion with the synapsin promoter gives severe epilepsy and death at 3 to 4 weeks | mouse | RESTATEMENT | Obeid 2026, PMID 42422765 / PMC13343157, Introduction (P5.7); Repudi 2021 EMBO Mol Med, PMID 34747138 / PMC8649866, Introduction (P4.9; the Synapsin I promoter appears there only for the vector) |
| Event onset | "beginning at P9", tonic-clonic, 68.5 ± 13.4 s, "n = 6 of P14-18" (spread type and unit of n not stated) | mouse, S-KO | HELD, MAIN-TEXT SENTENCE | held ingestion, section F.1 (H1) |
| Event recording | "recorded using a mobile camera, when monitoring the mice at the animal facility" | mouse | HELD (Methods sentence quoted in the ingestion) | held ingestion, section F.1 (H2) |
| Counts, P17 | cerebellar CC1 and NG2 positive cell counts "from three identical sections ... (S-Control, n = 3; S-KO, n = 3)" | mouse; unit of n unclear (sections or animals) | HELD, SUPPLEMENT LEGEND | Suppl. Fig. 6C-D (H3) |
| Counts, P17 | hippocampal RNA-seq, "S-KO (n = 3)", total n = 14 | mouse, hippocampi | HELD, SUPPLEMENT LEGEND | Suppl. Fig. 4A (H4) |
| Counts, P13 to P17 | neocortical slices with spontaneous bursting: 36 of 42 slices from 24 S-KO; 4 of 23 slices from 14 S-HT; 0 of 11 slices from 7 S-WT | mouse; unit = slice (animals in the same sentence) | OPEN CO-PUBLISHED RESULTS, text naming the primary's Fig. 1A | Breton 2021, Results, first section (P1.10) |

Counts at P18: nothing new; the held Suppl. Fig. 5B, 6 and 7C legends carry no animal count in the quoted lines.

## 3. What this changes for the pup brief

- **Line identity can be stated to a collaborating laboratory now**, at open co-published depth: alleles (floxed exon 1; Synapsin I Cre, stock number), the cross, the three Cre-positive control classes. The brief's Section 3 cross suggestion ("one parent Cre-positive and floxed/wild-type, other floxed/floxed") agrees with the published one apart from which parent carries Cre, which stays the laboratory's choice. **Background, backcross state and the Cre allele name** stay open (the allele name belongs to the stock number and was not read in any passage). A question to the authors would close them in one line.
- **The onset sentence stays "age at first documented event in animals watched when monitored"**. Nothing found supports a defined onset; the brief's margins (3 days, continuous video from P4) stay needed. The 2013 floxed-allele paper reports that some founders of the homozygous floxed line had reduced Wwox levels without Cre and that the line was normal for about two years in its own colony; whether that holds for the S-KO colony is not stated (a control the brief already has: the Cre-positive heterozygous class; the fl/fl Cre-negative class is a suggested addition for the laboratory, UNCONFIRMED).
- **Counts**: the P17 measurements of the neuron-targeted line carry n = 3 against 3 in the held legends; the unit (sections or animals) must be read from the primary figures.

## 4. Blind reader (one delegate, sonnet, medium; given only `delegate_input/`)

| Claim (short) | Reader | My action |
|---|---|---|
| C1 floxed exon 1, Abdeen 2013 | SUPPORTED | kept |
| C2 Synapsin I Cre stock #003966 | SUPPORTED | kept; source is Breton, not the primary |
| C3 cross, male Cre carrier with one floxed allele, partners with floxed alleles | PARTLY: "females" is mine, not in the passage | **corrected**: partner sex not given |
| C4 all three groups Cre-positive | SUPPORTED | kept |
| C5 background C57BL/6 | NOT SUPPORTED (trap, as intended) | not written |
| C6 review ties the line to Abdeen 2013 | SUPPORTED by chaining the text and the reference-list entry | kept, wording "reference 43" |
| C7 slice counts | SUPPORTED, digits matched | kept, unit = slice |
| C8 scheduled continuous video, written scale | NOT SUPPORTED (trap) | not written |
| C9 camera sentence and duration | PARTLY: "mean" and unit of n not in the text | **corrected** in section 2 |
| C10 P17 n = 3 for two measurements | PARTLY: unit unclear, "animals" not stated | **corrected** (sections or animals) |
| C11 "Methods read, so onset defined" | NOT SUPPORTED (trap) | not written |
| C12 later papers restate the lesions | PARTLY: only one of two ties the promoter to the deletion | **corrected** in section 2 |

The reader was given three traps (C5, C8, C11) and judged all three NOT SUPPORTED without using outside knowledge (it reports being tempted on C5 and on the meaning of the cell markers and not using either).

## 5. Ambiguities the reader found that a laboratory should resolve (kept)

1. The held legends say "S-Control"; Breton defines S-WT, S-HT and a pooled S-CTL. Whether S-Control equals S-WT, S-CTL or a Cre-negative class is not stated.
2. The unit of n in the P17 legends (sections or animals; hippocampi).
3. Age of recording against age of onset: P9 (sentence) against P14 to P18 (n = 6) against P13 to P17 (slices); and "n = 6" may count animals or events.
4. Quality of the floxed allele before Cre (reduced Wwox in some founders; retained FRT cassette not stated as removed).
5. Cre timing and completeness in neurons of this colony (no passage states it).

## 6. What I did not do, and limits

- No second reader. The three claims on which the brief's next lines depend (stock number, cross, groups) rest on one paper's Methods sentence (Breton, Animals); a second open paper of the same consortium naming the same cross would be a cheap check, none was found in the five opened.
- Only selected passages of the open papers were read (receipts prepared as `queried_not_full_read`, `FULLTEXT_READ_RECEIPTS_PREPARED_NOT_APPENDED.md`); no complete read of any of them, and none for the primary.
- Raw XML of the open papers is outside git (private job folder, hashes in `ROUTE_LOG.md`); the Methods of the electrophysiology paper contain drug concentrations, which the programme keeps out of every repo file.
- The Unpaywall API (asks for a contact address) and the authors were not used; no PDF was requested from the operator.
- I did not edit RP-054 or RP-017 rows or Sections 1 to 14 of the brief; only the dated foot Section 15 was added.

## 7. Cost (session_model_census.py --json --dir, own project folder, read back before the final commits)

| Window | Model run | Turns | Effort read back | Cache creation | Cache read | Output | Peak context |
|---|---|---|---|---|---|---|---|
| This session | claude-sonnet-5-5 (all turns) | 47 | high | 146,273 | 4,336,877 | 31,133 | 156,979 |
| The single delegate (blind reader) | sonnet, medium as asked (not read back by the census: its transcript was not read; harness report only) | not counted | medium (asked) | not read | not read | not read | 39,941 subagent tokens in total, 5 tool uses, 79 s (harness notification) |

A few turns after the census (landing) are not counted.

## 8. Files

`PREDICTIONS_ADV397_FIXED_BEFORE_ANY_ROUTE.md`; `ROUTE_LOG.md`; `routes/` (JSON search records, headers of the challenge page, citing-paper list); `delegate_input/` (PASSAGES_OPEN_SOURCES.md, PASSAGES_HELD_AND_REFERENCE.md, CLAIMS_TO_JUDGE.md); `delegate_output/READER_REPORT.md`; `FULLTEXT_READ_RECEIPTS_PREPARED_NOT_APPENDED.md`; `extract_passages.py`, `grep_paragraphs.py`; the brief's Section 15 in `../adv390_pup_cohort_brief_sci_20261203/COLLABORATOR_BRIEF_WWOX_PRESEIZURE_PUP_PANEL.md`.
