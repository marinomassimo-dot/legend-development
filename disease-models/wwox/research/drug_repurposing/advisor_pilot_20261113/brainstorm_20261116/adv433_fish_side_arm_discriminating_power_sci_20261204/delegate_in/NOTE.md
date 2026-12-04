# Could a fish side arm discriminate anything the mouse Stage 1 does not? (ADV-433 design note, SCI, 2026-12-04)

Hypothesis level. Not medical advice; no treatment guidance; concerns wild-type animals and published aggregates only; no individual-level information. No dose, concentration, amount or schedule of any compound appears here: compounds appear by name or class only. Source ids (H1..., M1..., P1a...) point to `SOURCE_LINES_ADV433.md`. Depth labels: BODY-PMC (main text and legends read; figure images not viewed), ABS (abstract only), SCAN (searched for antagonist strings only; results not read). UNCONFIRMED = only a laboratory or a partner can settle it. Date of every absence sentence: 2026-12-04.

## 0. The question and the answer in short

Question: before any fish work is named in the perampanel myelin Stage 1 brief, could the proposed fish side arm (wild-type oligodendrocyte-reporter larvae with a bath-applied AMPA-receptor antagonist beside the mouse arms) discriminate anything the mouse Stage 1 does not?

Answer: no. It would add a measurement, not a discrimination, for three reasons given below: (1) the one variable Stage 1 is built to separate (loss of receptor signalling against loss of activity) cannot be separated in a bath-treated larva with the tools in the sources; (2) the fish readouts are of a different kind (migration, sheaths) from the Stage 1 primary count (absolute density of newly formed cells in cortex), so no fish outcome maps to a Stage 1 label; (3) the Stage 1 decision rule is fixed before data and uses no outside result as an input. A premise of the earlier fish map is also corrected here: the antagonist-in-wild-type-fish experiment has already been published (section 2), so it would not be "built" but repeated. Recommendation: drop it from the Stage 1 brief (section 7).

## 1. What Stage 1 already varies and reads (from the brief, ADV-405 version 1.1)

- Varies: a systemic AMPAR block (test compound) against vehicle and against a comparator of a different mechanism that lowers a measured activity index by the same measured amount, in healthy wild-type mouse pups, one pup per arm per litter, 8 litters (H1).
- Reads: the absolute density, per area of cortex layer 4, of cells positive for a newly-formed-cell marker at P8, with a second marker that must agree in direction; progenitor density is the flatness control (H3).
- The question the count answers: which of two published routes operates in a healthy P8 brain; they predict opposite signs for the same count (H2). Route E1: AMPAR signalling supports new cells, so a block lowers the count. Route E2a: activity or AMPAR signalling restrains early differentiation, so a block raises it.
- The separation of "receptor" from "activity" is the third contrast (test against matched comparator). A contrast without verified engagement is UNRESOLVED, never negative (H4); a FLAT label needs an equivalence test (H8).
- The exposure window is the laboratory's choice and is reported with the result as "after N days", because a longer exposure favours E1 and a shorter one E2a (H5).
- Stage 2 (P14) is read only if Stage 1 is informative (H7). The brief's absence statement covers rodents between birth and P21 only (H6); it says nothing about fish.

## 2. What fish and amphibian literature holds (checked by content; strings, corpus and date in `QUERIES_ADV433.tsv`)

**A correction first.** The earlier fish map said no antagonist study of fish oligodendrocyte counts was found and that the antagonist arm "is to be built" (M1, M2). That was read from the abstract of Piller 2021 (P1a says only "genetic and pharmacological perturbation"). The full text, reached through the PMC article page on 2026-12-04 (two other routes had returned an HTTP 500 and an abstract only), contains exactly that experiment:

| Item | What the paper reports (Piller 2021, zebrafish, PMID 33975920, BODY-PMC) | Source line |
|---|---|---|
| Preparation | wild-type (gria4a +/+) embryos; bath treatment with the AMPA-receptor inhibitor NBQX against a DMSO vehicle; imaging at 56 to 72 hpf | P1b, P1c |
| Readout 1 | dorsally migrated nkx2.2a+/olig2+ OPCs per somite: significantly reduced with NBQX (p = 0.0305; DMSO n = 31, NBQX n = 30; the legend line does not say whether n counts animals or somites) | P1c, P1d |
| Readout 2 | OPC proliferation and cell death per somite: not affected in wild type (values given; "data not shown") | P1e |
| Readout 3 | dorsal myelin internodes per somite and internode length at 3 dpf: NOT significantly changed by NBQX in wild-type and heterozygous larvae (wild type n = 22 and 25); decreased in gria4a mutant larvae (p = 0.0347 and 0.0497) | P1f, P1g |
| Genetics | gria4a mutants: fewer dorsal internodes at 3 dpf; cell-autonomous OPC migration defect in a transplant mosaic; increased expression of the gria2b subunit gene in mutants and heterozygotes | P1h, P1m, P1j |
| Caveats the authors state | eight AMPAR subunit genes in zebrafish; NBQX is "a generic AMPAR antagonist"; NBQX has an opposite effect on migration and myelination in wild type and gria4a mutants | P1i, P1k, P1l |
| What it does not give | no engagement measurement, no activity measurement, no matched comparator, no stage-specific newly-formed-cell count, no cortex | P1b to P1l (absence of such text) |

Other fish records, all about larval zebrafish spinal cord or hindbrain, by what they vary and read:

| Record | Varies | Reads | Direction for the lineage | Depth |
|---|---|---|---|---|
| Mensch 2015 | block of synaptic vesicle release; stimulation of activity | sheaths per oligodendrocyte | block fewer sheaths; stimulation more | ABS (P3a) |
| Hines 2015 | silencing single axons | axon selection, sheath stability | initiation did not require activity; wrapping of silenced axons retracted more | ABS (P3b) |
| Koudelka 2016 | tetanus toxin in single neurons | sheath number and length | fewer and shorter in reticulospinal axons; entirely normal in CoPA axons (a null by neuron type) | ABS (P3c) |
| Almeida and Macklin 2023 | neuronal activity | repetitive ensheathment | independent of activity (a null for that step) | ABS (P3d) |
| Marisca 2020 | activity and calcium | OPC division and differentiation | activity-dependent division of one OPC subgroup; that subgroup is distinct from the cells that generate differentiated oligodendrocytes | ABS (P2a) |
| Li 2024 | synaptic genes dlg4a/b, gphnb, nlgn3b | OPC differentiation, myelination | impaired when disrupted; spontaneous release integral to OPC calcium | ABS (P3e) |
| Almeida 2021, Masson 2025 | vesicle fusion; dlg4a deletion in oligodendroglia | sheath growth | reduced | ABS (P3f, P3g) |
| Turan 2021 | glial glutamate sensor (buffers glutamate); a group III agonist | oligodendrocyte-lineage cell number, myelin genes | fewer cells with the sensor | ABS (P3h) |

Across the records read (mostly at abstract depth) the sign for "less activity or less glutamate signalling" is fewer or shorter sheaths, fewer migrating OPCs, or no change; none of them reports more differentiating cells. That does not contradict route E2a, because none of them reads a stage-specific absolute count of newly formed cells (their units are migration, sheath number or length per cell or per somite). Null or contradicting items: Piller internodes unchanged in wild type (P1f); Koudelka CoPA axons normal (P3c); Almeida and Macklin repetitive ensheathment independent of activity (P3d); Hines initiation did not require activity (P3b). A 2023 review states the findings "still do not provide a clear picture" (P3j).

Antagonist strings (NBQX, CNQX, GYKI, perampanel, AMPA, DNQX, kynurenic, talampanel) were searched in the PMC main text of ten zebrafish oligodendrocyte or myelin papers: an oligodendrocyte-lineage antagonist experiment occurs only in Piller 2021 (other hits were reference lists, an introduction, or a recording medium for conduction) (QUERIES Q12). Amphibians: PubMed returned no record for a Xenopus or tadpole query with oligodendrocyte and glutamate receptor; Europe PMC titles show Xenopus used for demyelination, remyelination, label-free imaging and a visual-stimulus pattern study (P4a), none with an AMPAR antagonist (QUERIES Q3, Q8, Q10). Not found after those strings, those corpora and this date; not "never".

## 3. The fish arm as it would be written

- **Variable varied:** a bath-applied AMPA-receptor antagonist against vehicle, in wild-type oligodendrocyte-reporter larvae (M3). Route, exposure and any measure of brain exposure are left to the laboratory; none is given here.
- **Variable read:** oligodendrocyte-lineage cell counts and myelin sheaths in spinal cord or hindbrain.
- **Readout in words:** under a blind scorer, how many oligodendrocyte-lineage cells of a defined position, and how many myelin segments of what length, a larva of a given age has after the treatment compared with vehicle-treated siblings.
- **The experiment of that shape has been done (section 2), once, with migration and internode readouts.**

## 4. Fish-specific confounds, and which of them the Stage 1 design already removes

| Confound | In the fish arm | In Stage 1 |
|---|---|---|
| Paralogues | eight AMPAR subunit genes; a mutant of one raises another (gria2b up in gria4a mutants, P1j); NBQX blocks all subunits (P1k) and the paper's own result differs between wild type and mutant (P1l). A second zebrafish copy of wwox was not searched in the earlier map (M6 lists one record) | one gene set; the test compound's action is stated by class and the brief says it may act on kainate receptors, so the arm is named AMPA/kainate |
| Age mapping | larval days at 56 to 72 hpf and 3 dpf (readouts of Piller) against P8 cortex; the unit of mapping (a day, a stage of first myelination, a fraction of the myelination period) is not stated in any source read: UNCONFIRMED | the age is P8 by design |
| Exposure route in water | bath uptake into the larval brain is not measured in any fish source read; no engagement figure exists (P1b to P1l); a flat result cannot be called FLAT under the brief's own rule (H4) | sentinels with measured AMPA-evoked response relative to vehicle (H4) |
| Acute against chronic | a short exposure beside a short readout window; the mouse design reports "after N days" (H5). Piller's migration (reduced) and internode (unchanged) readouts come from different treatment windows and different ages, so time and readout are confounded | one exposure window, same in the three arms, reported |
| Neuronal-activity feedback | a bath antagonist lowers both receptor signalling and, probably, network activity and spontaneous synaptic release, which in fish itself drives OPC calcium (P3e) and OPC division (P2a); so receptor and activity effects are not separable in one arm | the matched-activity comparator separates them (third contrast, H1) |
| Region | spinal cord and hindbrain; Stage 1 reads somatosensory cortex layer 4. Fish white matter is not cortex (background, not sourced here) | the cortical field |
| Stage markers | the programme's newly-formed markers (BCAS1, Enpp6) are mouse; no fish equivalent is in the sources read (UNCONFIRMED) | the markers are the readout |

## 5. What each fish outcome would favour for the Stage 1 question (AMPAR-dependent oligodendrocyte maturation)

The two routes: E1 predicts the newly formed count falls under a block; E2a predicts it rises (H2). "Reduced, unchanged, increased" below refer to the fish readout.

| Fish outcome | What it would favour | What it could not exclude | Does it change any Stage 1 label or the Stage 2 trigger? |
|---|---|---|---|
| **Reduced** (as the migrating-OPC count in Piller, P1c) | E1-direction support in a second species, for migration | E2a, because a migration count is not a differentiation count; a reduction caused by lower activity, because the fish arm has no matched comparator | No: Stage 1 labels depend on its own contrasts and engagement; none can take a fish result |
| **Unchanged** (as the internodes of Piller, P1f) | nothing, unless engagement is shown; a bath arm without engagement is UNRESOLVED in the brief's own terms (H4) | a true null; two opposing routes that cancel; no block in the brain | No |
| **Increased** (not reported in any fish record read) | the E2a direction in the fish, the only outcome that would be new for the lineage | a non-receptor activity effect; that cortex at P8 behaves alike | No: a hypothesis for the mouse arms that Stage 1 already tests |

Every row ends in the same place because the Stage 1 labels O1 to O7 (H8 and the brief's section 10) are assigned from the mouse contrasts and validity conditions fixed before data. The fish arm could only enter as a prior, and the brief fixes decisions without priors.

## 6. What the fish arm would NOT show about a Wwox-deficient animal

It uses wild-type animals. It would not show any property of a Wwox-deficient animal: no loss of the gene, no seizure state, no onset age, no cortical network, no effect of any drug in a patient, no functional myelin readout. It would not show that a systemic block in a P8 mouse pup acts as it does in a bath-treated embryo. A fish line lacking wwox would answer a different question (section 8) and is not part of this arm.

## 7. Would it change the Stage 1 decision rule, or only add a measurement?

Only add a measurement. The one place where a fish arm looks as if it could bear on a decision is the open design question on the exposure window (brief section 15, question 4), because a fish time course is cheap. Piller's two readouts come from different windows and ages (section 4), so they cannot show whether the sign depends on exposure length, and the brief already makes the window a reported variable rather than a rule. The one thing a larva offers that a pup does not, live single-cell tracking and genetic mosaics, was used for the cell-autonomy of the receptor effect on migration (P1m); the mouse genetic route already addresses cell-autonomy for the newly formed count (the brief's route E1 source), so the fish adds a second species for a question Stage 1 does not ask. The shared preparation is not a shared test: of the two contrasts a fish arm could mirror, the test-against-vehicle one is also in Stage 1 (investigated only in fish), and the test-against-comparator one is not available in fish.

Recommendation as a research decision: **drop** the fish side arm from the Stage 1 brief. The published fish observations (section 2) are kept as sign-context in the notes, not as a measurement to be commissioned.

## 8. The sleep side: could a wwox germline fish line fill the vertebrate sleep gap? (questions only)

The gap: no vertebrate sleep datum for Wwox and no sleep datum in a WWOX-DEE child; the only data are two fly datasets that differ in direction and one human locus below genome-wide significance (M9). In the earlier map, a rest/wake readout in a stable wwox line stands best of all pairings, but only if a germline line is viable to 6 dpf (M8, M5). The catalogue lists four sa-prefix point alleles (two stop_gained, two splice_donor) with no phenotype annotation (M6). What a partner would need to know first:

1. Does any of the four alleles exist as a living stock, who holds it, and is a null produced by a stop or a splice allele confirmed at the transcript level?
2. Are homozygotes viable to the age of tracking? The only viability observation is the morphant dying within one week (M7); germline viability is not published (M8).
3. Is the zygotic phenotype masked by a maternal contribution, so that maternal-zygotic mutants would be needed? (background; not sourced here)
4. On what genetic background are the alleles, how many outcross generations, and which co-segregating variants remain? (background; not sourced here)
5. Is there compensation within the gene family or by a related gene? An example in this species of a related gene rising in a mutant exists (gria2b up in gria4a mutants, P1j); nothing is known for wwox, and the earlier map names a single zebrafish wwox record (M6). Measure the transcript of wwox and of any related gene in homozygotes before behaviour.
6. Does the line reproduce the morphant's oedema (M7)? A separate check on the morphant, not on sleep.
7. Is there a seizure-like state in the line? None is known either way, and a rest/wake difference separates a seizure-independent contribution only if seizure-like activity is also absent (the programme's sleep map states the same logic for mouse).

What a fish rest/wake result would not show: fish sleep is defined by inactivity; a larva is diurnal, without medication; the sign or size of a difference would not map to a child's sleep.

## 9. Validation rule (research decisions only)

- **Decision named:** whether the fish side arm is added to the Stage 1 brief, kept as a held lead, or dropped.
- **Minimum useful result:** a fish outcome that would change a Stage 1 label or the Stage 2 trigger. That would need, in the fish arm: measured engagement in the larva, an activity comparator that matches by measurement, and a stage-specific count of newly formed cells with a marker equivalent to the mouse one. None is established in the sources read.
- **GO action (the three conditions met by a laboratory before the first larva):** name the arm in the brief as a labelled side arm, "first look, feasibility UNCONFIRMED, never a substitute for the mouse readout".
- **NO-GO consequence (the conditions not met, which is the present state):** the arm is not named; Stage 1 proceeds unchanged; the published fish observations of section 2 stay as sign-context.
- **Inconclusive use:** a fish result without engagement is recorded as "fish arm not informative for the P8 question", never as a negative for the mouse question.
- **Sleep line (a separate decision, unchanged):** the wwox germline line stays named as the first vertebrate sleep readout only after the questions of section 8 are answered by a partner; the fish map's rule for it stands.
