# Is there a therapeutic node for WWOX-DEE better than the existing portfolio — and unproposed by the field?

> **Dated note 2026-12-19 (`BATCH_20261219_006`, ADV-727):** wherever this note states that WWOX's inhibition of GSK3β is «S9-independent», that phospho-S9 is unchanged by it, or that a phospho-S9 western would give a false negative, read the statement as withdrawn as worded: the source reports phospho-S9 unchanged only along a retinoic-acid time course in cells, and no experiment in it manipulates WWOX and reads S9. See `CLAIM 035` as rewritten on that date. The text below is left as written.

**Node:** `DOMAIN_G_SUPERIOR_NODE_SEARCH` · **Actor:** Scientist F · **Date:** 2026-09-22
**Status:** non-canonical analysis file. No canonical file edited, no registry written, no receipt claimed, no commit, no gate.
**Read-only toward every canonical file, the receipt ledger and the state manifest. Public edition — no contact
details and no identifying information of any living person. Nothing here is medical advice.**
**BLOCK-1 observed throughout: no molecule is named, no dose, no route, no safety claim, no druggability score.**

---

## 0 · THE DIRECT ANSWER, BEFORE THE EVIDENCE

> **No. I did not find a node superior to the existing portfolio. I found one node that is a genuine
> *deepening* of an axis LEGEND already holds, two flags that are cheap to kill and have never been looked at
> by anyone, one candidate that this repository's own data kills outright, and one axis whose *sign* is
> contested 2:1 and which therefore cannot be a node at all today.**

The strongest thing this node produced is **not a therapy**. It is a **pre-emptive negative and a closed
locator gap**, both on the GSK3β/Tau axis, and both obtained by reading one primary in full in this act:

1. 🔴 **Tau-lowering — the reflex modality that the entire tauopathy field would import into a disease whose
   mechanism is "GSK3β de-repressed → pTau up" — is predicted by the primary data to be HARMFUL here**, because
   Tau is the *required effector* of the benefit, not the toxin. This is measured, not reasoned, and **no text in
   this repository states it.** It belongs with `N-01` (mTOR) as a negative that prevents a wrong move before
   anyone makes it.
2. ✅ **A `NOT_LOCATORED` flag standing in `therapeutic_routing_and_endpoint_hardening.md` is closed** with a
   verbatim quotation fetched from the primary in this act — with an important qualifier the canonical text does
   not carry (the assay is **cell-free, on purified tubulin**, not cellular).

Everything else below is flagged, not scored, per **FLAG FIRST**.

---

## 1 · READ DEPTH AND RETRIEVABILITY, DECLARED BEFORE ANY FINDING

| Source | Depth reached **in this act** | Basis |
|---|---|---|
| **PMID 22193544** / PMC3354054 (Wang 2012, *Cell Death Differ*, [DOI](https://doi.org/10.1038/cdd.2011.188)) | 🟢 **full text fetched and read in this act** via `get_full_text_article(pmc_ids=["PMC3354054"])` | `get_copyright_status` → `is_open_access: true`, CC BY-NC-ND 3.0, PMC3354054 |
| **PMID 31340538** / PMC6678113 (Tochigi 2019) | 🔴 **not re-fetched.** Quoted **only** via LEGEND's own full-text dossier `fulltext_dossiers/PMID31340538.md` and `DL-MECH-027`, and labelled as such at every use | `is_open_access: true` (CC BY 4.0) — retrievable, not spent |
| **PMID 19500159** (Suzuki 2009, *Genes Brain Behav*) | 🔴 **not retrievable here.** `get_copyright_status` → `pmc_id: null`, `is_open_access: false`. Quoted **only** via LEGEND's dossier `fulltext_dossiers/PMID19500159.md` (receipt `FTR-20260806-19500159-01`), labelled at every use | one-call pre-test, recorded and moved on |
| **PMID 28097321** (Reuter 2017, *JAMA Psychiatry*, [DOI](https://doi.org/10.1001/jamapsychiatry.2016.3798)) | 🔴 **abstract-depth only** | `get_copyright_status` → `pmc_id: null`, `is_open_access: false` |
| **PMID 36621327** · **31123603** · **35363364** · SEC23IP set (42486260, 40463098, 29978536, 24522181, 22922100) | 🔴 **abstract / metadata depth only** | metadata calls only |
| LEGEND local | `discovery_ledger_current.md`, `therapeutic_hypotheses_ledger_current.md`, `dismissal_ledger_current.md`, `claim_registry_current.md` (CLAIM 030/032/035/036/037/038/039), `mechanism_intervention_map.md` (M1–M10, CHAIN A–G, R-01…R-09, N-01…N-16), `downstream_wwox_independent_rescue_census_20260921.md`, `resilience_and_modifier_census_20260921.md`, `wwox_sdr_function_per_molecule_census_20260921.md`, `wwox_autophagy_sign_audit_20260921.md`, `phenotypic_neighbors.md`, `deepdive_manifests/PMID22193544.json` | 🟢 read directly | — |

📌 **Reading debt declared, not hidden.** Writing this file raised `UNREAD_PREMISE` from 0 to 5 in
`legend_lint.py` — five PMIDs the reasoning layer now names that carry no receipt, no registry full-text
declaration and no queue entry. Stripping the identifiers would have been the exact failure the check's own
docstring warns about (*"teach sessions to route around the check"*). The debt is therefore **declared** as
[`FT-131`](../research/full_text_queue_current.md) in the full-text queue — the third and intended clearing
route — and LINT returns to `PASS`. No registry, no receipt ledger and no state manifest was touched.

🔴 **No figure panel was inspected anywhere in this file.** Nothing below rests on a panel, and where a result
exists only in a figure this file says so and does not adjudicate it. ⚠️ **Extractor state:** the PubMed MCP
text surface deletes italicised tokens — in the PMC3354054 body every Greek subscript on `GSK3β` is stripped
(`GSK3` bare) and every figure callout is deleted. **No italic-class zero is used as evidence anywhere in this
file.** Every negative below is a *query census* — a statement about what a PubMed query returns, not about
biology — and each is given with its count and a positive control.

---

## 2 · THE DELTA — WHAT THE REPOSITORY ALREADY HOLDS

Five times this session a delegate reported as new something the repository already held. Stated explicitly,
**before any candidate**:

| Thing a naive Domain-G answer would "discover" | Where LEGEND already holds it | Verdict |
|---|---|---|
| HIF1α / the Warburg axis as a downstream lever | `DL-MECH-020`, `DL-MECH-028`, `DL-MECH-034`, `DL-BIO-007`, `DL-MOL-009`, `N-07`, CHAIN E, and the whole §4 of the downstream census | **Already held, already classified as target validation, not a candidate.** The census states the operator's own "LEGEND has no HIF1α entry" premise was **false** |
| Ketogenic / metabolic bypass | `HYP-20260709-01` (ranked 12/15), `R-05`, CHAIN E | Already held, already re-calibrated **downward** on 2026-09-21 |
| PDK inhibition | `HYP-20260709-05`, `N-08` | Already held, **parked and dominated** |
| Wnt hyperactivation / tankyrase; MYC in radial glia | `DL-MOL-003`, `DL-MECH-034`, CHAIN D, `R-03`, `TX-004`, `DL-THER-089` | Already held; the A51 attribution failure is already the census's best next experiment |
| NMDAR / gap junctions / network state | `DL-MOL-001`, `DL-MOL-002`, `M2`, CHAIN B, `R-02` (memantine), `E-9`/`E-D2` | Already held; `d-APV` is called the cleanest arm in the field |
| Chloride gradient / NKCC1 / KCC2 / depolarizing GABA | `M3`, §2.3, `R-07`, `N-04`, `RC-001`, `DL-MECH-035` | Already held and **admitted as mechanism, refused as target** at T6 |
| Pro-myelinating / OPC maturation | `HYP-20260709-07`, `N-13`, `DL-MECH-027`, `DL-MECH-031` | Already held and **rejected** (wrong cell compartment, closing window) |
| mTOR inhibition | §2.2, `N-01` | Already held and **refused** — the lesion already points that way |
| Antioxidants / ROS | `CLAIM 009`, `CLAIM 034`, `N-14` | Already held; relationship shown **non-monotonic** |
| Ethosuximide / T-type Ca²⁺ | downstream census §6.2 item 2 and WAVE 2 | Already flagged, this session, as the only genotype-specific in-vivo pharmacology in the field |
| Boosting WWOX / CRISPRa / anti-miR-153 | `DIS-003`, `HYP-20260709-02/03`, `N-05`, `DL-MOL-004` | Already held; `DIS-003` **holds** on a `PREMISE: DATO` |
| Zfra · pTyr33-WWOX · WWOX-mimetic peptides | `DIS-009`, `HYP-20260705-05`, `N-09`, `DL-MOL-008` + its correction | Already **rejected**; no `REVIVAL_TRIGGER` invoked here |
| Chemical chaperones (ER class) · HSP70 co-inducers | `DIS-004`, `D-02`, `D-03`, `N-11`, `N-12` | Already **withdrawn / warned as possibly accelerating damage** |
| Calpain as a turnover route | `DIS-008` | Already **rejected as a claim** |
| Neurosteroid / GABA-A bridge from the SDR | `wwox_sdr_function_per_molecule_census_20260921.md` §W2.4 | Already **reported dead**: *"`WWOX neurosteroid` → 0 records"*. **Not revived here** |
| Modifier / resilience biology | `resilience_and_modifier_census_20260921.md` | Domain F came back **negative**; **not re-run** |
| Substrate-accumulation framing of the SDR | `wwox_sdr_function_per_molecule_census_20260921.md` (the 2011 Bednarek steroid enzymology, the SGC deorphanisation route) | Already held and already specified as the right first experiment. **I do not re-propose it** |

**Nothing in §3 below duplicates any row of this table.** Where a candidate touches an existing axis, the row
says at which *depth* it differs.

---

## 3 · THE RANKED CANDIDATES

### 🥇 NODE 1 — **Tau's microtubule-binding competence: the polymer, not the kinase**

**The node, named precisely.** The **Tau-dependent tubulin polymer in the differentiating neuron** — i.e. the
*effector step* at which de-repressed GSK3β actually does its damage, one layer **below** the node LEGEND
already carries (`M4`/CHAIN C names the **Axin-like docking site on GSK3β**; every intervention listed there —
lithium, an Axin-site ligand — is **kinase-level**). Nothing in the portfolio acts at the polymer.

**The mechanistic chain, link by link.**

| # | Link | Tag | Evidence |
|---|---|---|---|
| L1 | WWOX binds GSK3β through an Axin-like motif at 388–407 in the SDR; **L404 is strictly required** | `DATO` · **full-text, verified in this act** | *"the mutation of L404A, but not L311A, completely abolishes the binding of WWOX to GSK3"* — Results, GST pull-down (PMID 22193544, [DOI](https://doi.org/10.1038/cdd.2011.188)) |
| L2 | The interaction exists **between endogenous proteins in mouse brain** | `DATO` · full-text, this act | *"immunoprecipitation was performed in mouse brain extracts to verify the physiological interaction between WWOX and GSK3. … both GSK3 and WWOX were precipitated by anti-GSK3 or anti-WWOX antibodies."* |
| L3 | **Removing** WWOX raises GSK3β output on Tau and shortens neurites — the loss-of-function direction, **measured** | `DATO` · full-text, this act | *"SH-SY5Y cells in which WWOX expression was reduced by RNAi showed increased pTau S396 levels and notably decreased neurite outgrowth"* |
| L4 | GSK3β-phosphorylated Tau loses microtubule-assembly competence, and **WWOX restores it — L404A does not** | `DATO` · full-text, this act. 🔴 **Cell-free, purified tubulin** | *"GSK3 diminished the microtubule assembly, as reflected by decreased turbidity. However, the new equilibrium reached a higher turbidity when treated with WT WWOX and GSK3 than with GSK3 alone. Interestingly, the GSK3-binding deficient WWOX, WWOX L404A, could not restore the microtubule assembly activity."* |
| L5 | **Tau is the required effector**, not a bystander | `DATO` · full-text, this act | *"Neither WWOX overexpression nor GSK3 knockdown promoted neurite outgrowth in the Tau knockdown condition, indicating that Tau is the effector of both WWOX and GSK3"* |
| L6 | A WWOX-deficient rodent cortex shows **reduced MAP2 at every age with neuron number, cortical thickness and laminar distribution intact** | `DATO` (rat) · 🔴 **quoted from LEGEND's dossier of PMID 31340538, not re-fetched in this act** | `DL-MECH-027`: *"MAP2 significativamente ridotto a tutte le età … Numero di neuroni, spessore corticale e distribuzione per strato: NESSUNA differenza"* |
| L7 | Therefore, in a WWOX-deficient **human** neuron, the neuronal microtubule polymer is destabilised and dendritic/axonal arborisation is the proximate casualty | `INFERENZA` | derived from L1–L6; **never measured in any human WWOX system** |
| L8 | Therefore, acting at the polymer restores arborisation without restoring WWOX | `IPOTESI` | **never tested in any system** |

**Chain quality: 6 × `DATO`, 1 × `INFERENZA`, 1 × `IPOTESI`.** Not a three-`IPOTESI` chain.

**Therapeutic class:** `DOWNSTREAM WWOX-INDEPENDENT`.

**Genotype classes.** Keep separate, and the answer is **not** uniform — which `CHAIN D`'s own warning predicts
(*"Downstream levers are not uniformly genotype-agnostic; only gene addition is"*):

| Class | Expected applicability | Basis |
|---|---|---|
| **null/null** · **CNV/deletion** | ✅ full — no WWOX, so the brake on GSK3β is wholly absent | L1 `DATO` |
| **splice/null** (canonical acceptor class) | ✅ full — `DL-MECH-045` places the acceptor allele in the **last exon**; a truncated product would lose 388–407 entirely (`predicted`, `DL-MECH-045`) | `predicted` |
| **splice/missense** *(the reference genotype class)* | ✅ likely full — Q230P is not detected on Western blot (`CLAIM 019`, with `CLAIM 030`'s `PREMISE: DETECTION_FLOOR` qualifier: *not detected* ≠ *absent*) | `predicted` |
| **missense/missense** | 🔴 **variable, and this is the honest limit.** An allele that folds and retains 388–407 retains the brake. **P47T has normal protein and is mild** (`CLAIM 030`) — this node would be worth **least** exactly where the disease is mildest, which is self-consistent but means it is **not** the general answer for all missense | `CLAIM 030` |

⇒ **Genotype-agnostic across every class that actually loses the protein; worth less in the class that keeps
it.** That is a real asymmetry and it is stated, not smoothed.

**The single cheapest experiment that would kill it.** In **isogenic human WWOX-KO neurons or cortical
organoids versus the parental line** (both exist, `DL-MOL-010`), measure three things on the same lysates:
**(a)** pTau S396 and S404 — 🔴 **not** phospho-GSK3β-S9, which `CLAIM 035` establishes returns a **false
negative** on this axis; **(b)** the **polymerised : free tubulin ratio** by standard fractionation; **(c)** MAP2.
**What kills it:** pTau S396/S404 unchanged **and** the polymerised fraction unchanged versus isogenic control.
That result falsifies L7 at its only human link and the node is dead. Cost: one differentiation, three blots,
no new reagent, no animal. **This has never been done in any human WWOX system.**

**Why the field has not proposed it.** Three reasons, all checkable. (i) **Field density:** `WWOX microtubule`
returns **3 records in all of PubMed** — and on inspection of all three abstracts, **two are lexical artefacts**
(PMID 36621327 uses "microtubule" only inside the protein name *microtubule-associated protein 1 light chain
3β*; PMID 31123603 uses it for capillary tube formation). **The real intersection is one paper.** Positive
control: `WWOX potassium channel` = 5, `Wwox astrocyte` = 5, `WWOX AND tau` = 16 (LEGEND's own census,
`deepdive_manifests/PMID22193544.json`), so the surface is returning records normally. (ii) **The one paper is
not a WOREE paper** — it is a kinase-signalling group's mechanistic study framed for **Alzheimer's**, whose own
Discussion speculates only *"that the upregulation of GSK3 … in AD may due to the downregulation of WWOX"*.
(iii) **The WOREE field reads this axis exclusively through lithium**, and LEGEND has already shown the lithium
arm is **not genotype-specific** (`N-02`, `CLAIM 016` evidence boundary). **The effector was never named as a
target by anyone, including this repository.**

**Competes or composes.** **Composes** with gene replacement (`TX-007`), with splice/protein rescue
(`TX-001`/`TX-003`) and with the network node (`R-02`) — different layers. **Competes with `TX-005`/CHAIN C**,
which is the same axis one layer up; it does **not** inherit `DIS-009`'s rejected safety argument, because that
rejection was about *substrate selectivity of the WWOX–GSK3β interaction*, and this node does not touch the
kinase at all.

**Why it is nevertheless not "superior to everything above", stated against my own interest.**
- It is a **deepening of `CHAIN C`, not a new axis.** `CHAIN C` already writes *"EXPECTED EFFECT: restore Tau
  S396/S404 phosphorylation control, microtubule assembly, neurite outgrowth."* My contribution is that nobody
  ever proposed intervening **at** that expected effect.
- **The entire human limb is missing.** Every measured link is in a **neuroblastoma line** (SH-SY5Y), by
  over-expression or RNAi, **never in a WWOX-DEE allele**. `CLAIM 035` says so in its own words: *"nessun allele
  WWOX-DEE è stato testato."*
- **L4 is cell-free.** The assay incubates purified tubulin, GSK3β, Tau and WWOX in a cuvette and reads turbidity
  at 350 nm. It demonstrates a biochemical capability, **not** a cellular or neuronal one. Any canonical text
  that reads it as cellular would be overclaiming.
- **L6 is a rat, and a sick one.** `CLAIM 038` records the same animal as uraemic; `CLAIM 036` records the
  species-adjacent mouse null as metabolically decompensated at P14–P18. A reduced MAP2 in a cachectic animal
  is not cleanly cell-autonomous.
  **Pointer (ADV-328, 2026-11-28, IT36).** Narrowed in line 23 of [[meta_gaba_paradox_current]]: blood chemistry of the systemic null is held for P18 only (glucose, total CO2 reported as total bicarbonate, BUN, calcium; n = 3/3/4; pH and creatinine not measured; white-cell count n = 2 per group, age not stated), so the metabolic-state statement above is wider than the held data; glucose has a longer record, plotted from day 10 in PMID 34747138 (read from the plot): untreated or GFP-injected null pups, one pooled line, below wild type at every plotted age, about 85 against 122 mg/dL at day 10 and about 45 at day 24 in panel C (day 20 in panel D), n = 5 per group, no test printed. The text above stays as the record of what was claimed.
- **The tau arc of `DL-MECH-019` is `INDETERMINATO`** (`DIS-010`, `D-14`) — but note this cuts the *other* way:
  the disputed claim is whether WWOX binds Tau **directly**, and this node does not require direct binding. The
  chain runs WWOX → GSK3β → Tau, and the primary I read states it explicitly: *"our results connect WWOX, GSK3
  and Tau in an exclusive, direct manner."*

---

### 🥈 NODE 2 — **Astroglial K⁺ and water homeostasis (the Kir4.1/KCNJ10–AQP4 node)** — 🔴 **FLAG ONLY**

**The node.** Astrocytic inward-rectifier potassium buffering and its coupled water flux, as the candidate
explanation for a lesion that the only rodent model with a documented epileptic phenotype actually has, and
that nobody has ever explained.

**Why it is on the list at all: it would explain three unconnected, unexplained repository facts at once.**

| Repository fact | Status today |
|---|---|
| **Extracellular vacuoles in CA1 and amygdala, 9/9 affected vs 0/10 controls**, with dentate gyrus and CA3 spared; the authors themselves call the regional restriction unprecedented: *"vacuolization localized to a specific region, such as the hippocampus or amygdala, has not been reported in other genetic epilepsy models"* | 🔴 quoted from **LEGEND's dossier** of PMID 19500159 (`FTR-20260806-19500159-01`) — **the paper is `is_open_access: false` with no PMCID and I could not re-fetch it.** `CLAIM 037` carries the finding; **nothing anywhere explains it** |
| **Ataxic gait in 95% versus 0%** — the most penetrant phenotype of the whole model — with **no marked cerebellar histopathology** | `CLAIM 039`: *"L'atassia non ha spiegazione strutturale"* |
| **Elevated BUN and creatinine with histologically normal kidneys, no proteinuria, no anaemia**, and **two competing explanations, neither ever tested** | `CLAIM 038`, verbatim: *"entrambe `IPOTESI`, entrambe mai testate"* |

**The chain.**

| # | Link | Tag |
|---|---|---|
| L1 | The three findings above are measured | `DATO` (rat; one laboratory, never independently replicated — `CLAIM 037`) |
| L2 | *Wwox* is expressed in astrocytes, and GFAP is reduced in the *lde* cortex | `DATO` — `DL-MECH-027`, via LEGEND's dossier of PMID 31340538 |
| L3 | Region-restricted extracellular vacuolation + ataxia + a renal electrolyte abnormality without renal histopathology is the signature of a failure of **astroglial K⁺/water homeostasis** | `IPOTESI` |
| L4 | WWOX loss causes that failure | `IPOTESI` — **no measured link of any kind exists** |

🔴 **Two consecutive `IPOTESI` links and no mechanistic bridge. Under the brief's rule this is a flag, not a
candidate, and it is ranked here only because its killer experiment is nearly free.** It is also exactly the
shape of lead this repository has already been burned by once: the neurosteroid/GABA-A bridge, of which
`wwox_sdr_function_per_molecule_census_20260921.md` §W2.4 wrote *"Both halves are true and the bridge does not
exist."* **I am flagging the same failure mode against my own candidate in advance.**

⚠️ **And one datum argues against it before anyone spends a day on it:** the authors of PMID 19500159 explicitly
contrast their lesion with *"the widespread spongy degeneration of tremor and SER rats"* — i.e. they had the
diffuse-spongiform comparison in front of them and rejected it as the wrong analogy.

**Therapeutic class:** `DOWNSTREAM WWOX-INDEPENDENT` **if** L4 ever acquires evidence; `MECHANISTIC PROBE` today.
**Genotype classes:** genotype-agnostic by construction (acts on glia, not on the allele) — **but unverified in
every class.**

**Cheapest killer.** Immunostain **KCNJ10/Kir4.1 and AQP4** on archived *lde/lde* hippocampus and amygdala
against controls — sections that already exist from the vacuolation work. **What kills it:** normal Kir4.1 and
AQP4 abundance and normal perivascular/endfoot localisation in the vacuolated region. One staining run, no new
animal, no new model.

**Why the field has not proposed it.** `WWOX KCNJ10` returns **1 record in all of PubMed** — PMID 35363364, a
review of candidate epilepsy genes in Saudi patients that merely **co-lists** both genes among 45 others with no
mechanistic statement (abstract-depth, [DOI](https://doi.org/10.26355/eurrev_202203_28362)). Positive control:
`Wwox astrocyte` = 5 records. Inside this repository the terms `Kir4`, `KCNJ10`, `AQP4`, `aquaporin`,
`spongiform`, `EAST syndrome`, `SeSAME` return **zero files each** across every markdown file in
`disease-models/wwox/`. **This is a genuinely untouched surface in both directions.**

**Competes or composes.** **Composes** with everything — it is a glial node, orthogonal to every neuronal axis in
the portfolio.

---

### 🥉 NODE 3 — **ER-exit-site / COPII outer-coat assembly (SEC23IP/p125A)** — 🔴 **FLAG ONLY**

**The node.** The **ER exit site**, specifically the stabilisation of the COPII **outer** coat, where WWOX's
directly-verified binding partner SEC23IP (p125A) works.

**The chain.**

| # | Link | Tag |
|---|---|---|
| L1 | WWOX binds **SEC23IP** directly — the interaction is confirmed by co-IP **and** GST pull-down, not merely by TAP-MS ranking; the same study confirms direct binding to **SCAMP3** and **VOPP1**, and its pathway enrichment converges on endomembrane trafficking and Acetyl-CoA metabolism | `DATO` — `DL-MECH-018`, PMID 30619736, HEK293T, **not neural** |
| L2 | SEC23IP/p125A links the inner and outer COPII layers and its loss **selectively destabilises outer-coat assembly** | `DATO` (outside the WWOX field; **abstract-depth**, PMID 40463098 preprint, [DOI](https://doi.org/10.1101/2025.05.07.652703); PMID 24522181, [DOI](https://doi.org/10.1242/jcs.138784)) |
| L3 | **SEC23IP is itself a candidate recessive neurodevelopmental gene**: a homozygous truncating variant in a consanguineous intellectual-disability cohort | `DATO`, **abstract-depth, and the authors class it as a candidate "awaiting confirmation in independent families"** — PMID 28097321, [DOI](https://doi.org/10.1001/jamapsychiatry.2016.3798). `is_open_access: false` |
| L4 | WWOX loss therefore impairs ERES assembly and secretory/membrane flux in neurons | `IPOTESI` — **never measured, in any system** |
| L5 | That impairment is why neurites are short and myelin is thin | `IPOTESI` |

🔴 **Two consecutive `IPOTESI` links again.** Flag, not candidate. What lifts it above pure speculation is L3:
the **partner has independent human-genetics candidacy in the same phenotypic space**, which is the "outside
the field, by people who never heard of WWOX" convergence the brief asked for. What holds it down is that L3 is
an unconfirmed candidate at abstract depth, and L1 is in a kidney-derived cell line.

**Therapeutic class:** `MECHANISTIC PROBE` today. **Genotype classes:** unresolved — L1 maps to **full-length**
WWOX, so `DL-MECH-018`'s own warning applies: if Q230P destabilises the whole protein, the scaffold is lost
regardless of which domain the lesion sits in.

**Cheapest killer.** In WWOX-KO versus isogenic human neural cells, count and size **ERES** (SEC31A/SEC16A
puncta) and time a synchronised ER→Golgi cargo release. **What kills it:** ERES number, morphology and cargo
transit rate indistinguishable from control.

**Why the field has not proposed it.** `SEC23IP` returns **33 records in all of PubMed**, of which the WWOX
interactome paper is one; the remainder are COPII cell-biology and one drug-target-prioritisation screen. The
originating WWOX paper is an oncology interactome study, and this repository's own note on it says the value is
*"biomarker/readout selection, non farmaco pronto."*

**Competes or composes.** Composes; orthogonal to every portfolio axis.

---

### ❌ NODE 4 — **YAP/TAZ–TEAD de-repression** — **CONSIDERED AND KILLED BY THIS REPOSITORY'S OWN DATA**

I built this one because it is attractive and because it would have explained the newest finding in the field.
**It is wrong, and the falsifier was already in the claim registry.**

**The attraction.** WWOX competes with YAP for PPxY ligands through its WW1 domain; its interactome's top hits
include **WBP2** (a YAP/TAZ co-activator) and **AMOT** (a Hippo-pathway component) — `DL-MECH-018`, `DATO`.
**MYC is a canonical YAP/TAZ–TEAD target**, and the field's newest result is that **MYC is the top upregulated
gene in radial glia** of WWOX-KO, WOREE and SCAR12 organoids, partially corrected by A51 (`DL-THER-089`,
downstream census row 8). A single upstream lesion — de-repressed YAP/TAZ — would unify it.

**The falsifier, verbatim from `CLAIM 030`:** *"**P47T** (WW1) ha **proteina a livelli normali** e **binding
PPxY abolito** → fenotipo **lieve** (SCAR12, pazienti vivi a 17-26 anni) … **La funzione WW1/PPxY-binding non
determina la gravità; il dominio SDR sì.**"*

A YAP/TAZ-competition node **predicts that P47T should be severe** — it abolishes exactly the binding function
that would restrain YAP. **It is mild.** The node is refuted by a human allele, at protein level, in patient
cells. **Dropped. Not carried forward, not softened, no `REVIVAL_TRIGGER` proposed** — the datum is direct and
on the exact function.

---

### ⏸️ NODE 5 — **Autophagy–lysosome induction** — **CANNOT BE A NODE TODAY: THE SIGN IS CONTESTED 2:1**

Three independent measurements, two directions, no resolution:

| Source | Direction | Depth |
|---|---|---|
| PMID 24008736 (SCC, methotrexate) | **WWOX ⊣ autophagy** ⇒ WWOX loss → autophagy **UP** | full text, already audited by LEGEND in `wwox_autophagy_sign_audit_20260921.md`, which narrows it to *"one blot … no lysosomal clamp … not neural"* |
| PMID 36621327 (LPS acute lung injury) | *"WWOX can activate autophagy"*, via mTOR–ULK1 ⇒ WWOX loss → autophagy **DOWN** | abstract-depth, [DOI](https://doi.org/10.1016/j.intimp.2022.109671) |
| `DL-MECH-034` (human WWOX-KO cerebral organoids, RNA-seq) | autophagy genes **DOWN** (RB1CC1/FIP200, MDM2, RB1), **and mTOR/EIF4EBP1 also DOWN** | full text read by LEGEND |

🔴 **An intervention whose sign is unknown is not a node; it is a coin toss with a safety cost.** Worse, the
organoid pattern is **internally discordant** — mTOR down should *release* autophagy, and autophagy is down
anyway. And a lysosome-directed lever is **genotype-splitting in the dangerous direction**: for a null allele it
could only act downstream, while for the missense class `D-03` already warns that pushing chaperone/lysosomal
routing *"could **accelerate** Q230P destruction."*

**The experiment that would make it a node, and not before:** clamped autophagic flux (LC3-II ± a lysosomal
block, with p62) in isogenic human WWOX-KO neurons versus parental. **Until that returns a sign, this stays
parked.** `TFEB` returns **zero mentions** in the entire `disease-models/wwox/` tree, and I am deliberately not
proposing it as a lever — naming a master regulator whose required direction is unknown would be exactly the
`D-03` error.

---

## 4 · THE HONEST VERDICT ON SUPERIORITY

**The portfolio is weak, and I did not find anything stronger. Both halves of that sentence are findings.**

The reason is structural and it is measurable. Every candidate node in this disease must pass three filters at
once, and the filters are close to mutually exclusive in a field this size:

1. **It must act on the *developmental* endpoint, not the seizure endpoint** — `DL-MECH-039`: it is a **DEE, not
   an EE**; `N-15` calls counting seizure control as developmental protection *"the most consequential negative
   in the whole portfolio."* This filter removes every symptomatic axis, including the one genuinely
   genotype-specific in-vivo result the field has (ethosuximide).
2. **It must have a window that is still open after diagnosis** — 🔵 **restated 2026-09-27
   (`CC-20260922-POSTDIAGNOSIS-WINDOW-01` §1, Mirror finding F5 on `BATCH_20260927_001`):** efficacy is
   **demonstrated P0–P5** in the mouse; the **upper bound is unknown and unmeasurable in this model**, which
   dies at 3–4 weeks — so this filter **is not to be used to remove candidates until an upper bound exists**.
   The primary says so of itself: the inability to assess later intervention *"likely reflects a combination of
   **model-specific biological constraints and technical limitations, rather than a definitive boundary for
   therapeutic responsiveness**"* (`fulltext_dossiers/PMID42422765_partial_locators.md`; `D-31` — the set of
   ages an experiment tested is not the window it measured). See the append-only rectification at
   `discovery_ledger_current.md` `DL-MECH-011`. The earlier wording of this filter — *"`DL-MECH-011` puts the
   gene-therapy window at P1–P5 in the mouse"* — is what §1 of that candidate corrects, and the pruning done
   in this dated artefact under the old wording is **not re-derived here**. `DL-MECH-031` calls it neonatal; the
   radial-glia abnormality is **not corrected even by WWOX restitution**. Read as restated, this filter no longer
   removes everything that acts on neurogenesis or corticogenesis; it ranks such candidates lower for an
   unmeasured upper bound.
3. **There must be an intervention arm somewhere in a WWOX-deficient system** — and the downstream census
   measured that there are exactly **four positive arms in the entire literature**, with `Wwox AND (animal
   model) AND (nine named drugs)` returning **3 PubMed records total**, all already held.

**`NODE 1` is the only thing I found that passes filters 1 and 2** — dendritic arborisation and myelination
continue for years postnatally, so its target process is still running when a child is diagnosed, which is
precisely what gene replacement, splice rescue, protein rescue and the MYC/Wnt arm all fail at. **It fails
filter 3 completely:** there is no arm, in any WWOX system, ever. So it is a **flag with a cheap first
experiment**, and it is ranked first because of the *shape* of its window, not because of the weight of its
evidence.

**The single most useful output of this node is therefore a negative, and it is stated plainly:**

> 🔴 **Tau-lowering must not be imported into WWOX-DEE.** The mechanism — GSK3β de-repressed, pTau S396/S404 up —
> looks like a tauopathy and will attract the tauopathy field's dominant modality. **The primary data say Tau is
> the effector of the benefit, not the toxin:** *"Neither WWOX overexpression nor GSK3 knockdown promoted neurite
> outgrowth in the Tau knockdown condition, indicating that Tau is the effector of both WWOX and GSK3"*
> (PMID 22193544, full text, this act). Removing Tau **abolished** the rescue. This belongs in
> `mechanism_intervention_map.md` §5 as a new negative alongside `N-01`.

---

## 5 · CORRECTIONS AND ADDITIONS AGAINST CURRENT REPOSITORY TEXT

*No file was edited. These are recorded here as material for a commit candidate.*

| # | Where | What is at issue | What it should say | Severity |
|---|---|---|---|---|
| **G-1** ✅ | `therapeutic_routing_and_endpoint_hardening.md` line ~625 — *"ripristina l'assemblaggio dei microtubuli Tau-dipendente"* marked **`NOT_LOCATORED`** | The locator exists and is retrievable | **Closed.** Verbatim, Results, microtubule assembly assay: *"GSK3 diminished the microtubule assembly, as reflected by decreased turbidity. However, the new equilibrium reached a higher turbidity when treated with WT WWOX and GSK3 than with GSK3 alone. Interestingly, the GSK3-binding deficient WWOX, WWOX L404A, could not restore the microtubule assembly activity."* (PMID 22193544, PMC3354054, fetched 2026-09-22) | **resolves an open flag** |
| **G-2** 🔴 | `CLAIM 035` Summary — *"ripristina l'assemblaggio dei microtubuli Tau-dipendente"* | Reads as a cellular result; it is **not** | The assay is **cell-free**: purified tubulin in a cuvette at 37 °C, turbidity at 350 nm, GSK3β pre-incubated with Tau ± WWOX, polymerisation started with GTP. **Attach the in-vitro qualifier.** The neurite-outgrowth and pTau limbs *are* cellular; the polymer limb is not | **medium** — a `DATO` is being read one compartment too high |
| **G-3** 🔴 | `mechanism_intervention_map.md` §5 (N-01…N-16) | No negative covers Tau-directed modalities | Add: **Tau-lowering is predicted harmful** — Tau knockdown abolishes both the WWOX and the GSK3β-knockdown benefit in the only system where the axis has been tested | **medium — pre-emptive** |
| **G-4** ℹ️ | `CLAIM 035` / `DL-MECH-019` | The **loss-of-function** direction is carried as transfer-`IPOTESI` | It is **measured** in the source: *"SH-SY5Y cells in which WWOX expression was reduced by RNAi showed increased pTau S396 levels and notably decreased neurite outgrowth."* This is RNAi in a neuroblastoma line, **not** a WWOX-DEE allele — but it is a knockdown datum, not an inference | **low — strengthens, with its own limit** |
| **G-5** ⚠️ | New, unregistered | Methods of PMID 22193544 print tubulin at **"0.2 mg/l"**, which is ~5000× below any workable tubulin polymerisation concentration and is almost certainly a typographic error for mg/ml | Record as **`REPORTED_UNIT_AMBIGUITY`**, the same discipline `DL-MOL-009` applies to the digoxin `100 mg/kg`. **There is no documentary basis to rewrite it**, so it stands as printed | **low, but it is the same class of defect the repository already tracks** |
| **G-6** ℹ️ | `DL-MECH-018` partner list | PMID 22193544's introduction names an additional reported WWOX partner not in LEGEND's list: *"small integral membrane protein of the lysosome/late endosome"* | Recorded only as a **pointer**; the statement is a review-style assertion in an introduction with its citation stripped by the extractor, and under `D-15` it must not be propagated before the primary is resolved | **informational** |

**Nothing in this file contradicts a current repository assertion.** The one place I expected a contradiction —
`DIS-010` / `D-14`, the disputed WWOX–Tau co-IP — I can now confirm from the body text I fetched: the paper does
say *"Tau was not co-immunoprecipitated in the complex … indicating that WWOX does not stably interact with Tau
in SH-SY5Y cells"*, **and** its own Discussion softens it — *"we were not able to detect a Tau–WWOX complex in
our co-immunoprecipitation experiment …; the inconsistency in results may due to the different expression
systems used."* `DIS-010`'s verdict of **non-valutabile** stands, and **NODE 1 does not depend on it**.

---

## 6 · WHAT I COULD NOT VERIFY

1. **PMID 19500159** (the vacuolation, the 95% ataxia, the audiogenic seizures) — `is_open_access: false`,
   `pmc_id: null`. **Every quotation of it here is second-hand from LEGEND's own dossier and is labelled.**
   NODE 2 rests on it, and that is NODE 2's single largest weakness.
2. **PMID 31340538** (MAP2 reduced, neurons intact) — retrievable but **not re-fetched in this act**; quoted via
   LEGEND's dossier and labelled. L6 of NODE 1 is therefore second-hand.
3. **PMID 28097321** (SEC23IP as a recessive NDD candidate) — `is_open_access: false`. **Abstract-depth only.**
   I cannot see the variant, the family, the segregation or the phenotype detail, and the authors themselves
   class these as candidates awaiting confirmation.
4. **Whether the neuronal microtubule polymer is actually destabilised in any WWOX-deficient cell.** Nobody has
   measured it. This is L7, the `INFERENZA` on which NODE 1 turns, and it is also the killer experiment.
5. **Whether *Wwox* is expressed in the astrocytic endfoot compartment at all** — L2 of NODE 2 establishes
   astrocytic expression, not subcellular localisation.
6. **The direction of autophagic flux in a WWOX-deficient neuron.** Three sources, two directions, none neural
   and clamped.

---

## 7 · SOURCE ATTRIBUTION

Bibliographic records, identifiers and the PMC body text in this file were retrieved from **PubMed / PubMed
Central**. Articles referenced with a DOI link above: PMID 22193544 ([DOI](https://doi.org/10.1038/cdd.2011.188)),
PMID 31340538 ([DOI](https://doi.org/10.3390/ijms20143596)), PMID 19500159
([DOI](https://doi.org/10.1111/j.1601-183X.2009.00502.x)), PMID 28097321
([DOI](https://doi.org/10.1001/jamapsychiatry.2016.3798)), PMID 36621327
([DOI](https://doi.org/10.1016/j.intimp.2022.109671)), PMID 31123603
([DOI](https://doi.org/10.1038/s41420-019-0176-4)), PMID 35363364
([DOI](https://doi.org/10.26355/eurrev_202203_28362)), PMID 40463098
([DOI](https://doi.org/10.1101/2025.05.07.652703)), PMID 24522181
([DOI](https://doi.org/10.1242/jcs.138784)), PMID 42486260
([DOI](https://doi.org/10.1016/j.jbc.2026.113356)).

No contact details of any living person are reproduced. Nothing in this file is medical advice; every therapeutic
statement is a non-canonical hypothesis for discussion with a treating clinical team.

[Update 2026-11-17, CC-20261117-ORCHESTRATOR-P47T-ABUNDANCE-WORDING-01 (IT; wording from the closure note IT56-Q05 of SCI, held files only): where this file says P47T protein is normal or at wild-type amount (lines 125), read "present, similar by the authors' wording, not quantified; folded state and stability untested". Descriptive mention only; no argument in this file depends on equal abundance. The original sentences above are not edited. Nothing else in this file changes.]
