# ADV-622 — Smallest decision design for the NMD question: stop-codon route against splice route

**Window:** SCI, bounded, started by ADV (operator order: the science team must not sit idle). **Date:** 2026-12-13.
**Branch:** `task/sci-adv622`. Public sources only. The unit is the independent family; no individual-level data of any real person. Nothing here is medical advice; no drug, dose, regimen, concentration, reagent or bench step appears. No contact with anyone is made or proposed; whether a design justifies a laboratory contact stays with the operator under the Foundation bar (RP-062). Labels: **[WWOX datum]**, **[other model]**, **[hypothesis]**, **[A]** = assumption proposed here (UNCONFIRMED), **[C]** = computed here.

---

## 0 · Prediction and decision rule — FIXED 2026-12-13 BEFORE the remaining lookups and before any table was computed

*(Committed on its own. Disclosure of what had been read first: `decisive_package_adv606_20261208_sci/PACKAGE.md` (format); `ADV-616_result.md` and `ADV-619_result.md` in full, including the dated ADV correction; `ADV-617_result.md` and `ADV-620_result.md` by targeted search only (c.606-1G>A lines; headings); the RP-062 and RP-064 rows; the heads of `analysis/wwox_nmd_assay_census_20260922.md`, `analysis/nmd_adjudication_reference_allele_20260922.md`, `analysis/splice_allele_rna_evidence_20260922.md` and `research/HUMAN_ACTION_GENOA_TX001.md`; a content grep for NMD in the retier and claim_audit folders, which matched only NMDA. Not yet done: a fresh PubMed check for NMD work on WWOX since 2026-09, and any reach table.)*

**Fixed vocabulary.** *Allele call* for one allele = the agreement of two independent families (§3 of the design). *Reach* is always counted in independent families on the ADV-619 enlarged denominator (56 LoF/LoF families), with the ADV-616 denominator (42) beside it. A *supported* family is one whose allele has a call RETAINED. An *open* family is one with no measurement; open is not reachable.

**Thresholds fixed in advance [A], to be changed only by the laboratory before enrolment, never after.** For a family line, level L = the target transcript, normalised to an NMD-insensitive reference, as a fraction of the matched wild-type controls in the same condition; block effect B = L(blocked) / L(intact).
- **RETAINED:** L(intact) at least 0.50 and B at most 1.5.
- **DEGRADED:** L(intact) at most 0.25; subtype D1 (NMD-dependent) if B at least 2.0, subtype D2 (low and not rescued by the block) if B below 2.0.
- **UNINTERPRETABLE:** any validity gate fails (positive-control NMD target does not rise; NMD-insensitive control moves more than 1.25-fold; wild-type controls differ by more than 2-fold between the highest and lowest; control signal not clearly above the assay blank; genotype of the material not verified; measured species not identified; fewer than 3 independent preparations), or L between 0.25 and 0.50, or two families of one allele disagree.

**Decision logic fixed in advance.**
1. Stop-route consequence per allele: RETAINED keeps its families as supported; DEGRADED (D1 or D2) removes them from the stop route's core (they stay in the denominator of the stop class, never leave the 56); UNINTERPRETABLE leaves them open. After any result the 9 families of the other nonsense alleles (19 minus 10) stay open by the position rule only.
2. Route order rule: the route with at least 1.5 times more supported families goes first; below that ratio the routes tie and the tie goes to the splice route, because the reference genotype class carries a splice allele and no stop allele (ADV-616 §11).
3. An allele is tested only if its result can change the order of the routes.

**Stop rule of the task.** If the design cannot be stated without bench-level steps, stop at the decision level and list what was left out.

**Predictions.**
1. The duplicate check finds no earlier design that states a threshold, an independent-unit rule and a denominator consequence for these three alleles; it finds the TX001 bench packet (a different allele, with steps), the NMD census (zero assays) and the splice-evidence stress test. Probability 90%.
2. A fresh PubMed check finds no NMD-perturbation assay on any WWOX allele since September 2026. Probability 85%.
3. No public patient-derived material for the three alleles is identifiable from public text. Probability 85%.
4. The design can be stated at decision level without bench steps. Probability 80%.
5. The smallest design is two alleles (c.790C>T and c.606-1G>A), two independent families each, three unrelated controls: 7 lines; the full design adds c.160C>T: 9 lines.
6. The result of the stage with c.790C>T and c.606-1G>A changes the order of the routes in most of its nine outcome pairs (at least 5 of 9).

**What each outcome changes.** Prediction 4 true → the design below stands as the decision-level document. Prediction 6 true → the two-allele stage is the smallest design that matters; false → the design is not worth a laboratory's time and the file says so.

---

*Everything below is written after the lookups and the computation. Section 0 is unchanged from the dated commit `f01aca562`. Two things below were added after §0 and are flagged where they occur: the leaky-product line (§2.4) and the reading of the order metric (§7).*

## 1 · Question, duplicate check, and what the design is for

**Question.** What is the smallest design whose result changes the choice between a stop-codon route and a splice route for WWOX biallelic loss-of-function families, and what must a laboratory be able to say yes or no to? Alleles: c.790C>T (p.Arg264\*, 7 families), c.160C>T (p.Arg54\*, 3 families), together 10 of the 19 nonsense families of 56 (ADV-619 with its ADV correction 4); c.606-1G>A (canonical acceptor of exon 7, 4 families, 3 if the Saudi candidate is merged) [WWOX datum, ADV-619 table].

**Duplicate check by content (2026-12-13).** Cited, not redone:

| Earlier work | What it holds | What it lacks for this question |
|---|---|---|
| `research/HUMAN_ACTION_GENOA_TX001.md` (TX-001 packet) | a bench-level splice-junction assay with a block arm, positive NMD control, three independent extractions, blinded quantification, aimed at a canonical splice-acceptor allele of the reference genotype class | thresholds, an independent-unit rule across families, any consequence for a denominator; not the three alleles here. Its steps are deliberately **not** repeated |
| `analysis/wwox_nmd_assay_census_20260922.md` | zero NMD-perturbation assays on any WWOX allele in 708 PubMed records and the repository (`NEVER TESTED`, `NOBODY_LOOKED`) | a design |
| `analysis/nmd_adjudication_reference_allele_20260922.md` | a position-rule prediction for the reference acceptor allele (no PTC, NMD not expected) | a measurement |
| `analysis/splice_allele_rna_evidence_20260922.md` | three cis splice alleles with an RNA method; the only "measured NMD" in the repository is an inference from a qPCR ratio without a block (microdeletion of exon 6, PMID 30362252); c.606-1G>A is annotated only (PMID 26345274) | a design |
| ADV-616 §11, §12; ADV-617 §0 and next step 1; ADV-619 §9 and its ADV correction | the one-line request for an NMD measurement "with and without an NMD-pathway block", the 8-and-7 and 10-and-9 arithmetic | the design itself |
| `retier_adv604_20261208_sci/`, `claim_audit_adv603_20261208_sci/` | content grep for NMD matches only NMDA | nothing on NMD |
| PubMed, `WWOX` with NMD / premature-termination terms, 2026-12-13 | 3 records: PMID 30362252 (the known microdeletion inference), PMID 32581702 (Iacomino 2020, abstract holds no NMD assay), PMID 25403906 (Ben-Salem 2015, exon 5 deletion: low mRNA in the child, moderate in the mother, "presumably subject to NMD", no block) | still no perturbation assay |

**Conclusion of the check:** no earlier document states thresholds, an independent-unit rule and a denominator consequence for these three alleles. The design below is new in that respect only; it reuses the earlier packet's logic (block arm, positive control, three independent preparations, blinding) and drops its steps.

**One public precedent that matters.** Riva 2022 (PMID 35573960, [DOI](https://doi.org/10.3389/fped.2022.847549)) ran RT-PCR on patient fibroblast RNA of a child who is compound heterozygous for c.790C>T and an 84.8 kb deletion of exon 6 only. The local dossier of that read records that a full-length-sized product, attributable only to the stop allele, is visible in the child's lane, that nothing is quantified, and that NMD was not tested [WWOX datum at dossier depth: `research/fulltext_dossiers/PMID35573960.md`; the figure was not re-read here]. So cells of this allele have been handled in print; their availability and the willingness of anyone is unknown, and no contact is made or proposed.

## 2 · The design: one readout, three alleles, one decision

### 2.1 Readout (a)

**One readout for every allele:** *the target WWOX transcript present in cells of an independent family, as a fraction of the matched wild-type control, measured twice, with the NMD pathway intact and with it blocked.* Two numbers per line: L(intact) and L(blocked), and the block effect B = L(blocked) / L(intact). Each is normalised to a transcript that the block does not change and expressed against the wild-type controls **in the same condition** (a block can move every transcript; only the patient-to-control ratio inside a condition is read).

Because the same readout must separate products, "the target transcript" means the species the allele is expected to make, identified as such: the stop-bearing full-length-reading-frame transcript for the two stop alleles; for c.606-1G>A each product (exon 7 skip, in-frame, 186 nt; each cryptic-site product named in ADV-617; a correctly spliced product) is read as its own fraction. A stop allele can also produce an exon-skipped isoform that removes the stop (nonsense-associated skipping) [other model]; exon 7 skip is both the default product of c.606-1G>A and a possible product of c.790C>T, which lies in the last bases of exon 7 [hypothesis]; the readout therefore records the exon 7 skip fraction in both.

### 2.2 Comparators and controls (b)

| Item | Purpose | Failing it makes the line |
|---|---|---|
| Matched wild-type controls: three unrelated lines of the same cell type and culture state (or one isogenic corrected line plus two unrelated) | give the denominator of L and the between-donor spread | uninterpretable if the highest and lowest control differ by more than 2-fold, or the control signal is not clearly above the assay blank |
| Positive control: an endogenous transcript known to be NMD-sensitive in that cell type | proves the block worked in that line | uninterpretable if it does not rise |
| Negative control: a transcript known to be insensitive | proves the block did not move everything | uninterpretable if it moves more than 1.25-fold |
| Two non-equivalent ways of blocking NMD that agree in direction | one block alone can act off target | uninterpretable if they disagree |
| Carrier cells (parents), where they exist | the heterozygous reference level; the only public precedent of this kind is the Ben-Salem pair (child low, mother moderate) | a comparator, never a unit |
| Genotype verified in the material itself, homozygous or phased | the allele is the one reported | uninterpretable if not confirmed |
| Within-WWOX comparators, if material exists: the three last-exon stops (p.Gln354\*, p.Gly372\*, p.Trp398\*), predicted NMD-escaping, and c.606-1G>A, predicted not NMD-sensitive | the design then carries a predicted-positive and a predicted-negative of its own, so the position rule is tested in both directions | extra, not required |
| Compound heterozygotes (R264\* family 1 of 7, R54\* 1 of 3) | read the stop allele by its product; if the other allele makes a product indistinguishable from it, the line is uninterpretable for this question | homozygous lines are preferred: 6 of 7 R264\*, 2 of 3 R54\*, 4 of 4 c.606-1G>A [WWOX datum, table] |

### 2.3 Thresholds fixed in advance (d) — carried unchanged from §0, label [A]

| Call (per family line, then per allele) | Rule | What it does to the stop-codon denominator (56 families; 19 with a nonsense allele) |
|---|---|---|
| **RETAINED** | L(intact) at least 0.50 and B at most 1.5 | the allele's families stay **supported** for the stop route: R264\* 7, R54\* 3 |
| **DEGRADED** | L(intact) at most 0.25; D1 if B at least 2.0 (NMD-dependent), D2 if B below 2.0 (low and not rescued: absent for another reason) | the allele's families are **removed from the stop route's core**: they stay among the 56 and among the 19 nonsense families, but no mRNA is left for a stop-codon strategy to act on (D1 and D2 count alike; D1 alone leaves a hypothetical block-plus-readthrough combination, never tested) |
| **UNINTERPRETABLE** | a validity gate fails; or L between 0.25 and 0.50; or two families of one allele disagree; **gap in §0 resolved here:** L at least 0.50 with B above 1.5 is also UNINTERPRETABLE (§0 names no call for it) | the allele's families stay **open**; nothing moves |

The allele call needs two independent families that agree (§3). Operating characteristics of the thresholds are **not computed**: no WWOX spread of control levels is held in any source; the 2-fold control-spread gate is the only guard, and the laboratory may change any threshold before the first measurement, never after.

**The floor.** Whatever the two recurrent alleles show, 9 of the 19 nonsense families (the other nine alleles) stay open: 9/56 of all families = 16.1% (8.7–27.8) [C]; in ADV-616 terms 7/42 = 16.7%. This 9/56 is the open nonsense families, not the both-allele-nonsense 9/56 of ADV-619 (equal counts by coincidence). Of the nine, the position rule predicts 5 NMD-degraded, 1 borderline (p.Trp335\*, 51 nt) and 3 retained (last exon) — a prediction only. The **ceiling** after a positive result is 10 supported of 56 (17.9%, 10.0–29.8) [C], never 19: supported is not reachable (§6).

Stop-class consequence of the two recurrent alleles together [C, `ADV-622_compute_output.txt`]:

| R264\* (7) / R54\* (3) | Supported | Lost from the core | Open (9 never-measured plus unresolved) | Supported share of 56 |
|---|---|---|---|---|
| Retained / Retained | 10 | 0 | 9 | 17.9% |
| Retained / Degraded | 7 | 3 | 9 | 12.5% |
| Degraded / Retained | 3 | 7 | 9 | 5.4% |
| Degraded / Degraded | 0 | 10 | 9 | 0.0% |
| Uninterpretable on either | as the row of the other allele, with that allele's families added to open | | 12 to 19 | 0.0 to 12.5% |

### 2.4 The splice allele and the choice between routes

c.606-1G>A (4 families, 7.1% of 56): ADV-617 predicts an in-frame exon 7 skip with no premature stop, so NMD is not expected [other model, position rule]; no RNA datum exists for it [WWOX datum, ADV-617].

| c.606-1G>A call | What it does |
|---|---|
| RETAINED (a product present at L at least 0.50 and B at most 1.5) | 4 families supported for the splice route; the route's next question is protein function of the product (not answered here); the product identity says what a splice-level strategy would have to do: if the exon 7 skip dominates, redirect to a cryptic site (ADV-617) [hypothesis] |
| DEGRADED | contradicts the prediction: the allele is null at RNA level, the 4 families leave the splice route's core, and trust in the position rule falls in the direction opposite to its use for the stop alleles |
| UNINTERPRETABLE | nothing moves |
| **Added after §0 (flagged): leaky product** — a correctly spliced product above 0.10 of wild type in both families | the allele is not a null; the 4 families leave the LoF/LoF denominator (56 to 52) and the splice route's reach is recomputed on 52 |

**Order rule (§0, rule 2) applied to stage-1 pairs** [C]: with R264\* = 7, c.606-1G>A = 4 supported when retained, the stop route goes first when R264\* is retained (7 is at least 1.5 times 4) whatever c.606-1G>A shows; the splice route goes first only when R264\* is not retained and c.606-1G>A is. The same nine-cell pattern holds under the merged count (3) and the lineage-collapsed counts (R264\* 3 lineages, c.606-1G>A 2: the ratio is 1.5, at the edge).

| R264\* \ c.606-1G>A | Retained | Degraded | Uninterpretable |
|---|---|---|---|
| **Retained** | stop first (confirms) | stop first (confirms) | stop first (confirms) |
| **Degraded** | **splice first (flip)** | neither supported | neither supported |
| **Uninterpretable** | **splice first (flip)** | neither supported | neither supported |

"Neither supported" is the case in which both counts are 0: the rule's tie clause would give the splice route, but nothing supports either route, and the rule's output is read as "neither", not as a win for splice.

## 3 · The independent-unit rule (c)

- **One independent unit = one family** (one line derived from one independent family; siblings, a proband and a fetus, and repeat sampling of one patient are one family). This is the unit of every call and every count in §2.
- **Nested units are not independent:** wells, cultures, passages, repeat extractions and repeat readings of one line. They give the assay's own spread and are averaged into the line's L; at least **3 independent preparations** (separate cultures, separate extractions) per line per condition are required for the line to be read at all.
- **An allele call needs two independent families that agree.** If they disagree, the allele is UNINTERPRETABLE (discordant) and the disagreement is reported with both families' origins; a third family is allowed only if declared before the first measurement, and then the call is at least 2 of 3. Families that plausibly share one founder (for example the two Saudi c.606-1G>A families F04 and F05, merged as one lineage in ADV-616's lineage-collapsed variant) count as one lineage: agreement of two lineages is stronger than agreement of two families of one lineage, and the report says which it was.
- **Controls:** three unrelated lines; their spread, not the patient lines', fixes how far L can be trusted. Controls are never pooled with carrier cells.
- **Size [C]:** stage 1 (R264\*): 2 families + 3 controls = 5 lines, 30 independent preparations; stage 1 and 2 (add c.606-1G>A): 7 lines, 42 preparations; full (add R54\*): 9 lines, 54 preparations. These are counts of independent units, not a bench plan.

## 4 · Decision tree and stop criterion (f)

An allele is tested only if its result can change the order (§0, rule 3) [C]:
1. **Stage 1: R264\*** (2 families). Retained: the order is decided (stop first), nothing more is needed for the order. Degraded or uninterpretable: go on.
2. **Stage 2: c.606-1G>A** (2 families). Retained: splice first; R54\* is not tested (3 against 4 gives splice first whatever it shows; under the lineage-collapsed counts, 3 against 2, it could give stop first, and the tree would then keep stage 3). Degraded or uninterpretable: go on.
3. **Stage 3: R54\*** (2 families). Retained: stop first on 3 supported against 0. Not retained: neither route is supported for these alleles.

**Smallest design that can change the order: stages 1 and 2, 7 lines.** Stage 1 alone can only confirm the present order (stop first) or leave it open. **Smallest design that decides the order in every branch:** the full tree, at most 9 lines; the expected use if R264\* is degraded as the position rule predicts is 7 lines.

**Stop rules (proposed; the laboratory may change a threshold before enrolment, never after).** Stop an allele, call it UNINTERPRETABLE and do not add families to rescue it if: (i) validity gates fail in half or more of its lines after one repeat with fresh independent preparations; (ii) the two families disagree and no third was declared; (iii) the control signal is not clearly above the assay blank. Stop the whole design when the order is decided by the tree, or when stage 1 cannot start (no material and no admissible construct, §5). Report every line, informative or not.

## 5 · Fallback when no patient-derived material exists (f)

What must be measured is **the same readout, in engineered constructs**, in a cell type where the target transcript is made at a measurable level:
- constructs for: the wild-type sequence; the allele; a **positive-control stop** at an early position predicted NMD-sensitive in the same construct backbone; a **negative-control stop** at a position predicted NMD-escaping (the last exon; p.Trp398\* is a real example);
- the construct **must carry the downstream exon–exon junction on which the NMD rule depends** (for the stop alleles the last junction, c.1056|1057), which a plain coding-sequence construct lacks; if the construct cannot carry it, the allele is **not testable** and is not reported as retained;
- for c.606-1G>A the construct must carry the splice site and enough flanking sequence to produce more than one outcome; a two-exon construct is a poor instrument for outcomes other than the one it was built for (`analysis/tx001_public_rna_data_feasibility_20260921.md`; the one published WWOX minigene, PMID 39101447, covers exons 1 to 3, `analysis/splice_allele_rna_evidence_20260922.md`);
- **units:** at least 3 independent experiments (separate days, separately prepared construct and cells) and 2 independently derived constructs per allele; no family exists, so the call is a *construct-level* call.

**What a construct result may do.** It is [other model]: it **cannot** move a family between supported, lost and open in §2.3 (the family counts stay as measured by patient-derived material only). It can (a) show that the position rule fails or holds in a WWOX context, (b) decide whether looking for patient-derived material is worth it. A construct in which the positive-control stop is not degraded is invalid (the backbone cannot report NMD), and the whole run is UNINTERPRETABLE.

## 6 · What is NOT answered (e)

- **Protein function.** A retained transcript is not a protein, and a protein from a stop-readthrough or a skipped exon 7 (a 62-aa internal deletion) is not known to work. Nothing about readthrough efficiency, insertion fidelity or splice-switching efficiency is measured.
- **The other families.** The nine other nonsense families (5 predicted degraded, 1 borderline, 3 last-exon predicted retained) and the other 8 canonical splice alleles stay open whatever happens (the floor of §2.3).
- **The reference genotype class.** It carries a splice acceptor allele and a missense allele, not a stop and not c.606-1G>A; this readout does not reach it, although its method would transfer to it.
- **Brain.** A result in accessible cells (fibroblast, blood-derived, engineered) says nothing certain about neurons: NMD efficiency and WWOX expression differ by cell type [other model].
- **Benefit and safety.** "Supported" counts families, not benefit; no drug, route, dose or timing is considered.
- **The Foundation bar (RP-062).** A transcript readout is not a rescue result: it does not make any candidate robust, promising or manageable. Whether any laboratory contact is justified remains a question for the operator.

## 7 · Numbers and prediction scorecard

All counts are independent families; [C] = `ADV-622_compute.py` (rerun `python3 -I ADV-622_compute.py`, output in `ADV-622_compute_output.txt`).
- Any-allele nonsense: 19/56 = 33.9% (22.9–47.0) [WWOX datum, ADV-619]; core R264\* + R54\* 10/56 = 17.9% (10.0–29.8) [C]; floor 9/56 = 16.1% (8.7–27.8) [C]; ADV-616 terms 8/42 and 7/42 = 16.7%.
- Stage-1 order pairs: 2 of 9 flip the order (R264\* not retained and c.606-1G>A retained), 3 confirm stop-first, 4 are "neither supported"; identical under the three counting rules [C].

| # | Predicted (§0) | Observed | Verdict |
|---|---|---|---|
| 1 | no earlier design with thresholds, unit rule and denominator consequence | none; TX001 packet, census, adjudication, splice-evidence note found | hit |
| 2 | no NMD-perturbation assay on WWOX since 2026-09 | PubMed returns 3 records, none a perturbation assay | hit |
| 3 | no public patient-derived material identifiable for the three alleles | **miss:** Riva 2022 holds fibroblast RNA of a c.790C>T compound heterozygote (stop allele product visible, unquantified); material for homozygous lines not identified | miss |
| 4 | statable at decision level without bench steps | statable; stop rule not triggered; left out: choice of cell type, means of blocking, quantification method, primer or construct design, culture steps, statistics beyond the unit rule | hit |
| 5 | smallest design 7 lines (two alleles); full 9 | 7 lines can change the order; 9 decides every branch; the order rule adds a tree in which stage 3 is conditional | hit, with an addition |
| 6 | at least 5 of 9 stage-1 pairs change the order | **miss on the committed metric:** 2 of 9 flips. §0 said a miss would mean the design "is not worth a laboratory's time". By the letter of that clause the two-allele stage fails it. **Post-hoc reading, flagged:** the order metric ignores that 4 of 9 cells end in "neither route supported", which ends the reopened status of the stop route (RP-064) and removes the splice route's first target; counting those, 6 of 9 change a standing, 3 confirm. Whether that reading is accepted is for ADV | miss, reading disclosed |

## 8 · What holds, what does not

**Holds [WWOX datum or computed].** The three alleles and their family counts; the 10 and 9 split; no NMD perturbation assay exists for any WWOX allele; one public precedent of patient fibroblasts of a c.790C>T compound heterozygote exists and shows an unquantified product; the order arithmetic and its robustness to the three counting rules.

**Does not hold / not established.** The thresholds are assumptions with no WWOX spread behind them; "supported" is a count of families, not a measure of reach or benefit; the position rule used for the predictions is [other model] and untested in WWOX; availability of material is unknown; the order rule's 1.5 ratio and the tie-break in favour of the splice route are choices made here (the tie-break rests on the reference genotype class carrying a splice allele, ADV-616 §11), and the pattern in §2.4 would change under a different ratio; the 7 R264\* families plausibly derive from 3 regional lineages (Sicily/Italy, India, Turkey), so "two families agree" can still mean two samples of one background.

## 9 · Rival explanation

The clean order result comes from the 7-against-4 asymmetry in family counts, not from biology: if lineage rather than family were the unit, the ratio sits at the 1.5 edge and a different threshold would turn "stop first" into a tie. A second rival: the readout is made in whatever cells exist, and NMD in fibroblasts or blood-derived cells need not match neurons, so "degraded" could be an artefact of the accessible cell and "retained" could hide neuronal degradation; the design makes a statement about transcript stability in a stated cell type only. A third: the position rule may be wrong in both directions at once (nonsense-associated skipping, translation-dependent effects, cell-type-specific decay); the design's within-WWOX comparators are the only guard.

## 10 · Plain-language page for the Foundation

**What is described.** An experiment that a laboratory with cells from families carrying certain WWOX variants could run to find out whether the message copied from the faulty gene survives or is destroyed by the cell's quality-control system. Nothing is requested of anyone.

**Why it matters.** Two ideas for repair (reading through an early "stop" signal, or correcting how the message is spliced) both need the message to exist. Nobody has ever measured it for any WWOX variant. About one in three families in the published list carries a "stop" variant; a result for the two commonest ones (10 of 19 such families) would say which of the two ideas has something to work on.

**What each result would mean.** Message survives: the stop idea keeps its largest group of families and is placed first. Message destroyed: those families no longer count for that idea; nine other "stop" families stay unmeasured. The splice variant is measured the same way and, if its message survives, becomes the first target when the stop message does not.

**What is not claimed.** That the survived message makes a working protein, that any treatment exists or would help a child, or that this meets the Foundation's bar for contacting a laboratory: it does not. That decision stays with the operator.

## 11 · Decision it changes

1. **RP-064 (variant mechanisms).** The question "stop route or splice route" gets a decision rule with fixed thresholds: the stop route (reopened by ADV-616 as a hypothesis-level numeric basis) stays first only if c.790C>T is retained in two independent families; the splice route (c.606-1G>A) goes first if c.790C>T is not retained and c.606-1G>A is; with neither retained, no RNA-level route has a supported allele and attention returns to the other families and other levers. Until a measurement exists the standing is unchanged: `NOBODY_LOOKED`.
2. **RP-062 (Foundation bar).** The design is not grounds for a contact by the bar: it measures a transcript, not a rescue. It is held ready; whether it justifies a contact is the operator's question.
3. **Denominators.** The stop-route floor is 9/56 (7/42) open families whatever the result; the ceiling after a positive result is 10/56 supported.

## 12 · Next step

1. ADV to decide whether the committed-metric miss in prediction 6 (2 of 9 order flips) or the post-hoc reading (6 of 9 change a standing) governs whether this design is worth holding ready; the numbers for both are in §7.
2. If held ready: append a pointer to RP-064 and RP-062; no contact is made by this window.
3. The cheapest public step that would sharpen the design without a laboratory: re-read the open-access Riva 2022 figure on the stop-allele product (a quantified lane would be a datum for the R264\* prior) and the Genoa group's own methods; a separate window, not done here.

## 13 · Provenance and receipts

- **Depth of reading.** No `complete_fulltext_read` is claimed and no receipt was appended: this window read ADV-616/617/619/620 result files, PACKAGE.md, the portfolio rows, the repository NMD notes at heading and targeted-search depth, one local dossier (PMID 35573960, written from an earlier full read with its own receipt), and PubMed **abstracts** (PMIDs 32581702, 25403906). An abstract is not a read; nothing here depends on one beyond identifying the records.
- Retrieval: PubMed search and metadata tools. A second query using variant strings was not supported by PubMed (it returned a hint and unrelated records) and was not used. PubMed attribution: article metadata retrieved through the PubMed tools, e.g. [10.3389/fnins.2020.00644](https://doi.org/10.3389/fnins.2020.00644) (Iacomino 2020), [10.1007/s12031-014-0463-8](https://doi.org/10.1007/s12031-014-0463-8) (Ben-Salem 2015), [10.3389/fped.2022.847549](https://doi.org/10.3389/fped.2022.847549) (Riva 2022).
- Files: `ADV-622_result.md`, `ADV-622_compute.py`, `ADV-622_compute_output.txt`. No individual-level record, no drug, dose, regimen, concentration, reagent or bench step.

---

**ADV correction, 2026-12-13 (dated line; the text above is unchanged).** Section 7, row 3 (prediction 3) should read: "Riva 2022 (PMID 35573960): detected in 1 family, one endpoint RT-PCR gel, unquantified, no NMD block; fails the pre-fixed rule of ADV-623 (rules (a) and (c) fail, (b) met)". The result of ADV-623 (f48a593d8, receipt FTR-20261213-35573960-23) shows that no other held source carries transcript data on a WWOX stop allele, so the order result (2 of 9 pairs) and the no-contact decision stand.

**Second ADV correction, 2026-12-13 (dated line; the text above is unchanged).** Prediction 6 ("at least 5 of 9 stage-1 pairs change the order") was unreachable by construction under the implemented metric: only a "retained" outcome (R) on an axis carries a positive count, "degraded" (D) and "uninterpretable" (U) count zero, so splice can come first only in the cells where splice is R and stop is D or U (2 of 9 cells) and, with unusual weights only, in the RR cell (3 at most); the other four cells are "none supported". Recomputed by ADV with weights 7/4, 7/3, 3/2 (stop first 3, splice first 2, none 4) and with the logical control 1/1 (splice first 3, stop first 2, none 4). Consequence: the "miss" says nothing about the information value of the measurement; it is a property of the order criterion. ADV's earlier statement that the two-allele stage "is not worth a laboratory's time on the order question alone" rested on that miss and is WITHDRAWN as a statement about value; the value of the NMD measurement is "not assessed by this criterion" and is not to be converted into a probability (neither 2/9 nor the retrospective 6/9). The no-contact outcome stands for a different reason: whether a sized design justifies a laboratory contact remains the operator's question (RP-062). Three separate questions are kept for any future use: who goes first; what was learned for each variant; which choice stays genuinely open. Wording: the sentence "no mRNA is left" in section 2 should read "below the proposed decision threshold" (L at or below 0.25 includes positive values); no impossibility conclusion about splicing follows. Source: an independent internal methodological opinion received 2026-12-13 (STRATEGY-27), enumerated and confirmed here.
