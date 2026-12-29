# Which part of the response changes after conditioning?

Cycle 181 · [Prior evidence](coagonist180.md) · Public, exploratory research for selecting comparisons in WWOX deficiency. Strategy Lead with Keplero, SCI_CODEX and Galeno. Targeted results, captions, abstracts and independent calculations. No complete article read claimed.

**Decision.** Separate the initial NMDA response from the change induced by conditioning. A larger late response to a second challenge could reflect less receptor downregulation, an altered initial response, disinhibition or recovery of energy. To credit metabolic recovery require preserved inhibitory output and more usable function after matching initial charge and actual workload. Keep the four comparisons at their current positions. There is no evidence here of clinical benefit or a treatment sequence.

## 1. What do the RNA estimates actually identify?

**Path definition.** Reconstructed release 92 coding sequences for all eight protein-coding Grin1 and seven protein-coding Srr transcripts using the minus strand exon coordinates and transcript sequences. Three Srr paths have identical 1,017 nt coding sequences (digest in [path inventory](iso181_paths.tsv)). Two contain the 226 nt leader exon U and use different adjacent exon boundaries, 171 and 172 nt. One omits U. Counting only the 172 boundary reproduces the earlier [screen](ig1.md) and omits the third full coding path. U may affect translation, stability or RNA processing. The RNA alone cannot establish any of these. Even the alternative first exons and 3′ ends can affect transcript assignment.

**Composition reversal.** In [P17 hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), U inclusion changes from 25.6% to 45.5% across all seven paths, but from 66.1% to 55.2% among the three identical coding sequences. Arithmetic mean TPM of those three combined is 11.01 to 11.68, whereas all seven combined fall from 64.16 to 50.67. The abundant short path ENSMUST00000123855 lacks U and its mean falls from 43.89 to 22.82 TPM. A decrease in total Srr cannot be converted into a numerical deficit of full-length enzyme. In [P17 cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) the corresponding three-path means are 33.10 to 30.88, with a larger change in the fraction. Nuclear findings in cycle 180 use a different compartment.

Percentage point change, neuronal deletion minus controls. Ranges omit each library in turn. S-hippocampus 3 versus 2 libraries, S-cortex 3 versus 4. Each library contributes one fraction calculated from sums of fitted TPM. No pseudocount.

| Event | Cortex | Hippocampus |
|---|---:|---:|
| U among identical coding paths | −15.72 [−18.35, −10.69] | −10.88 [−18.65, −3.12] |
| U among seven coding annotations | −7.15 [−14.01, +2.90] | +19.89 [+14.99, +23.72] |
| Grin1 N1 across eight paths | +3.62 [−0.57, +6.48] | +10.14 [+8.40, +11.88] |
| Grin1 C1 across eight paths | −8.37 [−13.92, +1.53] | +2.71 [+0.80, +5.78] |
| C1 only among long terminal paths | −14.34 [−19.40, −4.89] | −0.19 [−2.24, +2.66] |

**Receptor choice.** All eight combinations of the 63 nt N1 cassette, the 111 nt C1 cassette and the two terminal alternatives are represented. The conditional C1 change in cortex is stronger than the all-path change and the latter can reverse on omission. In hippocampus N1 shifts in the same direction in the N and global deletions (+9.13 and +3.80 points), as does U among full paths (−14.52 and −5.06). C1 changes sign by deletion. This is one experimental family. Reweighting fitted TPM by effective length preserves full-path U and N1 directions, while attenuating the seven-path U increase to +2.28 points in S-hippocampus. This is a mass sensitivity, not a reconstruction of read counts or evidence of cell specificity.

**Phase limit.** With only N1 and C1 marginal fractions a and b, their joint inclusion lies between max(0,a+b−1) and min(a,b). Applying the bounds within each library and differencing opposite group extremes gives −23.28 to +26.50 points in cortex and −22.09 to +32.23 in hippocampus. Both signs remain possible despite fitted joint changes of −2.20 and +8.58 points. These are identification bounds using only two marginals, not uncertainty intervals for the complete transcript model. Short local reads cannot link the distant decisions. A 75 nt read cannot directly phase N1 and C1.

## 2. Would the energy change reach serine racemase?

**ATP scale.** Human purified enzyme [PMID 23992455, Tables 1–2 and Fig. 2](https://febs.onlinelibrary.wiley.com/doi/full/10.1111/febs.12510) supports ATP stimulation of both racemization and elimination. L-serine elimination efficiency rose 25-fold. In a separate mouse cerebellar synapse study [PMID 40916622, Fig. 5B](https://onlinelibrary.wiley.com/doi/full/10.1111/jnc.70212), resting ATP was approximately 2.5–2.7 mM and the median decrease at 20 Hz for 30 s was 0.148 mM (n=16). Inserting this change into the normalized ATP-dependent Hill term A^h/(K^h+A^h), with the reported reaction-specific K and h, moves the racemization term by only −0.06 to −0.08 percentage points, and both elimination terms by less than 0.38 points. The same change from a hypothetical 0.5 mM starts on the steeper slope and moves the racemization term by −12.02 points. These cross-system sensitivities are not measured turnover. Saturating substrates, MgATP availability, the compartment and glycine can change the curve. A severe local deficit could restore the energy hypothesis.

**Persistent regulation.** In mouse brain slices NMDA-linked S-nitrosylation of the enzyme was lost with nNOS deletion [PMID 17293453, Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC1815287/). In separate primary cultures NMDA exposure shifted the soluble enzyme toward membranes and D-serine synthesis was 40% lower over the following two hours [PMID 19380732, Fig. 3I,K](https://pmc.ncbi.nlm.nih.gov/articles/PMC2678608/). These are alternative candidate controls. Neither experiment demonstrates that nitrosylation mediates relocalization or that ordinary stimulation reproduces injury-level exposure. Distinguish translation at matched RNA from soluble enzyme activity and newly made D-serine versus elimination products at matched ATP.

## 3. What if conditioning changes which cells carry the next response?

**Delayed gain.** [PMID 34187890, Figs. 5D–G and 6D](https://pmc.ncbi.nlm.nih.gov/articles/PMC8271567/) reported residual CA1 NMDA EPSCs after D-serine conditioning in interneurons of 89.9% in wild type versus 65.3% with forced N1 exclusion (9 and 6 cells). In pyramidal cells forced exclusion versus inclusion gave 52.4% versus 87.1% (8 and 6 cells). This supports differential conditioning. The interneurons were not resolved as PV and the comparator genotypes differ. A higher N1 fraction might sustain either recurrent drive or inhibitory recruitment. Cell identity and first charge decide the sign.

**Developmental rival.** Loss of exon 5 increased cortical pyramidal miniature EPSC frequency by 47% without a corresponding amplitude increase, unlike the sampled thalamic synapses [PMID 31570583, Fig. 5 and S5](https://pmc.ncbi.nlm.nih.gov/articles/PMC6800312/). Removing C1 changed transcriptional coupling despite similar immediate receptor readouts in reconstituted neurons [PMID 16436592, Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC6674576/). These separate receptor effects do not establish that a bulk RNA shift drives plasticity or early development in WOREE.

## 4. Which comparison still separates recovery from recruitment?

**Substrate confound.** [PMID 41811234, Fig. 2C–E](https://physoc.onlinelibrary.wiley.com/doi/full/10.1113/JP288960) reports larger and longer NMDA currents with pyruvate (6 cells, 2 cultures) and beta-hydroxybutyrate (6 cells, 3 cultures), each at 10 mM in cortical cultures at +30 mV. Lactate peak and decay responded differently to transport or LDH inhibition. GluN2B evidence for lactate cannot simply be assigned to pyruvate or ketone. Pyruvate bath concentration was 125 times the median 80 µM adult brain extracellular reference [PMID 27742889, abstract](https://pubmed.ncbi.nlm.nih.gov/27742889/). This scale comparison is neither a therapeutic target nor a safety margin or a pediatric exposure estimate.

**Matched comparison.** [PMID 18541342, abstract](https://pubmed.ncbi.nlm.nih.gov/18541342/) reports larger first spikes and secondary spikes with acute creatine in rat hippocampus. For creatine plus pyruvate, distinguish verified reserve loading after washout from acute co-exposure. Compare each single and the combination with the same glucose background. Require recovery of ATP/ADP, fractional and absolute phosphocreatine after comparable depletion, preserved late inhibitory charge per successful axonal spike and an improved repeat response without secondary recruitment. Separately report fixed-input effects so that matching does not erase the biological change in recruitment. For glutamine plus pyruvate also resolve transmitter supply, for lactate plus pyruvate resolve LDH and pH, and for ketone plus creatine confirm ketone form and use. A benefit disappearing after matching first charge would weaken the recovery interpretation.

## Independent replay

Public [input checksums](ig1.sha256) and [input locations](ig1.md). Run `python3 iso181.py CACHE OUT` in this directory with Python 3.11+, NumPy and an existing output folder. Inspect [per-library estimands](iso181_samples.tsv), [summary](iso181.tsv), [marginal bounds](iso181_bounds.tsv) and [ATP sensitivity](iso181_sensitivity.tsv). The [17 local junction signatures](signatures181.tsv) were screened on the release 92 cDNA reference, including other annotated Srr transcripts. These do not resolve complete proteins or genomic uniqueness. [Optional public read check](read181.py) streams only read one of a different P47T experimental family and requires multiple GB of transfer. No inference from that check enters this cycle. No raw public P17 run retrieved from [SRX9206265](https://www.ncbi.nlm.nih.gov/sra/SRX9206265).

## Next questions

1. Can the P47T cortex reads distinguish the local Grin1 and Srr junctions, and what remains unresolved?
2. Do upstream and downstream junctions agree independently of transcript fitting, maturation and tissue composition?
3. Is a persistent change after conditioning more consistent with receptor removal, altered clearance or changed recruitment?
4. Which substrate comparisons remain interpretable when peak, decay and response to a second challenge diverge?
