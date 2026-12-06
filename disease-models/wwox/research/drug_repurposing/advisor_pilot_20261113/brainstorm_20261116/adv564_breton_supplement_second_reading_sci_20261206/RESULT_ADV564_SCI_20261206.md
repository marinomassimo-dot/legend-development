# RESULT ADV-564 (SCI, window of 2026-12-06 UTC; documentary plus one small computation on held values; hypothesis level; reference genotype class only; nothing here is medical advice; no dose, regimen or concentration of any drug)

Header: no external report; no delegate (assignment: none); no mandate bound. Cost line (session_model_census.py --json, own project folder): 37 turns, all `claude-sonnet-5-5`, effort high (no change mid-run), birth context 32,812, peak context 129,314, cache read 2,772,355, cache creation 118,608, output 35,521 tokens (census taken before the landing steps).
Source: Breton, Aquilino et al. 2021, Neurobiol Dis; PMID 34634460, PMC8609180, DOI 10.1016/j.nbd.2021.105529 (all three resolved in the held JATS XML, article-id elements). Mouse, neuron-specific (Synapsin-Cre) Wwox knockout S-KO, heterozygote S-HT, wild type S-WT; neocortical layer II/III slices, 13 to 17 days.
PREREG: `PREREG_ADV564_SCI_20261206.md`, sha256 `def8c82ddd1934bf4ff55de001058c2f2c14cb17bbe9824260d640516d23e202`, written before the S4 image, the Fig. 6 image or the full Methods passage was opened by this window.

## 0. Answer

1. **The flag is closed as RESOLVED, not UNRESOLVED.** The supplement is retrievable and already held: `files/supplement/PMID34634460_r2/mmc1.docx` (sha256 `606cf250e9b64ea9c1dff49afd014050c200c12c1a2c1ccb54498cb41dc55ab7`), acquired 2026-10-19 from the PMC open-data bucket (`https://pmc-oa-opendata.s3.amazonaws.com/PMC8609180.1/mmc1.docx`, route recorded in `deepdive_manifests/PMID34634460.json`). It holds Supplementary Table S1 and Figures S1 to S4 and nothing else: the docx package has exactly four embedded images (`image1` to `image4` = S1 to S4, by the relationship order) and the main text cites no supplementary item beyond S1 to S4 and Table S1. No route failed in this window except one optional Europe PMC endpoint (section 5).
2. **The read-or-unread contradiction is a timing and wording artefact, not a retrievability one.** Per item, who read what and when is in section 1. As of 2026-11-26 every supplement figure had been read at figure level by at least one window; S4 b1 and b2 (the interneuron panels) were digitised in ADV-291 by a blind reader and are re-read here.
3. **The Breton interneurons are NOT PV-identified. They are untyped.** Not found after: the whole held text (two distinct JATS texts, four files, sha256 prefixes `934b4e1a42ac19f5` and `b01bfa4f6a9cb9cc`) and the supplement text, searched on 2026-12-06 with a regex for reporter, fluorescent protein, Cre or marker line, GAD, Pvalb, parvalbumin, fast-spiking, aspiny, stellate, basket, Lhx6, Dlx, somatostatin, VIP, biocytin, dye fill, neurobiotin, immunostain and non-pyramidal. The only identification criterion in Methods is for **pyramidal** cells ("putative pyramidal neurons ... based on their appearance under the infrared filter and their electrophysiological features", "later confirmed" by half-width, input resistance and time constant). The one "fast-spiking" hit is a Discussion sentence about oligodendrocyte progenitors, not about the recorded cells. The "interneuron" label is probably the remainder after that screen, but the paper does not say so; that sentence is my inference. This is a negative on a held text; a poster, a preprint or an author communication could differ.
4. **Features compatible with fast-spiking exist; none is a criterion.** Table 1 gives a narrower half-width for interneurons than for pyramidal cells (section 2); the Fig. 6A example traces show sustained, regular, high-rate firing without visible adaptation; S4 b1 and b2 reach mean rates of about 80 to 140 Hz. Each is also compatible with other fast-firing classes and none carries a printed inclusion rule. Correct wording: "layer II/III interneurons of unstated class, fast-firing-like in the example trace", never "PV interneurons".
5. **S4 b: no genotype difference in spike number is detected, and the test cannot rule one out.** 5 control against 6 knockout cells; the difference would have to be large to be seen (section 4).

Prediction check (from the PREREG): E1 (untyped by construction) holds; E2 (a criterion the earlier keyword searches missed) is refuted on the held text. The S4 b prediction (genotype curves overlap within bar width) holds, with one addition: the raw-current curves cross (b1). The register prediction holds as a wording contradiction (section 1, last list).

## 1. The supplement, item by item (what is plotted, n, unit, cell identification, who read it)

| Item | What is plotted or tabulated | n as printed, unit | Cell or event identification | Read by (date) |
|---|---|---|---|---|
| Table S1 | burst frequency, duration, amplitude, maximal phase-amplitude coupling and its frequency ranges, median [quartiles], baseline, carbenoxolone, brilliant blue FCF | bursts/slices/animals 119/18/9; 13/6/3; 25/6/3; field-potential bursts | not applicable | 2026-10-19 dossier addendum; ADV-291 (CLAIM 021 item d) |
| S1 A to G | time-frequency and phase-amplitude coupling examples; S1D 102 bursts, 11 slices, 6 S-KO animals; S1F 41 bursts, 5 slices, 1 animal; S1G rho and p per animal (n = 9) | bursts and animals as stated per panel; no wild-type panel | field potential | 2026-10-19 addendum (S1); FB08; ADV-291 (S1G labelled) |
| S2 | two example simultaneous field plus whole-cell recordings at three holding potentials | no n, no genotype, no statistic printed | recipient cell class not stated | FB08; ADV-291 |
| S3 A to C | delayed evoked field response, S-WT against S-KO; d-APV and washout | S3B 6 slices/3 animals S-KO, 7/4 S-WT; S3C 6 slices/3 animals; unit slice; unpaired t-test p values per step | field potential | 2026-10-19 addendum; ADV-289 (S3C) |
| S4 a1, a2 | pyramidal spike frequency against injected current, raw (a1) and referred to rheobase (a2) | Table 1: S-WT 13 cells/5 animals, S-HT 15/6, S-KO 40/15; test per cell, inferred | pyramidal screen only (infrared appearance, current-step response, later half-width, input resistance, time constant) | FB08 and A1.13 (2026-11-07/08); ADV-291 (pixel read) |
| **S4 b1, b2** | **interneuron spike frequency against injected current, raw (b1, up to 280 pA) and referred to 20 pA below rheobase (b2, up to 140 pA); legend S-CTL (S-WT + S-HT pooled) against S-KO** | **Table 1, column IN: S-CTL 5 cells/4 animals, S-KO 6 cells/5 animals; test per cell (caption: unpaired t-test, p > 0.05 for all combinations); bar type not stated for b** | **none printed beyond the label "interneuron"; no marker, reporter or inclusion rule anywhere in the paper** | **ADV-291 (blind digitisation); this window (independent by-eye read agrees within about 2 Hz at b1 100 and 280 pA, b2 60, 100 and 140 pA)** |

What each register says about the supplement, with its date:
* Dossier addendum 2026-10-19: S1, S3 (and Table S1) opened, "coverage now complete". S2 and S4 are not named in its list, so its coverage sentence is wider than its own list.
* ADV-085 first pass 2026-11-19, "Not read by anyone": "the Breton supplement". At that date S1, S3 and Table S1 had been opened (10-19) and S4 and S2 had been viewed by FB08 and A1.13 (11-07/08), so the sentence is wrong as written. The author probably meant the interneuron-selection question (its own list item 3, "for how the interneurons were selected").
* CLAIM 021 (registry line 450): already corrected on 2026-11-26 to "Supplementary Fig. S4 (held; read 2026-11-26)".
* ADV-561 (2026-12-06), row M5: "Suppl Fig S4B (text only)", and section 5: "recorded both as read and as unread". It did not open S4 and did not see ADV-291 (its scan keyed on PV strings). Not edited here (another assignment's file).

## 2. Interneuron identity: what Table 1 and Fig. 6A add (documentary)

* Table 1, columns IN (S-CTL against S-KO; unit cell; n 5/4 and 6/5; the ± is not defined in the table): AP half-width 0.7 ± 0.13 against 0.55 ± 0.05 ms (no mark); AP amplitude 60.78 ± 3.31 against 45.03 ± 3.58 (marked p < 0.05; unit not printed); input resistance 149.97 ± 16.86 against 118.32 ± 21.22 Mohm; time constant 10.58 ± 4.72 against 10.03 ± 1.82 ms. Pyramidal half-widths in the same table are 1.2 to 1.35 ms, so the interneuron half-width is roughly half the pyramidal one in both genotypes. The comparator of the starred interneuron AP amplitude is the pooled control, whereas the pyramidal columns are starred against S-WT alone.
* Fig. 6A (`files/figures/PMID34634460_r2/gr6.jpg`, sha256 `d02368a4513f6f748c9c7e2fb1ebf8a223caacce1386379cd4ba8e504a87ac15`): one example interneuron each for S-WT and S-KO, 500 ms depolarizing step; roughly 25 to 30 spikes in the wild-type example and more in the knockout example, regular, no visible adaptation; the knockout example's spike peaks sit lower than the wild-type example's. One cell per genotype, not a summary, no criterion printed.
* Two explanations, each with its observable. (i) Fast-spiking-class cells were targeted and recorded: predicts a stated rule or a reporter; absent. (ii) Any non-pyramidal layer II/III cell that was recorded was called an interneuron: predicts a heterogeneous group and a wide between-cell spread; the S4 b bars are wide, which fits (ii) and does not exclude (i). The paper does not discriminate between them, and neither supports the word PV.

## 3. S4 b values (read by the ADV-291 blind reader; spot-checked here; Hz, mean and bar half-length; unit cell)

Values used in `bars_robustness_adv564.py` are a copy of the ADV-291 table (`VERIFIER_REPORT_AS_DELIVERED_ADV291.txt`, lines 48 to 53). Examples: b1 at 100 pA control 41 ± 29, knockout 19 ± 10; b1 at 280 pA 118 ± 70 against 140 ± 31; b2 at 60 pA 41 ± 22 against 52 ± 9; b2 at 140 pA 82 ± 42 against 106 ± 19. Direction: in b1 the knockout curve lies below the control curve from 40 to 200 pA, crosses near 210 pA and lies above it at 220 to 280 pA; in b2 the knockout curve lies above control at all 7 plotted steps (4 to 24 Hz; the steps are not independent). The caption reports no significant difference at any step.

## 4. Does "no difference" depend on what the bars are? (small computation, `bars_robustness_output.txt`)

The caption says mean ± standard error for a1 only, and the interneuron bars are very wide. If the b bars were SEM, the control spread at 280 pA would be about 157 Hz (70 times the square root of 5) around a mean of 118 Hz, which is implausible; if they are SD, the standard errors are about 31 and 13 Hz. I therefore recomputed Welch tests for both readings, per step, with n = 5 and 6 cells.
* **Result:** no step reaches p < 0.05 under either reading. With bars read as SD the smallest p is 0.09 (b1 at 40 pA) and the range is 0.09 to 0.92; with bars read as SEM the range is 0.37 to 0.96. The caption's "p > 0.05 for all combinations" is reproduced under both readings.
* **Power:** at b2 140 pA the smallest difference the design could detect with 80 percent power is about 60 Hz if the bars are SD and about 136 Hz if they are SEM, against a control mean of 82 Hz and an observed difference of 24 Hz. The panel says "no difference detected", not "no difference": it is no evidence of equivalence and no evidence against a reduced or an increased interneuron excitability.
* Replication unit: cells within animals (4 and 5 animals). Animals are not recoverable, so the p values treat cells as independent and are, if anything, optimistic for a difference.
* Label: ARITHMETIC ON DIGITISED VALUES (read error about 1 to 2 Hz), not a source number; no source statistic is replaced.

## 5. Routes tried (date, query, corpus)

* Held bytes (above): the answer to retrievability. No fresh fetch of the docx was needed and none was attempted.
* Europe PMC REST search, 2026-12-06T18:11Z, `TITLE:"neocortical oscillations" AND TITLE:Wwox`: 1 hit, the journal paper itself (MED 34634460, DOI as above, open-access flag Y).
* Europe PMC REST search, same minute, `SRC:PPR AND (Wwox OR WWOX) AND (neocortical OR oscillations OR epileptic OR interneuron)`: 11 preprint records, none is a Breton or Aquilino neocortical-slice preprint (titles: gene therapy, case series, trios, P47T, others). **Not found after: those two queries, Europe PMC preprint index, 2026-12-06.** The index does not cover every preprint server; this is not "never".
* Europe PMC `supplementaryFiles` endpoint for 34634460: HTTP 503 (nginx "Service Temporarily Unavailable") on 2026-12-06; recorded as a result and not retried, because the supplement is already held from the PMC bucket.
* No outside contact, no request to the operator, no spend, no PDF. The held ADV-407 worktree was not read or cited. No classifier or safeguard refusal and no challenge page occurred in this window.

## 6. Proposed wording (text only; nothing edited; registry sentences only through BATCH_COMMIT; to ADV and IT)

1. Wherever the Breton interneuron intrinsic properties are cited: "layer II/III interneurons of unstated class (inclusion rule not printed; no marker, reporter or fill in Methods or the supplement), S-CTL 5 cells/4 animals against S-KO 6/5; spike-number curves (Suppl. Fig. S4 b1, b2; read 2026-11-26 and 2026-12-06) show no difference detected under either reading of the unlabelled bars; at b2 140 pA the design could not detect a difference smaller than about 60 Hz (bars as SD; control mean 82 Hz) or about 136 Hz (bars as SEM)".
2. Dossier addendum of 2026-10-19: dated note "S2 and S4 were not in the opened list; both have since been read (2026-11-26, ADV-291)".
3. ADV-085 first-pass line "Not read by anyone: ... the Breton supplement": dated correction "the supplement was read (S1, S3, Table S1 on 2026-10-19; S2 and S4 on 2026-11-26); the open item is the interneuron selection rule, which the paper does not state".
4. ADV-561 row M5 and section 5: replace "(text only)" and "recorded both as read and as unread" by the status of section 1; the RP-019 trigger status is unchanged.

## 7. Limits

* The b1 and b2 values are by-eye or pixel reads of low-resolution rasters; a bar type that the caption does not give changes the power statement but not the direction of the conclusion.
* Cell identity is judged from the printed text only. I have not seen the authors' raw traces beyond the single example cell per genotype in Fig. 6A.
* Nothing here concerns a human or a treatment. Whether the interneurons are PV cells cannot be settled from any held source; the experiment that would settle it is a reporter-identified or marker-identified interneuron recording in the same preparation (feasibility UNCONFIRMED, laboratory-dependent).

## Validation rule

* **Decision named:** whether the Breton 2021 "interneuron" datum may be called PV-identified, and whether the read-or-unread contradiction in the registers is closed.
* **Minimum useful result:** sections 0 and 1 (answer plus the per-item table).
* **GO action:** carry "interneurons of unstated class" wherever the Breton intrinsic properties are cited; keep RP-019 parked and RP-038 waiting; apply the dated corrections of section 6 through ADV and IT; treat the S4 b panels as no difference detected with a stated detection floor.
* **NO-GO consequence:** if ADV judges this a duplicate of ADV-291 plus ADV-562, file it as the independent re-read that confirms them and adds (a) the interneuron identification negative with its search strings, (b) the bar-type robustness and detection floor, (c) the dated register map.
* **Inconclusive use:** if the bar type of S4 b is ever stated, rerun `bars_robustness_adv564.py` with that reading; until then both readings are reported.
