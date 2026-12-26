# Can pentose recycling preserve NADPH at the expense of NAD⁺ salvage?

26 December 2026 · Review 18 · Research comparisons only

**Decision.** Keep nicotinamide (NAM) plus pyruvate as the leading metabolic comparison. Nicotinamide riboside (NR) plus pyruvate is more useful as a way to test a specific alternative if intact NR reaches neurons. There is no demonstrated precursor preference in WOREE. The [RPIA signal](pentose.md) motivates a test of ribose availability. Lower RNA alone gives no direction for cellular phosphoribosyl pyrophosphate (PRPP).

NAMPT uses NAM and PRPP to make NMN. Ribose 5-phosphate can feed PRPP synthesis via PRPS enzymes. Intact NR can instead reach NMN via NR kinase, with ATP still required. NMN adenylylation needs ATP downstream of both routes. A cytosolic NAD⁺/NADH shift during pyruvate reduction may occur without increasing the total NAD pool. Measure both. An increase in NAD⁺ also leaves the size and reduction state of the mitochondrial NADP pool unresolved, as discussed in [review 11](pooltransfer.md).

## Check against three WWOX datasets

**P17 contrast.** [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/). In [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) hippocampal excitatory-enriched nuclei, common state and depth support gives mutant/control RNA folds of 0.744 for Prps1, 0.538 for Prps2, 0.702 for Nampt, 0.648 for Nmrk1 and 0.766 for Nmnat2. The corresponding loss-side molecule counts are 58, 27, 147, 60 and 1,190. Nmrk1/Nampt changes by 0.923 and by 1.078 at the stricter gate. Only three Nmrk2 loss UMIs. One pool per condition prevents a biological variance estimate. These data are compatible with broader metabolic or developmental change. They cannot establish a selective failure of NAM salvage.

**Mosaic comparison.** [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/). Postnatal hippocampal excitatory Wwox guides versus non-targeting and safe controls give Prps1 0.863 and 0.881, Prps2 1.485 and 1.043 (16 guide UMIs), Nampt 1.135 and 1.019, Nmrk1 0.843 and 0.807, Nmnat2 0.947 and 0.933. Despite the lower Rpia signal there is no consistent downstream decrease across both mouse designs. Nmrk1/Nampt is 0.743 and 0.792. Two comparisons share the same guide arm. See [matching and input provenance](pgd.md).

**Human transfer.** [PMID 34268881](https://pubmed.ncbi.nlm.nih.gov/34268881/). In [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) WiBR3 organoids, four KO versus two control libraries, RPIA is higher at 1.359. PRPS1 is 0.994 and PRPS2 1.318. The [earlier observation](../neural_nad_20261225/README.md) of NMRK1/NAMPT 1.484 comes from the same material. NMRK1 is 1.153 and NAMPT 0.777. The apparent advantage at entry coincides with NMNAT2 0.612 and is sensitive to cell identity downstream. Treat this as one mixed tissue comparison. No biological replicate is gained by revisiting it.

## A quantitative reason the proposed cost may be negligible

**Purified enzyme.** [PMID 18823127](https://pmc.ncbi.nlm.nih.gov/articles/PMC2657875/), Table 1 and ATP effects on kinetic parameters. Apparent PRPP Km values for human NAMPT are 0.63 µM with ATP coupling, 7.2 µM in the uncoupled assay without phosphate and 11.7 µM with phosphate. Turnover differs too. These are distinct biochemical assay conditions. A modest fall in cellular ATP cannot be equated to switching assays.

**Sensitivity.** Using only the single-substrate saturation term S/(Km + S) and holding all other factors fixed, halving PRPP from a hypothetical 10 µM retains 94.4% of the coupled rate versus 70.5% and 65.0% in the uncoupled cases. Starting at 0.63 µM instead retains 66.7% in the coupled case. Each fraction is relative to that condition's own initial rate. Neither concentration has been measured here. Even a large relative drop in PRPP might have little impact when NAMPT remains near saturation. No estimate of flux or cellular ATP dependence follows from this calculation.

## Where a bypass works and where it may disappear

**Neuronal entry.** [PMID 29874584](https://pub.dzne.de/record/140004/files/DZNE-2020-06326.pdf#page=10), Fig. 6A and F and adjacent Results. In control human iPSC-derived neurons, NAMPT inhibition reduced basal NAD⁺ by over 90% while an NR response persisted. With NRK1 knockdown an NR-induced increase was no longer significant. The legends report n = 3. These separate contrasts support route feasibility. They do not test PRPP limitation in WWOX or establish the magnitude of an interaction.

**In vivo challenge.** [PMID 29685734](https://pmc.ncbi.nlm.nih.gov/articles/PMC5932087/), Fig. 7a,e and Results. Dual-labelled NR and NMN produced only M+1 tissue NAD in mouse brain under the reported conditions, consistent with recycling through NAM. Intact use would predict M+2. The tissue result cannot exclude a small cell-specific route, rapid turnover, or a difference between species. Metabolic delivery of NAM would remove the intended bypass.

**Human exposure.** [PMID 41858901](https://pmc.ncbi.nlm.nih.gov/articles/PMC12996706/), Fig. 3C–D. In six healthy adults the four-week mean brain NAD change was +39.73 ± 36.22% with NR. The time trend gave P = 0.02 and the paired four-week comparison P = 0.0577. A brain pool can rise without demonstrating intact NR entry, neuronal delivery or functional recovery in a developing brain.

**Downstream failure.** [PMID 38282024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10823734/), Fig. 6D–G. In NMNAT2-deficient neurons, glycolytic inhibition abolished rescue of axonal APP transport by exogenous NAD⁺ even with methyl-pyruvate supplied. This derivative and severe glucose perturbation differ from pyruvate added to glucose. The result illustrates that axonal work can require local glycolysis despite mitochondrial substrate provision.

**Decisive comparison.** Keep glucose constant. Cross no precursor, NAM or NR with vehicle or pyruvate. Resolve entry using label retention across the ribose and nicotinamide moieties, PRPP, newly formed NMN and NAD⁺, ATP/ADP and distal NMN/NAD⁺. Measure absolute NAD and NADP pools alongside redox ratios and repeat inhibitory output at comparable first response and delivered work. Require an incremental effect over each constituent. A selective NR advantage supports the proposed PRPP mechanism only if PRPP and NAM flux fall first, intact entry is verified, and restoring PRPP preferentially closes the gap for NAM. Check NAMPT activity separately. If both routes restore NAD yet function fails, inspect distal metabolism, transport and synaptic demand before adding another precursor. If PRPP and NAM flux stay adequate, drop the diversion hypothesis even when RPIA is low.

## Reproduction and scope

[RNA context](ribose_context.tsv) · [Within-panel contrasts](ribose_contrast.tsv) · [Mosaic sensitivity](ribose_mosaic.tsv) · [Input pins](ribose.sha256) · [Assay sensitivity](ribose_sensitivity.tsv). Use the [shared input cache](hiftransfer.md), including the additional pinned mosaic tracks, and an existing output directory. Post hoc comparisons, no patient records. Atlas PRPP at 289a8518 provided navigation. Targeted results, tables and legends only.

```sh
python3 -B "$D/ribose.py" "$MOSAIC" "$OUT"
python3 -B "$D/ribose_kinetics.py" "$OUT"
```
