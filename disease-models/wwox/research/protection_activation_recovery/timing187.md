# A subtype discrepancy and three different reasons for delayed inhibition

Cycle 187 · Public research with Keplero, SCI_CODEX and Galeno. Independent judgement and Explore First. Targeted results and abstracts only. Atlas par-sc186 unresolved at 2cd4d2b26b09cb9f088e54b18d0bb6d360a273fe. Direct fallback [cycle 186](composition186.md) at a2da88615.

**Decision.** The most unusual change in the RNA panel and the clearest reduction of the targeted transcript occur in different cell classes. This raises the value of independent functional evidence. It does not identify a treatment-responsive subtype.

## 1 · Does the SST signal depend on finding a PV cell in the same mouse?

**Unpaired extension.** Using the same [public postnatal mosaic](https://cells.ucsc.edu/?ds=whole-brain-perturb), keep exact within-mouse matching of the Wwox, non-target and safe-target groups. Remove only the requirement that both subclasses be available. The [new coverage](stand187.tsv) includes 26 SST sources with 33 target profiles and 45 PV sources with 98. The four added SST mice supply five cells from two litters. Their Ckb fold divided by their Ckmt1 fold is 0.849 versus 0.580 in the original subset. In the complete SST comparison it is 0.611, range 0.563–0.674 on deleting a litter. Both KATP markers are higher (1.300 and 1.240). PV values are 1.084 for the kinase ratio and a smaller of the two KATP folds of 1.005. This is a support extension within [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), not a new experiment.

**Within-study calibration.** For each background perturbation and each cell class, estimate how often reassignment gives as low a kinase ratio and as high a minimum of the two channel folds as that perturbation actually shows. Use two separate reallocations against non-target and safe-target controls, within mouse, batch, predicted group, subclass and depth fifth. Keep the third arm fixed. Require at least 12 sources and finite positive measures. Across 3,733 eligible perturbation–class comparisons this uses 89,870,000 [conditional draws](resampling187.tsv). The four Wwox rows use case 0 for SST, 1 for PV, comparator 1 for non-target and 2 for safe-target.

**Calibration outcome.** In SST, 11 and 3 of 100,000 reassignments meet both criteria. Taking the larger of the two plus-one tail fractions, none of 1,786 other perturbations has as small a value, including none of the 807 with similar support. In PV, 929 of 1,945 are at least as extreme by this same directional rule. Conversely just 46 of 1,945 have as small a PV lower-tail fraction for Wwox RNA. [Background counts](calibrated187.tsv). This compares two descriptive empirical ranks. The rule was chosen after viewing the original data. The labels may not be exchangeable in surviving cells. The two control results share all target observations. Small tail counts have substantial Monte Carlo uncertainty, and no selection-adjusted probability follows. Retain the [selection counterexample](selection185.md).

## 2 · Target depletion or sparse RNA?

**Measurement dependence.** In SST, Wwox is 1.120 by mean CPM, 0.966 by detection and 0.949 after capping individual counts at two before normalizing. The kinase ratio moves from 0.611 to 0.846 and 0.691 under the same changes. In PV the three Wwox estimates are 0.775, 0.800 and 0.763. See [measure and control sensitivity](split187.tsv). Among 36 other targeted transcripts with SST control abundance within twofold of Wwox, nine show a CPM fold at or above one in their own perturbation group. This [context panel](context187.tsv) uses 143 locally available, public features selected through prior work. It is not representative of the whole screen.

**Direct limit.** [PMID 42039528, preprint, Fig. 1L and Animals](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/) covers P16 perturbation and P37–44 sampling. Its mean reported RNA reduction of 18.1% concerns targets with expression of at least 100 CPM. Our control estimates differ between PV (107.6) and SST (72.1), with a different aggregation. Mutant transcripts may persist. In a separate rat model [PMID 19500159, abstract](https://pubmed.ncbi.nlm.nih.gov/19500159/), mutant Wwox RNA could be sequenced despite undetectable hippocampal protein. An SST RNA ratio near one proves neither retained protein nor effective loss. No RNA turnover rate was measured here.

## 3 · Where does the delay originate?

**Input and output.** Delayed excitatory release onto Martinotti cells can prolong and disperse their firing [PMID 31806492, abstract](https://pubmed.ncbi.nlm.nih.gov/31806492/). In contrast, asynchronous GABA output after fast-spiking activation reduced pyramidal spike reliability in the next 200 ms from 88.4% to 18.9% under a strong ex vivo train [PMID 20927409, Fig. 8D–E](https://pmc.ncbi.nlm.nih.gov/articles/PMC2946936/). Disrupting synchronization may be useful for pathological bursts and detrimental to precision of ordinary responses. A change in one does not predict the other.

**Clearance alternative.** [PMID 9705998, Results on tiagabine](https://pmc.ncbi.nlm.nih.gov/articles/PMC2231042/) reports longer miniature inhibitory event decay under tiagabine in rat dentate cells, 6.5 to 8.7 ms, without a detected peak or frequency change. Separate rat pharmacokinetics [PMID 15519917, abstract](https://pubmed.ncbi.nlm.nih.gov/15519917/) show extracellular brain timing distinct from serum. A prolonged current can reflect slower removal even if release timing has not changed. The acute concentrations do not establish achievable combined exposure.

**Identical charge.** [Illustrative calculation](tail187.tsv), unit peaks, monoexponential decays, 25 commands at 50 Hz. Holding event timing fixed and changing decay from 6.5 to 8.7 ms raises total area from 162.5 to 217.5 arbitrary current·ms. Scaling locked events, adding events 12 ms late, or reducing locked release by 20% and adding more delayed events each yields the same 217.5 by construction. In the last case the first 5 ms integral drops from 3.488 to 2.790 while residual current immediately before a hypothetical next command rises from 0.048 to 0.204. These are counterexamples, not estimates of drug response.

## 4 · Compound comparison

**Release split.** In mouse hippocampal CCK synapses [PMID 20720128, Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC2937572/), synchronous and asynchronous components during a train under kainate were estimated at 67% and 91% of baseline. This shows a functional separation in another class. A late tail alone cannot support a Kv3 or metabolic rescue. Keep ganaxolone plus tiagabine as an interaction control. No substrate alternative here establishes improved synchronized output over both components.

**Next discriminator.** Compare delayed glutamatergic recruitment, post-spike GABA event times and decay of isolated events separately. A restored number of precise second responses with unchanged event decay would be more informative than increased total inhibitory charge. Compare energy after matching delivered spikes, not just commands. Direct PV or SST activation can miss an upstream shift. No compound promotion.

## Replay

[Support](stand187.py) · [conditional comparisons](null187.py) · [own-target context](context187.py) · [hashes](available187.sha256) · [area model](tail187.py). Use the same public cache as [cycle 185](selection185.md). Python 3.11+, NumPy and xlrd. After 10,000 draws refine to 100,000 when the directed joint or kinase count is at most 30. This limits ties at low counts and is not an inferential stopping rule. Keep cache files per code digest. Reassignment conditions on observed surviving strata. Eligibility filters and cell labels remain shared.

```sh
python3 stand187.py "$CACHE" "$OUT" "$SCRATCH"
python3 null187.py "$CACHE" "$OUT" "$SCRATCH"
python3 context187.py "$CACHE" "$OUT" "$SCRATCH"
python3 tail187.py "$OUT"
```

## Next questions

1. Does a kinase contrast predict firing adaptation within cortical inhibitory classes in independent mouse Patch-seq material?
2. Do measured ion-channel correlates outperform energy markers when predicting another cell type?
3. Is direction preserved in another region or across alternative RNA measurements?
4. Which comparison should change if early and late spike capacity are associated with distinct markers?
