# Cycle 195 · A cell-resolved developmental reference changes the interpretation

**Decision.** Ask first whether altered maturation of the receiving excitatory cell can change apparent inhibition. The inhibitory origin of the tissue signature is unresolved. A separate calcium and energy exchange hypothesis is worth following, conditional on identifying the actual coding event. Keep the combinations in their current positions. Only public mouse aggregates and targeted primary results were used.

## 1 · What transfers within cell types?

**Coverage.** From [Joglekar et al., PMID 38594596, Figs. 3–4 and Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC11156538/) use the [authors' mouse aggregate tables at a fixed revision](https://github.com/noush-joglekar/biccn_tilgner_scisorseq/tree/f2e7efb285f6df0264ffcb3946553416e4f1986f/data). Match exact GRCm38 closed exon coordinates, strand and version-stripped stable gene ID. Of 1,527 mapped cassette events, 960 occur in the type and 932 in the subtype table. Among the 177-event cortical test panel from [cycle 194](interval194.md), 134 are listed in the type table. Only 73 have excitatory and 16 inhibitory data at both P14 and P21 in visual cortex. Only 16 have both, 9 agree on a nonzero direction, 5 change by at least 5 pp in both and just one of these has at most 10 pp between classes at both ages. [Availability](support195.tsv) · [matched panel](linked195.tsv). An unavailable value is never assigned zero. Tables use selected events with coverage requirements and two biological replicates per age and region. No replicate variance can be recovered from the published PSI cells alone.

**Class comparison.** Orient P17 S loss minus control by the sign of P14 minus P21 for the corresponding cell class in the external reference, considering changes of at least ten percentage points. The resulting medians measure agreement with earlier ages, in pp of estimated Wwox study transcript shares. A positive value says nothing about which cells generated those Wwox reads.

| Reference and tissue | Events | Genes aligned / tested | Signed median | Omit any Wwox library | Allocations ≥ observed |
|---|---:|---:|---:|---:|---:|
| Visual excitatory · S cortex | 30 | 22/29 | +3.67 | +2.68 to +4.41 | 1/35 |
| Visual inhibitory · S cortex | 8 | 5/8 | +0.65 | −1.23 to +4.12 | 15/35 |
| Visual astrocytes · S cortex | 10 | 6/9 | +7.50 | +4.49 to +9.35 | 1/35 |
| Hippocampal excitatory · S hippocampus | 22 | 14/22 | +3.83 | +1.87 to +3.90 | 1/10 |
| Hippocampal inhibitory · S hippocampus | 27 | 16/27 | +0.49 | +0.08 to +0.70 | 4/10 |

[All ages, thresholds and cell classes](within195.tsv) · [age direction checks](timing195.tsv). The early screen selects different events for each comparison. In cortex at a 5 pp threshold the 177-event panel yields 5/9 genes aligned using inhibitory cells versus 23/37 in the broader eligibility set, and the respective medians are +0.37 and +2.28 pp. No test establishes a difference between the classes. The same Wwox libraries recur. Label enumeration is exploratory under exchangeability. The small glial set cannot identify a dominant cell type.

## 2 · Can the reference explain individual targets?

**Layer direction.** [Direct exon table](cellage195.tsv) and [subtype comparison](layers195.tsv) show higher Nptn Ig1 inclusion from P14 to P21 in each of four excitatory visual layers. The type average rises from 0.345 to 0.627. Inhibitory inclusion rises from 0.092 to 0.192 in visual cortex but moves from 0.153 to 0.145 in hippocampus. Visual astrocytes go from 0.173 to 0.061. Gabrg2 inclusion rises in all four visual excitatory layers, with an unavailable P21 inhibitory estimate. The aggregate inhibitory label cannot distinguish PV and SST. Grin1 C1 drops in visual excitatory cells and N1 lacks the required matched observation.

**Mixture envelope.** In [the two extremes calculation](reweight195.tsv) using coding paths, Nptn shares of 0.246 and 0.177 in [P17 S cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) both fit between P14 excitatory and inhibitory reference values. A mixture-only account at that reference requires at least a 27.35 pp redistribution of the gene's RNA contribution. It would take at least 12.23 pp if all four classes at P21 were available. These are mathematical bounds for the stated reference, unrelated to actual cell counts. In contrast, the two P14 neuronal values for Gabrg2 top out at 0.097, already below both tissue estimates (0.695, 0.578). Direct junction PSI, assigned coding paths, region and age differ. An envelope missing controls is unsuitable for quantitative correction.

**Calibration.** Allowing each event its own mixture of P14 and P21 neuronal sources contains both group means for just 5/16 complete cases. Adding astrocytes and oligodendrocytes gives 11/14 complete cases, rising to 13/14 under a five-point tolerance. [Full envelopes](mixture195.tsv). The samples in these comparisons differ. The permissive result cannot demonstrate a common mixture, and the restricted one cannot isolate a splice defect.

## 3 · Can the alternate aggregate matrix fill in missing evidence?

**Annotation loss.** A separate [mouse aggregate transcript matrix](long195.sha256) from the same authors was checked against [GENCODE M21](https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_mouse/release_M21/). We matched 12,016 of 16,475 feature labels in the selected genes by gene ID and transcript name. Use only coding paths that include or span the exact cassette, or the two verified terminal paths for Kcnc1. [Path mappings](modelmap195.tsv). These assignments allow fractional mass. They are a sensitivity to incomplete assignment. For example, the included and skipped Nptn models cover only 1.18% and 2.47% of visual excitatory gene mass at P14 and P21. Retain the authors' direct exon estimates separately.

**Missing support.** [Replicate totals](agg195.tsv) and [age comparison](band195.tsv) give no assigned Kv3.1 path support in one P14 visual inhibitory replicate and only two units in the other. The exact Atp2b3 cassette is absent from the direct type table and the Slc25a25 cassette is missing at both relevant visual ages. A different Atp2b3 exon cannot substitute. The apparent decline of the annotated Atp2b3 path in excitatory cortex rests on as little as one mass unit in one P14 sample. The Slc25a25 contrast has empty denominators. No stable age interpretation is established for either. This limits the proposed link between [PMCA3](pump.md) and adenine nucleotide exchange.

## 4 · Could calcium recovery and ATP movement disagree?

**Transport direction.** [PMID 30080851, Fig. 3C and Methods](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.2005651) supports calcium-sensitive ATP exchange by SLC25A25 in a reconstituted system with internal ATP. The net direction in an active neuron remains open. [PMID 2111317, abstract](https://pubmed.ncbi.nlm.nih.gov/2111317/) supports calcium-dependent movement in both directions in liver mitochondria. A rapid neuronal mitochondrial ATP decline of 17.36% versus 5.01% after NMDA in [PMID 25716855, Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6605552/) concerns Slc25a23, a different paralog. Do not assign this rescue to Slc25a25.

**Local demand.** [PMID 20510449, Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC2900537/) reports slower calcium clearance with glycolysis impaired despite lactate in Purkinje cells, a 163% increase in half-time in spines and 114% in dendrites (five cells). This highlights local supply and compartment dependence. It does not show fuel failure in WOREE. For a creatine–pyruvate comparison, separate matrix ATP, local cytosolic ATP near calcium pumps and calcium recovery at equivalent entry. Preserved matrix ATP with slower local recovery and worse second response would defeat the functional interpretation. Persistent calcium delay after local ATP recovery would redirect attention to pump abundance and localization. Require a gain over each single agent without a lower initial workload or increased pathological recruitment.

### Public replay

Run [fetch195.py](fetch195.py) and [model195.py](model195.py) with a new cache, verifying [aggregate](long195.sha256) and [M21](model195.sha256) digests. Run [cellage195.py](cellage195.py), [mixture195.py](mixture195.py) and [extract195.py](extract195.py) with the IG1 cache, scratch from [193](dpanel193.py), new cache and dossier directory. No raw single-cell sequences are needed. All thresholds are descriptive sensitivities. The region-specific comparison uses [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and GSE158682 from the same mouse study. Matrix-based ratios are restricted to selected annotated paths. The original paper's exon-level estimates use different assignments.

## Next questions

1. Does the 36-nt Slc25a25 cassette alter an EF-hand or a separate structural element?
2. Which Slc25a25 and Slc25a23 paths are supported across Wwox regions and models after accounting for transcript ends?
3. Can calcium-dependent nucleotide exchange favor the matrix while limiting local cytosolic recovery?
4. Which existing substrate combination could resolve local supply versus pump capacity without reducing activity?
