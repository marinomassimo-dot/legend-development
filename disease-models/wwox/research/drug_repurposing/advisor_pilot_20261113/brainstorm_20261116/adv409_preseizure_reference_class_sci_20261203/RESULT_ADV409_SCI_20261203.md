# ADV-409 result: a literature reference class for pre-seizure molecular, cellular and myelin-stage readouts in genetic early-onset epilepsy models, and what it says about forecast F3 (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Rodent literature at gene and readout-class level; no individual-level detail; **no dose, regimen, concentration or exposure figure of any compound appears in this folder**. No outside contact, no spend, no mandate bound, `mandate_watch` not touched, SCI_CODEX not contacted and no Codex file opened (ADV-137, a held package of another window, was read). RP-045 and the sealed ADV-174/ADV-175 material untouched. No external report was involved, so no report hash applies. Depth ceiling: abstract or open full text, labelled per row. Rule, queries and predictions fixed before any search: `PREDICTIONS_ADV409_FIXED_BEFORE_ANY_SEARCH.md` (commit 99d7e309e). Measured cost of this window (`session_model_census.py --json`, own project folder, 2026-12-03): 70 turns, model claude-sonnet-5-5 throughout, effort high, first-turn context 31,417, peak context 253,985, cache read 9,497,351, cache creation 243,279, output 94,486 tokens; the one delegate (sonnet, medium) used about 35,800 tokens in 8 tool calls and is not in that census.

## Decision first

1. **The reference class exists and is very thin for the readouts of the pup brief.** After the inclusion rule was applied (and one re-check of rule I3, section 6), the primary class is **9 study cells from 8 papers (mouse 8 cells, rat 1)**; 7 more cells from 5 papers belong to models whose documented onset is later than P35 (tier L, sensitivity only); 3 cells first coded as primary were removed by I3 (their own paper puts the measurement at the age of onset or contradicts itself about onset). Per readout class (primary): neuronal 4, oligodendrocyte-lineage 2 (one paper, rat and mouse), astrocytic 2, signalling 1, interneuron 0, metabolic 0. **No class reaches n = 10; no PUP-class readout (oligodendrocyte-stage ratio, GSK-3 or STAT phosphorylation, sterol markers, interneuron markers) has even one primary cell** (interneuron markers: 2 cells in tier L). Table: `TABLE_ADV409_CODED_ROWS.tsv`; counts: `receipts/compute_counts_V2.output.txt` (first coding with 12 cells: `receipts/compute_counts.output.txt`).
2. **Share with a pre-seizure deficit (direction share; replicate unit: study cell, species mouse unless stated).** All primary cells with a defined deficit direction: **2 of 6 = 0.333 (exact 95% interval 0.043 to 0.777)**; any difference at all (deficit, opposite or direction-free change): **5 of 9 = 0.556 (0.212 to 0.863)**. **No cell is in the opposite direction**. By class: neuronal 2 of 3 (0.667; 0.094 to 0.992) with one more direction-free transcript change; **oligodendrocyte-lineage 0 of 2 (0 to 0.842)**; astrocytic 0 of 1 with direction (plus one direction-free cytokine rise); signalling 1 of 1 direction-free change (mTOR pathway up). **Germline models (stratum G): deficit 1 of 5 with direction (0.200; 0.005 to 0.716), any difference 3 of 7 (0.429; 0.099 to 0.816). Neuron-targeted or conditional (stratum N): 2 cells, deficit 1 of 1, any difference 2 of 2 (n too small to read).**
3. **What the class says about the pup brief's readouts.** The two oligodendrocyte-lineage rows (Wag/Rij rat and Scn8a+/mut mouse, one abstract: oligodendrogenesis and myelination increased in the seizure network "evident only after epilepsy onset") are **pre-seizure nulls, 0 of 2, abstract depth, onset age unverified**; the one astrocytic stain-level row at body depth is a null (Scn1a+/-, GFAP mRNA, GFAP intensity, density and Sholl all not different before PN20; n 5 to 12 mice per arm); the neuronal rows that show a deficit are protein or cell-count readouts of the cell type in which the gene acts. **Where the readout is a cell type other than the one the gene acts in (flag X), the deficit share is 1 of 4 (0.250; 0.006 to 0.806); where it is the gene's own cell type (flag A), 1 of 2 (0.500).** These are counts of 4 and 2: they illustrate, they do not test (section 4).
4. **Against F3 (rank 3, P(PRESENT) 0.40, ABSENT 0.40, UNINFORMATIVE 0.20; per readout GSK-3 0.30, sterol 0.35, OPC 0.25, pSTAT1/3 0.25).** The pre-declared rule updates a readout only where a PUP-class cell has n of at least 5 in the matching stratum; none has. **The mechanical result is "no update": P(PRESENT) stays 0.40.** A computed sensitivity (`receipts/f3_sensitivity.output.txt`, same correlation factor 0.672 as the sheet) shows that the headline is insensitive to the OPC readout: OPC 0.25 to 0.15 changes P(PRESENT) from 0.400 to 0.382; to 0.05, 0.363; only moving all four readouts together moves it by more than 0.05 (all four at 0.15 gives 0.257). **Recommendation (not an edit of the sheet): keep 0.40 / 0.40 / 0.20; if the sheet is revisited for another reason, give the OPC stage ratio its own line as the readout the class speaks to most (nulls before onset in two models, a different cell type from the one the gene acts in) and nothing else.** Nothing in the class supports raising any PUP readout.
5. **Weight of the pre-seizure arm in the programme order.** The class can neither raise nor lower it: the literature has no row for three of the four pup readouts, and the rows it has are 9 reports under reporting bias that points toward deficits. It does say something about the *design*: stain-level glial and oligodendrocyte-lineage readouts before onset are mostly null in the few places they were measured (here 0 of 3 with direction; ADV-137, 2026-11-21, independently found "mostly no difference, one rise" for stain-level glial markers and a rise in some cytokine readouts), so a pup cohort that powers only for large effects in those readouts should expect ABSENT as the common outcome and say so before the measurement; this is what the ABSENT category of the sheet already does. A *discovery* arm is justified by the absence of data, not by a prior from this class.
6. **Blind recompute.** One delegate (sonnet, medium) received the anonymised 19-row table and the counting rules and nothing else; it reproduced every n, k, proportion and exact interval of the first-coding (12 primary cells) tables, the sensitivities, the paper-level check, the reporting counts and the F3 mapping (prediction 13 scored below). The table was then revised by the I3 re-check; I ran the delegate's own script (`delegate_blind/blind_calc.py`) on the revised table (`INPUT_TABLE_V2.tsv`): its output (`delegate_blind/RESULT_V2_RUN_OF_DELEGATE_SCRIPT.txt`) matches my script's on every number checked. That second step is a re-run of the delegate's code by me, **not** a second blind pass.

## 1. Routes, each once (full log: `receipts/route_log_epmc.txt`, `receipts/route_log_r4.txt`, `receipts/route_log.txt`)

| Route | What | Result |
|---|---|---|
| R1 | Europe PMC REST, planned queries Q1 to Q8 (one page up to 100, core records, regex screen) | hit counts 29, 4, 2, 9, 14, 4, 4, 1; screen survivors 29, 3, 2, 8, 6, 2, 4, 1; union 31 records, **many off-topic** (a brain MRI paper, Alzheimer models, reviews); HTTP 200 on all |
| R1 addendum A1 | **Post hoc**, written after seeing those counts and the 31 titles and before any abstract was read: Q9 (a list of 31 human early-onset-epilepsy genes AND a widened set of 27 pre-onset phrases AND mouse or rat), Q10 (widened pre-onset phrases AND readout-class words AND genetic terms AND epilepsy) | Q9 hit 93, survivors 39; Q10 hit 11, survivors 11; HTTP 200; **union of all ten queries 55 unique records, all read at abstract depth** (below the cap of 120) |
| R2 | PubMed connector, Q1, Q3, Q4, Q7 in PubMed syntax, 10 records each | totals 576, 31, 81, 21; 40 PMIDs returned, 31 not in the Europe PMC union; metadata returned for 20 of the 31 (11 not returned, not chased); **1 new eligible paper (Knowles 2022, 2 cells)**. PubMed translated the quoted phrase "before seizure onset" into a loose OR of seizure AND onset, so ranking was broad |
| R3 | Europe PMC citation and reference lists of the first counted P1 papers | **not run**: the table had too few P1 papers with a body read to justify it (2 P1 cells) and the planned stop was reached with the queries; recorded as a skipped route, not a refusal |
| R4 | Europe PMC `fullTextXML` for PMC ids | PMC9159254 and PMC13285258 HTTP 200 (read); PMC3390029 **HTTP 500, route ended**; PMC13533332 requested once more after that 500 and also HTTP 500 (**a breach of my own stop rule: the second request should not have been sent**); no further R4 request |
| R5 | **Post hoc**, labelled: PubMed connector `get_full_text_article` for five PMC ids (3 whose R4 request failed, plus 2 more) in one call, result saved to a file and read with keyword windows (the `ft_kwic` script in the `scripts` folder) | HTTP-level success; five full texts read at body depth (Cntnap2, DS thalamus, Tsc1-GFAP cKO cytokines, Gabrg2 A105T, Arx(GCG)10+7). This is a different tool from R4 and not a retry of the failed request, but it exists only because R4 failed; stated here so that the reader may disagree |

No challenge page, no refusal and no safeguard stop occurred; the only non-200 answers were the two HTTP 500 above. Full-text copies and raw record dumps of third-party papers were not kept in the folder (release surface); survivor lists (identifiers, years, titles) are in `receipts/*_survivors.tsv`.

## 2. The coded table (primary class, after the I3 re-check)

Row, paper, species, model, stratum (N neuron-targeted or conditional; G germline), tier, readout class, outcome, autonomy flag (A gene's own cell type; X other cell type; U unclear), depth, replicate unit and n where stated. Full columns and locators in `TABLE_ADV409_CODED_ROWS.tsv`.

| Row | PMID | Model | Str | Readout (pre-seizure age vs onset) | Class | Outcome | Aut | Depth | Unit and n |
|---|---|---|---|---|---|---|---|---|---|
| R01 | 26003087 | Tsc1-GFAP cKO, mouse | N | cytokine and chemokine mRNA, 2 weeks vs seizures from about 3 weeks | astro | altered-other (3 of the panel up) | A | body | mice, n at 2 weeks not extracted |
| R05 | 30593850 | stargazer, mouse | G | AMPA-receptor subunit protein, PN13-15 vs PN17-18 | neuronal | deficit (GluA1, 3, 4; GluA2 null before onset) | A | abstract | not stated |
| R06 | 41841337 | Scn1a+/-, mouse | G | GFAP mRNA and protein, density, Sholl, before PN20 vs PN20 | astro | none | X | body | mice: 12 vs 8 (mRNA), 6 vs 7, 6 vs 7, 5 vs 5 |
| R07 | 35501379 | Wag/Rij, rat | G | oligodendrogenesis and myelination, "before onset" | oligo | none | X | abstract | not stated; onset unverified |
| R08 | 35501379 | Scn8a+/mut, mouse | G | same | oligo | none | X | abstract | not stated; onset unverified |
| R09 | 34877936 | Tsc1 inducible KO, mouse | G (assumed) | ion-channel transcripts "just before onset" | neuronal | altered-other | U | abstract | not stated |
| R10 | 42615842 | Tsc1-GFAP cKO, mouse | N | KCC2 protein "including prior to onset" | neuronal | deficit | X | abstract | not stated |
| R11 | 39374769 | Scn1a E1099X/+, mouse | G | mTOR signalling "prior to onset" | signalling | altered-other | U | abstract | not stated |
| R12 | 42424614 | Scn1a+/-, mouse | G | VGLUT1, VGLUT2 and total synapse counts, P13-17 | neuronal | none | A | body | 25 mice across genotypes, 3 fields per mouse; flag: window overlaps the third postnatal week |

Tier L (onset after P35; listed, counted in the sensitivity only): Pten cKO in POMC-Cre neurons (Gad67 lower at 6 to 8 weeks, mossy-fibre sprouting before onset), Cntnap2 knockout (neuronal migration, GAD1 interneuron number at P14; n 3 mice per genotype per age; **PUP-int**), Scn8a N1768D (cortical GFAP not different at P21-24, n 5 against 5 mice; abstract: reactivity only after onset), Scn8a N1768D transcriptome (pre-onset, sex-dimorphic), synapsin II knockout (endocannabinoid levels). **Removed by I3 after the held-read check (listed with reasons in the table, `counted = N-I3`):** Arx(GCG)10+7 at P7 (apoptosis and Arx-positive density; P7 is the paper's own spasm-onset age: ACTH was given P7 to P10 after spasm recordings, and ADV-137 reads it as "at onset") and Gabrg2 A105T (neuronal loss "prior to seizure onset" in the abstract, onset statements in the paper contradict one another, and the Methods place the Nissl staining after behaviour tests at 4 to 6 months).

## 3. Counts (primary 9 cells; exact Clopper-Pearson 95% intervals)

| Cell | n | deficit | none | opposite | altered-other | direction share | any-difference share |
|---|---|---|---|---|---|---|---|
| all | 9 | 2 | 4 | 0 | 3 | 2/6 = 0.333 [0.043, 0.777] | 5/9 = 0.556 [0.212, 0.863] |
| neuronal | 4 | 2 | 1 | 0 | 1 | 2/3 = 0.667 [0.094, 0.992] | 3/4 = 0.750 [0.194, 0.994] |
| interneuron | 0 | | | | | n/a | n/a |
| oligo | 2 | 0 | 2 | 0 | 0 | 0/2 = 0 [0, 0.842] | 0/2 |
| astro | 2 | 0 | 1 | 0 | 1 | 0/1 = 0 [0, 0.975] | 1/2 = 0.500 [0.013, 0.987] |
| metabolic | 0 | | | | | n/a | n/a |
| signalling | 1 | 0 | 0 | 0 | 1 | n/a | 1/1 |
| stratum G | 7 | 1 | 4 | 0 | 2 | 1/5 = 0.200 [0.005, 0.716] | 3/7 = 0.429 [0.099, 0.816] |
| stratum N | 2 | 1 | 0 | 0 | 1 | 1/1 | 2/2 |
| autonomy A | 3 | 1 | 1 | 0 | 1 | 1/2 = 0.500 [0.013, 0.987] | 2/3 |
| autonomy X | 4 | 1 | 3 | 0 | 0 | 1/4 = 0.250 [0.006, 0.806] | 1/4 = 0.250 [0.006, 0.806] |
| depth abstract | 6 | 2 | 2 | 0 | 2 | 2/4 = 0.500 | 4/6 = 0.667 |
| depth body | 3 | 0 | 2 | 0 | 1 | 0/2 = 0 [0, 0.842] | 1/3 = 0.333 |

Sensitivities (V2): primary plus tier L 16 cells, direction 5 of 10 (0.500; 0.187 to 0.813), any difference 11 of 16 (0.688); flagged rows removed 5 cells, direction 2 of 3, any difference 4 of 5; paper-level (one cell per paper per class) 8 cells, direction 2 of 5 (0.400; 0.053 to 0.853). First coding with the three later-removed rows (12 cells, 10 papers): direction 4 of 9 (0.444; 0.137 to 0.788), mixed 1; the change from 0.444 to 0.333 comes entirely from the I3 re-check, and the share is not stable at these counts. **Reporting among the 9 primary cells: replicate unit stated as animal in 3 (0.333), blinding stated in 3 (0.333), both in the same 3; these are exactly the three papers read at body depth**: an abstract cannot show either, so the share says as much about depth as about practice. Seven of nine cells (0.778) rest on the paper's own "before onset" label alone (tier P2); only two cells have a numeric gap (2 and 7 days).

## 4. The two explanations, scored

- **E1 (headline bias; abstract direction share above body share, both n of at least 4).** Not scorable in the revised table: abstract direction n = 4 (2 of 4 deficit), body n = 2 (0 of 2). In the first coding it was present (abstract 3 of 5, body 1 of 4) and flipped when two body-depth rows left. One feature fits E1 independent of counts: **one pre-seizure null (the DS thalamus synapse counts) is stated only in the body, not in the abstract**; the rows that put the pre-seizure null in the abstract (oligodendrocyte-lineage, Scn8a astrocyte) did so because the paper's message is "after onset".
- **E2 (cell autonomy; A share above X share, both n of at least 4).** Not scorable in the revised table (A with direction n = 2, X n = 4). Direction of the counts: A 1 of 2, X 1 of 4 (first coding A 3 of 4, X 1 of 5). It is **neither supported nor contradicted**; it remains a reason to treat the OPC stage ratio in a neuron-restricted line as the readout least likely to show a pre-seizure change, which the sheet's 0.25 already allows.

## 5. Predictions scored (section 4 of the predictions file)

| # | Prediction | Outcome |
|---|---|---|
| 1 | at least 40 counted cells (0.55); at least 25 papers (0.60) | **No**: 9 cells, 8 papers (first coding 12 and 10) |
| 2 | classes reaching n of 10: none 0.10; 1-2 0.55; 3 or more 0.35 | **None reached** (the 0.10 branch) |
| 3 | direction share 0.60 to 0.85 (0.60); none share at most 0.25 (0.70) | **No** (0.333; none cells 4 of 6 direction cells) |
| 4 | at least one opposite cell (0.85); one none cell each in neuronal and interneuron (0.60) | **No** (0 opposite cells; interneuron n = 0) |
| 5 | signalling any-difference share 0.75 to 1.00 (0.70) | **Not scorable** (n = 1; 1 of 1) |
| 6 | PUP-oligo, PUP-sterol, PUP-sig n below 5 (0.80, 0.95, 0.80); PUP-int n of at least 5 (0.65) | **First three yes (n = 0); PUP-int no** (0 primary, 2 with tier L) |
| 7 | stratum N at most 35 percent (0.70); N reaches 10 in any class (0.25) | **Yes** (2 of 9); no |
| 8 | E1 present if scorable (0.65) | **Not scorable** (present in the first coding) |
| 9 | E2 present if scorable (0.70); X reaches n of 4 (0.50) | **Not scorable**; X n = 4 reached |
| 10 | unit at most 30 percent; blinding at most 30 percent; both at most 15 percent; P2 at least 40 percent; gap at most 3 days in at most 25 percent | unit 33 percent **no**; blinding 33 percent **no**; both 33 percent **no**; P2 78 percent **yes**; gap **not scorable** (2 rows) |
| 11 | P(PRESENT) moves by 0.05 or more: up 0.35, down 0.15, unchanged 0.50 | **Unchanged** (no PUP cell with n of 5) |
| 12 | a challenge page or refusal on at least one request (0.15) | **No** (two HTTP 500, not challenges) |
| 13 | blind recompute reproduces every number (0.85) | **Yes** on the first-coding tables, to the last digit; the revised table was matched by running the delegate's own script, not a second blind pass |

Calibration notes in one line each: I over-predicted the size of the class by a factor of four and the deficit share by about two (the search was built on a narrow phrase list, and the genetic literature rarely labels a measurement "before the first seizure" in its abstract); the most useful surprise was that the readout classes of the pup brief (oligodendrocyte-lineage, astrocytic) are the ones where the few available pre-seizure rows are nulls.

## 6. Method corrections made while working (all dated 2026-12-03, all disclosed)

1. **The duplicate check in the predictions was incomplete.** It searched file names only. A content search after the first coding found `adv137_preonset_other_models_it_20261121/` (ADV-137): a held, narrower survey of glial and energy readouts before the first seizure in other early-onset models (seven seed papers, CONFLICT verdict for stain-level glia, FUNCTION readouts thin). It does not tabulate neuronal, interneuron, oligodendrocyte-lineage or signalling readouts and has no counts per class, so this table is new as a reference class; **six of my papers (Scn8a N1768D cortex, Scn1a PN19, Gabrg2 A105T, Arx P7, KCC2 in Tsc1-GFAP cKO, the DS thalamus paper as an unread title) were already in its candidate list**, and where its full-text read fixed an onset age I used it for the I3 re-check (cited above, not re-derived for Gabrg2).
2. **The I3 re-check.** The rule I3 (a paper whose own onset statements contradict, or whose measurement is at the age of onset, is out) was fixed before the search; I applied it to three rows after the held read, and I show both counts. The rule was not edited.
3. **A1 (Q9, Q10), R5 and the second R4 request** are labelled above. R3 was not run.
4. The Gabrg2 A105T age and the Arx onset age were not extractable from the text I read beyond what is stated; the keyword windows on a flattened full text could miss a sentence.

## 7. What the class cannot say

- **Publication-bias direction.** A pre-seizure null is rarely a headline. The search found nulls mainly where the paper's own point was "the change begins after onset" (Scn8a astrocytes, the myelination paper) or where a table of many readouts reports one null in a body (DS thalamus). The direction share is therefore an **upper bound** for a true pre-seizure effect in the ordinary case; here it is 0.333 and still low.
- **"Pre-seizure" is mostly the paper's own label** (7 of 9 cells), the animals' seizure-free state is inferred from the line's stated onset, and a measurement made at the first noticed abnormality selects for deficits.
- **Window.** The pup brief samples days before onset; the class's numeric gaps are 2 and 7 days in two cells and unknown in the rest; most lines are labelled over weeks.
- **Lines and cell types.** Strata N and G, A and X are not exchangeable and are not pooled in any claim above. The table says nothing about Wwox biology, nothing about the validity of an assay in a laboratory's hands, nothing about sterol markers, pSTAT1/3 or the GSK-3 phospho-pattern (no row at all), and nothing about the neuron-targeted line the sheet takes as the likelier cohort (stratum N has two cells).
- **Counts of reports, not preparations.** Ten reports of one line are not ten lines; one paper contributes two oligodendrocyte-lineage cells (rat and mouse).

## 8. Recommendation to ADV (not an edit of the sheet)

1. **Leave F3 at 0.40 / 0.40 / 0.20.** The class gives it no input (no PUP cell at n of 5), and a halving of the OPC readout alone moves P(PRESENT) by 0.02.
2. **Keep the prediction matrix as it is, but record this reference class as the base for the OPC stage ratio:** 0 of 2 pre-seizure oligodendrocyte-lineage rows with direction, in a different cell type from the one the gene acts in; ADV-137 adds stain-level glia mostly null before onset. If a single sentence changes, it is that the OPC stage ratio is the PUP readout with the most direct (if thin) evidence of an early null.
3. **State ABSENT as the expected common outcome for glial and OPC readouts in the pup brief's pre-registration** so that a null is not read as failure of the cohort.
4. **If a literature pass is repeated, the more productive search is a full-text one by gene** (one gene per query, with onset age and sampling ages read in the Methods), not a phrase search of abstracts: the ten abstract-phrase queries returned 55 records and 9 primary cells; ADV-137's per-gene routes found qualifying marker rows in only three gene-models.
5. **The decision "weight of the pre-seizure arm in the programme order" is not moved by this class** (section 5 of the decision list above).

Folder: `PREDICTIONS_ADV409_FIXED_BEFORE_ANY_SEARCH.md`, this file, `TABLE_ADV409_CODED_ROWS.tsv`, `scripts/` (route, union, keyword windows, counts), `receipts/` (route logs, survivor lists, count outputs, F3 sensitivity), `delegate_blind/` (brief, anonymised inputs V1 and V2, delegate result, delegate script and its run on V2).

## Dated corrections (ADV host, 2026-12-04, from ADV-411 section 6; the text above is kept; none changes a decision)

1. "Oligodendrocyte-lineage 0 of 2, pre-seizure nulls, abstract depth, onset age unverified" should read: the mouse cell is verified at body depth with its own pre-onset label (P21, onset about P21; n of 4 against 3 mice; collection and analysis stated blinded); the rat cell is verified pre-onset (1.5 against about 2 months) but its control is a Wistar strain; so 0 of 1 primary at body depth, 0 of 2 if a strain-matched control is accepted.
2. The reason for removing the Gabrg2 cell (section 2) is mis-stated: the pre-onset neuronal loss in the abstract is the P7 NeuN count, not the Nissl count at 4 to 6 months; the real ground is the contradictory onset statements, which is not in the committed rule text. Both treatments are shown in ADV-411.
3. R09 (PMID 34877936): stratum N (Camk2a-CreERT2, neuronal deletion), tier P1 (numeric onset day 8), body depth.
4. R10 (PMID 42615842): outcome `mixed` (hippocampus lower at P14, cortex not), body depth.
5. L01 (PMID 26961412): Gad67 `none` on the body sentence (P = 0.2817); the neuronal tier L cell also contains higher synapse markers (`opposite`, tied with the sprouting).
Source: `adv411_preseizure_second_coder_sci_20261204/RESULT_ADV411_SCI_20261204.md`. The direction share (2/6) holds only by coincidence and ranges 1/7 to 3/6 over defensible calls; F3 stays 0.40 / 0.40 / 0.20.
