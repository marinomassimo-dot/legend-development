# ADV-391 result: three pre-run fixes to the rank-1 RNA brief, and the public-splicing prior (SCI, 2026-12-03)

Hypothesis level. Not medical advice. WWOX c.410G>A (p.Gly137Glu) is a variant class; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug. No outside contact; no spend; no mandate bound; RP-045 and the sealed ADV-174/ADV-175 material untouched; no SCI_CODEX file opened. Predictions: `PREDICTIONS_ADV391_FIXED_BEFORE_THE_FOOT_SECTION.md` (commit 51401d46d). No external report was received, so no report hash applies.

## Decision first

1. **Fixes (a), (b), (c) are done**, as section 14 at the foot of `adv369_rna_readout_brief_sci_20261202/COLLABORATOR_BRIEF_WWOX_c410GA_RNA_READOUT.md`, with a dated line in its section 12; earlier text is kept. (a) a numeric calling rule for the partial outcome (floor L = the largest of 0.05, the smallest series level seen in every run, and twice the wild-type range; positive preparation at Δ ≥ L; two of three positive is aberrant; one of three triggers three more; a fitness limit L ≤ 0.10 below which only a NORMAL call is possible); (b) a second host of neural lineage is required before a "normal" releases the missense follow-on, with SH-SY5Y (Cellosaurus CVCL_0019, human neuroblastoma, ATCC CRL-2266) verified in a public catalogue today and Neuro-2a (CVCL_0470, mouse) as fallback; (c) a first-exonic-base control pair with published outcomes (COL4A5 c.2918G>A aberrant, c.3017G>T no change; PMID 38400605), a 2-nt size standard with a mixing series that also fixes L, and no-RT, mock and no-template lanes.
2. **A cold read by one fresh delegate found the first draft of section 14 unusable in four places, and I repaired it**: with the draft rule a blind assay could release a "normal" (floor 0.25 when only the 25 percent level of the series is seen), and a single noisy wild-type preparation could inflate L and mask a consistent excess of 0.10 to 0.12 (the delegate's cases f and d); the bias correction for f was undefined; the control constructs and their pass criteria were missing. The v2 text adds the fitness limit, a correction curve for the skipped product, pass criteria and an order of runs. The first draft is kept as read by the delegate (`delegate_coldread/INPUT_BRIEF_COPY.md`); the v2 text is `receipts/section14_v2.md`.
3. **The assay-based prior from public splicing data was NOT computed.** MaPSy is held only as a citation (below), and the per-variant tables of MaPSy and Vex-seq could not be obtained: the PMC download route returned a reCAPTCHA challenge page, and a request for the Vex-seq supplement from the publisher's file host was refused by the harness classifier. I recorded both as results and did not retry or take another route to the same table (GEO, GitHub, zenodo were not tried). So there is no empirical fraction for the comparison set and **the rank-1 prior stays the ADV-381 base rate: 6 of 11 = 0.545 (exact 95 percent 0.234 to 0.833)**; the forecast of ADV-381 is unchanged.
4. **Effect on the decision rule:** the brief now says what counts as partial, when a "normal" can release the protein follow-on (both hosts, controls passed, fitness met) and what a failed first-base control means; the forecast categories of ADV-381 are untouched (ADV-381's N rule, two preparations without a product above 5 percent, takes precedence for scoring; the brief's stricter rule governs release only).

## 1. Where MaPSy is held

Held as a citation only, not as data: PMID 28416821 appears in `disease-models/wwox/analysis/missense_splice_reclassification_risk_20260921.md` (a web-search candidate for the "about 10 percent" figure, flagged "CANDIDATE, unverified" there) and in `disease-models/wwox/research/full_text_queue_current.md` (about line 6816, with a weak-provenance note). Search strings: `mapsy`, case-insensitive, over `disease-models`, `framework`, `files`; 2026-12-03. No MaPSy table, supplement or allelic-ratio file is held. Resolved identifiers (PubMed ID converter, 2026-12-03): PMID 28416821 = PMC6679692 = DOI 10.1038/ng.3837 (Soemedi et al., Nat Genet 2017). PubMed copyright record: no open licence stated.

## 2. Public availability of the two datasets (access log: `receipts/access_log.tsv`)

| Dataset | What the article page says (read 2026-12-03) | What was reached |
|---|---|---|
| MaPSy, PMID 28416821, PMC6679692 | 4,964 published disease-causing exonic mutations; about 10 percent altered splicing; 81 percent concordance with patient-tissue splicing (abstract, text read); data "available at" an ESM browser at the Fairbrother laboratory; supplements 1 (xlsx, 46.4 KB) and 2 (xlsx, 31.3 KB), 3 (doc), 4 (pdf) | page read; supplements: reCAPTCHA challenge; the ESM browser did not connect (no bytes, 30 s) |
| Vex-seq, PMID 29859120, PMC5984807 (CC BY 4.0 in the PMC record) | 2,059 variants spanning 110 alternative exons; ΔΨ per variant; raw and processed data in GEO GSE113163; code on GitHub and zenodo; Additional file 1 (xlsx) | page read; supplement via PMC: reCAPTCHA challenge; via the publisher's open-access file host: one header request answered, the body request was refused by the safeguard |

Answer to "is Vex-seq publicly downloadable in a lawful, small way?": **yes in principle** (open licence, supplement and GEO series named), **not obtained in this window** because of the two results above. The article texts give no number for first-exonic-base variants (the words "first nucleotide", "last nucleotide" and "acceptor" do not occur in the MaPSy text; "acceptor" occurs only in a definition in the Vex-seq text), so no fraction can be taken from text.

## 3. What would complete the prior, and what I expect

The comparison rule (sets S1 and S2, strata by acceptor strength, aberrant as called by each dataset, Clopper-Pearson interval, n below 5 reported as not informative) is fixed in the predictions file P-A, before any table. Predictions P-B (S2 reaching n of 5 or more: 0.25; S1: 0.80; S1 fraction below 0.545: 0.80 with a point estimate between 0.10 and 0.35) are **unscored**: no value was read. The blind recompute by a delegate was not run, since there is nothing to recompute. Next step if it is wanted: read the two supplement tables by a route the operator authorises (small spreadsheets, a few tens of KB; no massive download), apply the stated rule, then one blind recompute. Default taken here: do not pursue; the rank-1 decision does not wait for it.

## 4. Fix (b) detail: hosts verified today

Cellosaurus API, 2026-12-03 (sha256 of the two JSON answers in the access log): CVCL_0019 SH-SY5Y, Homo sapiens, NCIt "Neuroblastoma", ATCC CRL-2266, DSMZ ACC-209, ECACC 94030304; CVCL_0470 Neuro-2a, Mus musculus, NCIt "Mouse neuroblastoma", ATCC CCL-131, DSMZ ACC-148, ECACC 89121404. PubMed `SH-SY5Y minigene splicing`, 2026-12-03, 5 records, abstracts read: PMIDs 18065781 (LDLR exon 12 minigene), 16230627 (tau minigene), 37108583 (AGRN minigenes), 23648111 (Bim minigene), 30606728 (SULT4A1); a first, narrower query with eight AND-joined conditions returned 0 records and is not a negative. Not verified: transfection and splicing of constructs of the vector in section 13 in either line, supplier availability today, a neuron-type splicing programme in the culture, WWOX RNA level per line (Human Protein Atlas record ENSG00000186153: "RNA cell line distribution: detected in all", no per-line value in the returned fields).

## 5. Prediction scoring (failures first)

| # | Prediction | Outcome |
|---|---|---|
| P-C2 | threshold number survives the cold read without a request to change the number | **Partly met:** the number 0.05 was not challenged, but the rule around it was changed (a fitness limit, a frozen floor, rounding, a wild-type range limit); the cold read showed the rule, not the number, was the weak part |
| P-C4 | control pair needs no new search | **Met for the choice** (two acceptor-first-base pairs in the held table, class "acceptor, first base"); **not met for buildability:** the cold read found that the constructs cannot be built from the brief without exon coordinates, now stated as read by the laboratory from the reference transcript |
| P-C1 | cold read finds a number without origin or unit | **Met** (the floor tied to an internal forecast sheet; the bias correction without formula; the series without a unit of mass) |
| P-C3 | a neural-lineage host verified; a minigene precedent at abstract level | **Met** (SH-SY5Y and Neuro-2a; five abstracts) |
| P-B1 to B4 | what the public data can say | **Unscored:** no per-variant table read |

## 6. Limits

Section 14 is a design text: no thresholds are measured, no replicate spread exists for the assay, the second host is a catalogue lineage claim, the control exons were not built or sized here, and the exon coordinates of the COL4A5 controls and the assembly of the position column in the calibration table were not re-verified (the position column was not used). The cold read tested clarity and the rule on six cases, not whether any laboratory can execute the plan. The prior computation is open.

## 7. DEFAULTS_TAKEN and STOP_LOG

- Condition: the per-variant tables were not obtainable (challenge page; safeguard refusal). Default: record, do not retry, do not use another route to the same table, finish the parts that do not depend on it, report the open step. Safe because nothing in fixes (a) to (c) depends on the prior. Different if the operator authorises a route: compute S1 and S2 and run the blind recompute.
- Condition: the assignment says "MaPSy is held (find where)"; it is held as a citation only. Default: report that and do not treat the premise as met.
- Note on the access log: three early requests (the page reads and the PMC supplement attempts) carried a generic browser-like client string; every later request, including the catalogue calls, used an honest tool string.
- STOP_LOG: none (no reserved act; the refusal was recorded, not stopped on).

## 8. Delegate and cost

One delegate (legend-delegate, dispatched as sonnet, effort medium), one run: cold read of the brief as a bench scientist; harness figures 56,785 tokens, 2 tool uses, about 126 s; it read only the brief copy and wrote `delegate_coldread/COLDREAD_OUTPUT.md`. Its output is reported in section 2 of the decision and kept as delivered. This window (`session_model_census.py --json --dir <own project folder>`, before the delegate output was read and the result written): 39 turns, model `claude-sonnet-5-5` on all 39, effort high, no model change; cache creation 148,929, cache read 3,664,920, output 44,253; first-turn context 32,418, peak context 159,635. External-contribution intake: none.
