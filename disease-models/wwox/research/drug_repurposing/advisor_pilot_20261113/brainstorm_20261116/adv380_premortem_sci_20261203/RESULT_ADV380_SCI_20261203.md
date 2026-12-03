# ADV-380: pre-mortem of the three decisive measurements (ADV-365 ranks 1 to 3) (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Reference genotype class and variant-class level only; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug anywhere. Origin marks used below: **S** = my predictions fixed before the delegate (`PREDICTIONS_ADV380_FIXED_BEFORE_THE_DELEGATE.md`), **L** = my own list written after reading the briefs and before opening the delegate output (`MY_LIST_BEFORE_READING_THE_DELEGATE.md`), **D** = the delegate (`DELEGATE_PREMORTEM_ADV380_AS_DELIVERED.md`, sha256 `752e69f210d751a376f94322c8eb3c107fd1cadd83ba1d15ad298840dc8ff2f3`; one fresh delegate, sonnet, effort stated high; it saw only `DELEGATE_INPUT_MEASUREMENTS.md`, `DELEGATE_INPUT_TASK.md` and the three briefs; model read-back and cost are in section 7). Item numbers 1.x, 2.x, 3.x are the delegate's; M1-x, M2-x, M3-x are mine.

## Decision first

1. **Measurement 3 is the weak one, and the weakness is that it has no design.** The held pup text is a provoked-seizure drug experiment; the per-animal panel (phospho-GSK-3 sites, a Ser9-independent substrate, phospho-STAT, 24S-hydroxycholesterol with a synthesis marker, oligodendrocyte stage ratio) appears in no brief, with no ages, regions, tissue map, sample size, primary readout or decision rule (S-no, L M3-1, D 3.2). Of 16 reasons the delegate listed, 8 are NOT GUARDED and none is GUARDED. The measurement should not be handed to a laboratory before a brief exists; writing that brief is computation-and-text work that needs no laboratory.
2. **One premise in ADV-365 over-reaches by one age.** ADV-365 says the pup cohort "can end ... the one-versus-two-block question". A cross-section before the first seizure can show whether a primary oligodendrocyte-stage deficit exists at all (present: a primary block; absent: the block is seizure-dependent). It cannot show a second, seizure-amplified block without a post-onset age with the same read, or a seizure-suppressed group (D 3.3, accepted with this narrowing; I had not predicted it). The synthesis section 3 wording needs a dated correction line (proposal, section 5).
3. **Measurement 1 (RNA) is the best guarded of the three and its remaining failure reasons are cheap**: a decision threshold for the partial outcome (NOT GUARDED, L M1-3 and D 1.4), a mandatory second, neuron-lineage host before a "normal" result releases the missense follow-on (PARTLY; S 1b, L M1-1, D 1.1), and controls that can fail (a 2-nt standard and a first-exonic-base control with a measured outcome; L M1-2, D 1.5 and 1.7). None needs a new experiment beyond a plate.
4. **Measurement 2 (slice panel) fails first on animals and on definitions, not on biology**: slices per animal binds (D 2.3, S 2b), the late-charge quantity and burst detection that define "matched effect" are not defined (D 2.1, a known ADV-374 open point not predicted by me), and class pharmacology does not map to a subunit without an in-session positive control (S 2c, L M2-4, D 2.2). Two items are mine only (L): donor-animal state at cutting and no blinding or randomisation (the delegate rates randomisation PARTLY; I find no mention of either in the brief text, grep of 2026-12-03: "blind" appears only for the recompute, "randomi" 0 hits).
5. **Cheaper or earlier discriminators exist for the first two and are partly already held**: see section 4. For measurement 3 the public transcriptome the delegate "found, not analysed" (GSE158685, P17) is already held and analysed in the programme (ADV-351 to 353 contrasts; held data census row 3) and is post-onset, so it cannot stand in for a pre-seizure read; it already says what the premise would predict for the sterol set.
6. **Where the delegate and I differ, both are kept**: top-three overlap is 2 of 3 for measurement 1, 1 of 3 for measurement 2 and 1 of 3 for measurement 3 (section 2). Against the predictions fixed in advance, the delegate's top threes contain 5 of my 9 predicted reasons (strict), so four of my nine predictions were not the delegate's top three; they are still in its full lists (S 1a is its item 1.3, GUARDED; S 3b is 3.5, 3.6, 3.15; S 3c is 3.11).

## 1. What was done

Predictions fixed and committed first (commit df8620873). I then read the three briefs, wrote my list, committed it, and only then opened the delegate output. The delegate's inputs were descriptions I wrote (`DELEGATE_INPUT_MEASUREMENTS.md`) plus the briefs as on main (RNA and slice briefs after the ADV-374 text repairs; pup text = the governing current text of 2026-11-21, 160 kB). It could use PubMed and a web index for its Part C only.

**Error in my input, found by the delegate (contradiction 1):** my description of measurement 2 said native E_GABA, native fractions and burst arms are read "in the same slices". The brief says same animals, one arm per slice, and isolated NMDAR currents cannot be recorded in a bursting slice. The delegate read the brief as operative. The description file is kept as written (history), this line is the correction.

## 2. Reconciled list per measurement

Guard status is against the supplied text, after my own check where I disagree with the delegate. "Cheapest change" is the smaller of the two proposals. All proposals are text or one plate; none names an amount of any drug.

### Measurement 1: RNA outcome of c.410G>A (brief ADV-369)

| Reason | From | Guard (reconciled) | Cheapest change |
|---|---|---|---|
| Normal band in a non-neuronal host or minigene read as normal splicing (cell-type-specific splicing) | S 1b, L M1-1, D 1.1 (D top 1) | PARTLY: second host "chosen by the laboratory"; nothing stops a one-host "normal" releasing the missense follow-on | state a criterion (neural-lineage host) for one of the two hosts, and that a one-host normal does not release the protein follow-on |
| Partial or leaky outcome has no action threshold | S 1c, L M1-3, D 1.4 (D top 2) | NOT GUARDED | write before the run the fraction difference from the wild-type construct, over independent preparations, that counts as aberrant |
| Controls: donor-side positive control only; the acceptor-loss control has no expected outcome; the negative is in another exon; no 2-nt standard | L M1-2, D 1.5 | PARTLY (the brief states the weaknesses) | add a first-exonic-base variant of measured outcome from the ADV-368 calibration set (one aberrant, one normal), and a synthetic 226/228 mixture to prove single-nucleotide resolution |
| A 2-nt or minor product below the assay's reach | D 1.7 (D top 3) | PARTLY (no limit of detection stated) | dilution series of the two known products, heteroduplex and no-template checks (same plate as above) |
| Minigene truncation of introns; wild-type construct skipping | L M1-5, D 1.2, 1.10 | GUARDED for the wild-type construct; PARTLY for the 250-nt window (no trigger for a longer construct) | optional longer-intron construct for wild type and variant only |
| NMD hides the product | S 1a, L M1-4, D 1.3 | GUARDED as a limit (minigene cannot test it; endogenous arm unconfirmed) | none; keep the sentence in the report header |
| RNA read as protein fate | L M1-6, D 1.8 | GUARDED | none |
| Minigene primers and sizes missing (gap G1); host WWOX co-amplified | L M1-7, D 1.6 | PARTLY (known) | read the vector map and compute (computation); add empty-vector and mock lanes |
| No-RT lane; single clone per construct | D 1.9 | NOT GUARDED | no-RT lane; two independent clones for wild type and variant, full insert sequenced |

Top three: mine M1-2, M1-1, M1-3; the delegate's 1.1, 1.4, 1.7. Agreed first two reasons (cell type, threshold).

### Measurement 2: slice panel (brief ADV-373)

| Reason | From | Guard (reconciled) | Cheapest change |
|---|---|---|---|
| Slices per animal binds; arms exceed what a pup yields; "1.75 per animal" is slices analysed per mouse in the published experiment, not shown to be a yield | S 2b, L M2-6, D 2.3 (D top 1) | PARTLY: the brief says the yield must be reported first and that its numbers are a lower bound; no reduced, ranked arm list | pilot of a few animals first; pre-write an arm priority order so a low-yield session answers one question |
| Late-charge stimulus, window, holding potential, burst detection undefined; the 0.41 remainder is not tied to burst abolition | D 2.1 (known ADV-374 open point 1 and 2; not predicted by me) | PARTLY (acknowledged, unrepaired) | fix the definitions from the cited paper's methods in writing before cutting; record late charge and burst state in the complete-block arm as well |
| Class pharmacology does not map to a subunit (mixed receptors only partly sensitive; unselective GluN2A arm; no in-session positive control) | S 2c, L M2-4, D 2.2 (D top 3) | PARTLY: NAM ceiling "reported", NAM-alone null "cannot be interpreted"; triheteromer ceilings are held in `nmda_composition_discrim_20261109/` but not carried into the brief | younger and older wild-type slices of the same compound batch as positive controls; a published selectivity criterion per compound before choice |
| Mixture outcome unclassified; no primary contrast or margin for NAM against competitive antagonist at matched charge | D 2.8 | NOT GUARDED | one pre-stated primary contrast with an equivalence margin, margin sized from the pilot |
| Deletion completeness per animal or per recorded cell not verified; line mismatch; reporter cross shrinks yield | L M2-1, D 2.5 | NOT GUARDED for deletion; GUARDED for line (section 6, pitfall 10) | per-animal protein check or post hoc stain on a subset of recorded cells; cost the reporter cross in the pilot |
| Donor-animal state at cutting (small, possibly hypoglycaemic, recent events) | L M2-2 (D none) | NOT GUARDED | record weight, litter and interval since the last observed event; glucose if available |
| No blinding or randomisation of arm to slice; no baseline-incidence gate | L M2-3, D 2.4 | NOT GUARDED (my grep) | blind scoring with a fixed detection algorithm; pre-written arm order; baseline-incidence gate |
| Native-fraction arm names no genotype contrast; wild-type reference for every cell type | L M2-8, D 2.6 | NOT GUARDED | native fractions in both genotypes in the same session; age to the day as covariate; strata resize the sample table |
| Evoked fraction called the "decision quantity" yet not the burst drive | D 2.7 | PARTLY (pitfall 3 states the limit) | state that burst arms are primary and the native fraction supporting |
| E_GABA protocol undefined (application mode, depth, tolerance) | D 2.9 | PARTLY | define protocol; younger wild-type slice as positive control |
| Interneuron number may differ by genotype (germline null, hippocampus, two weeks: PMID 30290271, abstract read; not neocortex, not this line) | D 2.11 | NOT GUARDED | post hoc PV and SST counts in recorded slices |
| GABA-block arm saturates; Mg; age switch; line transfer | L M2-7, M2-9, D 2.10 | GUARDED | none |

Top three: mine M2-1, M2-4 (with M2-8), M2-2; the delegate's 2.3, 2.1, 2.2. Shared: the pharmacology item.

### Measurement 3: pre-seizure pup cohort

| Reason | From | Guard (reconciled) | Cheapest change |
|---|---|---|---|
| "Pre-seizure" cannot be certified: no recording below P14 exists in the germline null; EEG is an optional subset with size, age and electrodes open | S 3a, L M3-2, D 3.1 (D top 1) | NOT GUARDED | an age with a stated margin before the earliest documented onset plus an older reference age after onset, EEG status reported per animal that has it |
| No design: assays, ages, regions, tissue map, sample size, primary readout, rule for "a difference exists" and for "one block or two" | L M3-1, D 3.2, 3.8, 3.10 | NOT GUARDED | write the brief for the panel (text work) before any laboratory is named |
| One versus two blocks is not readable from a pre-seizure cross-section; windows may not overlap | D 3.3 (not predicted by me) | NOT GUARDED; accepted with the narrowing in Decision first 2 | second, post-onset age with the same read, or a seizure-suppressed or two-line contrast |
| Developmental delay masquerades as pathway difference | D 3.4 | PARTLY | two or three ages with weight as covariate |
| Nutrition and glucose as the driver (germline null glucose low by P14, read from plots, pup text add-on e) | S 3b, L M3-5, D 3.5 | PARTLY: measured as optional add-ons, not as covariates | make weight, glucose and milk-spot required covariates; use the neuron-targeted line as the discriminator |
| Phospho-readouts depend on harvest handling (time to freeze, order, time of day, feeding) | S 3b, L M3-3, D 3.6 | NOT GUARDED | fixed written harvest protocol, genotype-balanced order, time-to-freeze recorded, total-protein normalisation |
| EEG surgery contaminates tissue markers | D 3.7 | NOT GUARDED | tissue from non-surgical pups, EEG in a separate subset |
| Phospho-state is not activity; substrate unnamed; STAT in bulk tissue reflects glia; bulk panel dominated by neurons | S 3c, L M3-6, M3-7, D 3.11 | NOT GUARDED | name and validate the substrate and each antibody; an oligodendrocyte-lineage normaliser beside the neuron one |
| Oxysterol assay may be near the quantification limit at P7; its normaliser moves with maturation | D 3.12 | NOT GUARDED | wild-type age series first, limit of quantification stated |
| Knockout scarcity and no variance: at the quoted 5.1 and 6.5 percent, 8 knockouts need about 18 to 23 litters (my arithmetic, 8 / (7 x 0.065) and 8 / (7 x 0.051); frequencies as quoted in the pup text, pups genotyped at P5 to P12, mouse) | D 3.9, L M3-4 | PARTLY | paired littermate design with litter as random effect; pilot variance |
| Deletion completeness; a pre-seizure difference is not a primary difference (earlier structural findings precede seizures in the germline null); litter and sex; no positive controls | L M3-8, D 3.13 to 3.16 | PARTLY | per-animal protein check as an interpretation criterion; littermate-only controls; positive lysates per assay |

Top three: mine M3-1, M3-3, M3-6 (with M3-7); the delegate's 3.1, 3.3, 3.2.

## 3. Score of my predictions

| Predicted (S) | Delegate item | Where in the delegate's list | Verdict |
|---|---|---|---|
| 1a NMD hides the product | 1.3 | listed, GUARDED, medium | in the list, not top three, and guarded in the brief |
| 1b wrong cell type or host | 1.1 | top 1 | hit |
| 1c readout does not map; partial threshold | 1.4, 1.8 | top 2 (1.4) | hit |
| 2a wrong line or age | 2.5, 2.6 | listed, medium | in the list, not top three |
| 2b underpowered | 2.3 | top 1 | hit |
| 2c readout does not map (subunit) | 2.2, 2.7 | top 3 (2.2) | hit |
| 3a window not pre-seizure | 3.1 | top 1 | hit |
| 3b body state, litter, handling | 3.5, 3.6, 3.15 | listed, high (3.5, 3.6) | in the list, not top three |
| 3c bulk tissue, phospho is not activity | 3.11 | listed, medium-high | in the list, not top three |

Strict hits 5 of 9 in the delegate's top three, 9 of 9 in its full list. Not predicted by me and important: D 2.1, D 2.8, D 3.2 and D 3.3. Items I raised that the delegate did not: L M2-2 (donor-animal state) and the blinding gap in the slice brief as NOT GUARDED (the delegate: PARTLY).

## 4. Cheaper or earlier discriminators (checked 2026-12-03)

| Measurement | Candidate | State |
|---|---|---|
| 1 | Published RNA for this variant | Not found after: PubMed, `"Gly137Glu" OR "G137E" OR "c.410G>A" WWOX`, 2026-12-03, 0 records (delegate); `WWOX splice variants exon`, 2026-12-03, 3 records, all already held (PMIDs 38407561, 30853297, 15870886), none on this variant (me). A query typed `WWOX p.Gly137Glu` was rewritten by PubMed to the bare gene name (717 records) and is not a negative. |
| 1 | Massively parallel splicing datasets (MaPSy, PMID 28416821, held in the missense-splice risk file; Vex-seq, PMID 29859120, not held, abstract level only) | Not mined by anyone. A computation: look up exonic first-base G>A variants that add an AG two bases in; their aberrant fraction sets a prior for the bench result but cannot replace it (ADV-368: 6 of 11 low-score controls aberrant). Proposed as an unassigned computation, not done here. |
| 1 | A WWOX minigene precedent for another variant (PMID 39101447, c.172+1G>C; verified by me: minigene assay, abstract only) | Could close the vector and primer gap G1 if the full text describes the vector; full text not opened. |
| 1 | Submitter text of the public variant record | Not checked by anyone. |
| 2 | Cell-type-by-age subunit expression in mouse neocortex (computation) | Not done (the delegate had no tool; my PubMed queries gave nothing usable). Held literature already says the subunit switch is slower in PV than in pyramidal cells at P15 to P45 in visual cortex (Mierau 2016, PMID 26185009, held with receipt) and gives recombinant ceilings (`nmda_composition_discrim_20261109/`). These move the prior for pattern C; they are another region. |
| 2 | Breton 2021 raw per-animal values and definitions | Needs the authors; not contacted (outside contact is out of this assignment). |
| 3 | Wwox deletion transcriptomes (GSE158685: P17, null, neuron-targeted and progenitor-targeted, 2 to 4 libraries per arm; held) | Already held and analysed (data census row 3; ADV-351 to 353). Post-onset, so it cannot test pre-seizure; it already shows the sterol-gene fall and its composition confound. The delegate's "found, not analysed" is therefore a held item. GSE215425 (another WWOX loss-of-function model) is also held in the portfolio records. |
| 3 | Any recording below P14 in the germline null | None in the sources read (pup text, section Ages); so the cheap step is done and the answer is none. |
| 3 | Reduced first pilot: one primary readout (phospho-Ser9 to total GSK-3 ratio) in two ages, no EEG; wild-type age series for the oxysterol and cholesterol markers with a limit of quantification | Not tried; both are cheaper than the full panel and either can stop it. Laboratory work; feasibility UNCONFIRMED. |

## 5. Proposals (ADV decides; fallback: leave as is)

The two collaborator briefs belong to closed assignments (ADV-369, ADV-373) and the pup text to earlier work; I edited none of them. Proposed dated lines, to be applied by whoever ADV names:
1. RNA brief, section 8 and section 3: criterion for the second host; a pre-stated threshold for the partial outcome; two controls (first-exonic-base variant of known outcome, a 226/228 standard) and a no-RT lane.
2. Slice brief, sections 1, 2.3 and 4: definitions of the late-charge stimulus and burst detection from the cited paper's methods; a ranked arm list for low yield; wild-type positive controls for each compound; blinding, randomisation and a baseline-incidence gate; native fractions in both genotypes; a per-animal deletion check; donor-animal state recorded; one pre-stated primary contrast with a margin.
3. ADV-365 section 3, measurement 3: dated correction that a pre-seizure cross-section settles "primary block present or absent", not "one versus two blocks", and that "pre-seizure" needs an age with a margin before the earliest documented onset.
4. A new assignment (text, no laboratory): a brief for the pre-seizure panel (tissue map, ages, primary readout, harvest protocol, litters needed, decision rule), before measurement 3 is named to any laboratory. It should precede the laboratory decision for rank 3; ranks 1 and 2 do not wait for it.
5. A computation (no laboratory): first-exonic-base variant behaviour in public massively parallel splicing data, as a prior for the RNA result; and cell-type-by-age subunit expression for the slice panel if a tool route exists.

## 6. Limits

The delegate's own checks passed: amplicon and frame arithmetic in the RNA brief, baseline-minute and SD-from-SEM tables in the slice brief, litter arithmetic in the pup text; it checked no sequence-level claim. I verified PMIDs 30290271 and 39101447 against PubMed and the held status of GSE158685, GSE215425, Mierau 2016 and MaPSy by grep; I did not open GEO or any full text. Likelihood grades are the delegate's judgement or mine and are ordinal, not probabilities. The pre-mortem reads documents; it did not examine whether any laboratory could execute either brief. No outside contact, no spend, no mandate bound, no frozen or sealed item touched (RP-045 untouched), no SCI_CODEX file opened.

## 7. Delegate, cost

One delegate (legend-delegate, dispatched as sonnet, effort high), one run, 206,007 tokens and 42 tool uses over about 8.6 minutes as reported by the harness; model per turn read back below. Session cost from `session_model_census.py --json --dir <own project folder>`: see the footer line, written after the census was run.

**Footer, measured cost (session_model_census.py, 2026-12-03, read back from transcripts).** Delegate: 24 turns, model `claude-sonnet-5-5` on all 24, effort high on all 24, cache creation 195,076, cache read 2,566,522, output 63,480 tokens, peak context 204,008 (the harness figure of 206,007 above is its own total). This window: 46 turns at the time of the census, model `claude-sonnet-5-5` on all 46, effort high, cache creation 178,211, cache read 4,759,210, output 42,679, first-turn context 32,533, peak context 188,917; no model change mid-run. External-contribution intake: none (no report received); no outside contact.
