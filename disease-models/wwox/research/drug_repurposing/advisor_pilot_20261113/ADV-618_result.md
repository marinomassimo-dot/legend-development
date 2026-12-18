# ADV-618 — What the already-held public data can answer about recovery versus silencing

**Window:** SCI, bounded, started by ADV (operator order: the science team must not sit idle). **Date:** 2026-12-13.
**Branch:** `task/sci-adv618`. Public sources only, nothing downloaded. The unit is the independent animal or family, never the window, slice or sample. Nothing here is medical advice, and no drug dose, regimen or concentration appears anywhere in this file.

---

## 0 · Prediction and decision rule — FIXED 2026-12-13 BEFORE the inventory was tabulated

*(Committed on its own. Disclosure of what had been seen first: ADV-616 and ADV-617 results (context, not this question); and, as the duplicate check, the repository's seizure-ascertainment census (`analysis/seizure_ascertainment_census_20260922.md`, read in full) and the headers of the SCI-47 inhibitory-defect answers and the perampanel README. From those I know that the rodent literature holds: a rat audiogenic series of three trials, a mouse audiogenic exposure at two ages, slice recordings with electrical stimulation at a fixed rate, and no inducible Wwox line. I had NOT tabulated n, rest intervals, first-demand data or ages per source, and had not opened the GEO sets or any dossier for this question.)*

**The mechanistic rule (given by ADV, restated).** *Silencing* (a fraction of units or synapses never recruited, or a reduced ceiling) predicts **lower first-demand recruitment and a lower response ceiling, independent of rest**. *Slow recovery* (units recruitable but refilling slowly) predicts a **normal first response and a delayed return that grows with the interval since the previous demand**. Labels used throughout: **WWOX datum**, **other model**, **hypothesis**.

**The four requirements, defined before looking.**
- **(a) Repeated demands with varied rest intervals:** the *same* animals (or the same preparations of the same animals) receive ≥2 demands separated by ≥2 *different* rest intervals, with a per-demand output. A fixed repeat interval is "repeated, single interval" (a-partial). Interval confounded with age or with survivors is not (a).
- **(b) Matched first-demand recruitment:** the output of the very first demand, before any earlier demand, is reported separately for each genotype group, with a matched comparator.
- **(c) Genotype class** stated: null, hypomorph, missense, conditional, other.
- **(d) Age** stated, per animal group.
- **Independent n:** animals or families, whatever the paper's slice, cell, event or window count. Where the animal n is not stated at the retrievable depth, the row says so and is not credited.

**Predictions (point, with range).**
1. Sources held with a WWOX-bearing in-vivo or ex-vivo demand paradigm (not expression-only, not human clinical): **about 10 (range 6-18)**.
2. Of these, meeting (a) with ≥2 *different* rest intervals in the same animals, per-demand output: **0 (range 0-1)**. Repeated-single-interval or interval-confounded designs: **2-4** (the rat three-trial audiogenic series; the mouse audiogenic exposure at two ages; slice stimulation at a fixed rate).
3. Meeting (b) at animal level with a matched comparator: **2-4**, mostly as seizure/no-seizure counts, not as a graded recruitment measure.
4. (c) and (d) are met by nearly every animal source (≥80%); the limiting requirements are (a) and the animal-level n.
5. **No inducible or late-restoration Wwox model is held** (no Cre-ER, no tamoxifen, no AAV given after onset). The restoration data held are neonatal AAV and a dose series: **0 late-restoration datasets**.
6. Human families and registry GEO sets (bulk expression, aggregate human counts) cannot meet (a) or (b).
7. **Verdict I expect: no held source qualifies for a recovery-versus-silencing re-analysis today**; a first-demand-only half-test may be partly possible on one or two sources and must then be labelled as such.

**Decision rule.**
- **RE-ANALYSIS TODAY (cheap):** at least one held WWOX source meets (a) with ≥2 distinct rest intervals in the same animals, (b), (c) and (d), with ≥3 independent animals per genotype group per interval and per-animal or per-trial values obtainable from files already held. I then name it and state which pattern would discriminate: silencing = first-demand and ceiling lower at every interval; slow recovery = first-demand equal and a deficit that increases with the interval.
- **HALF-TEST:** sources that meet (b), (c), (d) and only a single fixed repeat interval. They can test the first-demand arm (silencing predicts lower, slow recovery predicts normal) but not the interval arm, and cannot separate the two when the first demand is lower, because slow recovery from a spontaneous prior event (an earlier seizure, handling) is a rival. Reported as half-test, never as a re-analysis.
- **NEW EXPERIMENT:** no source meets (a) with ≥2 distinct intervals. I then state the minimum public dataset that would (genotype class, age, number of animals, number and range of rest intervals, first-demand output) and **stop**: no model is proposed.
- **Late restoration:** worth *asking about* only if some held source shows restoration after onset in any Wwox model, or an inducible allele exists; otherwise the question is stated as a hypothesis-level request to the field (via the operator) and is not tractable on held data.
- Anything that rests on abstract-level reading is flagged as such, and no full-text read is claimed without a receipt (`framework/protocols/fulltext_read_receipt.md`).

---

*Everything below this line is written after the tabulation.*

## 1 · Question

Which datasets and papers already held in this repository contain (a) repeated demands with varied rest intervals, (b) matched first-demand recruitment, (c) a stated genotype class, (d) an age, with the independent n of animals or families; and does any held source allow a recovery-versus-silencing re-analysis today? Labels: **[WWOX datum]** = measured in a Wwox/WWOX model, with the model named; **[other model]**; **[hypothesis]**.

## 2 · What was done, and the duplicate check first

**Existing work cited instead of redone** (found by content, not name):
- `analysis/seizure_ascertainment_census_20260922.md` (with its 2026-09-27 correction): the rodent seizure-provocation inventory, n and age per paper. It does **not** tabulate rest intervals or first-demand data; this file adds those two axes. Its row for Suzuki 2009 says latency shortens "across days"; **no held artefact shows the interval** (see row 1), so that phrase is carried here as unverified.
- `analysis/cerebellar_functional_readout_census_20260922.md`: rotarod and conduction readouts per allele and age.
- `research/drug_repurposing/inhibitory_defect_sci47_20261112/output/matrix.tsv`, row O05: *no evoked IPSC, no paired-pulse ratio, no failure rate* in the held Wwox inhibitory data (found by string search there).
- `research/drug_repurposing/research_portfolio.tsv` RP-049: 11 functional myelination readouts, none a rescue or drug arm.
- `analysis/resilience_node_20260922.md` (P6): `Wwox AND CreER/inducible` returned **1** record.
- `perampanel_20261122`, `memantine_burst_kinetics_20261123`, `adv137_preonset_other_models_it_20261121`: expression, simulation and other-model work; none contains a Wwox demand series.
- Grep of `research/`, `analysis/`, `registries/` for *paired-pulse / synaptic depression / short-term plasticity / vesicle replenishment / inter-stimulus interval* together with WWOX: **no earlier inventory of rest-interval designs exists**; the only hit is the SCI-47 O05 absence statement.

**Method.** (1) Keyword sweep of the 342 held full-text dossiers for demand-type terms (trials, rotarod, audiogenic, paired-pulse, EEG, kindling, refractory, interval), then filtered to Wwox/WWOX plus rodent or neural content; (2) receipts ledger lookup per PMID; (3) the passages that state each demand schedule and n were checked in the held text of each paper (Mallaret `.txt`; Hussain, Cheng, Obeid, Repudi 2021 EMBO, Breton as PMC XML; Repudi 2021 *Brain* operator-supplied `.txt`; Steinberg 2026 accepted-manuscript `.txt`; the Hussain 2023 Figure 2 image was opened); (4) the GEO folders under `files/geo` and the Hussain 2023 supplement were opened to see whether per-animal values exist. **Reading depth: passage-level checks of held files, no new complete-read claim and no new receipt recorded**; each paper's existing receipt is quoted so the depth is traceable. Nothing was downloaded. The sweep is keyword-based over the dossiers and the two prior censuses, not an exhaustive read of the 561 registry records, so a held source whose demand schedule is described in words I did not search for could be missing (that limit is stated again in section 8).

## 3 · The inventory, one row per source

**Reading the columns.** *(a)* ✅ = ≥2 different rest intervals in the same animals with a per-demand output; ◐ = repeated demand at **one** interval (or interval confounded with age/survival); ❌ = no repeated demand or no per-demand output. *(b)* ✅ = first-demand output reported separately per genotype with a matched comparator; ◐ = partly; ❌ = pooled, discarded or absent. *(c)* genotype class. *(d)* age at the demand. **n is independent animals (or organoid lines/families), never slices, cells, events, windows or samples.**

### 3a · Sources with a demand paradigm (8 rows; rows 4 and 5 share their slice animals)

| # | Source | (c) genotype class | (d) age at demand | Independent n | What was actually measured (demand → output) | a | b | Depth / receipt |
|---|---|---|---|---|---|---|---|---|
| 1 | **Suzuki 2009** (PMID 19500159), rat `lde/lde` [WWOX datum, rat] | null-equivalent (13-bp exon-9 frameshift, protein absent) | 21-33 d, **females only** | 19 of 20 mutants seized (net of 3 deaths) vs 0/14 controls; EEG 5 mutant, 3 normal | Audiogenic stimulus, **3 trials**; seizure latency 56±24 → 36±4 → 25±3 s (mean±SD across trials) | ◐ one schedule; **rest interval between trials is not in any held artefact** (body file not in the checkout; dossier says "3 trials") | ◐ trial-1 latency exists for mutants only; controls never seized so no latency comparator; per-animal trial-1 outcome not separated from "≥1 of 3" | complete read, `FTR-20260806-19500159-01`; dossier + manifest used |
| 2 | **Mallaret 2014** (PMID 24369382), mouse constitutive null (Aldaz allele) [WWOX datum] | null | 16 d, then 20 d | 8 KO exposed at 16 d; 4 survivors re-exposed at 20 d; WT n = 8 | 11-14 kHz tone 5-10 min at 16 d: **3/8** KO seized, **0/8** WT; 14 kHz 10 min at 20 d: all surviving KO seized (Fig. 4 legend accounts for three) | ◐ **one** interval (4 d) **confounded with age, tone frequency and survival (8 → 4)** | ✅ binary only: first exposure 3/8 vs 0/8 (two-sided Fisher p = 0.2, own arithmetic); unscored, no latency | complete read, `FTR-20260913-24369382-01` |
| 3 | **Cheng 2020** (PMID 32000863), two independent null lines WD1, WD234 [WWOX datum] | null ×2 | tests at 18-20 d (training days before that; ages of training not stated) | KO/WT/HET counts for the rotarod and seizure arms **not extractable** (known extractor defect on legends) | Rotarod: training 4 trials/day, 10-min intertrial, 3 days; accelerating test 2 trials/day, 5 days; **mean values compared**. Chemoconvulsant challenge, one session, Racine scored over 60 min | ◐ two rest scales exist in the protocol (10 min, about 24 h) but **only means are reported** | ❌ means pooled over trials | complete read `FTR-20260804-32000863-01` (+ partial reads) |
| 4 | **Breton 2021** (PMID 34634460), Syn1-Cre × Wwox-flox slices [WWOX datum, conditional] | conditional (S-KO, S-HT, S-WT) | P13-P17 | **7 S-WT, 14 S-HT, 24 S-KO animals** (11/23/42 slices); bursting 0/11, 4/23, 36/42 slices | Electrical pulses **every 30 s**, strength varied, repeated at constant strength **≥5 min "to achieve inter-response stability"**; spontaneous bursts (median inter-burst interval 26.2 s; Supp. Table S1 gives 0.84 bursts/min, an unreconciled difference) | ◐ one fixed interval; stimulus **strength** varied, interval never | ❌ pre-stable responses are excluded by protocol; no paired-pulse, no evoked IPSC | complete read `FTR-20260810-34634460-02` and later |
| 5 | **Repudi 2021 *Brain*** (PMID 33914858), same conditional line [WWOX datum] | conditional | slice P13-P17 (same counts as row 4); callosal-slice age not stated at the passage read | slice bursts: same 7/14/24 animals as row 4 (**counted once**); callosal evoked N1/N2: **5 control and 6 S-KO animals**, 8 slices each | Single callosal stimulus → latency to N1/N2 and N1/N2 amplitude ratio (KO later, lower); the same 30-s stimulation schedule as row 4 | ❌ single stimulus | ❌ | complete read `FTR-20261128-33914858-41` (earlier partial reads; operator-supplied text) |
| 6 | **Hussain 2023** (PMID 36828035), `Wwox P47T/P47T` knock-in [WWOX datum] | **missense** (hypomorph; lives >1 y) | **behavioural age not stated**; video-EEG at >6 wk | **19 WT, 17 het, 16 homozygous** (rotarod); video-EEG 3 vs 3 | Rotarod, accelerating, **3 trials with a 15-min break**; latency and distance; two-way ANOVA. Video-EEG: spontaneous only, no stimulus | ◐ one interval (15 min) | ◐ trial 1 is plotted per genotype (Fig. 2e) but only as **bar means ± SEM; per-animal values are not in the held supplement tables or workbooks** (genotype counts, blood chemistry and haematology, histology table, four RNA-seq sheets; the supplementary-figures PDF was not opened) | complete read `FTR-20260913-36828035-03` |
| 7 | **Obeid 2026** (PMID 42422765), null ± AAV9 [WWOX datum] | null, treated | rotarod at 3 months (treated HD arm vs WT only); ECoG P14-P21 | ECoG **n = 5 per group**; ICV timing arm **≥3 littermates per day, P0-P5** | Rotarod 3 trials, 20-min interval, **all trials averaged**; **no untreated-KO arm**; ECoG spontaneous 7 days | ◐ one interval, no KO | ❌ trials averaged; no null comparator | complete read `FTR-20260814-42422765-06` |
| 8 | **Repudi 2021 EMBO Mol Med** (PMID 34747138), null ± AAV9 at P0 [WWOX datum] | null, treated | firing P17-P21; behaviour in rescued adults | firing **n = 3 mice per group** (30-45 neurons); survival KO n = 8, GFP n = 6 | Rotarod 3 trials, 20-min interval; **trial 1 "considered as training", last two trials used**; blind cell-attached firing rate (spontaneous) | ◐ one interval | ❌ **first demand discarded by design**; no KO behaviour ("could not perform") | complete read `FTR-20260810-34747138-01` |

### 3b · Held sources checked and found to contain no repeated demand

| Source | (c) | (d) | Independent n | What it measured | Why it does not count |
|---|---|---|---|---|---|
| Steinberg 2026 *Brain* (PMID 42397075) and Steinberg 2021 (PMID 34268881), human iPSC/hESC organoids [other model: human in vitro] | isogenic WWOX-KO, WOREE (null-like), SCAR12 (missense) | organoid week 7 and 16 (no animal age) | organoids 3-8 per arm from **1 line per class (+ 2 clones)**; not families | Spontaneous Ca²⁺ events, % active ROIs, amplitude; AAV9 given at **week 10**, read at week 16 | No stimulus, no rest interval. **It is the only held late-restoration-type dataset (section 6).** Partial locator + accepted-manuscript text; receipt `FTR-20260810-42397075-04` |
| Aqeilan 2007/2008 (17360458, 18487609), Ludes-Meyers 2009 (19936220), Hussain 2019 (30290271), Iacomino 2020 (32581702), Ludes-Meyers 2007 gene-trap (17823927) | null / conditional / hypomorph (gt/gt) / rat null | P1-3 wk (gt/gt: adult) | various | Necropsy, histology, survival, cortical layering | No demand paradigm of any kind; the hypomorph gt/gt has **no neurological phenotyping at all** (abstract depth) |
| GEO: GSE158681, GSE158682, GSE158684 (mouse P17 bulk and single-nucleus), GSE156243 (organoid KO vs WT), others in `files/geo` | conditional, null, KO | P17; organoid weeks | animals per arm 2-4 (e.g. cortex 3 KO / 4 control; hippocampus 3 / 2; neuronal-stem-cell deletion 2 / 2, as stated in the P4 and perampanel notes); organoid 4 KO + 2 WT samples | Bulk or nuclear RNA-seq at harvest | Expression only. One panel is an activity-response transcript signature (cortex −1.56 log2 units), a **state at harvest**, not a response to a demand |
| Human families: ADV-616 table (42 biallelic LoF families, 72 resolved biallelic), Oliver 2023 (13 patients, 12 families), SCAR12 reports | missense, null, splice, deletion | onset ages | families, as counted in ADV-616/617 | Clinical, scalp EEG, imaging, aggregate | No stimulus, no rest design; individual-level data excluded by the rules of this window |
| Tsuruwaka 2015 (25649963), zebrafish morphant | knockdown | 30-48 hpf | embryos | Edema, Ca²⁺ dynamics | No demand; morpholino-class caveats in its own dossier |
| Zeng 2021 (33058734), `Wwox flox × Cdh5-CreERT2` | **inducible conditional deletion, endothelium** | adult | not extracted | Lung permeability | The only inducible Wwox allele held; **non-neural, deletion not restoration** |

## 4 · Numbers (independent n beside every count)

| Quantity | Count |
|---|---|
| Sources with a demand paradigm in a Wwox model | **8 rows (7 independent datasets; rows 4 and 5 share 7/14/24 animals)** |
| (a) ≥2 different rest intervals in the same animals with a per-demand output | **0 of 8** |
| (a) one repeated interval, or interval confounded with age/survival | 7 of 8 (rows 1-4, 6-8; row 5 is a single stimulus) |
| (b) first demand reported separately with a matched comparator | **1 graded, group-level** (row 6, bars) **+ 1 binary** (row 2) **+ 1 partial** (row 1) |
| Sources that **discard or average the first demand by design** | **4 of 8** (rows 3, 4, 7, 8: trial 1 used as training, trials averaged, or responses taken only after "inter-response stability") |
| (c) genotype class stated | 8 of 8 (null ×4 incl. rat, conditional ×2, missense ×1, null ± AAV ×2) |
| (d) age at the demand clearly stated | 6 of 8 (75%); row 6 behavioural age **not stated**; row 5 callosal age not stated at the passage read |
| Per-animal or per-trial values obtainable from held files | **0 of 8** (group means, bars or counts only) |
| Held Wwox inhibitory evoked-response data (IPSC, paired-pulse, failures) | **0** (SCI-47 matrix O05) |

**Row 6 read against the rule (the only graded first-demand data held).** Bar heights of Hussain 2023 Fig. 2e, read off the image, approximate to about ±1 s, no numeric table exists in the text or supplement: latency to fall, trial 1/2/3 (s): WT ≈ 13.8 / 16.3 / 22; het ≈ 16.5 / 28.5 / 27.5; P47T homozygous ≈ 6.1 / 8.7 / 12.0 (n = 19/17/16). First-demand ratio P47T/WT ≈ **0.44** (SEM-propagated about ±0.18); third-trial ratio ≈ **0.55** (about ±0.26); gain from trial 1 to 3: WT ×1.6, P47T ×2.0. The text states all genotypes improved and the mutant fell sooner overall. [WWOX datum, mouse missense; arithmetic mine, bar-read.]

## 5 · What the rule gives on the held data

The rule (section 0): silencing = lower first demand and lower ceiling regardless of rest; slow recovery = normal first demand and a delayed return that grows with the interval.

- **Interval arm: untestable today** [WWOX datum]. No source varies the rest interval. Seven of eight use one interval (30 s, 10 min, 15 min, 20 min, 4 d, or an unrecoverable one), so "grows with the interval" cannot be read from any of them.
- **First-demand arm: testable only at group level, on row 6 and row 2, and it does not discriminate.**
  - Row 6 (missense mouse): first demand is **not normal** (≈ 0.44 of WT), and the ceiling is also lower (≈ 0.55), with intact gain across trials. That is the silencing-side prediction and is *against* the slow-recovery precondition of a normal first response. **But** rotarod latency is a whole-animal motor outcome, not a recruitment measure of any synaptic or neuronal resource; body size and ataxia move it; the animals have frequent spontaneous seizures (11-22 per 43-53 h in the video-EEG cohort) so a post-ictal state before trial 1 could itself be a slow-recovery event; the age is not stated; and a single 15-min interval cannot show dependence on rest. [hypothesis]
  - Row 2 (null mouse, audiogenic): KO responds **more** at first exposure (3/8 vs 0/8, p = 0.2), the opposite sign of a recruitment deficit; seizure counts measure failed restraint, not a response ceiling of a resource. Rat row 1: latency **shortens** across trials, a growing response, not a depleting one. Neither speaks to silencing or to recovery. [WWOX datum; interpretation hypothesis]
- **Verdict.** No held source allows a recovery-versus-silencing re-analysis today. The half-test exists in one form (row 6) and returns a motor-outcome result that is compatible with silencing and with any fixed deficit; it must not be quoted as evidence for silencing.

## 6 · Late restoration: what is held

| Evidence | What it shows | Label |
|---|---|---|
| Obeid 2026: ICV AAV9-hSynI-WWOX in null pups at daily intervals **P0, P1, P2, P3, P4, P5** (≥3 littermates per day) | "Any time point between P0 and P5" fully rescued (survival about 3 weeks → nearly 1 year; body weight, glucose, partial motor, fertility); **beyond P5 not explored; the authors say the null deteriorates too fast** (Fig. S8; the supplement file `mmc2.pdf` was not opened here, text is from the main body) | [WWOX datum, mouse null] |
| Repudi 2021 EMBO: AAV9 at P0 | Rescue; "P17 / P19" in the legends are photograph ages, injection at P0 | [WWOX datum] |
| Steinberg 2026: AAV9-hSynI-WWOX or EGFP at **week 10** of organoid culture (phenotype already present at week 7), read at week 16 | Event rate returned toward WT; % active ROIs and amplitude in the treated arms stay above WT per the repository's panel read (no WT-vs-treated bracket); neuronal restoration did not correct the radial-glia defect | [other model: human organoid, 1 line per genotype class, 3-8 organoids per arm] |
| Zeng 2021: Cdh5-CreERT2 × Wwox flox | An inducible Wwox **deletion** allele exists, endothelium, adult, non-neural | [other tissue] |
| Chen 2025 (PMID 39847501): Scn1b-null DEE52 mouse, AAV at P2 vs P10 | P2: survival past P100; **P10: all 8 treated nulls died in the usual window** | [other model, context only; not a WWOX paper] |
| Aqeilan/Repudi conditional (Syn1-Cre) | dies at 3-4 weeks, so no long-lived neural conditional exists | [WWOX datum] |

**Late restoration after onset in an in-vivo Wwox null is not held beyond P5, and no re-expressible or neural inducible Wwox allele is held.** The only long-lived Wwox mouse is the P47T missense line (lives >1 year), and it is not a null.

## 7 · Prediction scorecard (section 0 vs observed)

| # | Predicted | Observed | Verdict |
|---|---|---|---|
| 1 | ~10 sources with a demand paradigm (6-18) | 8 rows, 7 independent datasets | hit |
| 2 | 0 with ≥2 distinct rest intervals; 2-4 with a single or confounded interval | 0; **7** with a single or confounded interval | first hit; second **missed** (my range left out rotarod trials and slice stimulation, which are repeated demands at one interval) |
| 3 | 2-4 with (b) at animal level and a matched comparator | 1 graded (group-level bars) + 1 binary + 1 partial; **none** at per-animal level | within range at group level; the animal-level reading I implied is not held |
| 4 | (c) and (d) ≥ 80% | (c) 8/8; (d) 6/8 = 75% | (c) hit; (d) **marginal miss** |
| 5 | 0 late-restoration datasets; no inducible model | 0 in vivo beyond P5 (hit); **1 in vitro dataset** (organoid, week 10 → 16) (**miss**); an inducible Wwox **deletion** allele exists (endothelium) (**partly wrong**: "no inducible model" holds only for neural and for restoration) | partly wrong |
| 6 | Human families and GEO cannot meet (a) or (b) | confirmed | hit |
| 7 | No source qualifies; half-test on 1-2 | no source qualifies; half-test on 2 (rows 6 and 2), neither discriminating | hit |

## 8 · What holds, what does not, rival explanation

**Holds.**
- **No held Wwox source varies the rest interval** (0 of 8 demand rows; 7 of 8 use a single interval), and none holds per-animal or per-trial values. [WWOX datum]
- **Four of eight demand sources discard or average the first demand by design** (rows 3, 4, 7, 8), which is the one quantity the rule needs. [WWOX datum]
- No held Wwox evoked inhibitory measure exists (SCI-47 O05), so the construct "recruitment of inhibition on demand" has no held measurement at synapse level. [WWOX datum]
- Restoration timing is held only to P5 in nulls and in one human organoid line at week 10. [WWOX datum; other model]

**Does not hold / not established.**
- The rest interval of Suzuki's three audiogenic trials: not recoverable here (the census's "across days" is unverified).
- That the P47T bars are significant at trial 1: the text reports an overall genotype effect (two-way ANOVA), not the trial-1 contrast; my ratio uncertainty is propagated from bar-read SEMs.
- That any seizure or rotarod outcome measures recruitment of a resource; that is a mapping assumption, not a datum. [hypothesis]
- Exhaustiveness: the sweep is keyword-based over the dossiers, the receipts and two earlier censuses; a held source describing its schedule in other words, or a registry-only record without a dossier, could be missing. The Hussain Figure 2e values are read from an image.

**Rival explanation.** The lower P47T first-demand is a fixed motor, body-size or post-ictal deficit with no change in any recruitable resource; Mallaret's higher KO response is hyperexcitability, not recovery or silencing; and the apparent "lack of rest-interval data" is a property of what papers report (means over trials, trial 1 as training), not of what the experiments recorded. The last point is why a data request to authors could recover per-trial values at low cost (see section 10), without a new experiment.

## 9 · Decision it changes

1. **A recovery-between-stimuli study is a new experiment, not a re-analysis.** The held data contain no interval series, no per-animal values, and four of eight sources removed the first demand. Verdict under the rule fixed in section 0: **NEW EXPERIMENT** (and the half-test is on record as non-discriminating).
2. **A late-restoration design is worth asking about only as a narrow question, and not in the null.** The null has a closed window (restoration works at every day P0-P5; the authors say later was not explored; the comparable Scn1b-null shows the window closing between P2 and P10, [other model]); no re-expressible neural allele exists. The long-lived held models are the P47T missense mouse and human organoids, where a late-intervention question can be posed without a lethal phenotype. [hypothesis]
3. **Cheap intermediate (not a re-analysis of held data):** the lowest-cost route to an interval series is the raw per-trial and per-burst values behind row 6 (rotarod trials per animal), row 1 (per-animal trial latencies and the trial schedule) and rows 4-5 (raw traces: amplitude against the preceding inter-burst interval, a natural spread of rest intervals in the 36 bursting KO slices from 24 animals). None of these is public in the held files; it is a data request, not a download.

## 10 · Next step and the minimal public dataset that would qualify (then stop)

**Minimal dataset that would make this a cheap re-analysis** (a specification, not a proposed model):
- one Wwox-deficient genotype class (null, conditional or missense) with matched wild-type littermates, **age stated** at the demand;
- the **same animals** given a standardised demand at **≥3 different rest intervals** spanning at least two orders of magnitude within the physiological range of the chosen output (the interval set must be defined before the data are collected);
- the **first demand recorded and reported separately, before any prior demand**, per genotype;
- **per-animal, per-demand values** deposited (or in a supplement), with **≥6 independent animals per genotype group** and the animal, not the slice or the trial, as the unit.

Any one such deposit, in any Wwox-deficient preparation, would allow the rule of section 0 to be applied. No such deposit exists among the held sources, so this window stops here. Nothing was downloaded, no model is proposed, and no medical or dosing statement is made.

**Handled in this window:** result file only. The two-line message to ADV carries the path and the decision (section 9).

---

**ADV correction, 2026-12-13 (dated line; the text above is unchanged).** Section 9, item 2 says "the null has a closed window". That wording is stronger than section 6 supports. What is held is: restoration works at every day P0-P5 and later ages were not explored by the authors; the practical window in the null is short because the null is short-lived, which is not the same as a biologically ineffective window beyond P5. Read it as "the null model leaves no tested window after P5", and the Scn1b-null comparison is an other-model hypothesis. Separately, an interval observed between spontaneous discharges is endogenous: the original trace could generate a prediction about recovery, but it cannot replace a comparison at controlled rest intervals. Source of both points: a public methodological return received 2026-12-13 (consult WWOX-R4-PUBLIC-1312), checked here against sections 6 and 9.

**Second ADV correction, 2026-12-13 (dated line; text above unchanged).** The rule in this file, and in the brief that produced it, reads slow recovery as "a deficit that grows with the rest interval". That is not guaranteed: with two components of time constant 1 and 4 and a common ceiling, the difference exp(-t/4) - exp(-t) peaks at an intermediate interval (about 1.9 in those units) and then returns to zero. A slow-recovery reading therefore needs at least three intervals that bracket the slow time constant, and a flat or shrinking deficit at the longest interval does not by itself exclude it; this is consistent with the minimal dataset of section 10 (at least 3 rest intervals) but makes the number of intervals and their spacing part of the pre-fixed rule. Also: a vanishing advantage after stratifying survivors by genotype class would be compatible with selection by genotype and would not by itself refute an intervention effect; the two independent studies of case A and B are not controls of each other.

**Third ADV note, 2026-12-13 (dated line; text above unchanged; illustrative arithmetic, no WWOX measurement).** An aggregate recovery curve can differ between two groups through the WEIGHT of a slow component alone, with identical time constants and an intact first response. Example (time constants 1 and 4, first response 1 in both groups, R(t,w) = 1 - (1-w) exp(-t) - w exp(-t/4)): changing w from 0.2 to 0.8 gives a gap that is exactly 0.6 times the gap between the two pure curves at every t (0.0423 at t = 0.1, 0.2466 at 1, 0.2835 at 1.848, 0.0492 at 10; recomputed by ADV). Consequence for section 10 and any future reuse: with three or more intervals, the peak-normalised shape of the difference does not by itself separate mechanisms; keep the two absolute curves and the per-unit values; where the data allow, compare within the same class of units followed over time and re-weight the groups with common weights; if the difference vanishes at common weights, the observed composition suffices; if it persists within independently identified homogeneous components, a change of weights alone does not. Without that, only the aggregate recovery can be described and attribution to an intrinsic kinetics stays open. This does not show that the absolute curves are indistinguishable. Source: STRATEGY-29, an internal methodological opinion.
