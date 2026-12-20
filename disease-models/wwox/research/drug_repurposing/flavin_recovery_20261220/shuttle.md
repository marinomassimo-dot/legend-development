# Does a FAD-dependent backup route behave differently in WWOX models?

20 December 2026. **GPD2 deserves a functional check alongside formation of FAD.** A cell can make enough cofactor yet have too little of an enzyme that uses it. The opposite is also possible. These data identify a comparison worth making. They do not establish which process, if either, limits neuronal work.

[GPD2](https://www.uniprot.org/uniprotkb/P43304/entry) uses FAD on the mitochondrial side of the glycerol-3-phosphate shuttle. In [primary rat hippocampal cultures, PMID 35999055, abstract](https://pubmed.ncbi.nlm.nih.gov/35999055/), reliance on this shuttle during firing emerged when both the malate–aspartate shuttle (MAS) and mitochondrial calcium uniporter were unavailable. That specific dependency has not been demonstrated in WWOX. An expression pattern alone cannot show that either alternative is impaired.

## Bulk RNA

**Relative decrease in three contexts.** GPD2 decreases more than each of six MAS components in the organoids and the two neuronal knockout tissues. This contrast retains its direction when any one library and one MAS marker are omitted together. The other hippocampal models give different results. Counts are control and knockout libraries. Each column after GPD2 subtracts a panel's mean change from that of GPD2.

| Untreated model | Libraries | GPD2 | Relative to MAS | Relative to mitochondrial markers | Relative to four FAD users | Relative to neuronal markers |
|---|---:|---:|---:|---:|---:|---:|
| [Human cerebral organoids, week 15](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) | 2 / 4 | −0.584 | −0.547 | −0.646 | −0.631 | −0.177 |
| [Syn1 deletion, P17 cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) | 4 / 3 | −0.759 | −0.653 | −0.675 | −0.622 | −0.807 |
| [Syn1 deletion, P17 hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) | 2 / 3 | −0.810 | −0.508 | −0.378 | −0.543 | −0.914 |
| Nestin deletion, same series and region | 2 / 2 | +0.036 | +0.100 | +0.466 | +0.325 | −0.206 |
| Global null, same series and region | 3 / 2 | −0.263 | +0.040 | −0.028 | −0.098 | −0.249 |

**Counterchecks.** In organoids the contrast against the neuronal panel ranges from −0.440 to +0.085 after jointly removing one library and one marker. The estimate against MAP2 alone is +0.046. GPD1 shifts +0.019 and MCU +0.120 in organoids, while both shift down in Syn1 hippocampus. This gives no common signature of failure of the entire shuttle or calcium entry. Model, age, injury and maturity remain alternatives. The human material has one genetic background. Mouse tissues and different reanalyses of the same libraries should not be counted as independent replications.

## Hippocampal nuclear RNA

**Cell assignment changes the interpretation.** In [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/), the all-nucleus Gpd2 change is −0.077, much smaller than the bulk Syn1 hippocampal contrast. The nuclear and bulk material differ in sampling, RNA compartment and denominator. There is one nuclear matrix per arm. Effects below subtract the same MAS panel from Gpd2 under each cell definition.

| Assigned class | Primary counts | Primary relative change | Requiring two markers | Relative change with two markers |
|---|---:|---:|---:|---:|
| Excitatory | 1,652 / 1,335 | −0.166 | 1,270 / 978 | −0.118 |
| Inhibitory | 259 / 300 | −0.295 | 171 / 181 | +0.491 |
| Astrocytic | 200 / 179 | −0.632 | 34 / 42 | −0.735 |

Gpd2 itself reverses in inhibitory nuclei from −0.149 to +0.618. The stricter subset has just 31 and 47 Gpd2 counts. Requiring two detectable markers selects a different population. For astrocytes only one MAS component retains at least 20 counts per arm with the stricter definition. The broader astrocyte result persists against the five adequately detected components (−0.550). These comparisons cannot assign a deficit to inhibitory neurons, a class of interneurons or a specific glial state.

## Consequence for the riboflavin question

Compare GPD2 protein amount, bound FAD and catalytic activity per unit protein with the availability of the two alternative responses during comparable evoked work. If GPD2 is scarce and adequately loaded, raising FAD alone may leave that limitation unchanged. If protein is retained but loading is low, test whether restoring cofactor formation also restores enzyme activity and electrical recovery. A normal reserve under comparable demand would weaken this explanation. No compound has been tested by these RNA comparisons.

## Reproduction

[Reader](shuttle.py) · [Bulk contrasts](shuttle.tsv) · [Nuclear contrasts](shuttle_nuclei.tsv). Reuse the public inputs and readers in [processing](processing.md). Bulk contrasts use knockout minus control mean log2(1 + CPM) for organoids or log2(1 + summed transcript TPM) for mouse. Panel means give equal weight to genes. The six MAS genes are GOT1, GOT2, MDH1, MDH2, SLC25A11 and SLC25A12. SLC25A13 is shown separately. Mitochondrial markers are CS, VDAC1, TOMM20, COX4I1 and [ATP5F1A, legacy Atp5a1](https://www.ncbi.nlm.nih.gov/gene/11946). The other FAD users are SDHA, ETFDH, DLD and GSR. The neuronal panel uses TUBB3, MAP2, RBFOX3, SYN1 and SLC17A7. The GPD2 direction in three contexts was known before selecting comparators. Joint omissions and nuclear checks are exploratory.

The nuclear reader reuses the [class assignment and shared-depth weighting](../redox_balance_20261216/replay.py), with at least 500 UMIs. The primary method balances log-depth bins and number of detectable class markers. Fine bins, depth alone and a two-marker minimum are sensitivities. Nuclear changes use log2(1 + weighted mean per-nucleus CPM). All-nucleus estimates use unweighted mean CPM per nucleus. The panels provide scale comparisons only. No normalized expression value estimates shuttle flux.

```sh
python3 -B shuttle.py bulk FILES | cmp - shuttle.tsv
python3 -B shuttle.py nuclei FILES | cmp - shuttle_nuclei.tsv
```
