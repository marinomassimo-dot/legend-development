# Cited lines (verbatim from held files, by file and line range)


## c1q_wwox_mechanism_audit_20260921.md lines 137-170 (Hong 2009 (PMID 19484134) Y33R and dn-WOX1 audit)

## 3 · Question 2 — 🔴 The Y33R epistasis test: real, but narrower and softer than the abstract

### 3.1 The abstract premise, verbatim-confirmed

> "A dominant negative and Y33R mutant of WOX1 blocked the apoptotic effect."

### 3.2 What the Results actually say — full quote of the load-bearing paragraph

Results section (heading delivered as "-terminal Tyr33-phosphorylated WW domain of WOX1 is responsible for C1q-induced apoptosis of DU145 cells"; the stripped italic is almost certainly *N*-):

> "We determined which domain(s) in WOX1 participates in C1q-mediated apoptosis of DU145 cells. Human and murine WWOX/FOR/WOX1 is composed of two␣-terminal WW domains, a nuclear localization sequence, and a␣-terminal short-chain alcohol dehydrogenase/reductase (SDR) domain [19–21,34; reviews]. A dominant negative-WOX1 (dn-WOX1) was designed previously, with alterations in the␣-terminal first WW domain. **dn-WOX1 is known to block the apoptotic function of p53 and prevent phosphorylation of endogenous WOX1 at Tyr33.** When DU145 cells were transiently overexpressed with dn-WOX1 (EGFP tag), the cells resisted C1q-induced apoptosis (). In controls, cells were transfected with an EGFP vector only, and the cells did not undergo apoptosis in response to C1q (data not shown or see). In positive controls, non-transfected cells were treated with staurosporine to induce apoptosis ()." *(emphasis mine)*

> "Thus, based on the above observations, the␣-terminal WW domain of WOX1 is likely to be responsible for C1q-induced activation of WOX1 for killing cancer cells. DU145 cells were transfected with the␣-terminal WW domain of WOX1 (WOX1ww with an EGFP tag) or EGFP only by electroporation and cultured for 24 hr. By time-lapse microscopy of live cells, exogenous C1q induced apoptosis of cells expressing the WW domains (). Cell shrinkage and nuclear condensation occurred approximately 100–130 min upon exposure of cells to C1q. This is a typical event of apoptosis. When DU145 cells were cotransfected with WOX1ww and dn-WOX1, **C1q-induced apoptosis was lessened** (). Tyr33 phosphorylation in WOX1 plays a key role in apoptosis both␣and␣–. **We altered Tyr33 to Arg33 in the first WW domain,, and determined that C1q did not mediate apoptosis when cells expressed this mutant protein ().** In the vector control cells, no apoptosis was observed (). C1q-mediated cell death was not observed in these control cells after a longer incubation for more than 8–24 hr…" *(emphasis mine)*

Figure 4 legend, verbatim and in full:

> "**The␣-terminal WW domain of WOX1 is associated with C1q-induced apoptosis of DU145 cells.** (A) Live DU145 cells-expressing the␣-terminal WW domain (WOX1ww; EGFP tag) were treated with C1q (1 µg/ml), followed by recording morphological changes by automatic time-lapse microscopy (one frame per 10 min). Cell shrinkage and nuclear condensation occurred approximately 100–130 min upon exposure of cells to C1q. (B) When cells were cotransfected with WOX1ww and dn-WOX1, C1q-induced apoptosis was significantly reduced. **(C) Alteration of Tyr33 to Arg33 in WOX1 did not cause C1q-mediated cell death.** (D) No apoptosis was observed in cells expressing EGFP only upon exposure to C1q. Compared to the above experiments, C1q concentration was increased for the time-lapse microscopy experiments. A representative data set is shown from 5 experiments. Approximately 100 cells were examined at the end of time-lapse microscopy. A merged photo of the cell expressing green fluorescence and the bright field image is shown (prior to challenge with C1q)."

Discussion, verbatim:

> "We determined that dominant negative and Y33R mutant of WOX1 blocked the cell death, indicating that Tyr33 activation is essential for C1q/WOX1-mediated apoptosis."

### 3.3 ✅ The test is real. 🔴 Six things constrain it, and they are all in the text above.

1. **The readout is live-cell morphology, not a death assay.** The Y33R arm (Fig 4C) is scored by **time-lapse microscopy of cell shrinkage and nuclear condensation**. The rigorous endpoints used elsewhere in the paper — SubG1 by flow cytometry (Figs 2, 3) and internucleosomal DNA fragmentation (Fig 5) — were **not applied to Y33R**. Figure 5, which is the DNA-ladder figure, lists its constructs explicitly: "WOX1, dn-WOX1 (DN), and/or p53". **Y33R is absent from Figure 5.**

2. **No statistic, and no n per condition.** Figure 4's legend gives "A representative data set is shown from 5 experiments. Approximately 100 cells were examined at the end of time-lapse microscopy." **No p-value. No mean±SD. No per-arm count.** By contrast Figs 7, 8 and 10 all carry explicit `[P]<0.001`/`[P]<0.0001` and `n`. **The load-bearing residue experiment is the least quantified experiment in the paper.**

3. 🔴 **No expression control for the mutant.** Nothing anywhere reports that EGFP-Y33R was expressed at a level comparable to EGFP-WOX1 or EGFP-WOX1ww. **A null result from a mutant construct without a matched-expression control is uninterpretable in principle** — "the mutant did not kill" and "the mutant was not there" are not distinguished by any datum in this paper. EGFP tagging makes this control trivially available (the paper elsewhere notes "The extent of green fluorescence was normally greater than 60%") and it is still not reported per-construct.

4. ⚠️ **The construct backbone is ambiguous.** The paragraph is about WOX1ww (WW domains only). The sentence says "We altered Tyr33 to Arg33 in **the first WW domain**"; the legend says "Alteration of Tyr33 to Arg33 **in WOX1**". Whether Y33R was made in **full-length WOX1** or in the **WOX1ww fragment** is not resolvable from the delivered text. Panels A and B of the same figure are WOX1ww. **I cannot determine which.** This matters: a Y33R in a WW-only fragment tests less than a Y33R in full-length protein.

5. ⚠️ **The dn-WOX1 arm is not clean, and the abstract overstates it.** The paper states that dn-WOX1 "prevent[s] phosphorylation of **endogenous** WOX1 at Tyr33" — so dn-WOX1 is not a construct-autonomous reagent; it acts in trans on the endogenous pool. And the body's verb is **"lessened"** / **"significantly reduced"**, i.e. **partial**, where the abstract says **"blocked"**. 🔴 **Abstract-versus-results drift, confirmed, on the dn arm.** (The Y33R arm's body verb — "C1q did not mediate apoptosis" — *is* consistent with "blocked".)


## missense_proteostasis_matrix_20260921.md lines 25-27 (rows 4-6 of the proteostasis matrix (P252A, P282A, PMID 27869163 dissociation))

| **4** | **Does increasing abundance recover function?** | 🔴 **There is no evidence. Not weak evidence — none.** In PMID 41124647 the word `restore` occurs **exactly once** in the entire body, and it is about a band: *"Importantly, lysosome inhibitors, chloroquine (CQ) and NHCl treatment, restored WWOXprotein level (Figure)."* `rescu*` occurs **zero** times (roman-class, admissible). No colony-formation, viability, invasion, wound-healing, comet, γH2AX or NHEJ-reporter assay is run under CQ or NH₄Cl anywhere in the paper. The confound is visible in the paper's own prose: *"The interaction between POLE4 and the WWOXmutant was also markedly reduced, likely due to the low abundance of the unstable WWOXmutant"* — and then, in the Discussion, a correlation word doing causal work: *"The impaired expression of WWOXmutant directly correlated with a marked attenuation of its tumor‐suppressive capacity."* For P252A, abundance and function are confounded and never separated. And the same paper supplies the counter-case: P282A loses every functional readout with no stability defect, so in the SDR span an amino-acid substitution can break function **without touching abundance**. PMID 27869163 contributes nothing here: it measures no WWOX protein level, stability or localisation for any mutant. | Any functional assay at all run under a level-restoring condition, read **per unit protein** rather than per well. Equivalently: a comparison in which mutant and wild-type WWOX are present at matched abundance and their outputs are compared. This measurement has never been made for a WWOX missense allele in any system. | **The abundance-clamped, function-per-molecule comparison** — set out in full in *The best next experiment* below. It is the single experiment this matrix converges on. |
| **5** | **What is the most appropriate functional readout?** | **Two point-mutant dissociations exist, and they point in opposite directions — which is exactly what makes the choice of readout load-bearing.** (a) *WW1-dependent functions are blind to an SDR catalytic lesion.* PMID 27869163: *"the SDR mutant Wwox-expressing cells are sensitive to radiation because they retain a WW1 domain, which interacts with Brca1"*, against *"This suggests that without a functional WW1 domain, Wwox does not sensitize cells to radiation."* and, on the binding side, *"a GST-fused SDR fragment did not bind HA-Brca1 (lane 6) and does not contain either WW domain."* A BRCA1-binding or radiosensitisation readout would therefore score an SDR-mutant protein as **normal**. (b) *SDR-span substitutions can abolish binding with normal abundance.* PMID 41124647 on P282A: *"the WWOXmutant protein was not able to bind to POLE4"*, in a mutant with no stability defect. (c) The repository already holds the same lesson from another direction: `DL-MECH-019` — *"nel SDR risiede anche una funzione **non catalitica di scaffold/anti-aggregazione**: una destabilizzazione del fold SDR può abolire il *binding* pur lasciando intatta la *catalisi*"*, with TPC6AΔ, tau and GSK3β mapped to the SDR span; and `TX-003` records the obstacle for the catalytic option — *"WWOX is an oxidoreductase with undefined physiological substrate/activity"*. | An abundance-normalised, domain-resolved binding panel for **any** disease-derived WWOX missense allele: there is none. No measurement of WWOX oxidoreductase activity exists for any disease allele, and the physiological substrate is undefined, so a catalytic assay has no validated readout. Subcellular localisation of a disease missense protein is also unmeasured in both papers (`localization` 0 in PMID 27869163, one occurrence in PMID 41124647 and it is the LAMP1 colocalisation). | **An abundance-normalised, domain-resolved binding panel, not a catalytic assay.** Run on equal amounts of immunopurified WT and mutant protein: an **SDR-domain partner** (tau or GSK3β, from `DL-MECH-019`; POLE4 as a second) as the **discriminating** readout, a **WW1-dependent partner** (BRCA1 or an ERBB4/p73 PPxY partner) as the **control that must stay normal** for an SDR lesion, plus subcellular localisation. **Why this and not the alternatives:** abundance is not a functional readout at all; catalytic activity has no defined physiological substrate and is shown dispensable for at least one WWOX function by Y293F; cell-level DDR endpoints (comet, γH2AX, NHEJ reporter) are integrative, not domain-resolved, and are confounded by abundance in exactly the way row 4 describes. The SDR-partner binding assay is the one that a Q230P-class lesion can fail while the WW1 control passes — that asymmetry is the discrimination. |
| **6** | **Is the same logic transferable to a Q230P-class SDR missense allele?** | **A mechanism class transfers. A conclusion does not.** The distance, itemised: **(i) domain attribution is the reader's, not the paper's** — `SDR`, `ADH` and `short-chain` occur **zero** times in the body of PMID 41124647 (roman-class, admissible), so placing P252/P282 in the SDR span is arithmetic performed here; **(ii) the allele is never tested** — `Q230P` occurs exactly once in the whole paper, in a background sentence, *"The missense variants (P47R, Q230P, and G137E) were also observed in WOREE syndrome individuals."*, with no experiment attached; **(iii) endogenous vs transgene** — *"CAL‐62 and BCPAP cells were transfected with pCMV‐Flag empty vector, pCMV‐Flag‐WWOX, pCMV‐Flag‐WWOXand pCMV‐Flag‐WWOXvectors."*: every functional and stability result is a stably over-expressed Flag construct, no knock-in, no patient-derived line; **(iv) cancer vs neuron** — CAL‑62 (anaplastic thyroid carcinoma), BCPAP, HEK293T and nude-mouse xenografts, with `seizure` 0 and `neuron` 0 in the body; PMID 27869163 is mouse embryonic fibroblasts and human cancer lines, with `neuron` 0, `seizure` 0, `epilep*` 0 and every occurrence of `brain` meaning "brain cancer"; **(v) designed-conservative vs disease-derived** — Y293F is a designed, conservative, catalysis-abolishing substitution chosen to leave the fold intact, and the paper that uses it measures **no** protein level, stability or localisation for any mutant, so it cannot distinguish *"SDR catalysis is dispensable"* from *"this SDR protein is present and folded"*; **(vi) a human datum runs against easy transfer** — *"the cancer patient harboring germline homozygousP252A and P282A variants did not suffer from WWOX‐related nervous system disease"*, at 35, although both mutants were indistinguishable from empty vector in every cancer assay. **Cancer-assay-dead is not neurologically null.** Set against that, the structural argument in `DL-BIO-001` and the in-silico result folded into `HYP-20260709-08` place Q230 *"completamente sepolto (relSASA 0.000), su α-elica"* — a different structural class from a surface substitution, which is why a folding-and-turnover lesion is the plausible class for it, not a proven one. | Any measurement whatsoever on a Q230P protein beyond the single human endpoint (`DL-MECH-029`: normal transcript, protein not detected in fibroblasts) — no half-life, no route, no solubility, no localisation, no binding, no synthesis rate. And no measurement of either P252A or Q230P in a neuronal or developmental context. `HYP-20260709-08` states the residual uncertainty precisely: *"che la proteina Q230P, una volta ristabilizzata, sia **cataliticamente e funzionalmente attiva**"* is untested; a buried proline imposes a backbone constraint a chaperone cannot remove. | **Add a lysosomal-inhibitor arm and a pulse-chase to the western/qRT-PCR already specified for donor-derived cells** — i.e. extend the `HYP-20260709-08` minimal experiment rather than rewrite it. Concretely: WWOX western ± CQ 40 µM/24 h and ± NH₄Cl 250 µM/24 h, with MG‑132 as the **expected negative control** and 3‑MA as a second negative, on donor-derived fibroblasts. If the mutant protein re-emerges under lysosomal block, the bottleneck is turnover and the P252A mechanism class transfers to the allele; if it does not, the bottleneck is synthesis or insolubility and the class does not. Note the trap this arm removes: with MG‑132 alone, a negative result would have been read as *"degradation is not the bottleneck"* and would have been wrong. |

## wwox_functional_readout_tractability_20260922.md lines 35-60 (verdict and four-way split (A1, GSK3-beta/Tau kinase inhibition))

## §1 · Q1 — THE VERDICT

> ## 🔴 **B's absolute is WRONG AS STATED. The census's conditional is RIGHT ABOUT EXISTENCE and INCOMPLETE ABOUT PRICE. And neither is right, because condition (d) was scored as a single binary when it is four separate conditions with four different statuses.**

**The paragraph, with the criteria named.** Scientist B scores **(d) a functional readout exists** as
*"NOT SATISFIED — TODAY, FOR ANY WWOX ALLELE, AT ANY PRICE"*
(`q230p_minimum_discriminator_20260922.md:667`). Held against the four criteria I was given —
**(1) a function, not a binding proxy; (2) a published protocol with defined protein amounts;
(3) discriminates alleles; (4) output normalisable to the amount of protein present** — that absolute
fails on three of the four. Wang 2012's *in vitro* kinase assay measures **phosphate transfer to a
substrate** and how WWOX suppresses it: the output is catalysis, not co-precipitation, so **criterion 1 is
met** — and met in a form binding can never reach, since `L404A` binds nothing *and* the same molecules
are shown to fail four downstream functional outputs. **Criterion 2 is met for one panel and not another**
(§5): the paper states *"GST-tagged WWOX protein (0.3 [µ]g) and His-GSK3[β] protein (30 ng) … before adding
0.5 [µ]g His-Tau protein"*, which is a defined-amount protocol; the *dose-response* panel — the one the
per-molecule question actually needs — states no masses at all. **Criterion 3 is met and is the strongest
row in the whole census**: `WT` versus `L404A` versus `L311A` versus `GST`, across five orthogonal readouts,
is the only demonstrated allele discrimination any WWOX readout has ever achieved. **Criterion 4 is the only
one B is right about — and B is right about the wrong half of it.** Normalisation to *folded monomer* is
unreachable **in a cell**; on a **recombinant preparation it is a day of analytical SEC and nanoDSF on
standard instruments**, which is the opposite of *"at any price"*. What is true, and what the census says
better, is that **nobody has run it** — the readout has never been pointed at a disease allele and has never
been divided by anything. `PREMISE: DATO` for criteria 1–3 (I read the body this session);
`PREMISE: INFERENZA` for the criterion-4 cost estimate, which rests on general protein-biochemistry practice
and not on any WWOX precedent.


## wwox_functional_readout_tractability_20260922.md lines 95-108 (scored inventory A1-A5)

### 2.1 · Candidates that measure a catalytic or biophysical OUTPUT

| # | Candidate | 1 function? | 2 defined amounts? | 3 alleles? | 4 normalisable? | Verdict |
|---|---|:--:|:--:|:--:|:--:|---|
| **A1** | **GSK3β/Tau kinase-inhibition assay, radiometric** — WWOX suppresses ³²P transfer to His-Tau S396/S404 (`PMID 22193544`, `CLAIM 035`) | ✅ **yes.** The measured event is phosphate transfer. WWOX's own act is docking-mediated occlusion, so this is WWOX's **inhibitory function** read through another enzyme's catalysis — a function, not a co-precipitation | 🟡 **split.** Single-point panel: *"GST-tagged WWOX protein (0.3 [µ]g) and His-GSK3[β] protein (30 ng) … 0.5 [µ]g His-Tau"* ✅. **Dose-response panel: no masses stated anywhere** 🔴 — and that is the panel the per-molecule question needs | ✅ **yes, uniquely.** `WT` 1.00→0.07 vs `L404A` 0.96 vs `L311A` vs `GST` (repo-held ratios; the qualitative statement *"completely abolished … but not GST or WWOX L404A"* I read myself) | 🟡 **to total/clarified-soluble protein: yes, today. To folded monomer: only on a recombinant prep (§4)** | 🥇 **PASSES 1–3; conditional on 4 — and the condition is now priced, not infinite** |
| **A2** | **GS-1 peptide-substrate variant of A1** — *"WT but not mutant WWOX inhibits GSK3[β] phosphorylation of GS-1"* (repo: Suppl. Fig C, ≈82 % inhibition) | ✅ yes | 🟡 **no WWOX amounts in this arm at all** — but the GSK3/GS-1 chemistry has a large independent protocol literature (peptide substrate, ADP- or luminescence-detected). 🔴 **The protocol would be imported, NOT inherited from the WWOX paper** — say so | ✅ WT vs mutant shown | ✅ **BEST of any row.** A short synthetic peptide gives a **continuous rate**, not an autoradiogram band; rate per µg is the native output format | 🥈 **PASSES 1–3 with an imported protocol; strongest on 4.** ⚠️ Removes Tau, the one disease-relevant substrate, and `DIS-009` already used GS-1 to kill the WWOXtide *selectivity/safety* argument — irrelevant to using it as a **ruler**, and that distinction must travel with it |
| **A3** | **Tau-dependent microtubule-assembly turbidimetry**, 350 nm light scattering; WWOX restores assembly, `L404A` does not (`PMID 22193544`, read this session) | ✅ yes — a physical polymerisation output | 🟡 tubulin stated (*"0.2 mg/[m]l"*, `SURFACE-BOUNDED`); **WWOX and GSK3β amounts not stated for this assay** | ✅ `L404A` nil | 🔴 **FATAL FOR ALLELE WORK, and the reason is specific to this readout.** The signal *is* light scattering. **A misfolded or aggregated GST-WWOX preparation scatters at 350 nm by itself and would read as rescue.** An allele suspected of misfolding is the one condition this assay cannot be pointed at | 🔴 **REJECT for missense work.** Excellent for mechanism, disqualified for the question asked. **Not previously recorded as disqualified** |
| **A4** | **WWOXtide³⁸⁸⁻⁴⁰⁷ competitive peptide** in the same kinase assay (active at **1 mM** → 0.07) | ✅ yes | ✅ **molar concentration stated** | ⚪ n/a — a peptide, not an allele | ✅ **trivially, and uniquely: a synthetic 20-mer has NO folding question.** Its molar amount is exact by construction | ⭐ **NOT an allele assay — the CALIBRATOR.** The one reagent that can put separate plates on one absolute scale and that carries no denominator ambiguity at all. ⚠️ Millimolar potency = very weak; `DIS-009` stands |
| **A5** | **Steroid-dehydrogenase assay** — the only assay of WWOX's *own* catalysis (`PMID 21476439`) | ✅ **yes — the only true WWOX catalysis in the literature** | 🔴 **no.** *"oxidoreductase activity in a **crude extract**"*; body unread by anyone here; no purified amounts; no dead-triad control; no negative-lysate control named | 🔴 **no allele has ever been tested** | 🔴 **no denominator exists, and that is structural, not a detail** | 🔴 **FAILS 2, 3, 4.** `PREMISE: UNREAD_PRIMARY`. Remains the highest-value acquisition in the node — as a **substrate question**, not as a discriminator |
| **A6** | **"Retinal oxidoreductase" proposal** (`PMID 25662954`, review, abstract-only) | ⚪ — | 🔴 **no measurement exists anywhere** | 🔴 | 🔴 | 🔴 **NOT AN ASSAY.** A twice-hedged subjunctive in an unreachable review, in open conflict with A5's oxidation-only result. Scored zero, carried only as an extra well in a substrate panel |
| **A7** | **Catalytic-triad mutants `S281A`/`Y293F`/`K297A`** | ⚪ | 🔴 *"unpublished observations"*, **no data shown**, readout was **localisation** | ⚪ | 🔴 | 🔴 **Not a readout.** ⭐ But as the **specificity control** for A5 they are indispensable — that use stands |
| **A8** | **Wnt/β-catenin TCF luciferase reporter** (`PMID 19465938`) — bidirectionally WWOX-validated | ✅ yes — a transcriptional output, and the best-validated WWOX-dependence in the census | 🔴 no protein amounts; cell lysate | 🔴 **never run on any allele** | 🔴 destroys the cell; domain attribution unknown, so an SDR lesion may not register | 🔴 **FAILS 2, 3, 4** |
| **A9** | **Surface lectin (HPA/GNL) binding after WWOX knockdown** (`PMID 42523332`, preprint, n=30, microscopy) | 🟡 a glycosylation output, several nodes downstream | 🔴 | 🔴 knockdown, never an allele | 🔴 | 🔴 **FAILS 2, 3, 4.** Live-cell and sortable, which is its only distinction |
| **A10** | **RedoxSensor Red CC-1 "oxidoreductase activity"** (`PMID 34140629`) | 🔴 a cellular-redox dye, not WWOX catalysis | 🔴 | 🔴 | 🔴 | 🔴 **FAILS ALL FOUR.** Unchanged |

## wwox_sdr_function_per_molecule_census_20260921.md lines 43-66 (direct answer of the field census)

## 2 · The direct answer

**Partly yes, and the part that is "yes" is not the part the therapeutic strategy needs.**
One laboratory — **Bednarek's group at the Medical University of Łódź, 2011** — did publish an assay of WWOX SDR
*catalysis itself*: bacterially expressed WWOX fusion proteins, a panel of steroid substrates, NAD⁺/NADP⁺ cofactor
dependence, and **Km values**. That is a genuine catalytic measurement and it is the only one in the literature;
**"WWOX enzymatic activity" returns exactly one record in all of PubMed, and this is it.** Two standing statements
in this repository — the 2026-09-20 verdict that no SDR *catalysis* assay exists anywhere, and the 2023 Battaglia
sentence LEGEND holds as a statement of absence — are therefore **too strong as stated and must be narrowed**.
But the paper does not answer the node's question: by its own abstract the activity was measured **"in a crude
extract"**, on **wild-type** protein, with **no disease allele**, and — on the abstract, which is all this
environment can reach — **no purified enzyme, no catalytically-dead triad control, and no per-molecule
normalisation**. Consequently: **no measurement anywhere, for any WWOX allele, normalises a functional output to
the amount of folded WWOX present**; no WWOX assay of any kind can tell "present but inert" from "absent"; and
there is **no deep-mutational-scanning, no VAMP-seq-class abundance map, no targeted mass-spectrometric absolute
quantification and no thermal-stability measurement on full-length WWOX** in the literature (query censuses, §3.4).
A transferable route does exist and it is well specified: the **Oxford Structural Genomics Consortium orphan-SDR
deorphanisation protocol** (purify → substrate screen → kinetics → structure), run by Oppermann — who is the last
author of a 2003 WWOX paper and therefore already sits one step from the target — combined, for the abundance half,
with the **VAMP-seq / Parkin-atlas** design. Both halves are cheap by the standards of this field. Neither has been
pointed at WWOX.

---


## wwox_engagement_partner_adjudication_20260922.md lines 14-60 (partner adjudication verdict)


---

## VERDICT UP FRONT

> ## 🎯 **The label is `P282A`. It is not a reconstruction any more — the panel legend itself was recovered.**
>
> Figure 5F's own legend, verbatim from a rendering that preserves superscript markup:
> *"F) Co‐IP analysis shows the interaction of WWOX and POLE4. HEK293T cells were co‐transfected with
> Flag‐tagged wild‐type (**WWOX^WT^**) or mutant (**WWOX^P282A^**) vector and HA‐tagged POLE4 vector."*
>
> And the Results sentence whose superscript the PMC extractor deleted, restored:
> *"However, the **WWOX^P282A^** mutant appeared to lose its interaction with POLE4 (Figure 5F). The
> interaction between POLE4 and the **WWOX^P252A^** mutant was also markedly reduced, likely due to
> the low abundance of the unstable **WWOX^P252A^** mutant (Figure S9, Supporting Information)."*
>
> 🟢 **Scientist D's reconstruction was correct. Falsifier #1 does NOT fire.** The primary numerator
> keeps its abundance-independent credential and **does not have to switch on label grounds.**
> `PREMISE: UNVERIFIED` → **`VERIFIED`** at the label level, on the panel label, the Results prose,
> the Discussion, the abstract and the docking summary — five places, two independent surfaces.
>
> 🔵 **A second load-bearing premise was carrying the same risk silently, and I resolved it too.**
> *"`P282A` is stable"* rested on the same superscript-deleted sentences. Restored:
> *"the protein expression of **WWOX^P252A^** mutant was much lower than the expression of wild-type
> WWOX and **WWOX^P282A^** mutant proteins"* and *"the **WWOX^P252A^** mutant exhibited significantly
> enhanced protein degradation, compared to its wild-type counterpart and the **WWOX^P282A^**
> mutant."* **Both poles of the `P252A`/`P282A` dissociation are now label-verified.**
>
> 🟠 **But the merits verdict is NOT "keep POLE4 and stop".** On criterion (a) — SDR-dependence —
> `POLE4` is the **weakest** mapped partner in the inventory, not the strongest: **the paper never
> names the domain** (`SDR`, `short-chain`, `dehydrogenase` = **zero occurrences**, verified
> case-sensitively), no fragment or deletion mapping exists, and no WW-domain control was run.
> `POLE4`'s binding site on WWOX is **unmapped**. `PREMISE: NOBODY_LOOKED`.
>
> ## 🟢 **RECOMMENDED: `POLE4` and `GSK3β` as CO-PRIMARY numerators on one plate — not primary-and-fallback. `BRCA1` (WW1) as the negative control. `HSC70` added as a third, inverse-sign channel. `tau` REMOVED from the design.**
>
> They are complements, not alternatives, and the reason is exact: **`POLE4` supplies the one
> credential `GSK3β` lacks (a demonstrated loss of engagement in a missense protein with no measured
> stability defect — criterion C6), and `GSK3β` supplies the one credential `POLE4` lacks
> (residue-level SDR-span mapping, five orthogonal assays, a ready-made loss-of-binding control, and
> the only non-oncological material of origin in the entire inventory).** Either alone leaves a
> criterion unmet. Scientist D's file already holds a slot for both — §3.3's *"secondary/confirmatory
> SDR numerator"* — and **my adjudication is that the slot should be promoted to co-primary, and that
> `tau` should be struck from it.**
>
> 🔴 **Three new blocking constraints the design did not carry, all found in the body:**
> **(1)** every WWOX–`POLE4` measurement in existence was made **after UV irradiation** — a ±UV arm
