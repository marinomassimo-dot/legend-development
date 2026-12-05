# ADV-487 · independent review of the SCI_CODEX continuous dossier "Trihexyphenidyl in WWOX loss of function"

Reviewer: SCI window (not the producer), 2026-12-05. Dossier read from `codex/sci-trigonelline-20261202` through `git archive` into a private temp folder (README, access.tsv, pretest.md, first_pass_20261129.md, ltd_inputs.tsv, ltd_replay.tsv, model_coverage.tsv, replay_ltd.py: all eight opened). Research use only; not medical advice. No dose, concentration or exposure figure of any drug is written in this record (the dossier prints several; they are deliberately not repeated here).

## Verdict

**0 claims fail.** Every carried number reproduces from the primary source at the stated table, panel and replicate unit; the replay was executed and **equals the printed table** (`diff` empty); every derived figure recomputes. What the review adds: five unstated limits, three omitted arms, one word without support, and one source (a closed-access paper) reached at abstract depth only.

**Coverage target: met.** All 9 distinct cited external sources were reached: 6 at open full text (Dang, Maltese, Bonsi, Downs 2019, Oliver, Abdal Qader), 3 at abstract depth (Rice and Waugh, Downs 2022, Shiho). One route was closed and is a result, not a gap in effort (see the negatives).

## Identifiers resolved before any statement (PubMed esummary, 2026-12-05)

| access.tsv id | Resolves to | DOI | PMC |
|---|---|---|---|
| 30707939 | Downs et al. 2019, Neurobiol Dis (THP and dopamine, DYT1 mouse) | 10.1016/j.nbd.2019.01.012 | PMC6863078 |
| 19182155 | Rice and Waugh 2009, J Child Neurol (pilot crossover, dystonic CP) | 10.1177/0883073808322668 | none |
| 36779245 | Oliver et al. 2023, Epilepsia (WWOX-DEE series) | 10.1111/epi.17542 | PMC10952634 |
| 40023598 | Shiho et al. 2025, J Pharmacol Exp Ther (fesoterodine metabolite; oxybutynin and THP as comparators) | 10.1016/j.jpet.2024.100058 | none |
| 21995941 | Dang et al. 2012, Behav Brain Res | 10.1016/j.bbr.2011.10.002 | PMC3225290 |
| 25195914 | Maltese et al. 2014, Mov Disord | 10.1002/mds.26009 | PMC4216601 |
| 18550768 | Bonsi et al. 2008, J Neurosci | 10.1523/JNEUROSCI.1678-08.2008 | PMC3849426 |
| 35314320 | Downs et al. 2022, Neurobiol Dis | 10.1016/j.nbd.2022.105699 | none |
| 42220653 | Abdal Qader et al. 2025, Dystonia | 10.3389/dyst.2025.15034 | PMC13218773 |

All nine identifiers resolve to the paper the dossier names. The Shiho paper is titled for a fesoterodine metabolite; the abstract names trihexyphenidyl as one of three test drugs, so its use here is supported (checked, because the title alone would suggest a mismatch).

## Claim table (comparator: same table, panel, row, species, replicate unit)

Unit and species beside each number: mouse corticostriatal slices unless stated; "n" is as the source gives it.

| # | Dossier claim | Source row | Verdict |
|---|---|---|---|
| 1 | Dang: mean post-induction depression 1% (knock-in, untreated), 22% (with THP), 18% (wild type), +21 points | Dang §3.2 and Fig. 1C: 1 ± 7%, 22 ± 4%, 18 ± 5% decrease in population-spike amplitude (field recording, slices) | REPRODUCES |
| 2 | Dang: >15% decrease in 1/7 untreated and 7/10 treated slices, each arm from six mice; wild type 14 slices from 8 mice | Dang §3.2 text, verbatim counts | REPRODUCES |
| 3 | Dang: sulpiride blocks wild-type LTD (separate Fig. 1A experiment) | §3.1: wild type 29 ± 10% (6 slices); with sulpiride no LTD (4 slices) | REPRODUCES (the Fig. 1A wild-type value, 29%, differs from the Fig. 1C littermate value, 18%; the dossier uses the right one for each comparison) |
| 4 | Dang Fig. 1A separate mutant count 2/6 | §3.1 | REPRODUCES |
| 5 | Dang: separate, older cohort for motor slips; authors name the age mismatch | Discussion | REPRODUCES |
| 6 | Maltese residual EPSP 98.04% (knock-in), 53.87% (THP), 47.90% (VU0255035), 52.80% (wild type); +44.17 and +50.14 points | Maltese Results, Fig. 2: n = 10, 13, 16, 12 neurons; sharp microelectrode, one neuron per slice | REPRODUCES |
| 7 | Maltese: 15-minute (caption) versus 20-minute (Results) THP pre-exposure | Fig. 2 caption vs Results | REPRODUCES (the dossier caught a real internal inconsistency) |
| 8 | Maltese: M1 antagonist prevents agonist-associated NMDA-current potentiation (separate assay) | Fig. 4 | REPRODUCES |
| 9 | Maltese: one neuron per slice; animal clustering unreported; GABA-A blocked; thalamic knife cut | Methods | REPRODUCES |
| 10 | Bonsi: wild type 49.3% (n = 6) at 25 min; AF-DX384 103% (n = 5, "data not shown"); M4-null 100.3% (n = 6); pirenzepine 53.0% (n = 6); +53.7 and +47.3 points | Bonsi Results "Lack of LTD at glutamatergic synapses", Fig. 3 and Fig. 4 text (read through the PMC HTML page, see negatives) | REPRODUCES (arithmetic recomputes: 103 − 49.3 = 53.7; 100.3 − 53.0 = 47.3) |
| 11 | Downs 2019: THP raised evoked dopamine; the β2-nicotinic blocker abolished the increase and washout restored it (n = 6 per genotype) | Results Fig. 4A and text | REPRODUCES, with an unstated limit (L1) |
| 12 | Downs 2019: baseline extracellular dopamine 38.8% lower in knock-in | Fig. 3 text: 3.07 ± 0.43 versus 1.88 ± 0.21 (microdialysis, awake mice); `100 × (1 − 1.88/3.07)` = 38.76 | REPRODUCES |
| 13 | Downs 2019: 2.40-fold control-to-mutant shift in the blocker's functional IC50 | Fig. 5A and abstract; 29.5/12.3 = 2.398 | REPRODUCES (ratio only is carried here) |
| 14 | Nicotinic blockade alone reduces release; a lower baseline can hide a drug response | Fig. 4A text | REPRODUCES |
| 15 | Downs 2022 (abstract): M4 on cholinergic interneurons by conditional loss; selective M4 antagonist recreates the effect | Abstract | REPRODUCES at abstract depth, with an unstated limit (L2) |
| 16 | Abdal Qader: 7 control and 10 mutant, within-animal; THP increased fast behaviours in both genotypes; no animal-level files linked | Methods, Results, Discussion, Data availability | REPRODUCES, with an unstated limit (L3) |
| 17 | Rice and Waugh: 14/16 completed (88%); baseline, week 12, week 28; no significant treatment effect; order effects on two secondary measures; side effects common | Abstract | REPRODUCES; 100 × 14/16 = 87.5 recomputed |
| 18 | Oliver: 11/13 movement disorder, 8/13 dystonia; heterogeneous genotypes; "coexisting weakness, hypotonia or spasticity" | Results §3.1; table of 13 patients | REPRODUCES for the counts; **the word "weakness" is not in the source** (axial hypotonia is in all 13, spasticity or limb hypertonia in 10/13); PARTLY as worded |
| 19 | Shiho: unbound brain-to-plasma ratio about 3.8 for THP; 67% tracer displacement versus 99% predicted; 2% probe recovery; the microdialysis group means | Abstract only: THP ratio "much higher" than the metabolite's, and 67% occupancy at clinical plasma concentrations | **67% and the direction REPRODUCE at abstract depth; the ratio, the 99%, the probe recovery and the group means are NOT CHECKABLE** (closed full text) |
| 20 | Replay: Dang bounds "three to six treated mice, one untreated mouse"; within-study contrasts | `replay_ltd.py` executed; output equals `ltd_replay.tsv`; bounds recomputed by hand: lower = max(1, 6 − (10 − 7)) = 3, upper = min(7, 6) = 6 | REPRODUCES, EQUALS PRINTED TABLE |
| 21 | Model coverage: public mouse Wwox sets omit dorsal striatum; organoids not region-resolved | `model_coverage.tsv` rows are accession-level statements about tissue; not re-opened at GEO in this window | NOT CHECKED (scope: this review reads literature, not GEO) |

Tally of the 21 claim groups: **15 reproduce outright** (rows 1–10, 12, 13, 14, 17, 20); **3 reproduce with an unstated limit** (rows 11, 15, 16); **2 partly** (row 18, one word without support; row 19, abstract-level part only); **1 not checked** (row 21); **0 fail**.

## Unstated limits and omissions (none changes a carried number)

- **L1 · Downs 2019, efficacy was smaller in the mutant.** The abstract reports that THP raised dopamine release less in the knock-in than in controls ex vivo (mean increase 65% in wild type versus 35% in knock-in). The README's disposition ("increases evoked dopamine in separate preparations") is true but does not carry that the effect is attenuated in the disease model. In vivo microdialysis returned the mutant's extracellular dopamine to the wild-type level. Adult mice 12 to 14 weeks, both sexes, C57BL/6J (not stated in the dossier).
- **L2 · Downs 2022 says "in part".** The abstract says THP acts "in part" at M4 on cholinergic interneurons and that the work "implicates a principal role"; the README says the work "identifies M4 on cholinergic interneurons". The dossier's own inference paragraph treats routes as separable, which is consistent, but the hedge is lost in the table row.
- **L3 · Abdal Qader, sex mix.** 10 mutant (5 males, 5 females) and 7 control (3 males, 4 females), 8 to 10 weeks; the paper reports that females moved faster and that the THP-induced speed increase appeared larger in females. The README carries neither the sex mix nor the sex effect.
- **L4 · Maltese, three omitted arms.** Pirenzepine rescued LTD (n = 12); orphenadrine rescued only partly; biperiden and ethopropazine did **not** rescue LTD or depotentiation. The last two are relevant to "is the antimuscarinic effect M1-specific" and are absent from the dossier, which says only that the data "do not isolate trihexyphenidyl as M1-selective". Age and sex of the mice are not stated in the paper (so none can be carried).
- **L5 · Dang, population.** Male mice, 3 to 4 weeks, heterozygous knock-in; field-potential population spikes. The README says "young" without the age or sex.
- **L6 · Bonsi, omitted arms.** The double M2/M4-null arm (96.6%, n = 6), scopolamine (n = 5 per null line) and the hemicholinium-3 rescue of LTD (cholinergic-tone control) are omitted; mice 4 to 6 weeks old, mixed genetic background. The omitted arms agree in direction with the carried ones.

## Comparator and counterexample

Explanation A (faithful carry) held for every number: identifiers match, repeated values were taken from the right panel (Dang's wild-type 18% from the littermate group, not Fig. 1A's 29%; Maltese's 20 versus 15 minutes noted), and every ratio and difference recomputes. Explanation B (summariser drift) had no observable. The counterexample sought (an identifier that resolves to another paper, an arm omitted from a ratio) found only the Shiho title mismatch (which resolves in the dossier's favour once the abstract is read) and the omitted arms above, none of which enters a ratio.

## Negatives and closed routes (date 2026-12-05)

- Shiho et al. full text: the publisher DOI landing page redirected to a 2.7 KB redirect shell; the journal's own full-text URL returned **HTTP 403**; a request to the ScienceDirect article page was **refused by the harness classifier** and was not retried or worked around. Europe PMC record for PMID 40023598: `isOpenAccess N`, `inPMC N`, licence field cc by-nc-nd, full text "subscription required" (query `EXT_ID:40023598`, source Europe PMC REST). The claims depending on the full text (items listed under 19) stay NOT CHECKABLE.
- Bonsi PMC3849426: the BioC open-access REST returned "No result can be found" (not in the open-access subset) and the E-utilities PMC record (`efetch db=pmc`) has no body element, so by the ADV-479 rule it is abstract-only there; the **PMC HTML page** carries the body and was used (all Bonsi numbers above come from it).
- Rice and Waugh (PMID 19182155) and Downs 2022 (PMID 35314320): no PMC copy; abstract depth. Closed full texts were not requested from the operator.

## Could a reviewed note reach `main`?

Not as a card. `continuous_compounds/trihexyphenidyl/` does not exist on `main` (237 slugs there; none of the three reviewed here), and the card generator reads only programme-table rows and slug READMEs on `main`. The folder is on the SCI_CODEX branch and reaches `main` only through SCI_CODEX's own landing path (which also changes the hash-chained ledger and registry files) after the operator lifts the pause. What a free-standing note may say today: "independently reviewed 2026-12-05, no failed claim, all 9 cited sources reached (3 at abstract depth), with limits L1 to L6 and the closed Shiho full text attached". What must not be copied from the dossier: the concentration and exposure values in its tables, the occupancy percentages, and the mechanism sentences as if reviewed. The closest `main` consumer is the M1/EBP reagent package, which uses trihexyphenidyl as an oligodendrocyte-question reagent, a different question from the corticostriatal one reviewed here; no `main` file needs an edit from this review.
