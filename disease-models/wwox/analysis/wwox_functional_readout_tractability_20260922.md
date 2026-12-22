# Condition (d) adjudicated — is a WWOX functional readout impossible, or merely unnormalised?

> **Dated note 2026-12-19 (`BATCH_20261219_006`, ADV-727):** wherever this note states that WWOX's inhibition of GSK3β is «S9-independent», that phospho-S9 is unchanged by it, or that a phospho-S9 western would give a false negative, read the statement as withdrawn as worded: the source reports phospho-S9 unchanged only along a retinoic-acid time course in cells, and no experiment in it manipulates WWOX and reads S9. See `CLAIM 035` as rewritten on that date. The text below is left as written.
>
> **Dated note 2026-12-21 (ADV-800, from IT; the text below is left as written):** two statements are overstated. "No thermal-stability measurement exists" (the denominator paragraph, beginning "Below the blot floor") and "the three numbers nobody reports for any WWOX construct … nanoDSF/CD thermal midpoint" (the express-in-parallel step) hold for the SDR domain and full-length WWOX, not for WW-domain constructs. PMID 22634283 (McDonald 2012; receipt `FTR-20260811-22634283-02`) ran DSC on WW constructs: isolated WW1 and three point mutants (T<sub>m</sub> about 54 °C, the mutants within 1 °C of wild type, small peaks), isolated WW2 and three variants (T<sub>m</sub> about 61 °C for wild type, variants about 57 to 70.5 °C), and the wild-type WW1–WW2 tandem (one dominant peak near 57–58 °C, lying in WW2's range; no tandem T<sub>m</sub> in the held material). Depth: figures 6 and 7b of the held rasters, article body not held, values read off plotted axes at about ±0.5 °C and none printed by the paper (`ADV-798_result.md`). What stands: no thermal-stability measurement exists for the SDR domain or full-length WWOX, and none for any disease variant; "any SDR construct" or "full-length WWOX" is the correct scope. *Provenance correction, 2026-12-22 (`BATCH_20261222_003`, from IT):* where this says the article body of PMID 22634283 is not held, that was true of the undated filename only. The body is held as `files/fulltext/PMID22634283_McDonald2012_PMC_20261221.html` and the efetch XML beside it (saved 2026-12-21 23:49Z). Nothing stated above was re-checked against it by this correction.

**Actor:** Scientist D · **Date:** 2026-09-22 · **Node:** `MECHANISM_WWOX_SDR_FUNCTION_AND_MISSENSE_RESCUE`
**Status:** NON-CANONICAL analysis file. No `*_current.md`, registry, queue, ledger, receipt chain or state
manifest was read-modified-written. No `BATCH_COMMIT`. No git operation of any kind, not even read-only.
No external contact, no purchase, no order — every such action is parked `HUMAN_REQUIRED` (§8.3).
**Public edition. No individual-level record. Nothing here is medical advice**; no molecule, dose or route
for any person appears anywhere. This is the single file written.

**§7 (the prospective trace) was persisted to this path BEFORE any fetch or query**, and its predictions are
scored below unchanged. The stub is superseded by this file; the trace text is reproduced verbatim.

---

## 0 · Read depth, declared before any finding

| Source | Depth reached **by me, in this act** |
|---|---|
| `PMID 22193544` / `PMC3354054` — Wang H-Y … Chang N-S, *Cell Death Differ* 2012 | 🟢 **Body + full Materials and Methods fetched and read this session**, via PubMed/PMC. 🔴 **Figure panels and figure LEGENDS are ABSENT from the served surface** — every figure callout renders as a bare "As shown in,". So the *legend* side of the reconstructibility conflict is **repo-held attestation from the 2026-07-26 complete read, not verified by me.** Passage/section-depth targeted re-read of an already-complete-read paper — **no new receipt is claimed and none was written** |
| `PMID 21476439` — Sałuda-Gorgul / Bednarek 2011, the only WWOX enzymology paper | 🔴 **NOT READ, BY ANYONE HERE.** `PREMISE: UNREAD_PRIMARY`. Three independent PMC checks negative (Scientist A's attestation); publisher egress blocked |
| `PMID 29808465` — the only `Q230P` paper | 🔴 **NOT READ, BY ANYONE HERE.** `PREMISE: UNREAD_PRIMARY`. Both `Q230P` protein data points are abstract-depth |
| `PMID 25662954`, `41124647`, `19465938`, `42523332`, `34140629`, `27869163`, `38378758` | 🟡 **repo-held, other actors' attestations.** Cited as such, never as my reading |
| Repository baseline | 🟢 **Enumerated by LISTING then GREPPING.** `ls` over `disease-models/wwox/analysis/` (139 files); then `grep -rln` across the whole tree for `GSK3`, `22193544`, `21476439`, `L404`, `GS-1`, `dehydrogenase assay`, `specific activity`, `per µg`, `reaction volume`, `turbidity`, `MgCl`, `streptomycin`. Files opened in full or in the matched region: B's `q230p_minimum_discriminator_20260922.md` (incl. the **V8** correction, which the brief did not mention and which pre-empts part of Q1), Scientist A's `wwox_sdr_function_per_molecule_census_20260921.md` (Waves 1+2), the prior `function_per_molecule_assay_design_20260922.md`, `wwox_activity_sensor_census_20260921.md`, `recursive_reread_2_cdd2011_20260922.md`, `superior_node_search_20260922.md`, `CLAIM 035`, `CLAIM 016`, `paper_registry_current.md` PAPER 056 note, `discovery_ledger_current.md` L1593/L1597/L1690 |

*Article metadata and full text **retrieved from PubMed / PubMed Central**. Wang 2012: [DOI](https://doi.org/10.1038/cdd.2011.188).*

🔴 **Surface caveat (rule 5c/5d).** The served PMC text layer **deletes `µ`, Greek letters, italics, subscripts
and every figure callout**: `0.3g`, `25g/ml`, `MgCl`, `GSK3`. Every µ I restore below is a restoration, marked.
**No figure panel was inspected anywhere in this file, and no finding rests on one.** Three numerical defects I
report in §5 are read off this surface and are `SURFACE-BOUNDED` until the rendered page is checked — I say so
at each one, and for the one case where µ-deletion could explain the reading, I say that too.

---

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

**So the accurate scoring of (d) is four-way, and each part has a different answer:**

| | condition | status | who was right |
|---|---|---|---|
| **(d1)** | an assay exists that returns a **graded number** for a WWOX-dependent **catalytic** output, with a published protocol at defined masses | 🟢 **SATISFIED** (`PMID 22193544`) — with the titration panel's masses missing (§5) | the **census** |
| **(d2)** | that output is a **demonstrated physiological function of WWOX** | 🔴 **NOT SATISFIED, for any WWOX readout in existence.** WWOX has no assigned substrate and no validated physiological activity | **B** — and this is the part B is right about and the census understates |
| **(d3)** | normalisable **per folded monomer** | 🔴 **NOT SATISFIED — and not satisfiable in a patient cell at any price.** 🟡 **On a recombinant preparation: reachable, cheaply** (§4) | **split** |
| **(d4)** | normalisable **per total (or clarified-soluble) protein** | 🟢 **SATISFIABLE TODAY**, and never attempted for any WWOX allele | **neither said it** |

🎯 **The consequence that matters.** B's classification `CHAPERONE PROGRAM — MECHANISTIC QUALIFICATION`
**survives intact**, and B's reviewer already said why (V8): not because function cannot be measured, but
because **it has never been measured on this allele.** Nothing here licenses a screen, a compound, a
repurposing sweep or a de-conditioning of `TX-003` / `HYP-20260709-02`. What changes is the *instruction*:
B's absolute says **build a readout**; the corrected scoring says **run the one that exists, on the allele
nobody has tested, with a denominator nobody has ever supplied.** Those cost different amounts and land in
different decades.

⚠️ **Prior art, credited.** The reviewer's **V8** appended to B's own file already states that the absolute
*"does not survive the repository's own record"* and already flags the three bounds. My file does not
discover that; it **tests** the asymmetry V8 left explicitly untested, and it adds (d1)–(d4), the
saturation constraint, the sink constraint, and five Methods defects not held anywhere (§5).

---

## §2 · Q2 — THE SCORED INVENTORY

**Criteria.** **(1)** a *function*, not a binding proxy · **(2)** published protocol with **defined protein
amounts** · **(3)** discriminates **alleles** · **(4)** output **normalisable to the amount of protein
present**. `✅` met · `🟡` partly / with named added work · `🔴` failed.

🔴 **The rule enforced in every row: a BINDING signal is not CATALYSIS.** Pull-down, co-IP, FRET, NanoBRET,
NanoBiT, ITC and colocalisation are scored `🔴` on criterion 1 **by construction**, however elegant and
however quantitative, and are listed separately in §2.2 so they cannot drift back in as function.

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
| **A11** | **phospho-GSK3β-S9 immunoblot** — the field-standard "GSK3 activity" readout | 🔴 | — | — | — | 🔴 **WORSE THAN USELESS HERE and already on the record:** `CLAIM 035` establishes the inhibition is **S9-independent**, so pS9 is a **documented false-negative generator** for exactly this axis. Listed so it is never reached for by reflex |

### 2.2 · Interaction-based proxies — enumerated, and scored `🔴` on criterion 1 by construction

GST pull-down of GSK3β · reciprocal endogenous co-IP from mouse brain (the most *physiological* result in the
whole corpus, and still binding) · WWOX–POLE4, –TRAPPC6AΔ, –Zfra, –BRCA1, –MERIT40, –HYAL2/SMAD4 panels ·
time-lapse FRET of WWOX complexes · intramolecular WW↔SDR FRET (a **folding probe**, correctly classified in
2026-09-20) · NanoBiT split-luciferase and donor-saturation NanoBRET engagement (the prior
`function_per_molecule_assay_design_20260922.md` recommendation) · E2/NSYK micromolar binding · ITC/NMR on
WW fragments (residues 16–91; the field's only real biophysics, and it contains no SDR).

🔴 **Every one of these is an ENGAGEMENT-COMPETENCE readout. None is catalysis, and none may be reported as
SDR activity.** The prior Scientist D file already names its own ceiling in those words and I endorse it
without softening. The NanoBRET design remains the best **cellular** per-molecule instrument in this
repository; it is not a function assay and does not satisfy (d1).

### 2.3 · The passing rows, stated plainly

**Two rows pass criteria 1–3 and are conditional on 4: `A1` (GSK3β/Tau kinase inhibition) and `A2` (its GS-1
variant).** `A4` (WWOXtide) passes 1, 2 and 4 and is the calibrator, not a discriminator. Everything else
fails at least two criteria. **This is the entire inventory. There is no third route.**

---

## §3 · Q3 — THE ASYMMETRY, TESTED

**The proposition put to me:** *equal specific activity per µg is informative (the fold must be adequate);
reduced specific activity is ambiguous between fold and species composition.*

### 3.1 The algebra, written out

Let a preparation of a variant have total mass **M**, of which fraction **f** is competent in the assay, each
competent molecule contributing intrinsic activity **a**, at molecular mass **m**. Measured specific activity
**S = A/M = f·a/m**. Comparing variant to wild type:

**S_var / S_WT = (f_var · a_var) / (f_WT · a_WT)**

- **Reduced S is ambiguous.** `S_var < S_WT` is satisfied by *f* down, by *a* down, or by any product of the
  two. Nothing in the measurement separates them. 🟢 **The second half of the proposition is CORRECT and
  needs no qualification.**
- **Equal S is informative — but only conditionally.** `S_var = S_WT` gives `f_var·a_var = f_WT·a_WT`, hence
  `f_var = f_WT·(a_WT/a_var)`. To read that as *"the fold is adequate"* you must add **a_var ≤ a_WT**.

**🟢 VERDICT: the asymmetry HOLDS — and it holds for a reason stronger than the one offered.** What `S_var =
S_WT` establishes directly, with no added premise at all, is **function per unit mass is preserved** — and
that quantity *is* the thing condition (d) was asking for. The inference to *folding* is the weaker, derived
one. **A one-directional readout is still a readout, and this one points in the direction the therapeutic
question needs**: it is the direction that says *the protein you managed to make is working*.

### 3.2 🔴 Three conditions the proposition omits, and one of them nearly inverts it

**A1 · The assay must run SUB-SATURATING — and the primary's decisive panel did not.**
At enzyme excess, both wild type and a partially competent variant drive the output to zero, and equal output
means nothing. The paper's own wording is *"completely abolished in the presence of **excess** WWOX"* — read
verbatim by me this session. **Reconstructing the molar ratio from the paper's own arithmetic (§5.2): WWOX ≈
208 nM, GSK3β ≈ 31 nM, i.e. ≈ 6.7 : 1 molar excess.** So the single-point panel — the only one with stated
masses — sits **in the regime where the asymmetry does not work**, and the dose-response panel — the only one
in the right regime — **states no masses at all.** `INFERENZA`, resting on §5.2's volume derivation.
🎯 **This is the sharpest operational consequence in the file: the informative window is BELOW the published
operating point, at roughly 1:1 to 3:1, i.e. ≈ 0.05–0.15 µg GST-WWOX per reaction.**

**A2 · The non-competent fraction must be INERT — and for an INHIBITION readout that is not free.**
The algebra assumes misfolded molecules contribute mass to the denominator and nothing to the numerator.
For a readout whose positive direction is the **production** of a signal, that assumption is nearly automatic.
🔴 **This readout's positive direction is the DISAPPEARANCE of someone else's signal.** Any nonspecific sink —
an aggregate adsorbing GSK3β, Tau or ATP — **counterfeits inhibition**. A badly folded preparation could
therefore return *equal or greater* apparent specific activity, which attacks the **informative** direction,
not the ambiguous one. `PREMISE: INFERENZA` (general biochemistry; no WWOX measurement bears on it).
🟢 **Remedy, and it is cheap:** (i) clarify before assay — 0.22 µm filtration plus a hard spin, which
operationally redefines the denominator as **clarified soluble protein**; (ii) a **matched-mass GST-only**
arm, which the paper already runs; (iii) a **matched-mass `L404A`** arm, which the paper already runs and
which is the folded-but-docking-dead control the design needs.
🔴 **What the remedy does NOT do:** `L404A` is asserted folded on a **single-partner** c-Jun co-IP, which the
repository already flags as weak; and a folded control does not model a *misfolded* test article's sink
behaviour. Clarification is the load-bearing step, not the control.
🎯 **Restated as the correction condition (d) actually needs: criterion 4 does not require the folded fraction
to be COUNTED. It requires the non-competent fraction to be INERT — and inertness can be engineered by
removing aggregate rather than measured by quantifying it.** That is the sentence this repository did not have.

**A3 · The premise `a_var ≤ a_WT`.** A gain of intrinsic docking affinity is implausible for a core proline
substitution but is not excluded. `PREMISE: DEFAULT_FROM_TEXTBOOK` — **a research target, not a foundation.**
Consequence: equal S licenses *"function per unit mass preserved"* unconditionally, and *"the fold is
adequate"* only under A3.

### 3.3 The bound that no amount of normalisation removes

🔴 **The docking determinant is `L404`, inside 388–407, a linear motif near the C-terminus; `Δ389` abolishes
binding** — I read both statements in the body this session. A linear terminal motif **can be presented by a
poorly folded or GST-solubilised polypeptide.** Therefore:

> **What `A1`/`A2` is a ruler FOR:** global integrity sufficient to present a C-terminal linear motif, read
> in the **strong direction only**, on a defined mass of protein.
> **What it is NOT a ruler for:** the fold of the **SDR core, where `Q230` sits.** A normal reading is *not*
> evidence that the core is folded, and must never be reported as such.

That narrowing is the repository's own (`RT-MD-09`, V4) and I adopt it unchanged. The `GOR IV`-on-`1O9U`
interface model is a **prediction threaded onto a template, self-cited by the same group** — I read the
authors' own admission *"As the structure of WWOX is unknown"* — and nothing above rests on it.

### 3.4 Answer to Q3

> 🟢 **The asymmetry holds, and condition (d) is therefore PARTIALLY SATISFIABLE TODAY** — with three
> conditions the original statement omits: run **sub-saturating**; make the non-competent fraction **inert by
> clarification**, not merely assumed inert; and carry **`a_var ≤ a_WT`** as a tagged textbook premise.
> With those, `S_var = S_WT` on clarified-soluble µg is a genuine, publishable, one-directional result about
> **function per molecule**. Without them — and in particular at the primary's published ~6.7:1 excess —
> "equal specific activity" is **not** informative, and B's caution would have been vindicated for a reason
> B did not give.

⚠️ **`abundance rescue ≠ functional rescue` is untouched and is the reason this matters.** The asymmetry is a
statement about **numerator ÷ denominator**; the fallacy is a statement about the **denominator alone**. An
intervention that raises a band has still proved nothing — `TS20`/E1 (*"Stabilizing E1 mutant is not
sufficient to rescue the temperature-sensitive phenotype"*) against `NPC1` (inhibitor rescue **did** recover
activity, because there **was a validated functional readout**) is the repository's own argued pair, both
passage-depth, both `PREMISE: UNREAD_PRIMARY`. **The asymmetry does not weaken that rule; it is the first
instrument in this node that could ever test it.**

⚠️ **`P282A` (`rs3764340`) is used below in DIRECTION only, never magnitude.** 18 healthy homozygous
controls, null meta-analysis homozygous model, ClinVar Benign, `OVEREXPRESSION-ARTEFACT SUSPECT`. **It may
not anchor anything as a complete-loss control**, and it may not calibrate a scale. Its legitimate use is
narrow: *if* an assay cannot return "engagement-poor at normal protein level" for the one allele reported
stable-and-functionally-impaired, the assay is not sensitive to the lesion class. That is a go/no-go on the
**assay**, and it carries the artefact flag with it every time. **`Q230G` is excluded as a discriminator**
(glycine perturbs side chain and backbone at once) and appears nowhere in this file's designs.

---

## §4 · Q4 — RECOMBINANT vs PATIENT-CELL, AND THE CIRCLE

**The circle is real, and only on one side.**

**Patient fibroblasts.** You need protein to test protein, and the protein may not be there. `Q230P`'s single
protein datum is *"protein not detected"* on a Western blot — `PREMISE: UNREAD_PRIMARY`, abstract-depth, from
a body nobody here has opened. Below the blot floor, **every** WWOX readout returns the same number as a
complete null, and that number is uninformative. Worse, the denominator itself is unobtainable: no WWOX
targeted-MS absolute quantification exists, no thermal-stability measurement exists, and **nobody has ever
looked in the pellet for any WWOX allele**, so you cannot even state which pool a denominator would be
counting. 🔴 **Folded-monomer normalisation in a patient cell is not expensive. It is undefined.** B's
*"at any price"* is exactly right **about this half** and should be preserved as a statement about cells.

**Recombinant GST-WWOX-Q230P in BL21(DE3).** There is **no circle**, because **you make the protein.**
Expression is set by a T7 promoter, not by a human cell's quality control. The route is not hypothetical:
Wang 2012's Methods state that `ww1 (1–60)`, `ww2 (40–110)`, `ww (1–110)` and **`ADH (110–414)` — a construct
that CONTAINS residue 230 — were expressed as GST fusions and affinity-purified on glutathione beads**, and
the ADH matrix pulled down GSK3β while three other fragments and GST alone did not. **A third heterologous
WWOX expression exists** (`GST-SDR` fragment, `PMID 27869163`). "Never been expressed" is too strong;
**"never been purified to a stated yield, never been characterised"** is exact.

### What the recombinant route CAN answer about the patient allele

1. **Does the `Q230P` polypeptide partition soluble in a host with no mammalian quality control?** Soluble
   supernatant versus inclusion-body pellet, wild type and mutant side by side in one host. 🟢 **No mammalian
   experiment can do this**, because in a mammalian cell intrinsic folding failure and cellular clearance are
   entangled by construction.
2. **Does the soluble `Q230P` species inhibit GSK3β per µg as wild type does?** — the (d4) measurement.
3. **A real denominator, in three ascending tiers, all available on the bench:** total protein (today) →
   **clarified soluble protein** (one filter, one spin) → **monomeric species with a measured cooperative
   unfolding transition** (one analytical SEC run plus nanoDSF; standard instruments, days not years).
   🎯 **And the third tier closes the ambiguous direction**: collect the SEC monomer peak and assay *that*,
   and the denominator **is** monomer — so a *reduced* specific activity on a monomeric preparation with a
   wild-type-like cooperative Tm becomes a positive statement, **"folded and inert"**, instead of an
   ambiguity. **This is the cheapest route to criterion 4 as literally written, and this repository has never
   proposed it.** ⚠️ Residual: a molten globule can run as a monomer, and Tm equality is not structural
   identity — so the claim ceiling is *"monomeric, cooperatively folding, and inert"*, not *"natively folded"*.

### What the recombinant route CANNOT answer — and this is the hard part

1. 🔴 **Whether any `Q230P` protein exists in a patient's neurons.** That is set by human synthesis,
   co-translational folding, chaperone availability and clearance — **none of which exists in *E. coli***.
   A recombinant "active per µg" result is **fully compatible with a patient in whom there is no protein at
   all.** It does not answer "inert or absent"; it **relocates** the question from *inert?* to *present?*,
   and leaves the second entirely open. Anyone who reads it as a rescue signal has made the abundance error
   in a new costume.
2. 🔴 **Whether the SDR core is folded.** §3.3. A terminal linear motif presented on a GST fusion is not a
   core-fold report — and GST is itself a solubilising partner, which is precisely the confound.
3. 🔴 **Whether bacterial folding predicts neuronal folding.** No human chaperones, no Golgi, no PTMs.
   A `Q230P` that partitions soluble in *E. coli* has **not** been shown to fold in a neuron. It is a
   **prior**, at best.
4. 🔴 **Whether GSK3β inhibition is a physiological WWOX function** — (d2), unsatisfied for every WWOX readout.
5. 🔴 **Anything about neurons, myelination, the developmental window, seizures, clinical course, or therapy.**

> **Stated as hard as it goes:** *the recombinant route answers a question about a POLYPEPTIDE. The patient
> question is about a PROTEIN POPULATION IN A CELL. They share a sequence and nothing else, and the bridge
> between them does not exist in this literature.* The recombinant route's honest value is that it converts
> an unanswerable question into a **bounded** one, and supplies the first denominator WWOX has ever had.

---

## §5 · Q5 — THE RECONSTRUCTIBILITY COST, QUANTIFIED

The repository holds (`discovery_ledger_current.md:1597`; `paper_registry_current.md:6625`) that the kinase
assay's conditions are *"non ricostruibili univocamente — 0.3 vs 0.2 µg di GST-WWOX, 25 µg/ml vs 0.5 µg di
Tau, 30 °C/20 min vs 20 °C/10 min fra Methods, Results e legenda."* **I read Methods and Results myself this
session; the LEGEND side is repo-held attestation and I did not verify it** (figure legends absent from the
served surface). Taking each axis:

### 5.1 The axes, priced

| Axis | Spread | What it costs | Fatal? |
|---|---|---|---|
| GST-WWOX **0.3 vs 0.2 µg** | **1.5×** | Nothing, in the right design. In a ≥5-point titration it is **one point on a curve** | 🟢 no |
| **30 °C/20 min vs 20 °C/10 min** | Q₁₀ ≈ 2–3 per 10 °C ⇒ ~2–3× slower, times half the duration ⇒ **≈ 4–6× less product** (`PREMISE: DEFAULT_FROM_TEXTBOOK` — a generic Q₁₀, not measured for this enzyme) | This is the axis that decides **whether you land in the linear range**. Costs one bracketing run | 🟡 costly |
| **Tau 25 µg/ml vs 0.5 µg** | 🎯 **NOT A CONTRADICTION — see §5.2** | Resolves, and pays a dividend | 🟢 no |

### 5.2 🎯 The "irreconcilable" Tau axis is an underdetermined equation with exactly one solution

The two figures are in **different dimensions** — a concentration and a mass — so they cannot contradict.
They constrain a missing variable: **V = 0.5 µg ÷ 25 µg/ml = 20 µl.** The Methods never state a reaction
volume anywhere (I checked the whole section), and **20 µl is an entirely ordinary kinase-assay
pre-incubation volume.** The Methods also say the reaction is started *"by the addition of an equal volume of
2X reaction buffer"* ⇒ **final volume 40 µl**, with masses unchanged. The system is **self-consistent and
fully determined.**

**What that buys — the paper's molar stoichiometry, recovered for the first time:**

| Component | Mass stated | in 20 µl | M_r used | Concentration | Molar ratio to GSK3β |
|---|---|---|---|---|---|
| GST–WWOX | 0.3 µg | 15 µg/ml | ≈72 kDa (GST 26 + WWOX 46, the paper's own 46 kDa) | **≈ 208 nM** | **≈ 6.7 : 1** |
| His-GSK3β | 30 ng | 1.5 µg/ml | ≈48 kDa | **≈ 31 nM** | 1 |
| His-Tau | 0.5 µg | 25 µg/ml | ≈46 kDa ⚠️ **isoform never stated** | **≈ 543 nM** | ≈ 17 : 1 |

🔴 **Classification: `INFERENZA`, not `DATO`.** It rests on one named premise — **that the Results' "0.5 µg"
and the Methods' "25 µg/ml" describe the same reaction.** If they describe different panels (plausible: the
repo-held legend carries *0.2 µg* and *20 °C/10 min*, which may be a second, different reaction), the
derivation collapses. **Falsifiable in one minute by anyone holding the figure legends:** the legend's
numbers should reconcile at 20 µl too, or name their own volume. `RT-D-03`.

### 5.3 🔴 Three further defects, found by reading, held NOWHERE in this repository

I grepped the whole tree for `20 mM ATP`, `MgCl`, `ATP cocktail`, `free Mg`, `streptomycin` and
`reaction volume`: **zero hits each.** These are new.

1. 🔴 **The ATP : Mg²⁺ ratio is inverted and the reaction as written cannot run.** Methods, verbatim from the
   served surface: *"ATP cocktail (20 mM ATP and 1 mM MgCl[₂])"*. A kinase turns over **Mg·ATP**; at 20 mM ATP
   against 1 mM Mg²⁺ the free Mg²⁺ is effectively zero and essentially no Mg·ATP complex exists. Either the
   two numbers are **transposed** (20 mM MgCl₂ / 1 mM ATP would be unremarkable) or a unit is wrong.
   **This axis is NOT within an order of magnitude and NOT resolvable by bracketing** — it requires deciding
   which number is wrong, and the only safe resolution is to discard both and set them from first principles
   (Mg²⁺ ≥ 2× ATP; ATP at or above K_m). `SURFACE-BOUNDED`: subscripts are stripped by this extractor, but
   **digits and units are not**, and no plausible µ- or subscript-deletion produces this reading.
2. 🔴 **The order of addition conflicts between Methods and Results, and it is mechanistically load-bearing.**
   Results: GST-WWOX and GSK3β *"were incubated in reaction buffer for 30 min **before adding** 0.5 µg His-Tau
   protein and a [γ-³²P] ATP cocktail."* Methods: *"The purified recombinant GSK3[β] protein was
   pre-incubated with WT or mutant GST–WWOX **and** 25 [µ]g/ml His-Tau for 30 min."* **In one, WWOX gets a
   30-minute head start on an empty kinase; in the other, WWOX and Tau are presented together.** If WWOX and
   Tau compete for the same kinase surface — which is what an Axin-like docking-groove mechanism implies —
   **the two protocols can give different answers with identical reagents.** This axis is not recorded anywhere
   in this repository and it is more consequential than the 1.5× mass spread.
3. ⚠️ **A calibration datum on the Methods' numerical reliability:** the culture medium is described as
   supplemented with *"100 mg/ml streptomycin"* — **1000× the standard 100 µg/ml**, a concentration that is
   neither used nor practical. 🔴 `SURFACE-BOUNDED`, and I state the one thing that would excuse it and does
   not: this extractor deletes `µ` and would have rendered `µg/ml` as `g/ml`, **not** as `mg/ml`. It does not
   bear on the kinase assay. It bears on whether an unstated number in this Methods section may be inferred by
   assuming care. **It may not.**

### 5.4 Verdict on Q5

> ## 🟡 **COSTLY, NOT FATAL — and the cost is paid in exactly the currency the asymmetry needs.**

**Because §3.2/A1 requires a sub-saturating regime, the dose-response curve must be re-derived in any case,
whether or not the published conditions are unique.** The published numbers therefore function as a
**starting bracket, not a protocol** — and a bracket is all a bracket needs to be. Quantified:

- **One additional titration** per construct (5–8 points), replacing the single published operating point.
  On a continuous peptide-substrate format that is **one plate and one afternoon**, not a redevelopment.
- **One Mg·ATP redetermination** — set from first principles, not from the paper (§5.3 item 1).
- **One decision on order of addition, run BOTH ways in the pilot** (§5.3 item 2), because the conflict is
  free to resolve empirically and expensive to resolve by argument.
- **Reaction volume: recovered, not missing** (§5.2), at `INFERENZA` grade with a one-minute falsifier.

🔴 **It becomes FATAL in exactly one use:** an attempt to reproduce a single published point and claim
concordance or discordance with it. **Nobody should attempt that, and this file recommends against it by
name.** A ratio measured within one plate, against controls on that same plate, is immune to every axis above
— which is the general principle and the reason the design in §6 is built as a within-plate comparison.

---

## §6 · ONE COMPRESSED EXPERIMENT

> ## **A mass-matched, sub-saturating GSK3β-inhibition titration of recombinant GST-WWOX `WT` / `Q230P` / `L404A` / `GST`, with the denominator defined as CLARIFIED SOLUBLE protein and, on the same preparations, the SEC monomer peak assayed separately.**

**Why this one.** It is the only design that runs the readout that already passes criteria 1–3 (`A1`/`A2`),
on the allele nobody has tested, in the regime where the asymmetry is informative, with a denominator that
ascends from total → clarified-soluble → monomeric-with-a-Tm — **and it is the only route in this node where
the circularity of Q4 does not apply, because the protein is made rather than found.**

**The design, compressed.**
1. **Express in parallel** in BL21(DE3), one induction, one buffer, four constructs × two spans: full-length
   WWOX (the construct with the published readout) and `ADH (110–414)` (which contains residue 230 **and** the
   388–407 motif, and which is the construct the paper showed pulls down GSK3β). Alleles: `WT`, **`Q230P`**,
   `L404A` (folded, docking-dead), `GST` alone (the matched-mass sink control).
   ⚠️ `P282A` (`rs3764340`) may appear **only** as a direction-only assay-sensitivity check, never as a
   complete-loss anchor and never to set a scale. `Q230G` is excluded entirely.
2. **Report the three numbers nobody reports for any WWOX construct:** soluble yield per litre, SEC monomer
   fraction, nanoDSF/CD thermal midpoint — *plus* the soluble-versus-inclusion-body partition, which is by
   itself the intrinsic-folding datum no mammalian experiment can produce.
3. **Clarify** (0.22 µm + hard spin) and **quantify twice** — A₂₈₀ and Coomassie densitometry against BSA —
   because a preparation carrying aggregate misreports A₂₈₀ and the denominator is the whole point.
4. **Titrate, sub-saturating:** ≥5 masses spanning **0.01–0.3 µg** per reaction against fixed GSK3β (30 ng)
   and fixed substrate, at 30 °C, in the 20 µl / 40 µl volumes derived in §5.2, with **Mg²⁺ set ≥ 2× ATP from
   first principles** and the order of addition run **both ways** in the pilot.
   Substrate: **GS-1 peptide as primary** (continuous, quantitative, rate-per-µg is its native output) with a
   **Tau S396/S404 arm** retained as the disease-relevant, historically-anchored comparator.
5. **Scale every plate with WWOXtide³⁸⁸⁻⁴⁰⁷ at a known molar concentration** — the one calibrator with no
   folding ambiguity — so plates are comparable in absolute terms.
6. **Then assay the collected SEC monomer peak.** This is the step that converts the ambiguous direction into
   an informative one: reduced activity on monomeric protein with a WT-like cooperative Tm reads
   **"folded and inert"**, not "ambiguous".

**Read-out logic, fixed in advance.**
- `Q230P` **equal specific activity** on clarified-soluble µg, at matched mass, with `GST` and `L404A` flat ⇒
  **function per unit mass preserved**; and, under `a_var ≤ a_WT`, global integrity sufficient to present the
  motif. **It does NOT say the SDR core is folded** (§3.3), and it says **nothing** about a patient's cells.
- `Q230P` **reduced** specific activity on *total or clarified-soluble* protein ⇒ **ambiguous**, by §3.1 — and
  reported as ambiguous, not as loss.
- `Q230P` reduced on the **monomer peak, with WT-like cooperative Tm** ⇒ **"folded and inert"** — the only
  positive evidence for that state this node can currently generate.
- `Q230P` **partitions to inclusion bodies with no soluble monomer** ⇒ **absent, not inert**, and the activity
  question does not arise. Report it as absent; do not score it as a negative.

**Cost class.** 🟢 **Modest — the repository's tier (c): standard molecular biology, a plate reader, one
analytical SEC run, one nanoDSF run.** No new technology, no library, no animal, no purchase decision inside
this file. Bench-weeks. It is **not** the tier-(d) de-orphanisation programme (`T1`/candidate D), which
remains a research programme and an Operator decision — and this design deliberately **does not require a
substrate for WWOX's own catalysis**, which is why it is affordable and why it sidesteps the 2011 paper's
unresolved reaction direction entirely.

**What it CANNOT settle — stated at least as prominently as what it can.**
Whether `Q230P` protein exists in a patient's neurons. Whether the **SDR core** is folded. Whether bacterial
folding predicts neuronal folding. Whether GSK3β inhibition is a **physiological** WWOX function — it is not
established to be one, and `CLAIM 035` itself is `in observation` on two sources. Whether any intervention
would raise the protein, and whether raising it would restore anything — **`abundance rescue ≠ functional
rescue` is not touched by this experiment and is not weakened by it.** Anything about neurons, myelination,
the developmental window, seizures, clinical course or therapy. And on the insolubility branch the
repository's standing verdict is unchanged and unsoftened: **a non-allele-specific WWOX boost is actively
dangerous**, because it adds substrate to an aggregating species.

---

## §7 · THE TRACE — persisted before any search, now scored

*Reproduced verbatim from the stub written to this path before the first fetch or query.*

### OBSERVATION
Two statements in this repository describe the same object and cannot both be exactly right.
`q230p_minimum_discriminator_20260922.md:667` (Scientist B): condition **(d) a functional readout exists** is
*"NOT SATISFIED — TODAY, FOR ANY WWOX ALLELE, AT ANY PRICE."*
`wwox_sdr_function_per_molecule_census_20260921.md:91` (Scientist A): the GSK3β/Tau readout *"passes criteria
1–3; conditional on 4 — only in a purified format with activity normalised to folded monomer, which nobody
has run."* One is an impossibility claim; the other names a single missing normalisation. An impossibility
claim and a to-do list are different epistemic objects.

### DIVERGE — four readings held open before choosing
**D1** B is right: "functional readout" means *demonstrated physiological function*, which WWOX has in no
assay, so no price buys one. · **D2** A is right: the assay exists and one normalisation is missing; that step
has a price. · **D3** Both are right about different objects — "readout" is doing two jobs (an assay that
returns a number vs. a validated report on physiology). · **D4** Both are wrong — the assay exists AND
normalisation is not the binding constraint; something upstream is.

### CONNECT
The general enzymology inequality: with total protein as denominator, measured specific activity = true
specific activity of the folded species × folded fraction. Unfolded molecules contribute mass and not
activity, so **measured specific activity is a LOWER BOUND** — an inequality, and inequalities are
one-directional. The repository already reasons in this shape: `abundance rescue != functional rescue` is the
same asymmetry pointed the other way.

### HYPOTHESIS
Condition (d) is **not binary**. (d1) an assay returning a graded number for a WWOX-dependent biochemical
output at defined masses; (d2) that output is a demonstrated physiological function; (d3) normalisable per
folded monomer; (d4) normalisable per total protein. H: (d1) SATISFIED, (d2) NOT, (d3) NOT, (d4) SATISFIABLE
TODAY — and with (d4) alone the inference is **asymmetric**, not absent.

### PREDICTION
**P1.** Wang 2011 contains ≥1 comparison of WT vs mutant GST-WWOX **at the same stated protein input**. If
not, criterion 3 is not demonstrated even in the primary and D1/D4 gain against D2.
**P2.** No WWOX measurement anywhere in this repository is expressed as **activity per unit protein**.
**P3.** Every axis of the reconstructibility ambiguity is **within one order of magnitude**, so it rescales
absolute specific activity but cannot invert a within-plate ratio ⇒ COSTLY, not FATAL.

### DISCRIMINATOR
Does a published protocol exist that (i) uses defined masses of purified WWOX protein, (ii) returns a graded
biochemical output, (iii) compares ≥2 WWOX sequence variants? All three ⇒ B's *"at any price"* is refuted and
the census's conditional is the better description. (iii) fails ⇒ B is right for a reason B did not give.
🔴 A **binding** result satisfies none of these.

### What I expected to be WRONG about
*"I expect P1 to be the one that hurts. The primary's mutant arms are described in the repository by EFFECT
and never by INPUT MASS, which is the shape of a record whose mass-matching was never stated."*

### RESULTS, scored

| # | Outcome | Evidence |
|---|---|---|
| **P1** | 🟡 **PARTIALLY SUPPORTED, and the doubt I flagged in advance was the right doubt** | Methods, verbatim: *"The purified recombinant GSK3[β] protein was pre-incubated with **WT or mutant** GST–WWOX and 25 [µ]g/ml His-Tau for 30 min"* — **one protocol sentence covering both arms**, which is the strongest available evidence of matched input. 🔴 **But that sentence states NO mass**, the mass (*0.3 µg*) appears only in the Results' single-point narration, and **no gel-verified input equivalence is reported anywhere.** So allele discrimination is demonstrated **by protocol construction, not by a reported matched-input measurement** |
| **P2** | 🟡 **SUBSTANTIVELY SUPPORTED, LITERALLY REFUTED — and I report the refutation** | `grep -rin "specific activity\|per µg\|U/mg\|nmol/min/mg"` returns hits, so the literal "zero instances" is wrong. **But every WWOX hit is DESIGN LANGUAGE** — proposals in `wwox_sdr_function_per_molecule_census`, `q230p_direct_discriminator`, `full_text_queue`, and B's own V8. The only measured specific activity in the corpus is **GSK3β's, not WWOX's** (`discovery_ledger:1696`, β1 234.5±7.8 vs β2 246.5±2.4 nmol/min/mg on pGS-2). 🟢 **No WWOX measurement, for any allele, has ever been expressed as activity per unit protein.** The substantive prediction holds |
| **P3** | 🔴 **REFUTED on one axis, and the refutation is the most useful result in §5** | The mass axis (1.5×) and the temperature/time axis (~4–6×) are within an order of magnitude as predicted. **The Tau axis is not an axis at all** — different dimensions, an underdetermined equation, one solution, V = 20 µl (§5.2). **And I found a NEW axis I had not modelled and which is NOT within an order of magnitude: ATP 20 mM against MgCl₂ 1 mM**, which cannot be bracketed and must be replaced from first principles (§5.3). 🟢 **The verdict COSTLY-not-FATAL survives, but by a different route than the one I predicted** — not because every axis is small, but because a **within-plate ratio is immune to all of them** and the sub-saturating requirement forces re-derivation regardless |

**🔵 A refuted prediction is a good outcome, and P3 is the one that earned its keep.** Had it been supported
as written, I would have concluded the published conditions are a usable protocol. They are not. They are a
bracket, and one of their numbers is unusable as printed.

### GRADE of the trace
**INFORMATION GAIN: HIGH.** The DISCRIMINATOR resolved cleanly — (i) ✅ partly, (ii) ✅, (iii) ✅ — so **D2 is
closest and D1 survives only as (d2)**; D3 is vindicated as the *diagnosis* (the word "readout" was doing two
jobs) and D4 is **partly vindicated in a way I did not anticipate**: a constraint upstream of normalisation
does exist, and it is **saturation** (§3.2/A1), not attribution.

### EXPERIMENT
§6, and it is the direct consequence of A1 + A2 + the SEC-monomer step, none of which existed before the trace
was scored.

---

## §8 · `REVIVAL_TRIGGER`s and `COULD NOT ESTABLISH`

### 8.1 `REVIVAL_TRIGGER`s — nothing here dies in silence

| ID | what is rejected / narrowed / cut | what would revive or overturn it |
|---|---|---|
| `RT-D-01` | **`A3` microtubule-assembly turbidimetry, rejected for missense work** (light scattering cannot be pointed at an allele suspected of aggregating) | A demonstration that GST-WWOX preparations of the relevant alleles show **no 350 nm scatter above buffer** in the absence of tubulin, at assay mass. One blank cuvette per construct retires this rejection |
| `RT-D-02` | **`A5` steroid-dehydrogenase assay, failing criteria 2/3/4** | The **body** of `PMID 21476439` — specifically whether the fusion proteins were purified, what negative-control lysate was used, and whether any catalytically-dead mutant was run. If a purified format with a dead-triad control exists in that Methods section, A5 moves from "fails 2" to "passes 2" in one reading. `HUMAN_REQUIRED` acquisition |
| `RT-D-03` | **The V = 20 µl derivation (§5.2), held at `INFERENZA`** | 🔴 The figure legends. If the legend's *0.2 µg GST-WWOX* reconciles at 20 µl, the derivation is corroborated; if the legend names its own, different volume, **the derivation is refuted and the two Tau figures do describe different reactions** — which would restore the repository's original "irreconcilable" reading. **One minute's work for anyone holding the legends** |
| `RT-D-04` | **`A2`/GS-1 preferred over `A1`/Tau as primary substrate** | Evidence that WWOX's inhibition is **substrate-selective** in a way that spares GS-1 — which the repository's own Suppl. Fig C datum (≈82 % GS-1 inhibition) currently argues against, and on which `DIS-009` already turns. If selectivity is re-established, Tau returns as primary |
| `RT-D-05` | **The claim that equal specific activity is informative (§3.4)** | 🔴 A demonstration that a **misfolded GST-WWOX preparation suppresses GSK3β output nonspecifically at assay mass** — i.e. that the aggregate is a sink. That refutes A2's remedy and inverts the asymmetry for this readout class. **The cheapest thing that could kill the central claim of this file**, and it is one heat-denatured control per plate |
| `RT-D-06` | **`P282A` refused as a scale anchor** (`rs3764340`, 18 healthy homozygotes, null homozygous model, ClinVar Benign, `OVEREXPRESSION-ARTEFACT SUSPECT`) | Nothing short of an endogenous-level, non-overexpression measurement in a relevant cell type. **Direction only, never magnitude** — and this trigger is deliberately hard to pull |
| `RT-D-07` | **The recombinant route declared non-circular (§4)** | Evidence that `Q230P` fails to express **even in *E. coli*** — which would mean the lesion is co-translational and the "you make the protein" premise fails at its first step. This is a real possibility and the experiment's own step 2 tests it |
| `RT-D-08` | **The narrowing "A1 is not a ruler for the SDR core"** (§3.3) | A measurement of whether presenting aa 388–407 **requires** the SDR core fold — e.g. an isolated 388–407-bearing minimal fragment retaining GSK3β binding. Until then the narrowing stands, and the repository's `RT-MD-09` says the same |

### 8.2 `COULD NOT ESTABLISH`

- 🔴 **Whether `L404A` was loaded at the same mass as `WT`.** Not stated. P1 is partial for this reason.
- 🔴 **The dose-response panel's masses.** Absent from the served body; possibly in the legend, which I could
  not see. **This is the panel the whole per-molecule argument needs.**
- 🔴 **The Tau isoform** used (2N4R? 0N4R? a fragment?). Never stated. The molar figures in §5.2 carry it.
- 🔴 **Whether the ATP/Mg figures are transposed or mis-united.** Undecidable from the text.
- 🔴 **Whether `Q230P` protein exists at all in any cell.** `PREMISE: UNREAD_PRIMARY` — the only `Q230P` paper
  has never been read by anyone here, and the pellet has never been examined for any WWOX allele.
- 🔴 **Any Km, kcat or absolute activity for WWOX.** None exists for any allele in any format.
- 🔴 **Whether the 2011 enzymology used purified or crude protein.** `PREMISE: UNREAD_PRIMARY`.
- ⚠️ **Query censuses run this session, reported as queries and NOT as biological zeros.** `WWOX recombinant
  purified protein activity assay specific activity` → `total_count: 0`; `WWOX kinase assay GSK3 inhibition in
  vitro recombinant` → `total_count: 0`. 🔴 **Both are artifacts and I say so rather than using them:** the
  translator expanded *recombinant* to include `"f8 protein human"[Supplementary Concept]` — a **wrong-MeSH
  expansion**, one of the eight established failure modes — and a 6–7 term `AND` chain collapses to zero on
  its own. `WWOX missense variant functional assay` → **6 records**, all already held (`41124647`, `29808465`,
  `29481666`, and three pre-2004 papers) — ⚠️ **and the `date_from=2023` filter was silently ignored**, since
  2001–2003 records were returned. **No absence in this file rests on any of these.** Every negative above
  rests on a READ or on a repository enumeration.

### 8.3 `HUMAN_REQUIRED` — parked, not performed

No external contact was made and none is made by this file. Four items are for a human: **(i)** acquisition of
`PMID 21476439` (body, Methods, Km table) — the corresponding author is reachable and the contact address is
**deliberately not reproduced in this public edition**; **(ii)** acquisition of the `PMID 29808465` body;
**(iii)** retrieval of `PMID 22193544`'s **figure legends** at rendered-page resolution, which alone would
close `RT-D-03`, the dose-response masses and the `L404A` input question; **(iv)** any decision to commission
bench work. **Nothing above is a purchase, an order or a recommendation to contact anyone.**

---

## §9 · SELF-GRADE

| Dimension | Grade | Honest reasoning |
|---|---|---|
| **Adjudication of Q1** | **A−** | The four-way decomposition is the right instrument and it resolves the contradiction without softening either party. 🔴 **Minus because the reviewer's V8, appended to B's own file, already reached half of this**, and I would not have known that had I not enumerated before reading. I credit it rather than re-deriving it |
| **Q2 inventory** | **B+** | 11 output rows + 10 named proxies, with binding held out by construction. `A3`'s disqualification (light scattering cannot be pointed at an aggregating allele) and `A4`'s promotion to calibrator are both new. 🔴 **Minus: three rows rest on other actors' attestations at abstract depth, and `A5` — the only true WWOX catalysis — is scored on an abstract nobody here has gone past** |
| **Q3, the crux** | **A−** | The asymmetry was **tested and survived**, but not unchanged: the saturation condition, the sink condition and the tagged textbook premise are three real additions, and the sink condition nearly inverts the proposition for this readout class. The reformulation — *criterion 4 requires the non-competent fraction to be INERT, not COUNTED* — is the file's best sentence. 🔴 **Minus: the sink argument is `PREMISE: INFERENZA` from general biochemistry with no WWOX measurement behind it, and I wrote its own falsifier (`RT-D-05`) rather than testing it** |
| **Q4 hardness** | **A** | The circle is real on one side and absent on the other, and I said the uncomfortable half plainly: a recombinant "active per µg" is **fully compatible with a patient in whom no protein exists**. The three-tier denominator and the SEC-monomer step are new to this repository |
| **Q5 quantification** | **A** | Three defects found by reading that are held nowhere (`ATP:Mg`, order of addition, the streptomycin calibration), and the "irreconcilable" Tau axis resolved into a **recovered reaction volume** with molar stoichiometry — which then drove §3.2's saturation finding. 🔴 **Minus: the legend side is repo-held and unverified by me, so half the original conflict is still second-hand** |
| **Discipline** | **B+** | Trace persisted first and scored unchanged, **P3 refuted and reported as the most useful result**, P2 literally refuted and reported. Baseline enumerated by LISTING then GREPPING. No canonical file, registry, queue, ledger, receipt or state manifest touched; no git; no external contact. 🔴 **Minus: I read one primary body and nothing else this session**; six of my sources are other actors' attestations, two of the load-bearing primaries are unread by anyone, and **no figure panel was inspected anywhere** |
| **Overall** | **A−** | The contradiction is resolved, the asymmetry is tested rather than accepted and survives in modified form, and one experiment is specified at a cost class that does not require a research programme. **Nothing is graded F.** The file's weakest joint is that its central positive claim (§3.4) rests on an inequality argued from general biochemistry, not measured in this system — and the one-control experiment that would kill it is written down as `RT-D-05` |

---

**Declaration.** Author: Scientist D. Date: 2026-09-22. **READ-ONLY** toward every canonical file, registry,
ledger, queue, receipt chain and state manifest: nothing was edited, no receipt recorded, no commit candidate
produced, **no git operation performed, not even read-only.** This file is the single file written.
No `BATCH_COMMIT`. No external contact, no purchase. **Nothing here is medical advice**, no molecule, dose or
route for any person is named, and every genotype class is held apart. **Public edition — no individual-level
record and no contact details of any living person.**

**Declared limits.** No figure panel and no figure legend was inspected. One primary body was read by me this
session; everything else is repository-held or another actor's attestation. `PMID 21476439` and `PMID 29808465`
are `PREMISE: UNREAD_PRIMARY` and **owed a reading, not doubted**. All numerical readings from `PMC3354054`
come from a text layer that deletes `µ`, Greek letters, subscripts and figure callouts, and the three defects
in §5.3 are `SURFACE-BOUNDED` until the rendered page is checked. Every "zero" in this file is a **query
census on 2026-09-22**, not a biological zero, and no conclusion rests on one.

*Article metadata and full text **retrieved from PubMed / PubMed Central**.*
[22193544](https://doi.org/10.1038/cdd.2011.188) · [21476439](https://doi.org/10.1515/znc-2011-1-210) ·
[29808465](https://doi.org/10.1007/s10048-018-0549-5) · [25662954](https://doi.org/10.1177/1535370214561586) ·
[41124647](https://doi.org/10.1002/advs.202507602) · [27869163](https://doi.org/10.1038/onc.2016.389) ·
[34140629](https://doi.org/10.1038/s42003-021-02271-2) · [35716775](https://doi.org/10.1016/j.jbc.2022.102145) ·
[38378758](https://doi.org/10.1038/s41467-024-45829-4) · [34210081](https://doi.org/10.3390/cells10071637)

---

# ORCHESTRATOR VERIFICATION — 2026-09-22

I hold `PMC3354054` from my own retrieval. According to PubMed,
[DOI](https://doi.org/10.1038/cdd.2011.188).

## V1 · 🟢 The decomposition of condition (d) is accepted, and it improves on my own V8

I had corrected Scientist B's absolute by pointing at the census's conditional. **This file is
right that neither was adequate, because (d) was being scored as one binary when it is four.**

| | status |
|---|---|
| **(d1)** an assay exists | ✅ |
| **(d2)** it measures a demonstrated *physiological* function | ❌ for every WWOX readout — **this is the half B was right about and the census understates** |
| **(d3)** per folded monomer | ❌ in cells; 🟡 cheap on a recombinant prep |
| **(d4)** per total / clarified-soluble protein | ✅ **satisfiable today, never attempted** |

🟢 **This is a better object than either prior statement**, and it changes the instruction from
*build a readout* to *run the one that exists, on the allele nobody has tested, and say which of
the four you satisfied.* `CHAPERONE PROGRAM — MECHANISTIC QUALIFICATION` survives unchanged.

## V2 · The verbatim checks

| Claim | Verdict |
|---|---|
| The decisive panel runs *"in the presence of **excess** WWOX"* | 🟢 **VERBATIM** — so the only panel with stated masses sits in the regime where the asymmetry does **not** work. Sharp catch |
| Single-point masses `0.3 µg` GST-WWOX / `30 ng` GSK3β / `0.5 µg` His-Tau | 🟢 VERBATIM |
| The dose-response panel states **no** masses | 🟢 CONFIRMED — *"reduced in a dose-dependent manner by GST–WWOX"*, with no quantities |
| Allele discrimination `WT` / `L404A` / `L311A` / `GST` | 🟢 CONFIRMED — *"completely abolished in the presence of excess WWOX, **but not GST or WWOX L404A**"*, plus the GS-1 substrate arm |
| Turbidimetry is read at **350 nm** | 🟢 VERBATIM — *"measuring the turbidity change at 350 nm"* |
| ATP cocktail *"20 mM ATP and 1 mM MgCl[₂]"* | 🟢 VERBATIM (the subscript is eaten by the extractor — the known deletion class) |

🎯 **`A3` is correctly and newly disqualified for missense work.** The microtubule assay's signal
**is** light scattering, so an aggregated GST-WWOX prep scatters on its own and reads as rescue.
That is a readout whose failure mode is *the precise artefact the experiment is meant to detect* —
and nobody had noticed. This one observation retires a readout the repository had been carrying.

## V3 · 🔴 One correction: *"the reaction cannot run as written"* is too strong

20 mM ATP against 1 mM Mg²⁺ does **not** mean no reaction. ATP chelates Mg²⁺ ≈1:1 with high
affinity, so the stated mixture yields **at most ~1 mM Mg·ATP and essentially zero free Mg²⁺** —
and ~1 mM Mg·ATP is an ordinary working concentration for a kinase assay. What is anomalous is the
**ratio**, not the feasibility.

**The right statement:** the stated ATP is **20× the available magnesium**, leaving free Mg²⁺ ≈ 0,
which is almost certainly a transcription error rather than the condition run. 🟢 **The practical
conclusion is unchanged and I endorse it** — a reproduction must **redetermine Mg·ATP from first
principles** rather than copy the printed numbers, and `Mg²⁺ ≥ 2× ATP` is the right default. The
finding survives; only *"cannot run"* is withdrawn.

🟢 The other two Methods defects are accepted as found: the **order-of-addition conflict** between
Methods and Results (Tau present during pre-incubation versus added at initiation) is
mechanistically load-bearing for a competing-docking mechanism; and *"100 mg/ml streptomycin"* —
1000× standard, verified verbatim in the cell-culture Methods — **calibrates that section's
numerical reliability downward** and is not explicable by the known µ-deletion.

🎯 **And the reconciliation is the better half of Q5.** `25 µg/ml` and `0.5 µg` are not
contradictory — they are a concentration and a mass, reconciled by `V = 20 µl`, which **recovers a
reaction volume the Methods never state**. `INFERENZA` with a one-minute falsifier in the legends.
Verdict **COSTLY, NOT FATAL** endorsed: a **within-plate ratio is immune to every one of these
axes**, which is the whole reason the asymmetry is worth running.

## V4 · 🟢 The reformulation of criterion 4 is the file's best idea

> *"Criterion 4 does not require the folded fraction to be **counted**; it requires the
> non-competent fraction to be **inert**."*

🟢 **Endorsed.** Counting folded monomer needs a folding measurement nobody has. Making the
non-competent fraction inert is **engineering** — clarify the prep, run matched-mass `GST` and
`L404A` arms, and add the SEC monomer peak. That converts a blocked criterion into a purification
step, and the **SEC-monomer arm closes the ambiguous direction**: reduced activity on monomeric
protein with a wild-type-like cooperative `Tm` reads *folded and inert* — the state that was
previously reachable only by elimination.

⚠️ **The `A2` warning is the one to keep visible.** The GS-1 readout's positive direction is the
**disappearance** of someone else's signal, so a nonspecific sink **counterfeits inhibition** and
attacks the *informative* direction. `RT-D-05` — one heat-denatured prep per plate — is the correct
killer control and the file wrote it against its own central claim.

## V5 · Bounds preserved, and one restated

🟢 `L404` / 388–407 is a **terminal linear motif**: a normal reading is **not** a report on the SDR
core where `Q230` sits. 🟢 `abundance rescue ≠ functional rescue` untouched. 🟢 `P282A` = `rs3764340`,
direction-only, never a scale anchor. 🟢 `Q230G` excluded.
🔴 **And the bound that matters most, which the file states against its own experiment:** a
recombinant *"active per µg"* result is **fully compatible with a patient in whom no protein
exists.** It relocates the question from *inert?* to *present?* — it does not answer it.

## V6 · Information gain and grade

**INFORMATION GAIN: HIGH.** It decomposed the session's binding constraint into four scorable
conditions, retired a readout by identifying an artefact identical to the signal, found three
unheld Methods defects, reconciled a stoichiometry the repository had filed as irreconcilable, and
reformulated criterion 4 into something purchasable.

**Grade: A− endorsed**, with the `P3` refutation — *"the ATP/Mg axis is not within an order of
magnitude"* — noted as the most useful single line: **the verdict survived by a different route
than predicted**, which is what a pre-registered prediction is for.

**No row is canonical; none is proposed for `BATCH_COMMIT`.** Nothing here is medical advice.
