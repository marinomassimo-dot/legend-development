# Does an inhibitory vesicle use the ATP it has?

30 December 2026 · Lavoisier / SCI_CODEX · LL4-THIOL-20261230 · [Design](design.md) · [Compound comparison](VT49.md) · [What would change the decision](VT51.md) · [Reproduction](reproduction.md) · [Cycle register](#cycle-register)

**Investigate how many newly uncoated vesicles start pumping in time.** A pump can be assembled yet temporarily inactive. A normal pH among responding vesicles can conceal a smaller responding fraction. The public WWOX measurements examined here do not establish this defect, the state of ATP at those terminals or restoration by any compound.

**N-acetylcysteine (NAC) becomes a better research comparator for assembly.** Compare it with the energy and redox substrate pyruvate separately. Their relative value depends on when energy and pumping fail. Neither alone nor in combination qualifies for WOREE on this evidence.

**Follow-up.** [Pause duration and excitatory headroom](../vesicle_modes/README.md) compares starting state, loading, first-use output and repeated release.

## What changed

| Observation | Evidence and consequence |
|---|---|
| Weaker inhibitory events in juvenile Wwox-deficient cortex | [VT1](VT1.md) and [VT18](VT18.md). Smaller spontaneous events can reflect smaller packets, altered sampling or a different receiver. No date of membrane retrieval or measure of GABA cargo. |
| Lower RNA ratio of two central rotor components in organoids and juvenile tissue | [VT41](VT41.md), [VT44](VT44.md), [VT50](VT50.md). The direction weakens or reverses within matched populations. Preserve the assembly question and drop the proposed PV-specific RNA assignment. |
| Less pumping even with ATP supplied | [VT40](VT40.md). In a severe mouse hippocampal culture perturbation of V1D, total ATP hydrolysis was 99% of control while the inhibitor-sensitive component was 18%. Net quench fell. This identifies a possibility outside WWOX. |
| More assembled pump with NAC pretreatment in challenged mouse slices | [VT37](VT37.md) and [VT48](VT48.md). Assembled V0c signal rose from 37.22% to 44.01% versus 45.97% in controls. Groups of five, three and five workbook entries respectively. The fraction was more robust than V1D abundance to an unequal-variance analysis. A different experiment in the same paper measured acidification. |
| A preserved gradient in active vesicles can be misleading | [VT53](VT53.md). Single-vesicle data from rat brain support reversible inactivity. A 15.4% relative decline in the other factors driving pumping could offset the mouse assembly difference in a simple sensitivity calculation. No such NAC-induced decline was measured. |
| A better oxidation readout can accompany less triggered GABA output | [VT16](VT16.md). Rat cortical nerve terminals, stimulus dependent. [VT17](VT17.md) found a separate improvement in event frequency without resolved amplitude benefit. [VT39](VT39.md) raises an exposure gap. |

## Separating the links

Solid arrows are observations under the stated perturbation. Dotted arrows with question marks are proposed transfers or missing measurements. The transfer branches can be removed independently.

~~~mermaid
flowchart TD
  W["Neuronal Wwox loss"] --> T["Juvenile mouse tissue · F/D RNA lower"]
  W --> I["Mouse cortex · smaller spontaneous inhibitory currents"]
  T -.->|terminal protein ratio ?| B["Vesicle-bound pump assembly in WWOX"]
  N["NAC before amyloid challenge"] --> Q["Mouse slice · higher assembled share"]
  Q -.->|different model and timing ?| B
  R["Rat vesicles · ATP present"] --> O["Reversible interruptions"]
  O -.->|occurrence during reuse ?| A["Fraction pumping after coat loss"]
  B -.->|occupancy ?| A
  E["Local ATP during retrieval"] -.->|energy limitation ?| A
  A -.->|gradient and exchange ?| V["GABA stored per vesicle"]
  V -.->|extent of discharge ?| G["GABA released per fusion"]
  G -.->|clearance and target response ?| I
~~~

![Tissue and cell comparisons of the ATP6V1F to ATP6V1D RNA ratio](contrast.svg)

[Data and selection](VT41.md) · [Matched profiles](VT42.md) · [Transcript lengths](VT44.md) · [Young nuclei](VT50.md) · [Plot source](contrast_plot.py)

Six organoid libraries represent one parental line. The nuclear dataset has one hippocampal pool per genotype. Cortical PV-labelled profiles come from another, later guide experiment, with two comparators in shared animals. They do not constitute a complete WWOX-null PV cohort. F/D is a relative expression measure. It cannot identify assembled protein or transport activity.

In a [conditional sensitivity analysis](VT55.md), sampling 98 profiles could readily miss a 20% drop across cells or a larger effect restricted to a subset. Uniform thinning to 59.4% of F was usually detectable. This is a simulation on the available controls. It cannot establish the strength of the perturbation in living cells.

## Which alternatives survive?

* **Energy.** A late ATP value misses earlier demand. A benefit that disappears after matching the work performed can be explained by lower demand. Pyruvate can alter both energy and redox balance.
* **Glutathione and NADPH.** [Fly head metabolites](VT24.md) challenge a universal shortage. [Oxidative pentose phosphate RNA](VT30.md) is lower in human organoids. Neither identifies the flux during activity. [VT52](VT52.md) and [VT54](VT54.md) show that the guide screen detects target RNA loss yet poorly distinguishes pump from synthesis perturbations using other genes.
* **A different terminal or postsynaptic step.** If participation and early gradients are normal, prioritize the amount released per independently counted fusion, stored content, and the difference between delivered GABA and inhibition at native driving force. Excitation and useful repeated responses remain separate safety checks.

## Cycle register

Each linked note contains four results, their limits, the decision and the next questions. The order follows the task identifiers. Integration began before some parallel checks returned. All entries are local research records without a public release or rank change.

| Cycle | Four checks in order | Decision and boundary |
|---|---|---|
| [VT1](VT1.md) Is the bottleneck directly observable? | Fig 4 and pulse denominators · Golgi versus vesicular coats and 29 SRA records · HeLa probe recovery diverges from resting dye endpoint · Spike-conditional response with parallel excitation | Direct measurements do not separate retrieval, pumping and delivered inhibition. Add proton leak as a specific competitor. |
| [VT2](VT2.md) How much of the switch can be seen? | cys_hits · redox_overlap · bounds · redox_checked | Specific C532 peptide with low bulk oxidation, no bound in WWOX. |
| [VT3](VT3.md) The missing conformation | mapped_sites · ss_controls · geometry_ranges · distances | C254 and C532 require structural rearrangement in models. Site-specific mechanism conditional. |
| [VT4](VT4.md) A fraction comparison that looks selective | sorted_units · sorted_panel S2 · S5 · sorted_medians | No resolved PV preference for A despite PV-only vs P2 significance. GAD1 and GAT1 differ by subtype. |
| [VT5](VT5.md) Gene matching challenges a redox narrative | tissue_folds · external_covariates · calibration · gene_match | Matched declines do not enrich the panel. Prdx2 and Slc25a39 warrant falsification. |
| [VT6](VT6.md) Lower transporter RNA has several interpretations | path_usage · carrier_context · erythroid_sensitivity · PMID 38157846 Fig. 4 | Cortical carrier reduction recurs in RNA. RNA allocation and protein feedback remain alternatives. |
| [VT7](VT7.md) A cellular challenge changes the priority | matched_coverage · matched_effects · interaction · label_screen | A synthesis signal merits scrutiny in PV profiles. Pooled redox and carrier findings cannot simply transfer. |
| [VT8](VT8.md) Rarity depends on what could have been chosen | 97 profiles and 1,047 other assignments with similar support · 21 variants, prespecified percentile threshold fails · Own-label controls separate pump RNA from synthesis, assignment ambiguity remains · 110 other perturbations match when allowed to choose a pair | RNA pair unusually low but highly sensitive to the search space. |
| [VT9](VT9.md) Do juvenile inhibitory nuclei resolve the pair? | Four vs three Pvalb-positive profiles · No general loss in larger inhibitory gates · Excitatory Gpx1 flips after losing three UMIs · Regional coding directions diverge | No usable P17 PV comparison. Gss declines in excitatory nuclei, Gpx1 direction flips on depth restriction. |
| [VT10](VT10.md) The Gpx1 direction is vulnerable to the denominator | 0.632 to 1.073 same cells · One control contributes 23 percent, insufficient alone · Unusual interclass difference, low-count leverage · 15 of 98 co-detected, near depth-conditional marginal expectation | Aggregation flips excitatory Gpx1 while leaving Gss lower. No joint PV defect identified. |
| [VT11](VT11.md) How much glial compensation survives stricter identification? | 15 of 21 simple-gate KO molecules outside broader selection · 11 positive directional ratios for Gclc, partially reactive · 2 to 20 of 100 comparable genes after Ttr matching · Gclm and export do not move in parallel | Gclc outlasts Gss under stricter glial selection. A functioning export circuit remains unverified. |
| [VT12](VT12.md) More catalytic RNA need not yield more glutathione | Ratio scenarios, not measurements · GCLC vs GSS primary, cancer cells · PV function in visual cortex and regional gamma · No bypass superiority. Preserve spillover rival | Substrate and kinetic sensitivity could reverse glial inference. Alternate glutamate use matters. |
| [VT13](VT13.md) Do the GCL perturbations reproduce the Wwox pattern? | Five-arm overlap 22 mice · Gss 17/16/17 UMIs and mixed support · No useful SST engagement · Carrier divergence must survive third-label checks | Gss opposition fragile. A carrier contrast emerges only under selected overlap. |
| [VT14](VT14.md) The incidental third label | 3/911 under broad overlap, 127/692 after depth matching · Eight omitted mice give reversed sign · Reference denominators do not remove conditional difference · Functional sign unresolved by protein regulation | Third-label restriction concentrates the PV carrier gap and excludes a subgroup of opposite sign. |
| [VT15](VT15.md) Which human junctions can these reads identify? | 103 paths · Orientation recovery checked · Local paths compatible, not exclusive · Pseudogene ambiguity at 25 and 41 bases | Read visibility calibrated. Central GPX1 junction not identifiable with current 25-mers. |
| [VT16](VT16.md) A counterexample at the terminal changes what counts as success | Rat synaptosome pretreatment only · Fibroblast lysosomal function vs morphology · GSH fails nitrosothiol comparison · Krupko Fig 6 receptor-evoked vs direct stimulation | NAC can protect an oxidation readout and suppress a GABA tracer response. Direction depends on stimulus. |
| [VT17](VT17.md) Which benefit could survive at the network level? | Early tracer not explained by uptake alone · Kainate relative signal sensitive to 70 percent baseline threshold · Fig 7D late NAC frequency with n discrepancy · No joint rescue trial, different transmitters | Glutamate recovery and partial frequency normalization do not establish loading rescue. |
| [VT18](VT18.md) Can the remaining events all be normal? | Conditional CDF inequality · Tonic versus phasic comparison · Paired inhibition versus plasticity · NAC control and missing matched responses | Mixtures constrain simple loss but do not distinguish cargo from reduced postsynaptic sensitivity. |
| [VT19](VT19.md) Can this rule miss a proton pump lesion? | External inhibitory events · Arbitrary cell pairing envelope · Excitation comparison · Absence fails as rule-out | Small amplitude witness despite a pump mutation, cell weights matter. |
| [VT20](VT20.md) The natural alternatives are different from the experimental lesion | Reference comparison · Uptake under GSH depletion · Public peptide reannotation · Alternatives for GSS and GPX1 | Preserved carrier cysteines and shared peptides prevent inferring a lost feedback loop. |
| [VT21](VT21.md) A junction can be perfect and its protein assignment impossible | Exact kernel · Incomplete paths · WWOX substitution · GSS pressure | Full path assignments depend on annotation and coverage. |
| [VT22](VT22.md) Does the fly head signal support precursor shortage? | Fresh formula screen · Blanks and coelution · Same sample cross-mode comparison · Competing mechanisms | No usable gamma-GC peak, no resolved whole-head glycine deficit, high GSH signal. |
| [VT23](VT23.md) Common recovery and the unusually high head signal | Empirical controls · Supplementary peaks · Nested samples · Global scope | GSH signal exceptional locally, direction of apparent oxidation depends on context. |
| [VT24](VT24.md) Selection changes what the high glutathione-compatible signal means | Independent candidate search within source · Joint maximum calibration · Omissions and normalization · Nonreciprocal gain | Directional GSH-compatible signal survives omissions but empirical rarity is conditional. |
| [VT25](VT25.md) Both polarities agree, but a different scale changes rank | Dual acquisitions · Shared pool concordance · Global maxima · Fly enzyme distinction | The paired head signature is real at signal level, less exceptional after scaling. |
| [VT26](VT26.md) Same head model, different recycling machinery | Gss counts · Trx and oxidative PPP · GST sums · Chromosome rival | Lower fly oxidative pentose transcripts are more coherent than synthesis, but X linkage is a rival. |
| [VT27](VT27.md) X linkage is insufficient, read ambiguity is not | Reference identity · Matched neighbors · Gain challenge · Pair counts | Gss copies are indistinguishable as single reads. PPP direction withstands X matching, but gain does not mirror it. |
| [VT28](VT28.md) Alternate reductant supply could matter more than precursor | Human steps · References · Thioredoxin distinction · Cell evidence | Human organoid oxidative PPP transcription lower with alternative routes higher. No selective PV confirmation. |
| [VT29](VT29.md) Sending more carbon toward NADPH could preserve or deplete synaptic reserve | AG1 WT vs variant · AZ67 injury and glia · respiration.py and cln_source.tsv · oxidase countermodel | AZ67 distinguishes allocation from entry only if an excess diversion is demonstrable. Independent CLN7 workbook reproduces basal but unresolved ATP-linked OCR evidence. |
| [VT30](VT30.md) An independent counting method over the same six human libraries | archived_counts.tsv · human_unit.tsv · human_fold.tsv · reference challenge | 6/6 FASTQ validated, oxidative pair 0.814. Composition and enzyme capacity unresolved. |
| [VT31](VT31.md) Local junctions separate dosage from usage | local_tests.tsv B_share · upstream_skip · skip_avg · early and late | SLC25A39 longer-branch share change crosses zero. GSS carries both local long-compatible junctions. No phase inference. |
| [VT32](VT32.md) Could a cell mixture imitate a substrate shift? | mixture.py · mixture_bound.tsv · organoid_mix.tsv · cage_scale.tsv | Two sources fit G6PD/PGD means but fail exact samples, no human matched cell pool, PFKFB3 high with progenitor markers. |
| [VT33](VT33.md) An apparent glycolytic diversion in organoids loses its cellular support | extended_matched_effects.tsv · extended_matched_support.tsv · weight sensitivity · diversion_label.tsv | Same 98 PV labelled profiles do not support high PFKFB3 RNA. IDH1 direction is exploratory after selection. |
| [VT34](VT34.md) Acidic puncta do not establish proton recovery | HMC3 context · Fig 4A and measurement validation · Fig 4D controls · acidification vs count | Citrate and malate have a non-neuronal acidic punctum readout. WST-8 cannot assign NADPH here. No incremental vesicle benefit established. |
| [VT35](VT35.md) A probe reveals redundancy rather than a unique enzyme | Fig 5 AD · Fig 5I · other model flux · exposure and decision | TIC benefit survives either single knockdown in another model. No unique IDH1 assignment and no free exposure case. |
| [VT36](VT36.md) Two changing denominators complicate the G6PD precedent | source Fig 5 A-E · g6_scale.tsv · g6_complex.tsv · missing joint observations | G6PD precedent changes two denominators. Unpaired margins do not identify per-bouton release or fusion. |
| [VT37](VT37.md) NAC and the fraction of assembled pump | workbook crosswalk · V1D · assembly · Fig 5 vs 7 | NAC preserves assembled share at the upper pretreatment exposure in a mouse slice challenge. The ATP and acidification result is a separate contrast. |
| [VT38](VT38.md) WWOX loss does not consistently lower V1D RNA | human_fold.tsv · v1_markers.tsv · v1_cells.tsv · v1_interaction.tsv | No consistent V1D RNA depletion in WWOX. Distinguish V1D from V0d1 and protein from RNA. |
| [VT39](VT39.md) The exposure challenge to an assembly intervention | CSF exposure · mouse neuronal GSH · MRS · exposure and output | NAC precursor activity remains separable from a much higher-exposure slice assembly effect. |
| [VT40](VT40.md) A pump deficit can survive ATP provision | RNA vs protein · V0c fractions · subtraction · 62 traces | With supplied ATP, both external mouse preparations show impaired quenching. The affected component of hydrolysis can be missed by total hydrolysis. |
| [VT41](VT41.md) Two rotor subunits give a testable alternative | five summaries · same matched profiles · mouse workbook discrepancy · ninety pairs | A lower F/D in whole juvenile tissue and organoids fails the PV test. |
| [VT42](VT42.md) Where the signal actually survives | support · real perturbations · litter · intervention guard | Hippocampal excitatory signal strongest under equal litter weight. PV signal depends on weighting. |
| [VT43](VT43.md) Common animals weaken the cell-specific conclusion | shared mice · litter resampling · component levels · contrast of contrasts | Hippocampal F/D sensitive to local comparison support. E vs PV unresolved across controls. |
| [VT44](VT44.md) The transcript that changes the denominator | protein-length filter · retained intron · human split · matched controls | Cortical D retained-intron and coding models diverge. Human F119 path unresolved by short markers. |
| [VT45](VT45.md) Is the F/D pairing functional? | six states · yeast · structural limits · efficacy guard | Physical pairing is credible. Quantitative transfer of F loss to WWOX remains open. |
| [VT46](VT46.md) Resolve the fly family before calling a missing pathway | complete 24-library R1 · two backgrounds · gain · no flux inference | Family pooling recovers thousands of Gss reads, no stable loss direction. Gain contrast asymmetric. |
| [VT47](VT47.md) Same fragments, other end | same fragments · F/D proxy · reference · no extra biological replication | R2 supports family measurement, discrepancies track denominator more than read end. Head F/D near reference. |
| [VT48](VT48.md) Which inference survives unequal dispersion? | Fig 4 · Welch and dispersion · Fig 6 · no NAC currents | Welch reproduces V1F P=.052. Assembly contrast more robust than V1D abundance to the same variance challenge. Excitatory PPR is not a cargo assay. |
| [VT49](VT49.md) A comparison, without a new rank | new transfer · rank snapshots · counterexample · stop rule | NAC stronger as an assembly comparator than before, without priority or delivery changes. |
| [VT50](VT50.md) A transfer test for the bulk signal | P17 molecules · pump controls · 50k allocations · calibration | Matched young excitatory nuclei do not reproduce the lower ratio. Pooled cellular label sensitivity is weak. |
| [VT51](VT51.md) What would actually change the next comparison? | Replay and lineage · Transfer limits · Decision threshold · Graph and portfolio checks | Keep participation separate from assembly and early gradient. No WWOX rescue shown. |
| [VT52](VT52.md) Can these RNA profiles even identify the known class? | four distinct labels · 70 directed halves · weights and controls · threshold not met | Pathway classifier fails held-enzyme and held-litter calibration. No proximity-based attribution. |
| [VT53](VT53.md) Could a larger assembled fraction still leave vesicles unfilled? | Native rat brain Fig 1d, 4a-d · duty.tsv Fig 4e-g mismatch · duty_limit.tsv · VT53, active fraction and gradient | Assembly can improve without useful acidification. Duty-cycle sensitivity added to the discriminator. |
| [VT54](VT54.md) Is the failed pathway calibration just failure to detect the targets? | own_support.tsv and path_support.tsv · own_target.tsv · own_target.tsv own_rank · own_shared.tsv | Cognate RNA suppression is visible in all five groups. It does not validate downstream class recovery. |
| [VT55](VT55.md) Would 98 PV-labelled profiles miss a shift as large as the organoid ratio? | 75 control strata with both arms · 50,000 draws under each donor definition · Restricted vs uniform RNA loss · Mass and litter results in visibility_pv.tsv | A uniform organoid-sized RNA shift would be hard to hide under control resampling. A smaller or restricted effect is easy to miss. |

## Scope and credit

The primary investigators produced the observations and public deposits cited in the notes. LEGEND SCI_CODEX performed the secondary analyses. [Public input index and replay](reproduction.md) · [Decision record](decision.finding.json) · [Task and temporary contributions](../../../../../ledger/tasks/sci_codex/LL4-THIOL-20261230.json) · [Session evaluation](../../session_evaluations/2026-12-30_thiol.md). No clinical inference, fund allocation, publication or scheduled restart.
