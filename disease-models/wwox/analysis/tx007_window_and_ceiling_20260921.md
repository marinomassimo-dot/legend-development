> **Landed on `main` 2026-09-28 from `origin/claude/legend-autonomous-woree-tv6gz8` (ACTOR_ID `scientist`, task `vps-residue-salvage`).** Written 2026-09-21 and never merged; the residue census of
> 2026-09-28 found it absent from `main` and referenced nowhere on it. Landed **verbatim** as a dated
> historical analysis record — non-canonical, read at its own date, changing no current file.
>
> ## State at landing, measured 2026-09-28 — read this before §8
>
> 🟢 **The CEILING half of this file's subject reached canon; the WINDOW half did not, and that is the
> half this file is about.** `CC-20260921-TX007-CEILING-AND-DOSE-CONTROL-01` was dispositioned
> **`PROPAGATED IN PART`** by `BATCH_20260927_004`, whose own residue line reads: *"§3(b)'s
> window/age append is **not applied** — the caveat is already general and §2's refusal-for-cause is
> recorded in the candidate, so re-stating it in the record adds no bound."* What did land is the
> `TX-007` `SAFETY 1–2` → `SAFETY 1` move with its ceiling and biodistribution notes, `CLAIM 011`'s
> ceiling extension, and `D-23`.
>
> 🔴 **So the wording this file's §3.3, §4.2 and N4 examine is still on canon, verbatim and
> unqualified.** `therapeutic_strategies_current.md` `TX-007` still reads *"largely
> prenatal/early-postnatal. **The older the patient, the smaller the reversible fraction.**"*, and
> `analysis/mechanism_intervention_map.md` still reads *"**Efficacious window P0–P5 in mouse**. … The
> older the recipient, the smaller the reversible fraction."* — the two formulations N1–N4 measure as
> a slope on an axis with at most four sampled points and as a continuous interval read into a
> coarsely sampled set. **This file's central finding is therefore LIVE, not superseded.** The residue
> is already queued: it is §3(b) of that candidate, which is open and in the backlog. **No new
> candidate is raised here** — a second one on the same proposal would be duplicated debt, and §3(b)
> is where a batch will find it.
>
> ⚠️ **One correction to §8, and one to §2.2 — both measured today, neither written into the body.**
>
> 1. **§8 is superseded: `PMID 33914858` HAS BEEN READ — and it did NOT falsify this file.** §8 states
>    *"No receipt exists. None has ever existed."* That was true on 2026-09-21 and is **false now**:
>    `FTR-20260923-33914858-01`, dated 2026-09-23, depth `partial_fulltext_read` — partial only
>    because figures are `captions_only`; abstract, introduction, **methods**, results, tables,
>    discussion, references **and supplementary** are all `read`. Its outputs are
>    `analysis/repudi2021_complete_bundle_ingestion_20260923.md` and
>    `analysis/wwox_antibody_epitope_census_20260922.md`.
>
>    🟢 **§8.1 item 3 — this file's own named falsifier — was therefore tested, and it did not fire.**
>    §8.1 item 3 says: *"It is the one place an intervention arm and its age might be reported that
>    LEGEND has not seen. **If this paper contains one, the four-day age axis of §3.2 is wrong and this
>    file's central negative is wrong with it.**"* The 2026-09-23 read answers it:
>    `repudi2021_complete_bundle_ingestion_20260923.md:250` records **"Vector work: 🔴 NONE"** for this
>    paper against `PMID 34747138`'s `AAV9-hSynI-mWwox … ICV at P0`, and `:257` gives `AAV9` → 🔴 **0**
>    on the fingerprinted surface with six positive controls non-zero. **The paper is conditional
>    genetics with no vector arm at any age.** ⇒ **N1, N2 and N4 are CORROBORATED, not refuted**, and
>    the one source that could have overturned them no longer can.
>
>    🟢 **§8.1 item 1's `D-15` exposure is also discharged.** The conditional-genetics result this file
>    called *"a result that parked a therapeutic hypothesis … currently resting on another paper's
>    description of a third paper"* is now first-hand: the same read records the four conditionals
>    (`N-KO`, `S-KO`, `O-KO`, `G-KO`; epilepsy + myelin) and adds seven previously-unknown cerebellar
>    panels across four genotypes. ⚠️ **§8.1 item 2 is NOT discharged** — whether the myelin defect has
>    an oligodendrocyte-autonomous component still turns on panels read as captions only.
> 2. **§2.2's WPRE drift is REPAIRED on `main`.** `analysis/mechanism_intervention_map.md` line 407
>    now carries *"⚠️ **Corrected 2026-09-27 — the therapeutic configuration is WPRE-FREE**"* with the
>    2021 vector map read at 300 dpi. The observation §2.2 recorded read-only was acted on by another
>    route; the file's description of the drift is now historical.
> 3. **§8.1 item 4's over-general zero is still on `main` and is corrected in the same act as this
>    landing.** `analysis/wwox_myelin_oligodendrocyte_census_20260921.md` still asserts *"no g-ratio
>    and no electron microscopy exist anywhere in this literature"*. A dated correction note was
>    appended to that file today, naming `PMID 34747138` as holding both.
>
> 🟢 **Nothing on `main` contradicts this file.** Two formulations `main` *declined* to propagate from
> the ceiling candidate — the specific regional multiples (8.2/10.7/5.6/1.4, 4.6/4.7/3.1/0.6) and
> *"never reaches wild type at any dose"* — **appear nowhere in this file**, checked by string. Its
> §5 myelin row asserts the weaker and correct thing: that myelin was **never quantified in a treated
> animal against wild type**.

---

# `TX-007` — the window and the ceiling: what gene addition can reach, and how it depends on age

**Scientist A · 2026-09-21 · READ-ONLY toward every canonical file and every ledger. No `BATCH_COMMIT`, no commit candidate, no receipt, no canonical edit. `TX-001`–`TX-007` are NOT re-ranked here. No trial is proposed.**

🔴 **Nothing in this file is medical advice or a treatment recommendation.** It is an evidence assessment of a **preclinical ceiling**, reasoning about a WWOX-DEE genotype class assembled from published literature — never about a person. Therapeutic output supports discussion with a treating clinical team; it never substitutes for one.

**Why now.** Today's allele-level census ([`woree_therapeutic_class_census_20260921.md`](woree_therapeutic_class_census_20260921.md)) established that **56.8 % of classifiable individuals are null/null** and **71.6 % of alleles are predicted null**. For that majority no allele-specific lever is conceivable on either allele, so the only lever is allele-agnostic gene addition — `TX-007`. This file asks what that lever's ceiling actually is, and what the `TX-007` window caveat rests on.

---

## 1 · VERDICT

**For the null/null majority the realistic ceiling of gene addition is measured only in one place — a mouse dosed within five days of birth — and there it is high: near-wild-type survival to 300 days, spike-wave discharge rate returned to a wild-type-indistinguishable level, growth, glycaemia and fertility restored, and myelination improved but never quantified against wild type in any treated animal.** The **age-dependence of that ceiling is NOT measured**: every WWOX gene-therapy experiment LEGEND holds treats a mouse at **P0–P5** or an organoid, the single age-varying experiment spans **four days of neonatal life at one dose**, and the authors state explicitly that later dosing was not attempted because the model dies — *"rather than a definitive boundary for therapeutic responsiveness"* (`L03`). **One half of the `TX-007` caveat is a finding and the other half is an inference**: that a neuron-restricted vector leaves the radial-glia compartment transcriptionally and cell-cycle-wise untouched **is measured once**, in human organoids (`L11`), whereas *"the older the patient, the smaller the reversible fraction"* (`L33`) has **no measurement behind it in any species** — no migration or cortical-layering endpoint has ever been read out in a gene-therapy-treated animal. The honest statement of the ceiling is therefore **a per-endpoint profile of when each defect ARISES, not of when treatment stops working**; the second curve does not exist, and "the defect is prenatal" has not been joined to the irreversibility argument that would be needed to turn it into "gene addition cannot help it".

---

## 2 · THE AGE TABLE — every WWOX gene-therapy experiment LEGEND holds

🔴 **The headline of this table is its `age at treatment` column: nothing anywhere is later than mouse P5.**

| # | Source | System / species | **Age at treatment** | Route | Promoter | Dose | Endpoints RESCUED | Endpoints NOT ASSESSED |
|---|---|---|---|---|---|---|---|---|
| **GT-1** | `PMID 34747138` Repudi 2021, *EMBO Mol Med* — `PAPER 005`, `complete_fulltext_read`, receipt `FTR-20260810-34747138-01` | mouse, `Wwox`-null (systemic) | **P0, "at birth"** (`L22`) | **bilateral ICV**, *"Free‐hand intracranial injections"* (`L09`) — not stereotaxic | **hSynI** (human Synapsin-I) | *"Approximately 1 μl (2 × 1010 GC/hemisphere)"* (`L08`) ≈ **4 × 10¹⁰ GC total**; murine and human transgene interchangeable | survival/premature death · growth retardation · hypoglycaemia · seizures · ataxia · myelination (OPC→CC1⁺, g-ratio, corpus callosum + optic nerve) · behaviour · neuroinflammation (GFAP/Iba1) · **fertility and Leydig cells** · expression durable ≥9 months | 🔴 **neuronal migration · cortical layering · progenitor pool — none measured, in treated or untreated animals** · any post-P0 dosing arm (*"should and will be explored in the future"*, `L07`) · tumour surveillance beyond *gross*, *limited number*, *8–11 months* (`L28`) |
| **GT-2** | `PMID 42422765` Obeid 2026, *Mol Ther Methods Clin Dev* — `PAPER 011`, `complete_fulltext_read`, latest receipt `FTR-20260814-42422765-06` · **Figure 1, promoter screen** | mouse, `Wwox`-null | neonatal ICV — 🔴 **the exact day is NOT recorded in LEGEND's records for this figure**; do not read "P0" into it | ICV, *"stereotactic technique"* | **EF1α · CMV · MBP · hSynI**, *"Constructs driven by EF1α, CMV, and MBP included WPRE, whereas the hSynI-driven vector was generated both with and without WPRE"* (`L19`) | **4 × 10¹⁰ vg, all four arms** | blood glucose at P14 (`ns` vs WT for CMV and SynI); survival ordering SynI > CMV > EF1α > MBP | myelin · ECoG · behaviour · progenitors. **MBP arm produced essentially no detectable WWOX** (panel M) → not an oligodendrocyte negative (`L27`) |
| **GT-3** | same paper, **Figure 2, the WPRE question** | mouse, `Wwox`-null | neonatal ICV | ICV | hSynI ± WPRE | **4 × 10¹⁰ and 8 × 10¹⁰ vg** | ⚠️ **none for survival in the panel reading** — no WPRE-free arm survives; the running text reports 8 × 10¹⁰ *"associated with improved outcomes"*, and the dossier logs that as an unresolved text-vs-panel conflict it declines to assert | everything else |
| **GT-4** | same paper, **Figures 3–7, the main dose-response** | mouse, `Wwox`-null | **early postnatal ICV**; S8 establishes that the paper's own supplementary timing figure *"does not contain a P0-treated group"* (`L35`) | ICV, stereotaxic | **hSynI, WPRE removed** — *"we removed WPRE as a proactive risk-mitigation step"* (`L20`) | **LD 1.23 × 10¹¹ vg · HD 2.63 × 10¹¹ vg** | **HD:** survival *"from approximately three weeks to nearly one year"* (`L30`), ~80 % plateau to 300 d, **`p = 0.78` vs WT**; SWD/hour `****` vs KO and **`ns` vs WT**; glycaemia `ns` vs WT from P20; neuroinflammation GFAP back to WT (`ns`); expression sustained to P240–P300 · **LD:** buys time only — dead by ~90 d, hypoglycaemia uncorrected at P20 [2026-12-19, ADV-741, HE: this bracket checks the figures «~80 %» and «dead by ~90 d» only; it does not re-adjudicate the threshold or any other wording of this row. They are not what the panel measures: the LD arm is a staircase decline, not a plateau and not a single drop, from about 90 percent alive at about day 18 through about 50 percent at about day 48 to 0 percent at about day 77 (median about day 48), and the HD arm holds 100 percent to about day 50 and plateaus at 76 to 77 percent, at or marginally above the wild-type plateau of 71 to 72 percent. The manifest disagrees with itself by two days on the LD extinction: its proposition says about day 77, its own correction note says about day 79 reproduced; both are stated and neither is chosen. Source: `PMID42422765.json` verbatim_locators entry 40, Figure 3B read at native resolution against its printed axes and audited twice (a measured reading, not a number stated in the paper's text).] | 🔴 **migration/layering/progenitors — never measured** · MBP **quantified in no treated animal** (see §7) · behaviour only at 3 months and only HD |
| **GT-5** | same paper, 🔴 **Supplementary Figure S8 — the ONLY age-varying experiment in the entire corpus** | mouse, `Wwox`-null | **P1 · P2 · P3 · P5.** 🔴 **No P0 arm. No P4 arm at all.** P300 survival plotted for **P1 and P5 only**; histology/molecular panels E–I for **P5 only** | ICV | hSynI, no WPRE | **high dose** per the running text — *"the high-dose vector at any time point between P0 and P5"* (`L01`). ⚠️ The S8 **panel** audit does not record a per-arm dose, so the constancy of dose across ages is **text-derived, not panel-verified** | survival to P40 (P1/P2/P3/P5) and to P300 (P1/P5); P14 weight and glucose `ns` vs WT across P1–P5; neuronal WWOX expression and GFAP at P5 | 🔴 **no treated-vs-KO comparison is drawn anywhere in S8** for weight, glucose or GFAP — only WT-vs-KO and WT-vs-P5 · MBP **not quantified** · P2/P3/P4 have no long-term survival · migration/layering never assessed |
| **GT-6** | `PMID 42397075` Steinberg 2026, *Brain* — `PAPER 094`, `complete_fulltext_read`, receipt `FTR-20260810-42397075-04` | **human** iPSC neural organoids: WT, isogenic `WWOX`-KO, **WOREE** and **SCAR12** patient lines | 🔴 **the organoid stage at infection is NOT recorded in LEGEND's records.** Readouts at **week 16**; the separate A51 pharmacology ran weeks 8→15 | in-culture AAV9 infection | **hSynI** (AAV9-hSynI-WWOX) | 🔴 **not recorded in LEGEND's records** | hyperexcitability reduced; NEUN⁺WWOX⁺ transduction ~21–31 % vs ~1–4 % control; calcium oscillations abolished; SATB2/BCL11B layer markers moved | 🔴 **radial glia: measured and NOT corrected** — *"did not affect the RGs, as appreciated by the absence of differentially expressed genes and cell-cycle abnormalities"* (`L11`) · WT-vs-treated bracket **absent** from Fig 6A(ii), so *"a level similar to the WT organoids"* (`L29`) is an untested comparison · WWOX protein after rescue spans **0.4×–7× WT across lines with the same vector** |
| **GT-7** | `PMID 34268881` Steinberg 2021, *EMBO Mol Med* — `partial_fulltext_read`, receipt `FTR-20260814-34268881-03` · **the `W-AAV` AAVS1 rescue** | human `WWOX`-KO organoids | 🔴 **not a delivered therapy and therefore has no "age": a genomic knock-in at the AAVS1 safe harbour, present from before differentiation** — the earliest and most complete correction anywhere in this corpus | n/a (integrated) | **constitutive UBP**, ubiquitous | n/a | firing rate normalised (`P = 0.7681`); **TBR1 and SATB2 cortical-layer markers normalised** (tested, `ns` vs WT under all-pairwise Tukey) | 🔴 **CTIP2 OVERSHOT wild type, `**`, drawn and significant** (`L34`); the paper scopes its own recovery to the KO comparator (`L31`) and closes with *"prevents these changes **to some extent**"* (`L32`) |

### 2.1 🔴 What the table establishes, stated plainly

1. **Every published WWOX gene-therapy experiment in a living animal treats a neonate.** The entire age axis of the evidence is **P0 → P5 in the mouse** — five days.
2. **So the age-dependence of the ceiling has never been measured in a living animal, and the `TX-007` caveat's second clause is an INFERENCE, not a finding.** The repository's own phrasing — *"The older the patient, the smaller the reversible fraction"* (`L33`) — is a **slope on an axis with at most four sampled points, all inside the first week of life, none past P5, and none with a long-term readout except P1 and P5.**
3. **The reason for the ceiling is declared, and it is the model, not the therapy.** *"Therapeutic rescue beyond this early postnatal window was not explored, as Wwox-null mice rapidly deteriorate with progressive neurological dysfunction and early lethality"* (`L02`), and the authors refuse to read their own limit as biology: *"the inability to assess later intervention likely reflects a combination of model-specific biological constraints and technical limitations, rather than a definitive boundary for therapeutic responsiveness"* (`L03`), adding that *"human patients … may exhibit different developmental trajectories, disease kinetics, and therapeutic responsiveness, potentially allowing for later intervention"* (`L04`). **This is the epistemically correct form of a negative and it must not be compressed into "the window is P0–P5".**
4. **Cross-species age mapping is mine, and labelled.** A mouse P0–P5 is not a human neonate. `DEFAULT` — the widely used developmental-neuroscience convention that **rodent ≈ P7 corresponds to human term** places the whole treated range **at or before human birth**. 🔴 **LEGEND holds no receipt for any cross-species staging source**, so this is cited as a **field convention, not as a fact**, and it is used only to say "perinatal", never to name a human age.

### 2.2 ⚠️ One inconsistency inside LEGEND's own therapeutics layer, recorded read-only

[`mechanism_intervention_map.md`](mechanism_intervention_map.md) describes the `TX-007` intervention as *"AAV9, human Synapsin-I promoter, WWOX cDNA, **WPRE element**; ICV"*. **The 2026 lead paper's clinical-track vector removed WPRE deliberately** (`L20`) and recovered efficacy by raising dose ~6-fold. The WPRE description matches the 2021 construct family and the Figure-1 promoter screen, not the vector that carries the dose-response result. This is a **derived-file drift**, not a claim error; no edit is made here.

---

## 3 · DOSE–RESPONSE vs AGE–RESPONSE — two different curves

### 3.1 The dose–response EXISTS, is four points wide, and is a **threshold**, not a gradient

| Dose (vg, ICV, hSynI, WPRE-free unless noted) | Survival outcome |
|---|---|
| 4 × 10¹⁰ · 8 × 10¹⁰ | no benefit — death at ~17–25 days (panel reading; the running text disputes the 8 × 10¹⁰ arm and the dossier logs that unresolved) |
| **LD 1.23 × 10¹¹** | death by **~90 days — the curve reaches zero**. `p < 0.0001` vs untreated |
| **HD 2.63 × 10¹¹** | **~80 % plateau to 300 days**; **`p = 0.78` vs wild type**; `p < 0.0001` vs LD [2026-12-19, ADV-741, HE: this bracket checks the figures «~90 days» (the LD row above) and «~80 %» (this row) only; it does not re-adjudicate the threshold or any other wording of this table. They are not what the panel measures: the LD arm is a staircase decline, not a plateau and not a single drop, from about 90 percent alive at about day 18 through about 50 percent at about day 48 to 0 percent at about day 77 (median about day 48), and the HD arm holds 100 percent to about day 50 and plateaus at 76 to 77 percent, at or marginally above the wild-type plateau of 71 to 72 percent. The manifest disagrees with itself by two days on the LD extinction: its proposition says about day 77, its own correction note says about day 79 reproduced; both are stated and neither is chosen. Source: `PMID42422765.json` verbatim_locators entry 40, Figure 3B read at native resolution against its printed axes and audited twice (a measured reading, not a number stated in the paper's text).] |

🔴 **The low dose does not rescue survival; it converts a rapidly lethal phenotype into a slowly lethal one.** `CLAIM 011` is `flagged for review` for exactly this: *"dose-dependent"* describes a continuum where the panel shows a threshold. The confirming prose is unambiguous — *"LD-treated mice did not survive to P90"* (`L17`). **Any inference of the form "a lower, safer dose would still help" is refused for survival in this model.** The corresponding `REVIVAL_TRIGGER` already standing in the repository — an intermediate arm between 1.23 and 2.63 × 10¹¹ vg — is the experiment that would locate the threshold.

**A second, unresolved feature of the dose axis:** across four brain regions, **seven of eight** vector-genome and mRNA comparisons between LD and HD are `ns`. Two doses that differ 2.1-fold in what is injected are statistically indistinguishable in what arrives and what is transcribed, yet produce opposite survival. The paper's own candidate explanation — non-survivors in both groups had lower WWOX — rests on a **survivor-versus-non-survivor** post-hoc comparison in unreachable supplementary panels. **So any dose statement from this paper rests on the survival curve, not on a measured expression difference.**

### 3.2 The age–response BARELY exists, and where it exists it is flat

**One experiment varies age at (nominally) constant dose: Supplementary Figure S8 — P1, P2, P3, P5.** Its own audited reading is the correct statement: *"efficacy is demonstrated at several early postnatal dosing times, including P5, but S8 does not map a complete P0–P5 window or establish uniform/full rescue across that interval"* (`L40`).

| What S8 does | What S8 does not |
|---|---|
| Survival to **P40** at P1, P2, P3, P5 | 🔴 **No P0 arm** (`L35`); **no P4 arm at all** |
| Survival to **P300** at **P1 and P5 only** | No long-term survival for P2, P3, P4 |
| P14 weight and glucose across P1–P5, `ns` vs WT | 🔴 **No treated-vs-KO comparison drawn anywhere**; `ns` vs WT is absence of detected difference, **not equivalence** |
| Neuronal WWOX expression and GFAP quantification at **P5** | Panels E–I examine **P5 only**; MBP is representative imagery and **not quantified** |

**So the age–response curve, such as it is, is: four points, four days, one dose, one model, one laboratory, and it is flat across that span.** There is **no data point at any age later than P5, in any species, at any dose.** 🔴 **"Nobody has varied age at treatment beyond the first week of life" is the finding of this file.**

### 3.3 🔴 The two curves are not interchangeable and the repository has been conflating them

`TX-007`'s caveat asserts a **monotone decline along the age axis**. The only monotone relationship actually measured in this literature is along the **dose** axis, and even there it is a step, not a slope. **A threshold on dose says nothing about a slope on age.** The one genomic-rescue data point that bears on the age axis (GT-7, correction present from before differentiation, the earliest possible intervention) does **not** deliver clean normalisation of cortical lamination — two markers normalised, one overshot (`L34`) — which is evidence that **"earlier is uniformly better" is itself not established** for patterning endpoints.

---

## 4 · PER-ENDPOINT WINDOW PROFILE

**The evidence supports a per-endpoint profile of WHEN EACH DEFECT ARISES. It does not support a per-endpoint profile of WHEN TREATMENT STOPS WORKING, because that experiment has never been run for any endpoint.** Both columns are given, and the second is mostly empty — which is the point.

| Endpoint | When the defect arises (measured) | Latest age at which treatment is shown to work | Is the "closing" of this window measured? |
|---|---|---|---|
| **Neuronal migration / cortical layering** | 🔴 **Prenatal.** Rat: BrdU at **E16.5**, read at **P1** — *"altered distribution of BrdU-positive cells in lde/lde cerebral walls, revealing delayed migration of late-born neurons"* (`L14`), and *"These results indicate that Wwox deficiency impairs prenatal neuronal migration which is required for normal cortical layer formation at birth in rats."* (`L13`). Human: disordered granular/molecular layering in a `WWOX`-null fetal cortex at **21 gestational weeks**. Panel 3J: **8 of 10 cortical zones significant**, zone 2 ~810 vs ~70 BrdU⁺/mm² — an order of magnitude — at **n = 3 per genotype** | 🔴 **NEVER TESTED.** No gene-therapy-treated animal has ever been birth-dated or layer-stained | **NO.** The prenatality of the defect is `DATO`; its irreversibility is **not a claim anyone has made or tested** |
| **Progenitor / radial-glia compartment** | Prenatal / corticogenic. In organoids, MYC is the top upregulated gene in `WWOX`-KO radial glia, with S/G2-M accumulation and reduced neuronal generation | 🔴 **Measured NOT corrected, once** — *"the infection with AAV9-WWOX of WOREE organoids did not affect the RGs, as appreciated by the absence of differentially expressed genes and cell-cycle abnormalities"* (`L11`), and *"neuron-targeted AAV9-hSynI-WWOX restoration effectively rescued neuronal functional phenotypes without correcting RG abnormalities"* (`L10`) | **PARTLY.** ⚠️ **This is a COVERAGE fact about a neuron-restricted vector, not an irreversibility fact about the compartment** — and the authors present it as a **safety** property. The same supplementary figure is titled *"Neuron-targeted gene therapy affects cortical layer marker expression, with no effect on radial glia transcriptome"* (`L25`): the vector is **not inert**, it moves layer markers while leaving radial glia unchanged. The authors name the progenitor-directed alternative and its constraint: *"constrained by promoter specificity, vector targeting efficiency, and the **time-limited nature of corticogenesis** as a window for intervention"* (`L12`) |
| **Myelination** | 🔴 **Largely postnatal and long.** Rat: MBP/CNP reduced from **PND 5**, mature APC/CC1⁺ oligodendrocytes reduced only at **PND 15–21** — the myelin-protein deficit **precedes** the demonstrated oligodendrocyte deficit. Rodent myelination runs PND10 → peak ~PND20. Human biallelic null: poor myelination at **9 weeks**, absent at **23 weeks**, progressive demyelination. Human myelination continues for years | Improved by P0 ICV (GT-1) and by early-postnatal HD (GT-4); **P5 treatment shows representative MBP imagery only** | **NO.** And see §7 — **MBP is shown in three separate panels of the 2026 paper and quantified in none of them.** The one MBP quantification has **no treated arm** |
| **Excitability / seizures (ECoG, SWD)** | Syn-Cre conditional: behavioural seizures from **P9**. `Wwox`-null: SWDs measured **P14–P21**; onset is **unbounded below** because nobody recorded earlier. Rat `lde/lde`: day 16 | **P0–P5.** HD returns SWD rate to a **wild-type-indistinguishable** level (`ns`), the cleanest efficacy result in the corpus. The authors hedge their own electrophysiology: *"Although conducted in a limited cohort, these findings support the capacity of WWOX gene therapy to correct epileptiform activity **at its developmental onset**"* (`L37`) | **NO.** 🔴 **This is the endpoint with no obvious structural deadline and therefore the best candidate for a window that stays open — and it is precisely the one nobody has tested late** |
| **Survival / growth / glycaemia** | Postnatal decompensation; null dies at 3–4 weeks | **P5** (GT-5), high dose | **NO** — bounded by the model's lethality, not by biology (`L02`, `L03`) |
| **Fertility / Leydig cells / bone** | Peripheral phenotypes, **downstream of the CNS** — restored by a vector that expresses **nowhere peripherally** | **P0** (GT-1). The most robustly powered assay anywhere in the corpus: *"Fertility**: 20 breeding cages per group"* (`L38`) | **NO** |
| **Behaviour** | — | 3 months, HD only | **NO.** ⚠️ And "normalised" is contradicted by the paper's own panels — open-field velocity, distance and rotarod latency each carry `*` **against** wild type, in the direction of *more*; only the four anxiety measures are genuinely `ns` |

### 4.1 The window's biological basis cannot be built from WWOX's own expression

🔴 **A treatment-window argument built on a WWOX expression peak has no anchor in anything LEGEND can reach.** The only *measured* CNS developmental time course is rat PND 5→21, and it shows Wwox protein **rising**, not falling: *"the expression of Wwox protein increased with age in whole brains and cerebral cortices"* (`L16`). The single developmental primary that staged mouse CNS expression has **no PMCID and was never read**; four secondary restatements of it **disagree with one another** about whether early-embryonic WWOX is low or high. **No reachable source reports an embryonic day for WWOX expression at all.**

### 4.2 🔴 So do the different phenotypes have different windows? — Yes for ONSET, unknown for CLOSURE

**The onset windows are genuinely different and the difference is therapeutically load-bearing:** a migration defect that is complete before birth and a myelin defect that is still unfolding at PND 5–21 in rodents and over years in humans **cannot have the same deadline**. That much the evidence supports, and it means **the ceiling is not one number but a profile.**

**But the closure windows are unmeasured for every single endpoint**, and the repository must not let the onset profile silently substitute for a closure profile. Two guards, both of which this corpus has previously needed:

- 🔴 **"Not measured" is not "not rescued."** No migration or lamination endpoint has ever been read out in a treated animal. The statement "gene therapy does not fix the migration defect" is currently a **prediction from the timing of the defect**, not a measurement.
- 🔴 **"The defect is prenatal" is not "gene therapy cannot help it."** That step needs the prenatality **plus an irreversibility argument**, and irreversibility is itself a claim requiring evidence. **Nobody has made it.** The one relevant observation points the other way: the rat's cortical wall is **not thinner** and its total neuron number is normal — *"**Wwox is not required for proliferation and migration of immature neurons**"* was the same group's earlier, instrument-limited conclusion (`L24`), later refined to *placement*, not *number*. **A mislaminated cortex containing the right number of neurons is a different therapeutic object from a cortex missing them.**

---

## 5 · WHAT THIS MEANS FOR THE 56.8 %

**Stated as a profile where the evidence supports one, and as `UNMEASURED` where it does not.**

| For the null/null majority | The ceiling as the evidence allows it to be stated |
|---|---|
| **Survival** | In the mouse, at ≥2.63 × 10¹¹ vg, within 5 days of birth: **wild-type-indistinguishable (`p = 0.78`) to 300 days.** Below threshold: **no survival rescue at all.** At human ages: **UNMEASURED** |
| **Seizures / SWD** | Mouse, same conditions: **returned to wild-type rate (`ns`)**, treated at developmental onset. At human ages: **UNMEASURED** — and this is the endpoint most likely to remain addressable late, on a structural argument nobody has tested |
| **Growth, glycaemia, fertility** | Mouse: restored by neuron-only restoration, despite zero peripheral expression. Human relevance: **UNMEASURED** |
| **Myelination** | Mouse: improved; 🔴 **never quantified in a treated animal against wild type.** Where the only WT-vs-treated myelin comparison was drawn (2021 EM), it was **significant AGAINST the rescue** — ~26 unmyelinated axons/field in WT vs ~52 in treated, `**`. Human, longer window: **UNMEASURED** |
| **Cortical layering / migration** | 🔴 **UNMEASURED in every treated animal.** The defect is prenatal in rat and human fetus; whether it is reversible, partially reversible or fixed is **unknown**. The nearest data point — an AAVS1 genomic correction present from before differentiation — normalises two of three layer markers and **overshoots the third** |
| **Progenitor / radial glia** | 🔴 **Measured NOT corrected by a neuron-restricted vector, once, in organoids.** This bounds the **coverage** of the current construct; it does not establish that the compartment is beyond reach of a different one |
| **Overall, for a patient older than the treated range** | The repository's existing formulation — *aim at functional protection and recovery, not reversal of developmental damage; "reduce damage / buy time", not a reset* — is **a reasonable prior and is not supported by an age-varying measurement.** It should be carried as `INFERENZA`, not as `DATO` |

⚠️ **And the only human data on symptomatic levers in this class is a single negative.** In one published biallelic-null WOREE case with first-day-of-life onset, four levers were tried and all four failed, including *"The ketogenic diet did not significantly improve seizures and was suspended."* (`L21`). **`n = 1`, an atypically early onset, and not a refutation of anything** — but it is the only test, and it is why a causal lever matters for this class rather than a symptomatic one.

---

## 6 · THE HUMAN ANCHOR — and why an enrolment window is not a biological finding

| Item | What it is | What it licenses |
|---|---|---|
| The first-in-human WWOX gene therapy | **News-level only.** An eight-month-old, compassionate-use `n`-of-1, **one month** of reported follow-up, no peer-reviewed case report; today's monitor found none at ≥3 months either | ✅ that the route is operationally possible. ❌ **nothing about efficacy, and nothing about age-dependence.** One month is not a developmental follow-up interval |
| The sponsor's sibling programme, ICV AAV9, **enrolling ages 2–25** | A registered Phase 1/2 in **a different gene and a different disease** | 🔴 **"A sponsor's enrolment window is a commercial, regulatory and recruitment decision, not a biological finding."** (`L39`) Designing a study for ages 2–25 is evidence that the sponsor is **willing to test** benefit at those ages, not that benefit is obtainable there |

### 6.1 What would turn an enrolment window into evidence

Two things, neither of which exists, and both of which the repository already names elsewhere:

1. **Clinically** — an **age-at-dosing-stratified outcome readout** with a prespecified developmental endpoint and enough power to detect an age × outcome interaction. An enrolment range produces that only if the analysis is designed to ask the question; a range alone never answers it.
2. **Preclinically** — the experiment the evidence itself names: **delayed, post-onset dosing in a model that lives long enough to be dosed late.** 🔴 This is the structural point: the `Wwox`-null mouse **cannot** answer the age question, because it dies at 3–4 weeks — the authors say so (`L02`). Asking the age question requires a **non-null / hypomorphic** model, and the authors point the same way from the delivery side: *"future studies should explore alternative strategies to extend the therapeutic window, including earlier prenatal delivery, less invasive or systemic administration routes"* (`L05`). **This is the description of an experiment the sources themselves call for, not a trial proposal, and nothing here is a recommendation for any person.**

---

## 7 · VERBATIM LOCATORS — re-match count and provenance order

### 7.1 🔴 PROVENANCE ORDER, DECLARED FIRST

🔴 **ZERO first-order artefacts exist in this checkout for any of the five gene-therapy sources.** `files/fulltext/` holds **16 files** and **none** of them is `PMID42422765_Obeid2026_PMC.html`, `PMID34747138_Repudi2021_PMC.xml`, `PMID32581702_Repudi2020_PMC.xml`, `PMID42397075_Aqeilan2026_fitz.txt` or any figure asset. `files/` is gitignored, so each worktree carries its own evidence tree and this one carries none of these.

**Consequence, stated without softening: every quotation in this file is SECOND-ORDER — dossier-derived or manifest-derived.** Each was re-matched programmatically against the *dossier or manifest that holds it*, never against the article. **That verifies faithful transcription from LEGEND's record; it does not re-verify the record against the source.** The primary readings themselves were first-order (receipts and manifests exist, with artefact SHA-256s), so the chain is sound — but the link this file adds is one step removed, and it is declared per locator below.

### 7.2 RE-MATCH RESULT

| | |
|---|---|
| Locators asserted | **40** |
| Re-matched programmatically against their source file | **40** |
| 🔴 **Re-match count** | **40 / 40 = 100 %** (exact substring match, UTF-8, no normalisation; `L25` matches twice in its manifest, all others once) |
| Method | Two passes. **(i)** Python exact `str.count()` over the raw source text, non-ASCII preserved verbatim — including the U+2010 hyphens of the JATS-derived 2021 quotes, `μ`, `×`, `∼`, `α` — **40/40**. **(ii)** The 40 quotations were then parsed back **out of §7.3 of this file as written** and re-matched against their sources under whitespace normalisation only (the dossiers' `>`-blockquote line-wrapping and Markdown bold are unwrapped when rendered here; no character is otherwise altered) — **40/40**. The second pass exists because the first verifies a string I held in memory and the second verifies the string a reader will actually see. |
| First-order (matched against a published article artefact) | **0** |
| Second-order — matched against a **dossier** | 29 (`L01`–`L12`, `L15`, `L17`–`L20`, `L26`–`L30`, `L34`–`L38`, `L40`) |
| Second-order — matched against a **deep-dive manifest** | 2 (`L14`, `L25`) |
| Matched against an **analysis file** that itself quotes the source | 5 (`L13`, `L16`, `L22`, `L23`, `L24`) |
| Matched against a **canonical registry / therapeutics tracker** (LEGEND's own words, not a paper's) | 4 (`L21`, `L31`, `L32`, `L33`, `L39` — see note) |

⚠️ **Class note.** `L31`, `L32` and `L21` are **paper quotations transcribed into a LEGEND registry or ledger**, so they are second-order in the same sense. `L33` and `L39` are **LEGEND's own prose**, quoted as the object of analysis rather than as evidence — they are what this file examines, not what supports it. `L34` is a **dossier's interpretation**, not a paper sentence, and is quoted as such.

### 7.3 THE LOCATORS

**From `PMID 42422765` (Obeid 2026) — dossier `research/fulltext_dossiers/PMID42422765_partial_locators.md`**

- `L01` > "neuronal WWOX restoration using the high-dose vector at any time point between P0 and P5 was sufficient to fully rescue the Wwox-null phenotype"
- `L02` > "Therapeutic rescue beyond this early postnatal window was not explored, as Wwox-null mice rapidly deteriorate with progressive neurological dysfunction and early lethality"
- `L03` > "the inability to assess later intervention likely reflects a combination of model-specific biological constraints and technical limitations, rather than a definitive boundary for therapeutic responsiveness"
- `L04` > "human patients with WWOX-related encephalopathies may exhibit different developmental trajectories, disease kinetics, and therapeutic responsiveness, potentially allowing for later intervention"
- `L05` > "future studies should explore alternative strategies to extend the therapeutic window, including earlier prenatal delivery, less invasive or systemic administration routes"
- `L17` > "Behavioral testing could not be performed in untreated Wwox-null mice due to severe morbidity and early lethality, and LD-treated mice did not survive to P90"
- `L18` > "Representative MBP immunostaining at ∼P90 in KO+W LD (1.23x1011vg) and KO+W HD (2.63x1011vg) mice relative to WT-RI." — **figure legend in body text; quotable. This is `S7I`, and it quantifies nothing**
- `L19` > "Constructs driven by EF1α, CMV, and MBP included WPRE, whereas the hSynI-driven vector was generated both with and without WPRE."
- `L20` > "we removed WPRE as a proactive risk-mitigation step to improve the predictability and control of neuronal WWOX expression for potential clinical translation"
- `L26` > "deletion of Wwox in neural stem/progenitor cells (Nestin-Cre) or postmitotic neurons (Synapsin I-Cre) recapitulated the severe neurological and metabolic phenotypes of global KO mice, whereas astrocyte- (GFAP-Cre) or oligodendrocyte-specific (Olig2-Cre) deletion produced no overt abnormalities" — 🔴 **this is Obeid 2026 describing `PMID 33914858`. See §8**
- `L27` > "may reflect the limited oligodendrocyte tropism of AAV9 following neonatal ICV administration rather than a lack of relevance for oligodendrocyte WWOX expression"
- `L30` > "a dramatic extension in survival, from approximately three weeks to nearly one year"
- `L35` (dossier's own S8 audit) > "It does not contain a P0-treated group."
- `L36` > "WWOX protein was also detected in the sciatic nerve of HD-treated mice"
- `L37` > "Although conducted in a limited cohort, these findings support the capacity of WWOX gene therapy to correct epileptiform activity at its developmental onset"
- `L38` (dossier note) > "Fertility**: 20 breeding cages per group"
- `L40` (dossier's corrected inference) > "efficacy is demonstrated at several early postnatal dosing times, including P5, but S8 does not map a complete P0–P5 window or establish uniform/full rescue across that interval."

**From `PMID 34747138` (Repudi 2021) — dossier `research/fulltext_dossiers/PMID34747138_locators.md`**

- `L06` > "The limited life span and poor conditions of Wwox‐null mice prompted us to treat these mice very early on in their life (P0)"
- `L07` > "attempts to treat post‐natal Wwox‐null mice by different route of AAV administration should and will be explored in the future"
- `L08` > "Approximately 1 μl (2 × 1010 GC/hemisphere) virus was dispensed" — ⚠️ **the extractor elides the superscript: `1010` is `10¹⁰`.** Recorded as an extraction artefact, not a source figure
- `L09` > "Free‐hand intracranial injections"
- `L15` > "there are still some differences between rescued and WT mice which could be attributed to an oligodendrocyte‐specific WWOX function in regulating the myelination process"
- `L28` > "we did not detect gross tumor formation in the limited number of adult Wwox‐null mice treated with AAV9‐hSynI‐WWOX that we examined (age 8–11 months)"

**From `PMID 42397075` (Steinberg 2026) — dossier `research/fulltext_dossiers/PMID42397075_partial_locators.md` and manifest `deepdive_manifests/PMID42397075.json`**

- `L10` > "neuron-targeted AAV9-hSynI-WWOX restoration effectively rescued neuronal functional phenotypes without correcting RG abnormalities"
- `L11` > "the infection with AAV9-WWOX of WOREE organoids did not affect the RGs, as appreciated by the absence of differentially expressed genes and cell-cycle abnormalities"
- `L12` > "this approach is constrained by promoter specificity, vector targeting efficiency, and the time-limited nature of corticogenesis as a window for intervention"
- `L29` > "neuron-specific restoration of WWOX was sufficient to reduce hyperexcitability to a level similar to the WT organoids" — ⚠️ **the WT-vs-treated bracket is absent from the panel; this is an interpretation of an untested comparison**
- `L25` (manifest, figure attestation) > "Neuron-targeted gene therapy affects cortical layer marker expression, with no effect on radial glia transcriptome"

**From `PMID 32581702` (Iacomino 2020) — manifest `deepdive_manifests/PMID32581702.json` and the timing audit**

- `L14` > "we found altered distribution of BrdU-positive cells in lde/lde cerebral walls, revealing delayed migration of late-born neurons"
- `L13` > "These results indicate that Wwox deficiency impairs prenatal neuronal migration which is required for normal cortical layer formation at birth in rats."

**From `analysis/wwox_developmental_timing_audit_20260920.md` (itself quoting the sources)**

- `L16` > "the expression of Wwox protein increased with age in whole brains and" *(rat, PND 5→21 — `PMID 31340538`)*
- `L22` > "were injected into the ICV region of Wwox-null mice **at birth (P0)**, to achieve widespread transduction of neurons throughout the brain."
- `L23` > "WWOX expression was lacking in non-neuronal cells of the brain such as oligodendrocytes of KO mice injected with either AAV-mWwox or AAV-hWWOX."
- `L24` > "**Wwox is not required for proliferation and migration of immature neurons**." *(`PMID 31340538` Discussion — the instrument-limited earlier conclusion, later refined)*

**LEGEND's own text, quoted as the object of this analysis**

- `L21` (`discovery_ledger_current.md`, quoting `PMID 35573960`) > "The ketogenic diet did not significantly improve seizures and was suspended."
- `L31` (`claim_registry_current.md`, `CLAIM 002` boundary, quoting `PMID 34268881`) > "recovered and layering improved in W-AAV COs **compared with WWOX-KO COs**, RNA levels did only partially"
- `L32` (same) > "prevents these changes **to some extent**"
- `L33` (`therapeutic_strategies_current.md`, `TX-007`) > "neuronal GT rescues excitability/function but does **NOT** repair the progenitor defect (radial glia/neurogenesis), largely prenatal/early-postnatal. The older the patient, the smaller the reversible fraction."
- `L34` (dossier `PMID34268881.md`, the dossier's own reading) > "an AAVS1-driven ubiquitous WWOX rescue produces a CTIP2 level significantly **above** wild type, while TBR1 and SATB2 show no significant WT-versus-rescue difference"
- `L39` (`tx007_monitor_update_20260921.md`) > "A sponsor's enrolment window is a commercial, regulatory and recruitment decision, not a biological finding."

### 7.4 Zero-class discipline, applied

- **No figure image was inspected in this session.** Every panel value used here is **quoted from a dossier's recorded figure attestation**, which is second-order twice over and is labelled as such wherever it appears.
- **Roman-type method words give admissible zeros; italic-class zeros are instrument readings.** The zeros asserted in §8 — *no post-P5 arm*, *no P0 arm in S8*, *no P4 arm*, *no migration endpoint in any treated animal* — are **structural zeros over LEGEND's own holdings** (the union of the paper registry, the receipt ledger and the manifest directory), not extractor counts, and are therefore admissible as method-level negatives.
- **`ns` and "no differentially expressed genes" are read as absence of detected difference, never as equivalence**, throughout.

---

## 8 · WHAT `CLAIM 003`'s UNREAD PRIMARY WOULD ADD, AND WHY ITS ABSENCE BITES **HERE**

**`PMID 33914858` — Repudi et al. 2021, *Brain* 144:3061–3077, "Neuronal deletion of Wwox, associated with WOREE syndrome, causes epilepsy and myelin defects" — is the primary of `CLAIM 003` (`consolidated baseline`) and has never been read.** Its state, as the JOIN of all three surfaces rather than any one of them:

| Surface | State |
|---|---|
| Paper registry | `PAPER 004`, **`Status: integrated`** — and there is a **duplicate record** (`CORPUS-STUB-087`, same DOI) awaiting merge, plus a recorded identifier ambiguity in which two registry records claim this PMID |
| Receipt ledger | 🔴 **No receipt exists. None has ever existed.** The 2026-08-09 reading was **suspended before any receipt was written** |
| Manifest directory | 🔴 **No manifest** — correctly, because there is no artefact to fingerprint from a completed read |
| Full-text queue | `FT-044`, **priority ALTA, open**, `pdf_only`, **sentinel `SUSPECT`** |
| Acquisition packet | Item **`A4`**, 🔴 **raised 2026-09-21 to the top of the mechanistic half**; *"no PMCID"*; routes remaining are **OUP institutional access and ILL** — both human-actionable only |
| ⚠️ **But NOT nothing** | **Partial rendered-page adjudications exist** (`CC-20260826-CLAIM003-01`, `CC-20260826-CLAIM037-01`), which read pages 1, 4, 5, 6 at 200–220 dpi and one page at 600 dpi. So `NO RECEIPT ≠ NOTHING HELD` — a fragment of this paper **has** been adjudicated, from the rendered page, never from the text layer |

**Why it is suspended, and why that matters to this file specifically.** Deterministic extraction returns *"Results were considered significant when P 5 0.05"* where the rendered page prints `P < 0.05`; **zero** occurrences of `<`, `>`, `≤`, `≥` against 14 of `P 5 0.0…`; `fitz`, `pdfplumber` and `pypdf` all agree on the wrong character, so cross-checking extractors does not detect it. 🔴 **This is a paper whose entire statistical apparatus is unreadable from its own text layer** — and its twin from the same lab and year, on a JATS surface, carries the identical sentence intact. The suspension is about the **surface**, not the paper.

### 8.1 What it would add to **this** question — four things, each load-bearing here

1. 🔴 **It would put the conditional-genetics result on a first-order footing, and that result is the entire foundation of "neuron-targeting is the right strategy."** LEGEND currently holds it **only through Obeid 2026's one-sentence summary** (`L26`): Nestin-Cre and Synapsin-Cre recapitulate the phenotype including the myelin defects; Olig2-Cre and GFAP-Cre produce no overt abnormality. **A result that parked a therapeutic hypothesis (`HYP-20260709-07`) and that justifies restricting the vector to neurons is currently resting on another paper's description of a third paper.** That is a standing `D-15` exposure, and it sits directly under the ceiling question: **if neuron-restriction is the right strategy, the progenitor non-correction is a rational design boundary; if it is not, the same observation is a coverage failure.** Those two readings recommend different vectors.
2. 🔴 **It is the only paper that could say whether the myelin defect has an oligodendrocyte-autonomous component — i.e. whether the myelin endpoint's ceiling is bounded by the vector's cell-type restriction.** The AAV arm that appears to agree with the genetics is **confounded by the authors' own admission** (`L27`) — the MBP-driven vector produced essentially no detectable WWOX, so its failure measures tropism, not relevance. **Only the conditional genetics carries this claim, and LEGEND has never read it.** `CLAIM 003`'s own evidence boundary already concedes that *non-cell-autonomous* describes **a component**, not the whole phenomenon, and that the authors' attribution of the residual gap to oligodendrocytes is their `IPOTESI`.
3. 🔴 **It is the one place an intervention arm and its age might be reported that LEGEND has not seen.** Packet `A4`'s own "what to look for" list asks, as item (5), for *any intervention arm and the age at which it was given*. **If this paper contains one, the four-day age axis of §3.2 is wrong and this file's central negative is wrong with it.** That is the sharpest reason it bites here and nowhere else: **it is the only unread source that could falsify the finding.**
4. **It carries the oligodendrocyte-lineage time course with precursor markers, the EM/g-ratio geometry, and the never-built-versus-built-and-lost distinction** — which is the difference between a myelin window that can still be entered and one that has closed. ⚠️ **And a correction while this is being written:** the orchestrator note prepended to [`wwox_myelin_oligodendrocyte_census_20260921.md`](wwox_myelin_oligodendrocyte_census_20260921.md) states that *"no g-ratio and no electron microscopy exist anywhere in this literature"*. **That is over-general.** The census's own §3 scopes its zeros correctly to *"the paper read"* (`PMID 31340538`), and **`PMID 34747138` contains both EM quantification and a g-ratio scatter** — the g-ratio is in fact the one myelin measure that **normalises** to wild type in treated animals, while unmyelinated-axon counts remain significantly **worse** than wild type. Recorded read-only; no edit made.

**What its absence does NOT do.** It does not put `CLAIM 003` in doubt, and it does not leave the cell-autonomy question open at the level of the field — the conditional alleles answer it. **The exposure is provenance, not substance**, with the single exception of item 3, which is substantive and unresolved.

---

## 9 · NEGATIVE RESULTS — explicit and prominent

🔴 **These are the load-bearing content of this file. Several are structural zeros over LEGEND's complete holdings and are the most reusable thing here.**

| # | Negative | Class |
|---|---|---|
| **N1** | 🔴 **No WWOX gene-therapy experiment in any living animal, anywhere in LEGEND's holdings, treats later than mouse P5.** | Structural zero over the registry ∪ receipt ledger ∪ manifest directory |
| **N2** | 🔴 **No experiment varies age at treatment outside P1–P5.** The single age-varying experiment (S8) spans four days at one dose and is **incompletely sampled**: no P0 arm, no P4 arm at all, long-term survival for P1 and P5 only, histology for P5 only. | Structural zero + panel-audited |
| **N3** | 🔴 **No migration, lamination or progenitor endpoint has ever been measured in a gene-therapy-treated ANIMAL.** The prenatal migration result is in **untreated** `lde/lde` rats; the P0-treated mice were never birth-dated or layer-stained. **The `TX-007` caveat's progenitor clause is measured only in organoids, and its age clause is measured nowhere.** | Structural zero |
| **N4** | 🔴 **The "efficacious window P0–P5" phrasing does not survive its own panel.** S8 *"does not contain a P0-treated group"* (`L35`); the P0 evidence is a different experiment in a different paper with a ~6-fold lower dose and a different construct. **`P0–P5` reads as a continuous validated interval what is a coarsely sampled set of points.** This was already corrected in `PAPER 011` on 2026-08-10 and the shorthand persists in derived files. | Corrected-record negative |
| **N5** | 🔴 **Myelin dose-response is shown three times and quantified zero times in treated animals.** Fig 6F, S7I (`L18`) and S8G are all representative imagery. The only MBP quantification (Fig 6E) contains **WT and KO only — no treated arm**. | Figure-attested (dossier), roman-class |
| **N6** | **The MBP-promoter vector failed AND produced essentially no detectable WWOX.** Its failure is a tropism measurement, not an oligodendrocyte negative (`L27`). **The oligodendrocyte question is not closed by this experiment.** | Authors' own hedge, panel-corroborated |
| **N7** | 🔴 **Radial glia: no differentially expressed genes and no cell-cycle change after AAV9-hSynI-WWOX in organoids (`L11`).** ⚠️ **Absence of detected difference, not equivalence**, from a vector designed not to reach that compartment, and the same figure's title says the vector **does** move cortical layer markers (`L25`). The authors read it as **safety**; it is simultaneously a **coverage boundary**. Both readings are in the source; neither may be dropped. | Measured null, scope-qualified |
| **N8** | **The low dose does not rescue survival.** Four doses over 6.6-fold: nothing at 4–8 × 10¹⁰, death at ~90 d at 1.23 × 10¹¹, plateau at 2.63 × 10¹¹. **"A lower, safer dose would still help" is refused by the data** for survival in this model. | Panel + text (`L17`), `CLAIM 011` flagged |
| **N9** | **LD vs HD differ 2.1-fold in dose and are `ns` in 7 of 8 measured vector-genome and mRNA comparisons**, yet produce opposite survival. **Any dose statement rests on the survival curve, not on a measured expression difference.** | Panel-attested, unresolved |
| **N10** | ⚠️ **"Behaviour normalised to WT" is contradicted by the paper's own panels** — open-field velocity, distance and rotarod each `*` against WT, in the direction of *more*. Only the four anxiety measures are genuinely `ns`. Eight comparisons, no declared multiplicity correction. | Text-vs-panel contradiction |
| **N11** | ⚠️ **The interictal-spike half of the hyperexcitability claim is not statistically supported**: panel 7C prints `0.2000`, `n = 5`, and the running text calls it significant. The SWD half is `p < 0.0001` with the WT-vs-treated comparison drawn and `ns`. | Text-vs-panel contradiction |
| **N12** | **A WWOX expression peak cannot anchor a window.** The only measured CNS time course shows Wwox **rising** PND 5→21 (`L16`); the one developmental primary is unobtainable; four secondary restatements of it disagree. **No reachable source reports an embryonic day for WWOX expression.** | Field-level zero, from the 2026-09-20 audit |
| **N13** | **Four symptomatic levers — vigabatrin, ACTH, CBD oil, ketogenic diet — all failed in one biallelic-null WOREE patient with first-day-of-life onset (`L21`).** `n = 1`, extreme early pole, **not a refutation**; it is the only test that exists. | Human `n = 1` negative |
| **N14** | 🔴 **No human age-at-treatment datum of any kind exists.** One `n`-of-1 at eight months, one month of follow-up, news-level, no peer-reviewed report at ≥3 months. | Structural zero |
| **N15** | ⚠️ **Even a correction present from before differentiation does not uniformly normalise cortical layering** — the AAVS1/UBP genomic rescue normalises TBR1 and SATB2 and **overshoots CTIP2** (`L34`), with the paper scoping its own recovery to the KO comparator (`L31`) and closing at *"to some extent"* (`L32`). **"Earlier is uniformly better" is not established for patterning endpoints.** | Panel-attested, dossier-derived |
| **N16** | **The one WT-vs-treated myelin comparison that was drawn is significant AGAINST the rescue** — ~26 unmyelinated axons/field in WT vs ~52 in treated, `**`. Where the rescue looks strongest (myelinated axons, CC1⁺, PDGFRα⁺) the WT-vs-treated bracket is **not drawn at all**. | Panel-attested, `CLAIM 004` boundary |

---

## 10 · INFORMATION GAIN

| Axis | Gain | One line |
|---|---|---|
| **Mechanistic graph** | ✅ **YES** | The onset windows of the WWOX phenotypes are **separable and measured** — migration prenatal, myelin postnatal-and-long, excitability with no structural deadline — so the mechanism graph now carries a **per-endpoint time axis** where it previously carried one undifferentiated "developmental" label. |
| **Therapeutic hypothesis** | ✅ **YES** | The `TX-007` window caveat splits into a **measured half** (a neuron-restricted vector does not act on radial glia — a coverage fact) and an **unmeasured half** (the age slope), which changes what the caveat licenses without changing the strategy. |
| **Experimental roadmap** | ✅ **YES** | The decisive missing experiment is named by the evidence itself and is **structurally blocked by the model**: the age question cannot be asked in an animal that dies at 3–4 weeks, so it requires a **hypomorphic/non-null model dosed post-onset**, plus the standing intermediate-dose arm between 1.23 and 2.63 × 10¹¹ vg. |
| **Genotype stratification** | ⚠️ **PARTIAL** | The ceiling is stated for the **null/null 56.8 %** as a per-endpoint profile, but every experiment is in a **systemic full null**, and a genotype with residual protein has a different — and plausibly higher — expected ceiling that **no experiment addresses**. |
| **Intervention ranking** | ❌ **NO — deliberately** | Nothing here re-ranks `TX-001`–`TX-007`, and the file's own finding (the age axis is unmeasured) is a reason **not** to move a ranking on it. |
| **Uncertainty** | ✅ **YES, the largest gain** | Three things previously carried as settled are shown to be unmeasured — the age slope, the reversibility of the migration defect, and the treated-animal myelin quantification — and one apparent field-level zero (*no EM or g-ratio anywhere*) is shown to be **over-general**, since `PMID 34747138` holds both. |

---

## 11 · DEFAULTS_TAKEN

1. **Scope of "every WWOX gene-therapy experiment LEGEND holds."** Took the union of the sources named in the brief **plus** `PMID 34268881`'s AAVS1 genomic rescue, which is gene addition by a non-viral-delivery route and bears directly on the window question. **Default: include it, labelled as not-AAV-delivered and as having no "age at treatment."**
2. **Dose in the S8 age series.** The S8 panel audit does not record a per-arm dose. **Default: take the running text's *"high-dose vector"* (`L01`) and label the constancy of dose across ages as text-derived, not panel-verified.** If the arms were not dose-matched, §3.2's already-weak age curve weakens further, never strengthens.
3. **Did NOT open a new full text**, though the brief permits one. The only reading that would materially change the answer is `PMID 33914858`, which **has no PMCID**, is `SUSPECT` on its text layer, and whose remaining routes (`A4`) are OUP institutional access and ILL — **human-actionable only.** No other candidate could change the age finding. **Default: declare the gap rather than substitute a reachable proxy for it.**
4. **Did not attempt retrieval of `PMID 33914858`** and wrote no receipt. Today's monitor file records `pubmed`, `pmc` and `europepmc` egress as blocked in this checkout, and `A4` records the remaining routes as human-only.
5. **Cross-species age mapping.** Used the **field convention** rodent ≈ P7 ↔ human term **only** to characterise the treated range as *perinatal*, never to name a human age. **LEGEND holds no receipt for any cross-species staging source**, so this is flagged as a convention, not a fact, and no number rests on it.
6. **`ns` and "no DEGs" read as absence of detected difference, never as equivalence**, throughout — including for the radial-glia null, which is the single most quotable negative in this file and the one most at risk of being over-read.
7. **Did not convert "not measured" into "not rescued"**, and did not convert "the defect is prenatal" into "gene therapy cannot help it." Both conversions are named explicitly in §4.2 so a later reader cannot make them silently.
8. **Provenance.** With zero first-order artefacts in this checkout, chose to **proceed on dossier and manifest surfaces with the second-order status declared per locator**, rather than either (a) asserting first-order provenance or (b) declining to answer. §7.1 states the consequence without softening.
9. **Two read-only observations recorded and NOT acted on**: the WPRE drift in `mechanism_intervention_map.md` (§2.2) and the over-general g-ratio/EM zero prepended to the myelin census (§8.1 item 4). **No canonical or derived file was edited.**

---

*Non-canonical analysis-layer file. `READ-ONLY` toward every canonical file and every ledger — no `BATCH_COMMIT`, no commit candidate, no receipt, no registry edit, no re-ranking of `TX-001`–`TX-007`, no trial proposed. Sources are LEGEND's own dossiers, deep-dive manifests, registries and ledgers; no external retrieval was performed and no new full text was opened. **Not medical advice and not a treatment recommendation.***
---

## APPEND-ONLY CORRECTION NOTE — 2026-09-28, `BATCH_20260928_005`, ACTOR_ID `scientist`

**Source:** `CC-20260921-TX007-CEILING-AND-DOSE-CONTROL-01` op `C3`, propagated by
`BATCH_20260928_005` under the operator's standing authorisation of 2026-09-28, in translation:
*“Proceed, I authorize you to improve whatever you find … the authorization also supersedes
things I did in the past.”* **Nothing above this line is altered.** Three records, in the order they
bear on this file's own conclusions.

**(i) §7.1's *«ZERO first-order artefacts exist in this checkout»* is SUPERSEDED for two PMIDs.**
Both artefacts are present in the root checkout and their sha256 was recomputed by this batch and is
**equal to the fingerprint the receipt ledger already carries**:
`files/fulltext/PMID42422765_Obeid2026_PMC_2026-09-27.xml`, sha256
`7bea83346b708e541d2c432e5da4029f69673e1abc3c6fe70926ad0e3ec2eef2`, and
`files/fulltext/PMID34747138_Repudi2021_PMC.xml`, sha256
`7da156e82cb7014f837d8c29374d888cb99ecc3268d1c383af2c3d0832b988bb`. Eight of this file's locators —
`L01`, `L02`, `L03`, `L04`, `L06`, `L07`, `L28`, `L30` — were re-matched **first-order** against the
articles on 2026-09-28. ⚠️ The supersession is **scoped to these two PMIDs**; §7.1's statement stands
for the other three gene-therapy sources it names, and no other quotation in this file is upgraded.

**(ii) `N2`'s panel sub-clause is CONTRADICTED by the body text — recorded, NOT adjudicated.**
`N2` states *«no P0 arm, no P4 arm at all»*, read off Figure S8. The Results text says the opposite:
*«we performed ICV injection of AAV9-hSynI-hWWOX in Wwox-null mice at daily intervals from P0 to P5,
with at least three littermates treated per time point»*, under a Methods heading *«ICV injection of
AAV particles into P0-P5 Wwox-null mice»*. So the body declares six daily arms with `n ≥ 3` each while
the dossier's S8 audit (`L35`, *«It does not contain a P0-treated group.»*) reads fewer. 🔴 **Neither
side is asserted as settled.** `N2`'s structural core — that nothing in either paper treats outside
P0–P5 — is CORROBORATED and is independent of which side is right, and the canonical ops this note
accompanies were written so that they do not depend on the adjudication either.

**(iii) `N4` is RE-AIMED, and this is the substantive correction.** *«P0–P5»* is **source-supported as
the interval that was tested** — the Results say *«at any time point between P0 and P5»* and the Methods
heading says `P0-P5` — so it is **not** the phrase that fails. ⚠️ The paper is not even self-consistent
on its lower bound: its **abstract** says *«efficacy was shown in an early postnatal therapeutic window
(P1–P5)»*. 🔴 **What has no source at all is the SLOPE**, and the authors decline it in their own
words: *«the inability to assess later intervention likely reflects a combination of model-specific
biological constraints and technical limitations, rather than a definitive boundary for therapeutic
responsiveness»*, and *«human patients with WWOX-related encephalopathies may exhibit different
developmental trajectories, disease kinetics, and therapeutic responsiveness, potentially allowing for
later intervention»*. Ops `C1` (`therapeutic_strategies_current.md`, `TX-007`) and `C2`
(`mechanism_intervention_map.md`) retire the slope and **keep the tested interval**, because deleting
the interval would discard a real bound. Every quotation above was re-verified first-hand against the
two fingerprinted artefacts by the propagating batch (producer ≠ verifier).

**Not medical advice.**

## Update 2026-11-21 (ADV-140, IT; the text above is kept as written)
Row GT-6 and quotation `L29` (the missing WT-versus-treated bracket) are confirmed and extended metric by metric. Fig. 6 of Steinberg 2026 (Brain, PMID 42397075) is the AAV9-SynapsinI-WWOX rescue experiment (infection at week 10, read at week 16), not a baseline comparison. What it prints: event rate falls to near zero in both genotypes (tests against untreated printed: MADE); amplitude and the active-region share of treated groups sit at or above wild type with no test printed against wild type (treated WOREE amplitude about 0.044 against 0.023 and active regions about 70 against 45 percent, bar readings; treated SCAR12 amplitude below wild type); the wild-type arm is untreated, so it is not vector-matched; the transduced fraction is not quantified in Fig. 6 itself; n is organoids and regions of interest, and the preprint pools two lines per genotype. 'WOREE about 3-fold SCAR12' (bars about 0.257 and 0.075 Hz) is NOT PRINTED as a comparison: no bracket between them. A sentence of the form 'restoration normalised hyperexcitability to wild type' should carry the above, not stand alone. Source: `../research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv140_aqeilan_fig6_sci_20261121/RESULT_ADV140_AQEILAN_FIG6_SCI_20261121.md`. No compound ranking changes.

## Update 2026-11-21, second line (ADV-142, IT; the text above is kept as written)
ADV-142 (baseline five-metric reading; AM = accepted manuscript, PP2 = bioRxiv preprint v2; every figure below is a bar reading, not a printed value). (1) A WOREE-against-SCAR12 test is printed for none of the five metrics at either age. Week 7 (cell-attached, spikes per neuron, AM Fig. 1D, groups are lines, units are neurons): wild type about 105, every mutant line about 330 to 370; 'similar hyperactivity' is VISUAL (the AM cites Fig. 1B(i) and Fig. 1C for it; the quantification is Fig. 1D). Week 16 (calcium imaging, the AAV9-EGFP arms of AM Fig. 6): event rate about 0.257 against 0.075 Hz (ratio about 3.4, no test printed), amplitude about 0.069 against 0.061, share of active regions 100 against 100 percent: the '3-fold' is event rate alone, and the share is at ceiling. (2) 'Similar at week 7, about 3-fold apart at week 16' is a statement across two assays, units, infection states and line groupings, NOT a time course: 350 spikes per neuron in 4 minutes is about 1.5 Hz per neuron, whereas the week-16 rate is 0.075 to 0.257 Hz per region, so the numbers are not on a comparable scale and are not a fall in activity with age; no held figure uses the same assay at both ages. (3) SCAR12 'similar to WT' for CTIP2 and SATB2 is a week-16 immunofluorescence statement with no mark; SATB2 fraction is reduced at week 7 (***), and the PP2 week-16 SATB2 mRNA is about 3.4 times wild type (bracketed); WOREE is low at both ages. (4) The large radial-glia expansion is in the WWOX-knockout line only (AM Fig. 2F: WOREE about +0.07 log2 against the text's 'prominent increase'); the week-7 SOX2-positive fraction is expanded in both patient-derived genotypes. (5) Only two genes differ between SCAR12 and WOREE neurons (PP2 EV9C); the early-neuron share is about 0.66 and 0.68 against about 0.33 for wild type. (6) Transduction: NeuN-positive WWOX-positive cells in PP2 EV10B, treated bars about 21 to 31 percent and control bars about 1 to 4 percent, pooled by genotype; the assignment of bars to genotypes rests on SCI's reading of the uncropped page, per-line values are not plotted, and the y axis says 'cells' where the legend says NeuN-positive cells. Competing explanations of the activity gap, as SCI tabulates them: B (immature neuronal state) is weakened for the WOREE-SCAR12 gap; D (inhibitory deficit) stays untestable (no interneuron cluster); E (vector or batch) is partly separated; G (a line effect, two lines pooled per genotype) and H (regular versus irregular transients) are new. No compound ranking changes and no lever is proposed. Source: `../research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv142_baseline_five_metric_sci_20261121/RESULT_ADV142_BASELINE_FIVE_METRIC_SCI_20261121.md`.

## Update 2026-11-21, third line (ADV CIRM monitor, IT; the text above is kept as written)
CIRM-reported programme update, 2026-11-21: IND reported cleared and study start-up reported initiated (sponsor text on a funder page); NOT a registry record, NOT an enrolment, NOT an outcome; ClinicalTrials.gov for MZ-9138 = 0, WOREE = natural history only (see `../research/drug_repurposing/clinical_census_20261020.md`, same date). The vector class named for that programme (AAV9, hSyn1 promoter, ICM injection) is the same class as the benchmark (Obeid 2026) and the organoid rescue (AAV9-SynapsinI): a class-level fact only; no inference on doses is drawn. No ranking changes.

Dated line 2026-11-21 (IT, ADV-156): POOLED-ONLY (ADV, from SCI's reading): the week-16 WOREE-over-SCAR12 contrast (printed pooled event-rate ratio about 3.4, no test printed) is carried as POOLED-ONLY: week-16 pooled; per-line ordering is unsupported at the one age with per-line data, week 7, where four lines lie within about 10 percent; the pooled gap is confounded with AAV9-EGFP exposure from week 10; the per-line week-16 table is not printed. No mechanism row and no circuit parameter may use a WOREE-specific rate until the per-line table exists. Sources: advisor_pilot_20261113/brainstorm_20261116/adv142_baseline_five_metric_sci_20261121/RESULT_ADV142_BASELINE_FIVE_METRIC_SCI_20261121.md and advisor_pilot_20261113/brainstorm_20261116/adv140_aqeilan_fig6_sci_20261121/RESULT_ADV140_AQEILAN_FIG6_SCI_20261121.md. The text above is unchanged.

*English renderings of repository quotations follow the wording recorded in the [original snapshot](https://github.com/marinomassimo-dot/legend-development/blob/97093724c6d8ecab0002e14512b21a4f5a9b3a3c/disease-models/wwox/analysis/tx007_window_and_ceiling_20260921.md).*
