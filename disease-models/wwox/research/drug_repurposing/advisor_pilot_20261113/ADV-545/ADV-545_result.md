# ADV-545 — cold re-read of six repaired cards (result)

Window: SCI, one bounded increment, 2026-12-05, own worktree `sci-adv545` (main merged at 7485bcf9c). No delegate, no card/register/generator edited, no dose, concentration or amount of any drug written (figures read in papers are described, not copied). Predictions were fixed first in [`ADV-545_predictions.md`](ADV-545_predictions.md) (before any source, diff, ADV result or `reviewed_delta` was opened).

## 0. What was read

| Item | Value |
|---|---|
| Live page | https://marinomassimo-dot.github.io/legend-development/ fetched 2026-12-05 (HTTP 200); section `compound-analyses` sha256[:12] **e0cf51b7c6c3** |
| Build about to go live | `repurposing_shareable_package.py --pages-out` from main 7485bcf9c: section sha256[:12] **e0cf51b7c6c3** (identical; the six cards are byte-identical live and in the build) |
| Card hashes (sha256[:12]) | tiagabine ba49911c28e2 · carisbamate 6ae1f588a66c · nicotinamide_riboside bdc062fa81a0 · palmitoylethanolamide bd0be0beeebd · riboflavin ffb768c3665a · citicoline 5004c37bc281 |
| Provenance method | for each card the paragraph in `continuous_compounds/README.md` was extracted at every commit that changed it; each live clause was traced to the first commit holding it |
| Source bodies opened (full text via PMC efetch / Europe PMC XML, read by pattern search) | 31440726, 41648160 (preprint), 37501613, 41858901, 36287209, 39352636, 33468503, 27259049, 21770922, 28230232 |
| Abstract only | 10332104 (Werhahn, body held in PMC but the cited numbers are in the abstract), 10085346, 18615011, 21824485, 25524711, 41317319, 24844747, 39878351 |
| Held raw text (local, not a PubMed body) | 33914858 (the 3.5- to 4-fold sentence) |
| Not opened | 29685734; the three PEA primary papers (the card names none) |
| Own tables used only to check own-analysis clauses | NR `bulk.tsv`, `axon_markers.tsv`; riboflavin `screen.tsv`, `adult.tsv` (not re-derived from GEO) |

Retrieval rule applied: a clause is "confirmed" only against a body or, where stated, an abstract that prints the number; abstract-only items are labelled. Round order of repairs read from git: ADV-526/527 integration, ADV-530/531/533 (tiagabine, carisbamate), ADV-535 (carisbamate), ADV-537 (NR), ADV-539 (PEA), ADV-542 (riboflavin, citicoline).

## 1. Predictions scored

15 clauses predicted (the 15 rows of the predictions file). **6 hit** (a fault was found at the predicted clause): tiagabine "(both low)", carisbamate "at its top", NR "instead", NR "separate nicotinamide control", riboflavin Fig. 6C reading, citicoline "Reopen if" placement. **6 refuted** (the clause was right): tiagabine 3 ms / 160 ms, tiagabine "every animal" / "opposite in sign", tiagabine absence of human occupancy, carisbamate spasm levels, NR 3.5- to 4-fold, riboflavin "two of the three rose". **3 unresolved** (the source could not be opened, so neither hit nor refuted): PEA adult-female sentence, PEA "not a quiet cell", citicoline schedule count. Net: a cold reader's suspicion located most of the faults, but suspicion on counts and directions was wrong in about as many clauses as it was right, so the blind check is not redundant with the repair rounds in either direction.

## 2. Per-card audit

Verdict labels: confirmed · overstated · opposite · not in source · no referent · introduced-by-repair (R) or inherited (I). "Wrong/unsupported" is marked separately from "unclear".

### 2.1 Tiagabine hydrochloride — verdict: DEPLOY AFTER ONE WORDING FIX

| # | Claim in the card (unit / species / comparator) | Verdict | Origin |
|---|---|---|---|
| T1 | Eight healthy adults (human, TMS): inhibition at 3 ms interstimulus interval reduced, at 160 ms increased (PMID 10332104, abstract) | confirmed | numbers R (ADV-533); direction I |
| T2 | Rat CA1 slices: suppression of the population spike after a 100 Hz train enhanced (10085346, abstract) | confirmed | R/I |
| T3 | Human PET (18615011) used flumazenil, GABA-A benzodiazepine-site tracer, so not GAT-1 occupancy | confirmed (8 subjects, flumazenil binding rose) | R |
| T4 | "No human GAT-1 occupancy by tiagabine found in PubMed on 2026-12-05 (three abstract-level queries)" | reproduced: three of my own PubMed queries on 2026-12-05 (tiagabine+GAT-1+occupancy+PET+human; GABA transporter 1+PET+radioligand+tiagabine+blocking+humans; GAT1+positron emission tomography+tracer) returned zero human occupancy studies; the third returned a rat radioligand study (39878351), the macaque occupancy study (40908122) and a human GABA-A [11C]Ro15-4513 study with tiagabine (24844747), none a human GAT-1 occupancy measurement. The card declares its depth (abstract) and says "found", not "never" | R |
| T5 | Het S295L mouse synaptosomes: GABA uptake about half of wild type (3641 vs 7255 CPM; preprint 41648160, mouse brains 2–4 months) | confirmed | R |
| T6 | "the difference from wild type disappeared when GAT-1 was blocked (both low)" | confirmed in substance (residual uptake with the GAT-1 blocker 2098 vs 2042 CPM, equal in both genotypes) — **unclear wording**: "(both low)" has no referent | R (ADV-533 replaced "normalized") |
| T7 | Microdialysate GABA, prefrontal cortex: comparable at 1 month, higher at 7 months (roughly twofold; significant) | confirmed | R/I |
| T8 | Evoked inhibitory currents decay more slowly (median 57.5 vs 34.3 ms, cortical slices, het mice); tiagabine lengthens them much less than in wild type (34% vs 110%) | confirmed | R |
| T9 | NO-711 (tool compound) provoked spike-and-wave discharges in wild-type and in het knockout or S295L/+ mice, animals as units (37501613, n = 8 per genotype group) | confirmed | R |
| T10 | Homozygous knockouts "showed no effect, though the Fig. 2H legend reports a significant test across drug conditions" | confirmed (Fig. 2G repeated-measures ANOVA p = 0.37, n = 8; Fig. 2H p = 0.026, n = 7; the test spans vehicle, NO-711 and ethosuximide) | R |
| T11 | Lamotrigine-resistant kindled rats (31440726): dose-dependent efficacy against convulsive seizures; "the highest level tested also impaired every animal" | confirmed (impairment 8 of 8 at that level; efficacy 7 of 8) | R (ADV-533) |
| T12 | "this is opposite in sign to NO-711 but in another model and species" | confirmed as characterisation (tiagabine reduced convulsive seizures in rats; NO-711 provoked discharges in mice) | R |

Fix (wording, not a fact): in "…disappeared when GAT-1 was blocked (both low)" replace "(both low)" by "(residual uptake equal in both genotypes)". Nothing wrong or unsupported found. The introduced faults of ADV-531/533 are not reproduced: the earlier "normalized" ambiguity was replaced by a clearer clause, leaving only the unreferenced parenthesis.

### 2.2 Carisbamate — verdict: DEPLOY AFTER ONE FIX

| # | Claim | Verdict | Origin |
|---|---|---|---|
| C1 | Neonatal rats with spasms (multiple-hit model, 21770922): carisbamate reduced spasms at two of three levels tested (the middle and highest), phenytoin at two levels did not | confirmed | I (ADV-526 era) |
| C2 | That study "measured no drug level and no sodium-channel effect", so the sodium-independence inference rests on the carisbamate–phenytoin comparison | confirmed (the paper cites an earlier study for phenytoin level; no measurement) | R/I |
| C3 | Recombinant human CaV3.1 current (tsA-201 cells, six cells per level) fell by about 17% and 29% at the only two levels tested (28230232) | confirmed (remaining current 83.2 ± 1.9% and 71.2 ± 4.2%, n = 6 each, paired t-test) | R |
| C4 | "so a lower threshold is untested" | confirmed (two levels only) | R |
| C5 | "both levels lie inside the range tested in a rat dentate granule-cell synaptic study, the higher at its top" (21824485, abstract) | confirmed on the abstract's range (the lower level inside, the higher equal to the top) | R |
| C6 | "…the higher at its top, where evoked excitatory currents fell by about a fifth" | **OVERSTATED**: the abstract gives "about 20%" as the effect of the whole tested range ("by the same extent (20%)"), not as the effect at the top level; the abstract does not print a per-level figure. Introduced by ADV-535 (absent at ADV-530/531). | **R (ADV-535)** |

Fix (exact): replace "…the higher at its top, where evoked excitatory currents fell by about a fifth (PMID 21824485, abstract only)" with "…the higher at its top; across the range tested there evoked excitatory currents fell by about a fifth (PMID 21824485, abstract only; no per-level figure)". Reader note, not a fault: unlike the other five cards this one has no Decision box, the decision sentence opens the findings paragraph; a cold reader finds that inconsistent but not misleading.

### 2.3 Nicotinamide riboside chloride — verdict: DEPLOY AFTER THREE FIXES (one close to a hold)

| # | Claim | Verdict | Origin |
|---|---|---|---|
| N1 | NMNAT2 RNA lower in three WWOX bulk profiles (mouse cortex, mouse hippocampus, human organoids) | confirmed against the card's own table (log fold change −0.23, −0.27, −0.69; not re-derived from GEO) | I |
| N2 | Mouse brain tracer data favor nicotinamide recycling (29685734) | **not opened — could not confirm** | I |
| N3 | Healthy adults, oral NR (41858901): whole-blood NAD rose in all six (individual rises 96–211% at day 8); occipital-lobe NAD no group-level rise (p = 0.90); "the authors report a measurable cerebral increase at the later time point" | confirmed; **unclear**: "early / later time point" carry no unit (day 8 of supplementation; week 4 in the later cohort, where the paired 4-week test is p = 0.057 and the mixed-model test p = 0.02) | R (ADV-537) |
| N4 | Mice with two human NMNAT2 variants (36287209): cADPR raised in both femoral and sural nerve; activated CD68-positive macrophages raised only in the femoral nerve | confirmed (4-month mice, n = 4–5 per group) | R |
| N5 | Neuronal Wwox knockout at postnatal day 17: myelinated callosal axons 3.5- to 4-fold fewer (33914858) | confirmed (held raw text: "~3.5–4-fold"; per-field counts 180 vs 55) | R |
| N6 | Hippocampal nuclei, one count matrix per genotype: NMNAT2 RNA lower relative to all four measurable neuronal markers in both excitatory and inhibitory nuclei | confirmed against own table (excitatory ratios 0.58–0.81, inhibitory 0.55–0.94; the fifth marker is zero in both genotypes) | I |
| N7a | SCG cultures from newborn mice with sub-heterozygous NMNAT2: NR raised NAD in cell bodies, lowered it in neurites (39352636; neurites n = 4 pups) | confirmed | R |
| N7b | "removing SARM1 raised neurite NAD instead" | **WRONG-READING RISK**: the paper shows that in neurites **lacking SARM1, NR raised NAD** (Fig. 5f, n = 3 pups); it does not show that removing SARM1 alone raised neurite NAD. As written the clause names the wrong manipulation. The earlier text said "removing SARM1 reversed the neurite response", which was correct. | **R (ADV-537)** |
| N8 | "Growth did not significantly change." | confirmed (neurite outgrowth slightly improved, not significant) — **no referent** for "Growth" | I |
| N9 | "The separate nicotinamide control used whole wild-type explants." | **WRONG as worded**: the nicotinamide arm was a condition-finding step in wild-type **dorsal root ganglion** cultures from embryos (supplementary Fig. 1), not in the SCG cultures and not a control of them; nicotinamide alone did not raise NAD, NR did | **I** (present in the text before ADV-537) |
| N10 | "The human measurements do not identify a WWOX axonal precursor concentration." | judgement, true | I |

Exact fixes: N7b → "…lowered it in the neurites; in neurites lacking SARM1, NR raised NAD instead (PMID 39352636)". N9 → "A nicotinamide arm, run only in wild-type dorsal root ganglion cultures, did not raise NAD (supplementary data)." N3 → "…rose in all six by day 8 …; the authors report a measurable cerebral increase after four weeks". N8 → "Neurite outgrowth did not significantly change". N2: open the abstract before deploy.

### 2.4 Palmitoylethanolamide — verdict: DEPLOY AFTER ONE FIX (the source must be named)

| # | Claim | Verdict | Origin |
|---|---|---|---|
| P1 | Cultured rat microglia: PEA raised CB2 expression through PPAR-alpha (antagonist and silencing); cells became reactive, more migratory and phagocytic, "so the rise is not a sign of a quiet cell" | **could not confirm**: no identifier on the card (a PubMed search with these words returns one candidate, 28336953, not opened and not assumed to be the source); the last clause is the card's own interpretation | R (ADV-539; the earlier text said only "nominal 100 nM … CB2 response") |
| P2 | Newborn rats after perinatal asphyxia: early reflexes earlier in injured pups, not for every endpoint; gait onset interaction not significant | **could not confirm** from the primary paper (no identifier); consistent with the card's own dossier (injury-by-treatment interaction recomputed as not significant) | R |
| P3 | Adult female rats, acute PEA at the highest of three doses tested reduced open-field distance | **could not confirm** from the primary paper (no identifier); the dossier records a reduction at "the high intraperitoneal exposure studied", six rats per arm; "of three doses" is not in what I read | R |

The three sentences are the only evidence in the card and none names a paper, a year or a PMID, while each of the other five cards names its papers. A cold reader cannot check any clause. Fix: add first author, year and PMID to each of the three sentences from the dossier (and open each source before keeping "three doses" and "not a quiet cell"). This is the largest unverifiable block of the six, and it is entirely introduced by the ADV-539 rewrite.

### 2.5 Riboflavin — verdict: DEPLOY AFTER THREE FIXES

| # | Claim | Verdict | Origin |
|---|---|---|---|
| R1 | Lower RNA of SLC52A2, RFK, FLAD1 in juvenile Wwox-deficient mouse hippocampus and cortex and a human knockout organoid; not reproduced in adult Wwox P47T mouse hippocampus (GSE215425): two of the three rose | confirmed against own tables (juvenile deltas all negative; adult sex-balanced deltas +0.09, +0.11, −0.13; "five against five" not re-derived) | R (ADV-542) |
| R2 | "In motor neurons from two people with a riboflavin-transporter disorder (PMID 33468503)" | **unclear / overstated reading**: the neurons are iPSC-derived motor neurons (two patient lines, P1 and P2); the card drops "iPSC-derived", so a clinician reads primary patient neurons | R (ADV-542) |
| R3 | "riboflavin alone closed about one-sixth to one-third of the neurite-length gap (our reading of Fig. 6C)" | **could not confirm**: a reading of a bar chart, not in text; the paper says riboflavin alone improved neurite length, most with the combination. Honestly labelled "our reading", but a figure estimate that a reader cannot check | R (ADV-542) |
| R4 | The paper's calcium response was to ionomycin, not evoked activity | confirmed | R |
| R5 | "whole-cell FAD sits within the control range, as in fibroblasts from a child with FLAD1 variants (PMID 27259049, Table 3)" | confirmed for one line (S4a, inside the range of the three controls) but **selective**: the other two patient fibroblast lines in the same table (S1a, S2) sit below every control; the card does not say which line | R (ADV-542) |

Fixes: R2 → "iPSC-derived motor neurons from two people…". R3 → either quote the paper's own words ("riboflavin alone improved neurite length; the combination more") or keep the estimate only with the panel and the stated measurement unit; do not leave a fraction a reader cannot find. R5 → "…as in one of three fibroblast lines from children with FLAD1 variants (line S4a; the other two were below controls)".

### 2.6 Citicoline — verdict: DEPLOY AFTER TWO FIXES

| # | Claim | Verdict | Origin |
|---|---|---|---|
| Ci1 | Cuprizone-fed mice (25524711; six per group): citicoline from the start accelerated early remyelination, none by week 6; "of five shorter schedules, only the three that covered weeks 4 to 5 of the five weeks of cuprizone raised myelin staining and mature oligodendrocytes, with more dividing oligodendrocyte precursor cells" | **could not confirm**: no body available (no PMC record; abstract only). The abstract supports "enhanced myelin regeneration" and "an increase in proliferating oligodendrocyte precursor cells and oligodendrocytes"; the group size, week 6 and the counts of schedules are not in it. Count arithmetic (five schedules, three covering) cannot be checked | R (ADV-542) |
| Ci2 | Slc44a1 conditional-knockout mice: citicoline improved developmental myelination (41317319; three to four mice per panel); neither is a WWOX model | partly confirmed: the abstract reports restored developmental myelination in SLC44A1-deficient animals (zebrafish and rodents); "conditional knockout" and "three to four per panel" not in the abstract | R |
| Ci3 | "Reopen if, at a fixed number of oligodendrocytes and matched firing, restoring lipid synthesis in WWOX cells is followed by a functional gain (new sheaths, evoked conduction)." | **misplaced**: a decision rule inside "What the analysis found", repeating the next field's question; not a finding | R (ADV-542; the earlier text had it as the decision sentence) |

Fixes: Ci3 → move to the "What would move it forward" field. Ci1 → keep the schedule detail only after the Brain 2015 body is read; until then write "the abstract reports more proliferating precursor cells and oligodendrocytes; schedule details not checked". Ci2 → "abstract-level" tag.

## 3. PATTERN

Clauses read: **40** (tiagabine 12, carisbamate 6, nicotinamide riboside 11, PEA 3, riboflavin 5, citicoline 3).

| Outcome | Count |
|---|---|
| Confirmed in substance against a source body, an abstract that prints the figure, or (own-analysis clauses) the card's own table | 27 (of which 3 carry an unclear wording: tiagabine T6, NR N3, NR N8) |
| Wrong, overstated or misleading against the source | **3** (carisbamate C6, NR N7b, NR N9) |
| Could not confirm (source not named, not opened, abstract-only, or a figure reading) | **7** (NR N2; PEA P1, P2, P3; riboflavin R3; citicoline Ci1; citicoline Ci2 in part) |
| Not wrong but misleading by omission or wording (outside the 27) | 2 (riboflavin R2, R5) |
| Misplaced | 1 (citicoline Ci3) |

Items to fix: wrong 3 + could not confirm 7 + unclear 5 (T6, N3, N8, R2, R5) + misplaced 1 = **16**. **13 were introduced by a repair or rewrite round and 3 were inherited** (NR N9 wrong, NR N8 no referent, NR N2 not opened). By round: ADV-533 1 (T6); ADV-535 1 (C6); ADV-537 2 (N3, N7b); ADV-539 3 (P1–P3); ADV-542 6 (R2, R3, R5, Ci1, Ci2, Ci3). Of the 3 factual faults, 2 were introduced (C6, N7b) and 1 inherited (N9).

**Did the rule "re-open every added clause" hold?** Partly. Where an added clause quotes a number that a source prints, it held: tiagabine 12 of 12, carisbamate 5 of 6, NR 8 of 11 are right. It failed in three ways: (a) a rewrite that shortened a correct clause lost its referent (N7b: the earlier, correct "removing SARM1 reversed the neurite response" became "removing SARM1 raised neurite NAD instead"); (b) an added comparison used a figure wider than the abstract prints (C6, "about a fifth" attributed to the top level when the abstract gives it for the whole range); (c) two rounds (ADV-539 PEA, ADV-542 citicoline and riboflavin) wrote precise details (three doses, five schedules, one-sixth to one-third, three to four mice per panel) whose support was an abstract, a figure or the card's own dossier, not the paper; so the "re-open" step cannot have been done at primary level for them. I could not confirm 7 clauses and 6 of the 7 were added in the last two rounds. One inherited false statement (N9) survived ADV-537 because the repair rewrote the sentence next to it. No repair made a previously correct clause wrong in the opposite direction (N7b is the nearest).

## 4. Validation rule

- **Decision changed by this result.** Whether a further repair is needed on these six cards and whether the method changes. Answer: yes to a short repair on all six (16 items, none requiring new science except opening three sources); no card needs HOLD.
- **Minimum useful result.** A verdict per card with exact fixes: delivered (DEPLOY AFTER FIXES for all six; none DEPLOY AS IS; none HOLD).
- **GO action.** One repair round limited to the exact items above, followed by a blind check on the changed sentences only (not the whole card). Two items need a source opened first: the PEA primary papers (three) and the Brain 2015 body for citicoline; NR N2 needs its abstract.
- **NO-GO consequence.** If not repaired, three statements in the live page are wrong or misleading for a reader (NR "separate nicotinamide control", NR "removing SARM1 raised…", carisbamate "about a fifth at its top") and seven cannot be checked by the reader of the page.
- **Inconclusive use.** The 7 unconfirmed clauses are not shown wrong; treat them as abstract-depth statements and label them so until a body is read. A zero-hit statement (tiagabine T4) stays at abstract level as declared.
- **Method.** The blind check after a repair round paid for itself: of 16 items, 13 came from repair or rewrite rounds. Cheapest change: after any round that adds a number, a reader who has only the cited source (not the dossier) re-opens each added number, and a clause with no identifier is not accepted into a card (PEA).

## 5. Limits of this reading

Not opened: 29685734, the PEA primary papers, the cuprizone and Slc44a1 bodies; the Fig. 6C bar chart was not measured. Own-analysis clauses (NR N1, N6; riboflavin R1) were checked against the card's own tables, not recomputed from the deposited matrices. No private table was quoted, no individual-level detail appears, no outside contact other than the public live page, PubMed and the Europe PMC/PMC full-text services. No classifier or safeguard refusal and no challenge page occurred.
