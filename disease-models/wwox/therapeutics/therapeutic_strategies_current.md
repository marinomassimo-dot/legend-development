# THERAPEUTIC STRATEGIES

> **Operational tracker of candidate therapeutic strategies** for "buying time" until gene therapy.
> Enacts the mission defined in [[mission]] (§2 levers, §3 guardrails).
> Version: v1.4 (disease-level public edition).
>
> **Public edition.** Disease-level portfolio for the WWOX-DEE population. No identified individual is described. Specific variants are used only as decoupled public worked examples — a destabilizing SDR missense on one side, a canonical splice-acceptor variant on the other — each carried independently in the analysis layer, never as one person's genotype.

---

## 0. What it is / is not

- **It is** a structured portfolio of *candidate* interventions (ASO, editing, molecules, repurposing, supplements, window-protection), each scored and with a next action.
- **It is NOT** a list of validated therapies nor a clinical plan. Every entry is material for discussion **with a treating clinical team**. Nothing here is medical advice.
- **READ-ONLY toward the canonical files.** A strategy that matures into promotable evidence goes through the normal pipeline (INGEST → DEEP_DIVE → COMMIT); it does not enter the canonical files from here.
- Every entry is tagged `DATO` / `INFERENZA` / `IPOTESI` / `ESPANSIONE`. **No implicit epistemic upgrade.**
- Every entry declares its beneficiary scope and a falsifiable next action. Severity without a bearing on a lever, safety, monitoring or trial stays background and does not set priority.

---

## 1. Scorecard (0–3 per dimension)

| Dim | Question |
|---|---|
| **MATCH** | how well the mechanism fits the specific biology (alleles/pathway)? |
| **EVID** | strength of evidence (0=speculative EXTENSION · 1=HYPOTHESIS · 2=INFERENCE/convergent preclinical · 3=human DATA) |
| **TIME→patient** | how quickly it could realistically reach the patient (3=already available · 0=years/decades) |
| **SAFETY** | pediatric safety profile (3=very favorable · 0=high/unknown risk) |
| **TIME-BUY** | does it act on a *time-sensitive* (window) variable? (3=yes, strong) |
| **REVERS** | reversibility if it fails/harms (3=stoppable immediately · 0=irreversible) |
| **ACTION** | concrete actionability with the clinical team *now* (3=discussable immediately · 0=theoretical only) |
| **PROTO-FIT** | compatibility with the safety block (one variable at a time; protect concurrent care) |

> Priority = holistic reading (not a simple sum): a strategy with high MATCH + high TIME-BUY + high SAFETY rises even if EVID is low — provided it is honestly labeled.

---

## 2. Active strategies

### TX-001 — Correcting a canonical splice-acceptor allele: RNA assay → ASO/editing choice
- **Scope:** carriers of the same splicing architecture · **Axis:** 🧬 allele-specific correction · **Tag:** HYPOTHESIS conditional on the real transcript
- **Mechanism:** SpliceAI predicts loss of the exon-9 acceptor (DS_AL 0.96), but the biological output is not yet measured. Exon skipping is **EXCLUDED by architecture** — exon 9 is the terminal exon, there is no exon 10 and no intron in the 3'UTR out to `c.*385`, so skipping it is not a splice outcome but the absence of one; what remains open is cryptic acceptors, intron retention, intronic polyadenylation or multiple isoforms. ⚠️ All four published WWOX splice-allele measurements report skipping, so the field's empirical prior is **inapplicable** to this allele rather than merely weak (narrowed 2026-09-27, wave-2 `splice_sdr`, from `CC-20260922-TX001-CEILING-REASSESSMENT-01` §1 — applied outside batch; no score, safety line or gate changed). An ASO does not repair the sequence, but could redirect splicing if a productive outcome exists; editing/prime editing remains the alternative if the sequence must be corrected.
- 🔴 **Ceiling note (2026-09-27, `BATCH_20260927_004`, from `CC-20260922-TX001-CEILING-REASSESSMENT-01` §2–§3; CONDITIONAL — the `c.1063` outcome is PREDICTED, `DS_AG 0.64`, never measured):** the expected value of this strategy is **bimodal**, and the experiment that resolves it is the gating assay this record already requires. IF the cryptic acceptor at `c.1063` is used, the transcript is in-frame, carries no PTC and encodes a **412-aa** protein (`p.Gln353_Gln354del`) — correction then recovers **two residues, not a protein**, and the stated efficacy endpoint (*«the fraction of correctly spliced transcript»*) can move a long way while the protein endpoint barely moves. IF intron-8 retention or intronic polyadenylation dominates, correction recovers **a protein from none**. 🔴 What collapses under the first branch is the **FRAMING** of this strategy as restoring an absent protein, **not** the strategy: two residues carrying a tertiary staple and a helix N-cap are not nothing, and the missense allele in trans is untouched by any of this. ⚠️ The structural argument is available in **neither** direction — pLDDT at 353/354 is 85.81/87.25, not the 60.47/76.38 that belong to 350/351, so the low-confidence reading is withdrawn and no high-confidence reading replaces it. **No re-score:** `FLAG FIRST; SCORE ONLY AFTER MECHANISM + REAGENT + ALLELE VERIFICATION`, and none of the three is satisfied. **Not medical advice.**
- **Real precedent:** *Milasen* (Kim et al. 2019, NEJM) — an n-of-1 ASO designed for a single child with a splice variant (Batten/CLN7), from identification to dosing in ~1 year. An n-of-1 regulatory/ethical model exists (individual FDA IND).
- **Provisional scoring:** MATCH 3 · EVID 1 · TIME→patient 1 · SAFETY 1–2 · TIME-BUY 3 · REVERS 2 for ASO / 0 for editing · ACTION 2 (assay immediately actionable) · PROTO-FIT 2
- **Mandatory gate:** no ASO-vs-editing choice before junction-specific RT-PCR + amplicon sequencing + allele-specific quantification; long-read if multiple isoforms appear. The Milasen precedent is an n-of-1 regulatory precedent, not proof of amenability for WWOX.
- **Next action:** (1) measure the RNA output in variant-carrying cells using a published exon-8→9 assay as a template to redesign; (2) define which transcript/protein is recoverable; (3) only then run an ASO design walk or evaluate editing; (4) map n-of-1 channels with the clinical team.


 - 🔴 **2026-09-21 literature census. The efficacy endpoint has no baseline denominator for any WWOX allele in any tissue.** The search was bounded to the splice-transcript literature (audit [`wwox_splice_transcript_census_20260921.md`](../analysis/wwox_splice_transcript_census_20260921.md), reading `FTR-20260921-39101447-01`). Of 20 relevant records, **three** measured a transcript from a WWOX splice allele and **two** annotated it without measurement, covering six patients across two canonical alleles whose RNA was never examined. One of the three full texts was accessible here.
   - **Measurement in the accessible paper.** `PMID 39101447` tested `c.172+1G>C`, a canonical **donor** distinct from the acceptor class. It used a **minigene in HEK293T** with artificially shortened intron 1. Patient RNA was unavailable. The observed product **skipped exon 2**. All four measurements in the census reported **skipping**. No intron retention or cryptic splice site was reported.
   - 🔴 **The census found no WWOX splice allele tested with an NMD inhibitor.** Searches for `cycloheximide`, `emetine`, `actinomycin` and `nonsense-mediated` returned **zero** informative results in full text. The proportions of degraded and stable transcript remain unknown for each allele. The strategy needs that measurement to define what it could correct.
   - 🔴 **An aberrant-to-normal transcript ratio is unavailable.** No quantification or densitometry was reported. The accessible result states, *"The gel-electrophoresis of RT-PCR revealed a band for wild-type and another for mutant-type."* **TX-001's endpoint, the fraction of correctly spliced transcript, lacks a measured baseline for comparison.**
   - 🔴 **The WWOX literature has no ASO or splice-correction arm in this census.** Searches for `antisense` and `oligonucleotide` returned **zero**. TX-001 lacks a within-gene precedent. *Milasen* supplies a regulatory and procedural precedent in another gene.
   - **Protein from a WWOX splice allele has not been measured.** The accessible paper **translated the predicted protein in software** (*"Snapgene software was used to translate nucleotide sequences into protein sequences"*). Its conclusion states *"A minigene assay … revealed that the variation resulted in protein truncation"*. **The minigene assay cannot show protein truncation.** This is the third instance recorded that day of a hypothesis presented as an observation.
   - ✅ **Traceable lead.** The Genoa group (`PMID 35573960`) has WOREE fibroblasts and performs RT-PCR on WWOX transcripts. RNA had never been examined for **ten patients across two canonical alleles**, the Argentine founder cohort with `c.107+1G>A` (`PMID 42721537`, five patients, `FT-110`) and the cohort with `c.606-1G>A` (`PMID 26345274`, five patients, package `A8`). Junction-spanning fibroblast RT-PCR, with and without cycloheximide, and band quantification could supply the missing denominator and turn the hypothesis in [[discovery_ledger_current#DL-BIO-002 — Trascritto/proteina dell'allele di sito accettore, nominati dalla predizione di skipping esone 9 (SpliceAI/Pangolin)|DL-BIO-002]] into a measured result.
   - **The evidence strengthens the need for the existing gate.** Junction-specific RT-PCR precedes any ASO-versus-editing decision. The census shows that the required measurement is missing for every WWOX allele examined.


### TX-002 — CRISPRa / endogenous WWOX transcriptional boost — PARKED, not refuted
- **Scope:** subgroups with dose-limited functional protein output · **Axis:** 🔼 endogenous boost · **Tag:** HYPOTHESIS `stress-tested`
- **Mechanism:** for Q230P, published data show normal transcript but protein not detected, leaving open impaired translation or premature degradation. mRNA normality does not prove the boost is useful, but does not falsify the translational branch.
- **Scoring:** MATCH 1 · EVID 1 · TIME→patient 0 · SAFETY 1 · TIME-BUY 1 · REVERS 1 · ACTION 1 · PROTO-FIT 1
- **Status/next action:** `parked`; reopen only after metabolic labeling/fractionation/turnover and a boost-vs-rescue-vs-combination comparison with function.

### TX-003 — Pharmacological chaperone / proteostasis modulators (Q230P example)
- **Scope:** the missense-example class; extendable only to variants with demonstrated amenability · **Axis:** 🧪 proteostatic rescue · **Tag:** HYPOTHESIS `stress-tested`
- **Mechanism:** Q230P has normal transcript and protein not detected in fibroblasts, but synthesis, insolubility and degradation are not discriminated. AlphaFold makes a core perturbation plausible; it does not demonstrate degradation or a recoverable state. Any rescue must produce **soluble, correctly localized, functional WWOX**.
- **Correction (epistemic-discipline example):** a prior ΔΔG heuristic, a "misfolding-dominant" tally, and a P47T↔Q230P equivalence were retracted. P47T has protein **present, of similar abundance to controls on visual inspection, not quantified**, and a **PPPY-binding defect measured in vitro against one peptide**; [corretto 2026-09-28 da «P47T has normal protein and a WW1/PPxY defect;» in `BATCH_20260928_007`, census decision-A1 `L2` sito 4 (`CC-20260928-A1-RESIDUE-01` §4)] G372R is a natural variant comparator, **not** a validated negative control.
- **Three families (in order of applicability here):** (1) site-specific chaperone (e.g. **migalastat**/Fabry — closest analogy, but requires an active-site ligand); (2) kinetic/allosteric stabilizer (e.g. **tafamidis**/TTR); (3) indirect proteostasis regulator (HSP70/HSP90, heat-shock response; e.g. **4-PBA, TUDCA**, already in pediatric use). Other paradigm precedents: **Trikafta** (CFTR-F508del), **sapropterin** (PKU), **ambroxol** (Gaucher, repurposing).
- **Scoring:** MATCH 3 · EVID 1 · TIME→patient 1 · SAFETY 1–2 · TIME-BUY 3 · REVERS 3 · ACTION 2 · PROTO-FIT 2
- **Openings/obstacles:** WWOX is an oxidoreductase with undefined physiological substrate/activity; migalastat is a variant-specific assay precedent, not a direct mechanistic analog. CMA, degron and helical trigger are not assigned to Q230P. A stabilizer targeting the SDR domain remains `conditional / not design-ready` and must avoid both the functional region (388–407/L404) and perturbations of the putative catalytic triad.
- **Next action:** (1) variant-carrying cells + WT/null and, as soon as possible, an isogenic corrected/knock-in Q230P; (2) distinguish synthesis, degradation and insolubility (qRT-PCR/RT-PCR, metabolic labeling, CHX chase, soluble/insoluble fractions, brief proteasome/lysosome perturbations with viability); (3) a mini-screen with pre-specified endpoints; (4) promote only hits recovering at least two orthogonal readouts beyond abundance; (5) confirm in iPSC neurons. G372R/P47T remain comparators, not read-across proof.

### TX-004 — Wnt / MYC modulation (downstream)
- **Scope:** potentially all WWOX-LoF, pending context validation · **Axis:** 🔻 Wnt/MYC · **Tag:** INFERENCE (preclinical)
- **Mechanism:** Steinberg 2024 identifies **MYC overexpression** as a key node of hyperexcitability in WWOX organoids, corrected by rescue. Wnt-adjacent. Wnt/tankyrase inhibitors would act *downstream*, without repairing WWOX → potentially genotype-agnostic.
- **Scoring:** MATCH 2 · EVID 2 · TIME→patient 1 · SAFETY 1 (Wnt inhibitors: intestinal/bone toxicity, high pediatric caution) · TIME-BUY 2 · REVERS 2 · ACTION 1 · PROTO-FIT 1
- **Caution:** "lower MYC/Wnt = better" is NOT a safe default (context-dependent WWOX output). A narrow therapeutic window is required.
- **Next action:** map Wnt/tankyrase inhibitors with a pediatric profile (Open Targets/DRKG); look for MYC/Wnt data as state biomarkers.

### TX-005 — Repurposing: lithium / GSK3β (and other nodes)
- **Scope:** potentially all WWOX-LoF with a compatible network endpoint · **Axis:** 💊 Repurposing · **Tag:** INFERENCE (preclinical) → to evaluate
- **Mechanism:** lithium abolishes PTZ-induced seizures in Wwox-/- (see prenatal-structure meta); GSK3β is an emerging node. A known, pediatrically used drug, narrow but manageable therapeutic window. 🔴 **Boundary (propagated `BATCH_20260927_001`, `CC-20260826-LITHIUM-BOUNDARY-01`, from `CLAIM 016`):** the effect is a **general anticonvulsant effect, not a WWOX-specific rescue**, and it is a **negative result in an assay of demonstrated sensitivity** — lithium suppressed PTZ seizures in all three genotypes including wild type (Fig. 7d), while ethosuximide in the same figure and cohort is `n.s.` in `+/+` and `+/−` and significant in `−/−`. The assay could detect genotype specificity; for lithium it did not. **`EVID` is therefore carried on the failed specificity test, not on the mechanistic rationale.** ⚠️ Caveat (Mirror F4, from the candidate's own § DIRECT_EVIDENCE): per-genotype significance is not an interaction test — the paper reports none, and the wild-type suppression is significant against a near-floor baseline (the per-panel brackets are manifest entry 22 of `PMID32000863.json`; the floor and the absent interaction term are the candidate's reading of the Fig. 7 image, not a manifest locator).
- **Scoring:** MATCH 2 · EVID 2 · TIME→patient 3 (existing drug) · SAFETY 1 (pediatric lithium: tight monitoring, low therapeutic index) · TIME-BUY 2 · REVERS 3 · ACTION 2 · PROTO-FIT 1 (would interfere with concurrent-care readability → critical timing)
- **`EVID` re-examined (2026-09-27, Mirror F3 on `BATCH_20260927_001`; the re-score `CC-20260826-LITHIUM-BOUNDARY-01` owed):** `EVID 2` survives, at the lower edge of its band. It now scores only the one direct preclinical measurement in the null genotype — PTZ suppression under acute LiCl pretreatment in `Wwox−/−` (Fig. 7d, N = 6 vs 7, one study) — read as a **general** anticonvulsant effect; the failed specificity test bounds that datum but does not remove it, and the strategy no longer claims specificity. Scored as a WWOX-specific rescue or a disease modifier it would be `EVID 1` (mechanistic rationale only, specificity tested and not found) — which is why the boundary above, not the number, carries the change. `SAFETY` not re-examined here and unchanged.
- **Caution:** high potential but requires safety caution and NOT during titration phases. To be discussed with the team as a hypothesis, not an immediate move.
- **Next action:** targeted review of lithium/GSK3β in WWOX/DEE; map other repurposing candidates on model nodes (Ca²⁺, myelin, metabolic).

### TX-006 — Window protection (time-sensitive variables already active)
- **Scope:** all WWOX-LoF, individualized to the clinical profile · **Axis:** ⏳ Window protection · **Tag:** DATA/INFERENCE
- **Mechanism:** optimize network stabilization, quality of life, status-epilepticus/SUDEP prevention and respiratory/ophthalmologic surveillance while causal levers mature. WWOX is a DEE: seizure control **must not be automatically counted as recovery of development or myelination**. It remains essential for symptomatic benefit, safety and preserving the conditions needed to access therapies.
- **Scoring:** MATCH 3 · EVID 3 · TIME→patient 3 · SAFETY 3 · TIME-BUY 2 (benefit/safety, not demonstrated developmental recovery) · REVERS 3 · ACTION 3 · PROTO-FIT 3
- **Note:** this is the care floor, not a substitute for causal levers. Endpoints and interventions must declare which concrete benefit they measure without turning symptomatic improvement into disease modification.
- **Next action:** define the time-sensitive N-of-1 endpoints and their priority (link to [[clinical_monitoring_endpoints_current]]).

### TX-007 — AAV9-WWOX gene therapy (gene addition) — the north-star, now FIRST-IN-HUMAN ⭐
- **Scope:** all WWOX-LoF · **Axis** (mission §2): 🧬 gene therapy / gene addition · **Tag:** preclinical DATA (mouse) + **news-level n=1** (human compassionate use) — ⚠️ human efficacy NOT demonstrated
- **Mechanism:** AAV9 delivers a healthy copy of WWOX to neurons → restores the protein **bypassing any mutation** (gene addition) → **genotype-agnostic**, covering both allele classes. Preclinical base = Repudi/Aqeilan 2021 (AAV9-hSynI-WWOX, neonatal ICV → rescue of **survival** and of **spike-wave discharges**, with **myelination partially restored and unresolved in the dose study**, in the Wwox-null mouse — narrowed 2026-09-27, `BATCH_20260927_004`, from `CC-20260826-AAV9-ENDPOINT-SPLIT-01` Part 2: no endpoint of this preclinical base supports a statement of the form *«the phenotype is rescued»*, and motor/locomotor behaviour is **neither impaired nor normalised** while cognition and developmental trajectory are **not measured**).
- **Clinical event (2026):** first-in-human WWOX gene therapy reported at news level — a compassionate-use n-of-1 in an infant with WOREE, by the Aqeilan group with an industrial partner (Mahzi Therapeutics). One-month outcome reported as stable, with no recurrence of severe seizures. An FDA filing was reported as pending. *(Details are news-level, not peer-reviewed; individual case specifics are not reproduced here.)*
- **Scoring:** MATCH 3 · EVID 2 (strong preclinical + n=1 news; *not* 3 = no proven human efficacy) · TIME→patient 1–2 (company + FDA route exist; trial not yet open; n-of-1 compassionate route possible) · SAFETY 1 (AAV9 CNS: n=1, immunogenicity/dose/long-term unknown, **and no measured upper bound on expression** — see the ceiling note below; moved from `SAFETY 1–2` on 2026-09-27, `BATCH_20260927_004`, MAJOR, under the operator's standing authorisation of 2026-09-27: *«procedi tu, ti autorizzo su tutto»*) · TIME-BUY 3 (causal lever) · **REVERS 0** (⚠️ irreversible — AAV persists) · ACTION 2 · PROTO-FIT 2
- 🔴 **Ceiling note (2026-09-27, `BATCH_20260927_004`, from `CC-20260921-TX007-CEILING-AND-DOSE-CONTROL-01` §3(a)) — why `SAFETY` moved to 1.** The strategy has a measured efficacy **floor** and **no measured ceiling**. The target is a **tumour suppressor whose induction is pro-apoptotic**, delivered for life by a vector with `REVERS 0`. The dose-ranging study's own text reports a **dose-dependent regional increase** in WWOX protein and states the price of the safety change — *«Although no overt toxicity was observed in prior studies, we removed WPRE as a proactive risk-mitigation step…»* and *«However, this reduction in expression necessitates the use of higher vector doses to achieve comparable therapeutic outcomes.»* — while performing **no tumour surveillance of any kind** (measured on the **main-text JATS surface** `files/fulltext/PMID42422765_Obeid2026_PMC_2026-09-27.xml`, sha256 `7bea83346b708e541d2c432e5da4029f69673e1abc3c6fe70926ad0e3ec2eef2`: `neoplas` 0, `carcinog` 0, `histopatholog` 0, `necropsy` 0 — ⚠️ **and that surface carries no caption of any supplementary panel S1–S8** — it carries exactly **two** `<supplementary-material>` container captions (*«Document S1. Figures S1–S8»*, *«Document S2. Article plus supplemental information»*) and the token `supplementary` **40** times — so the absence is asserted **of the article’s running text and of its own captions**, which is what this argument needs. *(✎ Corrected 2026-09-28, Mirror ex-post review of `BATCH_20260928_001` FINDING 9: the earlier wording «carries no supplementary captions at all» was a **universal negative that this same artefact disproves**, and it originated in Mirror's own `N3` phrasing; counts re-measured first-hand on the fingerprinted artefact here. this strategy's safety score does **not** move — it rests on the absence of a surveillance endpoint, which is what the four zero counts above measure.)* The artefact names its own missing surface: it declares `mmc1.pdf`, captioned *«Document S1. Figures S1–S8»*, and that file is **absent from this checkout** and on this batch’s deferral list, so a supplementary surveillance panel is **not excluded** by this census. Scope named 2026-09-28, Mirror `N3`; the score does not move). **No published experiment asks whether excess WWOX harms a neuron.** With `REVERS 0`, an unmeasured ceiling is not a gap in knowledge — it is an unbounded, irreversible exposure. ⚠️ **The specific multiples are declared supplementary attestations, not verified quotations:** the blind audit returned them `UNVERIFIABLE_SURFACE` because no supplementary artefact of that PMID exists in any checkout reachable here (`research/locator_audits/2026-09-27_wave2_audit_B.md`). The score move does **not** rest on them; it rests on the absence of a surveillance endpoint, which is measurable on the text. **Not medical advice.**
- ⚠️ **Biodistribution — a SEPARATE finding from the dose finding, and kept on its own line for that reason.** The organ carrying the ataxic phenotype is the one the vector reaches **least**: the source's own words are *«most prominently in the cortex and to a lesser extent in the hippocampus, midbrain, and cerebellum»*, and **no efficacy endpoint was measured in cerebellum**, so whether the level reached there suffices is unknown. 🔴 **Raising the dose is not the remedy** — bringing cerebellum up would push forebrain further into a range with no measured ceiling (see above). The lever is **route and capsid, not titre**, and `WPRE` — removed for safety — was the element whose absence *«failed to recapitulate the expression levels achieved with lower dose (LD) containing WPRE»*. ⚠️ **The authors' own framing sits here beside LEGEND's reading, because the candidate had dropped it:** they write that *«widespread, stable expression was maintained at P240 and P300 throughout the cortex, hippocampus, midbrain, cerebellum, and spinal cord»*. **«Least-reached region» is text-supported and relative; «never reaches wild type at any dose» is a reading of absent supplementary panels and is not asserted here.**
- ⚠️ **Window/age caveat (from the group's own preclinical work):** neuronal GT rescues excitability/function but does **NOT** repair the progenitor defect (radial glia/neurogenesis), largely prenatal/early-postnatal. 🔴 **The age SLOPE is retired as unsourced (2026-09-28, `CC-20260921-TX007-CEILING-AND-DOSE-CONTROL-01` §3(b); verified first-hand against the primary).** What the only dose-and-age source reports is a **tested interval and an untested exterior**, not a decline: *«we performed ICV injection of AAV9-hSynI-hWWOX in Wwox-null mice at daily intervals from P0 to P5»*, and then *«Therapeutic rescue beyond this early postnatal window was not explored, as Wwox-null mice rapidly deteriorate with progressive neurological dysfunction and early lethality, precluding effective intervention at later stages»* — an **absence of experiment**, in an animal that dies at three weeks. The authors decline the biological reading explicitly: *«the inability to assess later intervention likely reflects a combination of model-specific biological constraints and technical limitations, rather than a definitive boundary for therapeutic responsiveness»*, and *«human patients with WWOX-related encephalopathies may exhibit different developmental trajectories, disease kinetics, and therapeutic responsiveness, potentially allowing for later intervention»*. ⚠️ **`NOT_MEASURED ≠ SMALLER`.** No experiment in any WWOX model varies age at treatment beyond mouse P5; no human age-at-treatment datum of any kind exists. `PREMISE: NOBODY_LOOKED` on the shape of the age–response. **The clinical posture below is unchanged and does not depend on the slope:** it rests on the progenitor/radial-glia defect being unrepaired by neuronal restoration, which is measured, and on irreversibility (`REVERS 0`). `REVIVAL_TRIGGER`: any intervention arm at an age beyond P5 in any WWOX animal model, or any human age-stratified outcome. For a patient older than the neonatal window: reasonable to aim at **functional protection/recovery**, not reversal of developmental damage. Consistent with "reduce damage / buy time", not a reset.
- **Why it is central:** it is the mission **destination** becoming real, with a class genotype-match.
- **Next action:** (1) structured monitoring (📡 block below); (2) evaluate **with the clinical team** contacting the program for expanded-access/trial eligibility and the **window question** (how much a given patient benefits, given age); (3) on publication of the case report → INGEST → DEEP_DIVE (real route/dose/promoter/mutation/follow-up).

#### 📡 MONITOR (watchlist — review every LEGEND session)
| # | What to monitor | Where | Action trigger |
|---|---|---|---|
| M1 | Peer-reviewed case report | PubMed ("WWOX gene therapy", Aqeilan), Brain/NEJM/Nat Med | → INGEST + DEEP_DIVE on the real data |
| M2 | Mahzi / WWOX trial registration | ClinicalTrials.gov ("WWOX", "Mahzi Therapeutics") | → evaluate patient eligibility |
| M3 | FDA filing/decision (IND, orphan, RMAT) | FDA / Mahzi releases | → regulatory pathway opening |
| M4 | ≥3/6/12-month follow-up (durability, safety, development) | news / publications | → update TX-007 EVID/SAFETY |
| M5 | Expanded-access / compassionate program open | Mahzi / Aqeilan group | → concrete channel for a patient |
- **Cadence:** fast-moving event → **~monthly** check. Hook: `wwox-scout` includes "WWOX gene therapy / Mahzi / Aqeilan clinical" in scans; every update refreshes the corresponding M row.

---

## 3. Summary view (current priority)

| ID | Strategy | Axis | Tag | Priority | Critical next step |
|---|---|---|---|---|---|
| TX-007 | GT AAV9-WWOX (north-star) | 🧬 | preclin. DATA + news n=1 | **active watch** | 📡 monitor M1–M5 + evaluate contact with the team |
| TX-003 | Functional Q230P rescue | 🧪 | HYPOTHESIS | **high experimental** | define synthesis/degradation → screen → function |
| TX-001 | Splice-allele correction | 🧬 | conditional HYPOTHESIS | **high experimental** | allele-specific RNA → decide ASO vs editing |
| TX-006 | Protection/safety | ⏳ | DATA/INF | **ongoing** | real benefit endpoints; do not confuse with disease modification |
| TX-005 | Lithium/GSK3β repurposing | 💊 | INFERENCE | med-high | targeted review + safety/timing |
| TX-004 | Wnt/MYC downstream | 🔻 | INFERENCE | medium | inhibitors with a pediatric profile |
| TX-002 | WWOX CRISPRa | 🔼 | stress-tested HYPOTHESIS | **parked** | discriminate synthesis/turnover; then boost-vs-rescue test |

---

## 4. Layer rules

- New strategy → new ID `TX-NNN`, with a mandatory epistemic tag and scoring.
- Status/next-action updates: free (this is an operational tracker, not canonical).
- Promotion of a strategy to canonical evidence (claim/paper) → **only via the pipeline** INGEST → DEEP_DIVE → BATCH_COMMIT.
- Every entry keeps the disclaimer: discussion with the clinical team, not medical advice.
- Minimum fields: `beneficiary_scope`, lever, next decisive experiment/decision and `what changes if true`; `none_background` does not enter the priority view.

---

**End of `therapeutic_strategies_current.md`.**

> The portfolio exists for one reason: **to have the right lever ready when it is needed, not to be looking for it when it is too late.**
