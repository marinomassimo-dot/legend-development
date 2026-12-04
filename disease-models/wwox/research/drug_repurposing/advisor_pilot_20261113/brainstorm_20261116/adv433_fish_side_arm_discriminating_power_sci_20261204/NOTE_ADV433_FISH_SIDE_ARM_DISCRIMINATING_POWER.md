# Could a fish side arm discriminate anything the mouse Stage 1 does not? (ADV-433 design note, SCI, 2026-12-04)

Hypothesis level. Not medical advice; no treatment guidance; concerns wild-type animals and published aggregates only; no individual-level information. No dose, concentration, amount or schedule of any compound appears here: compounds appear by name or class only. Source ids (H1..., M1..., P1a...) point to `SOURCE_LINES_ADV433.md`. Depth labels: BODY-PMC (main text and legends read; figure images not viewed), ABS (abstract only), SCAN (searched for antagonist strings only; results not read). UNCONFIRMED = only a laboratory or a partner can settle it. Date of every absence sentence: 2026-12-04.

## 0. The question and the answer in short

Question: before any fish work is named in the perampanel myelin Stage 1 brief, could the proposed fish side arm (wild-type oligodendrocyte-reporter larvae with a bath-applied AMPA-receptor antagonist beside the mouse arms) discriminate anything the mouse Stage 1 does not?

Answer: no, on the evidence read. It would add a measurement, not a discrimination, for three reasons given below: (1) the contrast Stage 1 is built around (receptor signalling against activity, the third contrast K3 of section 1) has no fish counterpart in the sources read (no measured engagement, no activity-matched comparator, section 4); that is "not established in the sources read", not a proof that none could be built; (2) the published fish readouts are of a different kind (migration, sheaths per cell or per somite) from the Stage 1 primary count (absolute density of newly formed cells in cortex), so a fish outcome cannot be placed on the Stage 1 label scale; (3) even a fish arm that met the conditions of section 9 would give a result about fish, which reaches Stage 1 only as a prior, and the question for a decision is whether it would change a Stage 1 design choice (section 7). A premise of the earlier fish map is also corrected: an earlier version of the proposed experiment (NBQX on wild-type zebrafish with an OPC and internode readout) has already been published (section 2); what the proposed arm would add to it is what that paper lacks (engagement, a matched comparator, a stage-specific count). Recommendation: drop it from the Stage 1 brief (section 7).

## 1. What Stage 1 already varies and reads (from the brief, ADV-405 version 1.1)

- Varies: a systemic AMPAR block (test compound) against vehicle and against a comparator of a different mechanism that lowers a measured activity index by the same measured amount, in healthy wild-type mouse pups, one pup per arm per litter, 8 litters (H1).
- Reads: the absolute density, per area of cortex layer 4 (somatosensory, the brief's pre-declared field, H15), of cells positive for a newly-formed-cell marker at P8, with a second marker that must agree in direction (H8); progenitor density is the control, because the two routes agree on it (H17, H3).
- The three contrasts (H13): K1 test compound against vehicle; K3 test compound against the matched comparator; K2 comparator against vehicle. K3 is the one that separates a receptor effect from an activity effect. The study-level labels O1 to O7 (H14) are assigned from these contrasts plus engagement and activity checks.
- Design size (H15): 24 counted animals, 8 per arm, from 8 litters, one pup per arm per litter; Stage 2 is the same three arms at P14.
- The question the count answers: which of two published routes operates in a healthy P8 brain; they predict opposite signs for the same count (H2). Route E1: AMPAR signalling supports new cells, so a block lowers the count. Route E2a: activity or AMPAR signalling restrains early differentiation, so a block raises it.
- The separation of "receptor" from "activity" is K3 (test against matched comparator). A flat result without verified engagement is UNRESOLVED, never negative (H4); engagement is measured in 4 sentinel pups per arm (H16); a FLAT label needs an equivalence test (H8).
- The exposure window is the laboratory's choice and is reported with the result as "after N days", because a longer exposure favours E1 and a shorter one E2a (H5).
- Stage 2 (P14) is read only if Stage 1 is informative (H7). The brief's absence statement covers rodents between birth and P21 only (H6); it says nothing about fish.

## 2. What fish and amphibian literature holds (checked by content; strings, corpus and date in `QUERIES_ADV433.tsv`)

**A correction first.** The earlier fish map said no antagonist study of fish oligodendrocyte counts was found and that the antagonist arm "is to be built" (M1, M2). That was read from the abstract of Piller 2021 (P1a says only "genetic and pharmacological perturbation"). The full text, reached through the PMC article page on 2026-12-04 (two other routes had returned an HTTP 500 and an abstract only), contains exactly that experiment:

| Item | What the paper reports (Piller 2021, zebrafish, PMID 33975920, BODY-PMC) | Source line |
|---|---|---|
| Preparation | wild-type (gria4a +/+) embryos; bath treatment with the AMPA-receptor inhibitor NBQX against a DMSO vehicle; imaging at 56 to 72 hpf | P1b, P1c |
| Readout 1 | dorsally migrated nkx2.2a+/olig2+ OPCs per somite: significantly reduced with NBQX (p = 0.0305; DMSO n = 31, NBQX n = 30; the legend line does not say whether n counts animals or somites) | P1c, P1d |
| Readout 2 | OPC proliferation and cell death per somite: stated by the authors as not affected in wild type; the text gives means (cell death 0.20 against 0.46 per somite, proliferation 0.40 against 0.38) with "data not shown" and cites no test | P1e |
| Readout 3 | myelin internodes per somite and internode length (imaged at 3 dpf, the age the paper gives, P1o): NOT significantly changed by NBQX in wild-type and heterozygous larvae (wild type n = 22 and 25); decreased in gria4a mutant larvae (p = 0.0347 and 0.0497) | P1f, P1g, P1o |
| Genetics | gria4a mutants: fewer dorsal internodes at 3 dpf; transplant mosaic reported by the authors as showing a cell-autonomous OPC migration defect; increased expression of the gria2b subunit gene in mutants and heterozygotes | P1h, P1n, P1m, P1j |
| Caveats the authors state | eight AMPAR subunit genes in zebrafish; NBQX is "a generic AMPAR antagonist"; NBQX has an opposite effect on migration and myelination in wild type and gria4a mutants | P1i, P1k, P1l |
| What it does not give | no engagement measurement, no activity measurement, no matched comparator, no stage-specific newly-formed-cell count, no cortex: not found in the lines read (a limit of excerpts; the PMC page was searched for the strings antagonist, NBQX, CNQX, GYKI, perampanel and only NBQX was used) | P1b to P1l, QUERIES Q13 |

Other fish records (zebrafish; larval spinal cord in the records that name a region; Turan 2021 names larvae and adult brain), by what they vary and read:

| Record | Varies | Reads | Direction for the lineage | Depth |
|---|---|---|---|---|
| Mensch 2015 | block of synaptic vesicle release; stimulation of activity | sheaths per oligodendrocyte | block fewer sheaths; stimulation more | ABS (P3a) |
| Hines 2015 | silencing single axons | axon selection, sheath stability | initiation did not require activity; wrapping of silenced axons retracted more | ABS (P3b) |
| Koudelka 2016 | tetanus toxin in single neurons | sheath number and length | fewer and shorter in reticulospinal axons; entirely normal in CoPA axons (a null by neuron type) | ABS (P3c) |
| Almeida and Macklin 2023 | neuronal activity | repetitive ensheathment | independent of activity (a null for that step) | ABS (P3d) |
| Marisca 2020 | activity and calcium | OPC division and differentiation | activity-dependent division of one OPC subgroup; that subgroup is distinct from the cells that generate differentiated oligodendrocytes | ABS (P2a) |
| Li 2024 | synaptic genes dlg4a/b, gphnb, nlgn3b | OPC differentiation, myelination | impaired when disrupted; spontaneous release integral to OPC calcium | ABS (P3e) |
| Almeida 2021, Masson 2025 | vesicle fusion; dlg4a deletion in oligodendroglia | sheath growth | reduced | ABS (P3f, P3g) |
| Turan 2021 | a glial glutamate-sensor transgene; an agonist rescue | oligodendrocyte-lineage cell number, myelin genes | fewer cells with the sensor | ABS (P3h) |

Across the records read (mostly at abstract depth) the reported results for "less activity or less glutamate signalling" are fewer or shorter sheaths, fewer migrating OPCs, or no change; I found no record that reports more differentiating cells. Piller's authors do put forward, as a hypothesis and not as a result, that calcium-permeable AMPAR signalling may block differentiation while calcium-impermeable signalling may stimulate it, and they note NBQX has an opposite effect on migration and myelination in wild type and gria4a mutants (P1l); the direction in mutants was not read at panel level. That does not contradict route E2a, because none of these records reads a stage-specific absolute count of newly formed cells (their units are migration, sheath number or length per cell or per somite). Null or contradicting items: Piller internodes unchanged in wild type (P1f); Koudelka CoPA axons normal (P3c); Almeida and Macklin repetitive ensheathment independent of activity (P3d); Hines initiation did not require activity (P3b). A 2023 review states the findings "still do not provide a clear picture" (P3j).

Antagonist strings (NBQX, CNQX, GYKI, perampanel, AMPA, DNQX, kynurenic, talampanel) were searched in the PMC page text (references included) of ten zebrafish oligodendrocyte or myelin papers (Marisca 2020, Hines 2015, Mensch 2015, Koudelka 2016, Almeida 2021, Braaker 2025, Masson 2025, Czopka 2013, Almeida and Macklin 2023, Madden 2021; Li 2024 and Turan 2021 have no PMC id and were read at abstract level only): an oligodendrocyte-lineage antagonist experiment occurs only in Piller 2021 (other hits were reference lists, an introduction, or a recording medium for conduction) (QUERIES Q12). Amphibians: PubMed returned no record for a Xenopus or tadpole query with oligodendrocyte and glutamate receptor; Europe PMC titles show Xenopus used for demyelination, remyelination, label-free imaging and a visual-stimulus pattern study (P4a), none with an AMPAR antagonist (QUERIES Q3, Q8, Q10). Not found after those strings, those corpora and this date; not "never".

## 3. The fish arm as it would be written

- **Variable varied:** a bath-applied AMPA-receptor antagonist against vehicle, in wild-type oligodendrocyte-reporter larvae (M3). Route, exposure and any measure of brain exposure are left to the laboratory; none is given here.
- **Variable read:** oligodendrocyte-lineage cell counts and myelin sheaths in spinal cord or hindbrain.
- **Readout in words:** under a blind scorer, how many oligodendrocyte-lineage cells of a defined position, and how many myelin segments of what length, a larva of a given age has after the treatment compared with vehicle-treated siblings.
- **An earlier version of an experiment of that shape has been published (section 2), once, with OPC-migration, proliferation, death and internode readouts, without engagement, activity matching or a stage-specific count.**

## 4. Fish-specific confounds, and which of them the Stage 1 design already removes

| Confound | In the fish arm | In Stage 1 |
|---|---|---|
| Paralogues | eight AMPAR subunit genes; a mutant of one raises another (gria2b up in gria4a mutants, P1j); NBQX blocks all subunits (P1k) and the paper's own result differs between wild type and mutant (P1l). The earlier map lists one zebrafish wwox record and did not search for a second copy (M10) | one gene set; the test compound's action is stated by class and the brief says it may act on kainate receptors, so the arm is named AMPA/kainate |
| Age mapping | larval ages at 56 to 72 hpf and 3 dpf (the readout ages of Piller, which are the same age by convention, P1o) against P8 cortex; the unit of mapping (a day, a stage of first myelination, a fraction of the myelination period) is not stated in any source read: UNCONFIRMED | the age is P8 by design |
| Exposure route in water | bath uptake into the larval brain is not measured in any fish source read; no engagement figure exists (P1b to P1l); a flat result cannot be called FLAT under the brief's own rule (H4) | sentinels with measured AMPA-evoked response relative to vehicle (H4) |
| Acute against chronic | a short exposure beside a short readout window; the mouse design reports "after N days" (H5). Piller's migration (reduced) and internode (unchanged) readouts come from two experiments whose treatment windows differ (the windows are omitted here as a schedule, P1o), so exposure length and readout type are confounded | one exposure window, same in the three arms, reported |
| Neuronal-activity feedback | a bath antagonist lowers both receptor signalling and, probably, network activity and spontaneous synaptic release, which in fish itself drives OPC calcium (P3e) and OPC division (P2a); so receptor and activity effects are not separable in one arm | the matched-activity comparator separates them (third contrast, H1) |
| Region | spinal cord (the region named in the records that name one); Stage 1 reads cortex layer 4. Fish white matter is not cortex (background, not sourced here) | the cortical field |
| Stage markers | the programme's newly-formed markers (BCAS1, Enpp6) are mouse; no fish equivalent is in the sources read (UNCONFIRMED) | the markers are the readout |

## 5. What each fish outcome would favour for the Stage 1 question (AMPAR-dependent oligodendrocyte maturation)

The two routes: E1 predicts the newly formed count falls under a block; E2a predicts it rises (H2). "Reduced, unchanged, increased" below refer to the fish readout.

| Fish outcome | What it would favour | What it could not exclude | Does it change any Stage 1 label or the Stage 2 trigger? |
|---|---|---|---|
| **Reduced** (as the migrating-OPC count in Piller, P1c) | literature-level support for the E1 direction in a second species, for a migration readout; not a Stage 1 label | E2a, because a migration count is not a differentiation count; a reduction caused by lower activity, because the fish arm has no matched comparator | No: Stage 1 labels depend on its own contrasts and engagement; none can take a fish result |
| **Unchanged** (as the internodes of Piller, P1f) | nothing, unless engagement is shown; a bath arm without engagement is UNRESOLVED in the brief's own terms (H4) | a true null; two opposing routes that cancel; no block in the brain | No |
| **Increased** (not reported as a result in the records read; Piller's authors state a related hypothesis, P1l) | literature-level support for the E2a direction in the fish, the only outcome that would be new for the lineage | a non-receptor activity effect; that cortex at P8 behaves alike | No: a hypothesis for the mouse arms that Stage 1 already tests |

"Favour" in the second column means support in the published literature for a route, in fish, not a Stage 1 label. Every row ends in the same place because the Stage 1 labels O1 to O7 (H14) are assigned from the mouse contrasts and validity conditions fixed before data (H8). A fish outcome could only enter as a prior for which route to expect, and the question for a decision is whether any prior would change a Stage 1 design choice (section 7).

## 6. What the fish arm would NOT show about a Wwox-deficient animal

It uses wild-type animals. It would not show any property of a Wwox-deficient animal: no loss of the gene, no seizure state, no onset age, no cortical network, no effect of any drug in a patient, no functional myelin readout. It would not show that a systemic block in a P8 mouse pup acts as it does in a bath-treated embryo. A fish line lacking wwox would answer a different question (section 8) and is not part of this arm.

## 7. Would it change the Stage 1 decision rule, or only add a measurement?

Only add a measurement. The one place where a fish arm looks as if it could bear on a decision is the open design question on the exposure window (brief section 15, question 4), because a fish time course could be run on many treatment lengths (no cost figure is sourced). Piller's two readouts come from two experiments with different treatment windows and different readout types (section 4), so they cannot show whether the sign depends on exposure length, and the brief already makes the window a reported variable rather than a rule. The one thing a larva offers that a pup does not, time-lapse imaging (P1a) and genetic mosaics, was used by Piller for the cell-autonomy of the receptor effect on migration (P1n, P1m); the mouse genetic route already addresses cell-autonomy for the newly formed count (H9, read at P14), so the fish adds a second species for a question Stage 1 does not ask. A shared preparation is not a shared test: of the contrasts of H13, a fish arm could mirror K1 (test against vehicle), which Stage 1 already measures in the right species and region, so in the fish it would be investigated only; K3, the contrast that separates receptor from activity, has no fish counterpart in the sources read; K2 (comparator against vehicle) is not discussed because no fish comparator is established.

Criterion for the three outcomes of the decision: DROP means no condition could be written under which the arm would change a Stage 1 design choice (comparator class, exposure window, marker set, Stage 2 trigger); HELD LEAD would mean such conditions exist and are not yet met. I found no such design choice: the conditions of section 9 would make a fish result discriminate between routes in fish, but the Stage 1 choices above are set by mouse measurements (H5, H7, H13). Hence drop, not held lead.

Recommendation as a research decision: **drop** the fish side arm from the Stage 1 brief. The published fish observations (section 2) are kept as sign-context in the notes, not as a measurement to be commissioned.

## 8. The sleep side: could a wwox germline fish line fill the vertebrate sleep gap? (questions only)

The gap: no vertebrate sleep datum for Wwox and no sleep datum in a WWOX-DEE child; the only data are two fly datasets that differ in direction and one human locus that the authors state did not reach conventional genome-wide significance (M9, M12). In the earlier map, a rest/wake readout in a stable wwox line stands best of all pairings, but only if a germline line is viable to 6 dpf (M8, M5). The catalogue lists four sa-prefix point alleles (two stop_gained, two splice_donor) with no phenotype annotation (M6). What a partner would need to know first:

1. Does any of the four alleles exist as a living stock, who holds it, and is a null produced by a stop or a splice allele confirmed at the transcript level?
2. Are homozygotes viable to the age of tracking? The only viability observation is the morphant dying within one week (M7); germline viability is unknown in the earlier map (M8).
3. Is the zygotic phenotype masked by a maternal contribution, so that maternal-zygotic mutants would be needed? (background; not sourced here)
4. On what genetic background are the alleles, how many outcross generations, and which co-segregating variants remain? (background; not sourced here)
5. Is there compensation within the gene family or by a related gene? An example in this species of a related gene rising in a mutant exists (gria2b up in gria4a mutants, P1j); nothing is known for wwox, and the earlier map lists a single zebrafish wwox record (M10). Measure the transcript of wwox and of any related gene in homozygotes before behaviour.
6. Does the line reproduce the morphant's pericardial oedema (M11)? A separate check on the morphant, not on sleep.
7. Is there a seizure-like state in the line? None is known either way, and a rest/wake difference separates a seizure-independent contribution only if seizure-like activity is also absent (the programme's sleep map states the same logic for mouse).

What a fish rest/wake result would not show: fish sleep is defined by inactivity; a larva is diurnal, without medication; the sign or size of a difference would not map to a child's sleep.

## 9. Validation rule (research decisions only)

- **Decision named:** whether the fish side arm is added to the Stage 1 brief, kept as a held lead, or dropped.
- **Minimum useful result:** a fish outcome that would change a Stage 1 design choice (comparator class, exposure window, marker set or Stage 2 trigger). Before any fish outcome can be informative about the receptor-against-activity question, the fish arm would need: measured engagement in the larva, an activity comparator that matches by measurement, and a stage-specific count of newly formed cells with a marker equivalent to the mouse one. None is established in the sources read.
- **GO action (the three conditions met by a laboratory before the first larva, and a design choice identified that a fish result could change):** name the arm in the brief as a labelled side arm, "first look, feasibility UNCONFIRMED, never a substitute for the mouse readout". Without the identified design choice the conditions alone give a held lead, not GO.
- **NO-GO consequence (no Stage 1 design choice identified and the conditions not met, which is the present state):** the arm is not named; Stage 1 proceeds unchanged; the published fish observations of section 2 stay as sign-context.
- **Inconclusive use:** a fish result without engagement is recorded as "fish arm not informative for the P8 question", never as a negative for the mouse question.
- **Sleep line (a separate decision, unchanged):** the wwox germline line stays named as the first vertebrate sleep readout only after the questions of section 8 are answered by a partner; the fish map's rule for it stands.
