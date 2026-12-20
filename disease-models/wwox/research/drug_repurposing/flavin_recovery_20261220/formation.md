# What would demonstrate a change in flavin formation?

20 December 2026. **The available fly head measurements cannot establish a fall in the conversion of riboflavin to FMN or of FMN to FAD.** The practical question is how much newly formed cofactor reaches a functioning enzyme while the neuron does comparable work. Formation, retention, redistribution and measurement error can move a single readout in different directions.

## Checking the original fly data

**Full retention-time check.** We revisited the negative-ion MS1 files of [MTBLS12344](https://www.ebi.ac.uk/metabolights/MTBLS12344), linked to the [fly Wwox study, PMID 42909904](https://doi.org/10.1093/braincomms/fcag385). We asked whether weak support near the previously observed retention time could reflect a missed feature elsewhere. A file passes this descriptive screen if at least three distinct scans within a 20-second interval have a positive-intensity peak within five parts per million of the candidate mass. This is a deliberately permissive test of scan coverage.

| Candidate negative ion | Pooled QC runs, any interval | Study files, anchor interval | Study files, any interval | Matrix blanks, any interval |
|---|---:|---:|---:|---:|
| FMN | 0 / 12 | 1 / 40 | 1 / 40 | 0 / 6 |
| FAD | 12 / 12 | 23 / 40 | 29 / 40 | 0 / 6 |
| ADP | 12 / 12 | 40 / 40 | 40 / 40 | 0 / 6 |

The anchor intervals are centred at 589 seconds for both flavins and 721 seconds for ADP. The wider search allows a different window for every file. For FMN, 25 of the 40 study files have at least one match somewhere. Only one has three close scans, even when the mass tolerance changes to three or ten parts per million. The stronger FAD candidate and the ADP comparison show that this check can recover repeated mass matches in the same files. Detectability is molecule dependent.

This analysis pools files across study groups for analytical coverage only. Files, pooled quality controls and scans are not biological replicates. The input is fly heads, separate from the paper's brain ATP assay. The screen covers singly deprotonated molecules in negative mode. It cannot confirm molecular identity, rule out other ions, estimate concentration, identify source fragmentation or assign a genotype effect. An absent peak is insufficient evidence of biological depletion. [FAD can itself generate an FMN signal during ionization](exposure.md). A calibrated, resolved feature would still represent a pool without information on formation and loss.

[Reader](ms_support.py) · [Results and sensitivities](ms_support.tsv). From the public study, supply the directory containing the 58 negative-mode mzXML files. The digest checks the sorted set of file-content hashes. The reader also reports support outside the anchor window and the largest number of files meeting the criterion in a common window starting at an integer second. The three-scan rule is exploratory and has no clinical threshold interpretation.

```sh
python3 -B ms_support.py FILES/DERIVED_FILES/Negative | cmp - ms_support.tsv
```

## Two reasons to measure more than the soluble product

**Incorporation can increase in deficiency.** In [newborn rats, PMID 920802, abstract](https://pubmed.ncbi.nlm.nih.gov/920802/), more labelled riboflavin entered brain flavins, especially FAD, following maternal deficiency. Label appeared more slowly in the covalently bound fraction. In [adult rat brain, PMID 3966919, abstract](https://pubmed.ncbi.nlm.nih.gov/3966919/), a thyroid hormone perturbation decreased incorporation into the measured FAD fraction while increasing incorporation into covalently attached FAD. Neither experiment tests WWOX. The second observation gives a concrete alternative explanation for less recovered product.

**Binding and synthesis can diverge.** [Recombinant human FAD synthase 2, PMID 21951714, abstract](https://pubmed.ncbi.nlm.nih.gov/21951714/) bound FAD tightly but noncovalently. This pool is distinct from covalent attachment to client enzymes. [Recombinant human FAD synthase 6, PMID 29316637, §2.3 and Fig. 5A](https://pmc.ncbi.nlm.nih.gov/articles/PMC6017331/) retained synthetic activity. This does not establish a compensatory isoform in WWOX. Total FLAD1 RNA cannot resolve which catalytically competent protein products are present.

### Interpretation

Track the flavin part of the precursor separately from the adenylate part of FAD. Compare initial entry, accessible intracellular precursor over time, newly labelled FMN and FAD, and recovery of protein-associated material. Follow losses and return of product as well. A standard added at extraction addresses analytical recovery from that point onward. It cannot reconstruct earlier biological entry. The first step can look slow if FMN is rapidly converted onward. The second can look slow if only free FAD is counted. Test enzyme capacity and activity of a FAD user alongside these quantities. See [shuttle](shuttle.md) and [time dependence](timing.md).
