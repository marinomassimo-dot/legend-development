# Cycle 193 · A cortical developmental comparison with two reversible exceptions

**Decision.** Earlier cortical maturation is a serious rival for three selected RNA changes. A shared cause for all five is still underdetermined. The apparent exceptions depend on the same library. Test Kv3.2 alongside both Kv3.1 tails before treating drug response as evidence of a restored scaffold or a need for more fuel. Public targeted results, data and figures only.

## 1 · Does the Kv3.1 tail follow a developmental trajectory?

**Age labels.** [PMID 29875359, Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC5989265/) and [Dataset 1a](https://pmc-oa-opendata.s3.amazonaws.com/PMC5989265.1/41467_2018_4559_MOESM3_ESM.xlsx) give the provenance for two libraries per stage. The narrative also mentions P17. Use the actual P15 and P110 labels from SRP055008 and the supplement. No claim of an exact P17 match. Male cortex, nine stages. [Matrix](https://recount-opendata.s3.amazonaws.com/recount3/release/mouse/data_sources/sra/junctions/08/SRP055008/sra.junctions.SRP055008.ALL.MM.gz). The earlier reference used in [cycle 97](ig1.md) and this re-extraction belong to one study.

**Kv3 trajectory.** For Kcnc1 take the mean of the two b-related junction counts divided by counts at the common junction within each library. The mean index is 0.365 at P7, 0.726 at P15 and 0.980 at P30. Both junctions rise in every P7 versus P15 library comparison. The index reaches 1.066 at P110. Values above one warn against reading this as a molecule fraction. [Raw counts](raw193.tsv) and [profiles](profile193.tsv). In independent mouse neocortex [PMID 20705896, Fig. 4a](https://pmc.ncbi.nlm.nih.gov/articles/PMC3041012/) reports Kv3.1b protein 5.03 and 7.18 times P10 at P18 and P30 (n=2). No paired a denominator. The number of Kv3.1b-positive cells can stabilize before protein content in [rat hippocampus, PMID 8551335, abstract](https://pubmed.ncbi.nlm.nih.gov/8551335/).

## 2 · How many observations can one developmental shift explain?

**Joint test.** Compare an earlier-minus-later cortical reference with loss minus control in [P17 Wwox S cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), four controls and three losses. Only compare signs across platforms. For cassette exons, the junction index is average inclusion support divided by that support plus skipping. For Kcnc1 use the unbounded index above. Wwox values are inferred transcript shares. A lower value in both contrasts fits a delay for Kcnc1, Gabrg2 and Nptn.

| Event | P7 | P15 | P30 minus P15 | P17 Wwox difference (pp) | Fits P7 relative to P15 |
|---|---:|---:|---:|---:|---|
| Kcnc1 long tail | 0.365 | 0.726 | +0.254 | −6.20 | Yes |
| Gabrg2 long cassette | 0.080 | 0.308 | +0.186 | −14.53 | Yes |
| Nptn Ig1 | 0.195 | 0.511 | +0.081 | −6.64 | Yes |
| Grin1 N1 | 0.117 | 0.154 | +0.048 | +3.62 | No |
| Grin1 C1 | 0.696 | 0.673 | −0.0004 | −8.37 | No |

**Single-library dependency.** [Leave-one results](cross193.tsv) preserve the first three directions in all seven omissions using both TPM and the effective-length sensitivity. Omission of CRTX_S_KO_3 alone changes both N1 and C1 signs to −0.57 and +1.53 pp. Keep this library. This is a joint sensitivity of two readouts, without a demonstrated quality failure. For all 35 allocations of the same seven labels, 11 meet the first three signs but just one attains as large a minimum signed change (6.20 pp). Extending that minimum to all five early-stage predictions gives 20/35 at least as large. [Calculations](allocation193.tsv) condition on exchangeability and post hoc targets, with no confirmatory significance interpretation.

**Age selection.** [All 36 earlier versus later pairs](match193.tsv) give two five-of-five mean matches, P0 relative to P7 or P15. Neither survives every individual cross-library comparison. The P0-to-P15 match also loses a sign on pooling reads. Selecting endpoints after observing the answer would exaggerate support. Earlier RNA characteristics do not establish an age deficit or reversibility.

## 3 · Could the same pattern arise with activity?

**Activity control.** In [PMID 26958833](https://www.nature.com/articles/nature17187) and [GSE77243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE77243) compare three visual cortex RiboTag libraries per cell class per light condition to the dark group. Among 15 light-versus-dark comparisons, the three downward directions coincide in Emx at 3 h and PV at 7.5 h. No comparison matches all five mean signs. No PV event has all nine between-library comparisons in the predicted direction at 7.5 h. PV changes at 7.5 h are −0.0480, −0.0139, −0.0092, −0.0760, +0.0566 respectively. [Results](shift193.tsv). These groups share controls, overlap biologically, and are neither a developmental series nor a Wwox model. Standard housing is a separate contrast.

**Activity rival.** [PMID 18708127, abstract](https://pubmed.ncbi.nlm.nih.gov/18708127/) reports that prolonged visual deprivation in rats increased Kv3.1b protein and Kv3.2 expression. It did not prevent developmental upregulation. [PMID 19762510, Fig. 4B](https://pmc.ncbi.nlm.nih.gov/articles/PMC2758739/) found different responses of N1 and C1 to the Fox-1 intervention in a reporter system. A common time course is insufficient to identify a shared regulator. Preserve independent terminal processing, exon regulation, cell proportions and chronic compensation as alternatives.

## 4 · Which response could survive loss of Kv3.1b?

**Regional alternative.** [Kcnc2 against coding Kcnc1 paths](subtype193.tsv) gives a geometric S loss/control Kcnc2-to-b ratio of 1.591 (single omissions 1.321–1.743) in cortex versus 0.975 (0.902–1.019) in hippocampus. Relative to all coding Kcnc1 it is 1.386 and 0.648 respectively. Reference-normalized Kcnc2 itself is 1.043 in cortex and 0.513 in hippocampus [under the coding median sensitivity](tissue191.tsv). This is compatible with a changed relative target pool in cortex, driven largely by loss of the denominator. No increase in Kv3.2 protein, shared cell or tetramer composition established.

**Functional alternative.** [PMID 10903572](https://www.nature.com/articles/nn0800_791) reports reduced maximal interneuron firing and fast oscillations under H2/PKA modulation, absent in Kv3.2 knockout. Distinguish this from the Kv3.1b PKC response in [cycle 192](tails192.md). A shift in the channel population could change sensitivity to neuromodulation even with the same energetic recovery. A stronger early response with poorer late inhibitory transmission would count against functional recovery.

**Compound interpretation.** The [ACNP 2016 industry poster, voltage shifts](https://autifony.com/wp-content/uploads/2022/07/ACNP-2016-AUT00206-in-vitro-poster.pdf) gives vehicle-corrected shifts at the two concentrations shown for AUT00206. Human Kv3.1b versus Kv3.2a gives −7.1 versus −11.2 mV and −15.9 versus −29.2 mV. No 1a arm or appropriate paired exposure to either fuel. This is preliminary subtype pharmacology. Hold all three combinations. Ask whether the observed inhibitory gain survives adjustment for channel subtype, axonal arrival, and release per successful spike. Require separate incremental recovery of energy and inhibitory output over both constituent arms. No identification of the Baylor compound.

### Reanalysis and limits

Run [fetch193.py](fetch193.py) with an empty developmental cache and compare to [digests](dev193.sha256). Then run [dpanel193.py](dpanel193.py) with [IG1](ig1.sha256), development and [visual](visual182.sha256) caches, output and scratch directories. [Mapping](mapping193.tsv) uses all 1,527 prior cassette matches plus explicit junctions, including C1 across both major terminal paths. Use [profiles193.py](profiles193.py) with output directory and [joint193.py](joint193.py) and [subtype193.py](subtype193.py) with IG1 cache and output. Use this dossier directory for outputs and reference tables. For Kcnc1 L/R/S refer to the first, second and shared junctions. For other events they denote two inclusion junctions and skipping. M denotes averaged inclusion support. Missing ratios remain unavailable. The signed target for the three-feature and five-feature age comparisons uses P7 relative to P15. A second five-feature pattern reuses observed signs, for sensitivity only.

## Next questions

1. Does a developmental direction generalize to held-out genes once the five hand-picked events are removed?
2. Can a common late-splicing shift survive differences in cell composition and terminal annotation?
3. Is the Grin1 reversal associated with sample-wide estimated splicing, RNA coverage or a distinct biological deviation?
4. Which remaining pattern points most directly to a change in late inhibition and which compound comparison would distinguish it?
