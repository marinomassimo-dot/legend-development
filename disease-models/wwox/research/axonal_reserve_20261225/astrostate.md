# Low xCT, preserved transporter RNA and a weaker pump signal

26 December 2026 · WOREE research · Review 7 · [Prior developmental check](nrfwindow.md) · [Decision history](../resilience_combinations/README.md)

**Decision.** Ask which cost appears first when a glial antioxidant response increases cystine exchange. A network could face less basal glutamate export with lower xCT and still clear evoked glutamate poorly if ion gradients recover slowly. These are competing predictions. Neither flux has been measured here. Revisit NAC plus sulforaphane with both readouts. Keep NAC plus ceftriaxone (antibiotic) on hold.

## Direct Wwox evidence

**Study unit.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) lists four sample titles per genotype. Both released barcode files have a single suffix within each group. The [primary report, Fig. 3F](https://academic.oup.com/brain/article/144/10/3061/6259140) (PMID 33914858) states one per group. The 3,182 and 2,920 P17 hippocampal nuclei cannot be used as independent animals. The public Atlas topic SLC7A11 was an index, not another cohort.

**Main comparison.** S-KO versus S-control. At least two of Aqp4, Aldh1l1, Slc1a3 and Glul, no competing two-marker excitatory, inhibitory or oligodendrocyte call, and 500 or more UMIs gave 291 and 290 nuclei in control and KO. We matched the detection pattern of all four markers and depth decile, giving 204 effective weight per arm. Means of per-nucleus counts per million were calculated with smaller stratum size as shared weight. Supported UMIs below are unweighted. A second streaming reader reproduced all six focal estimates within 0.000001.

| RNA | Control / KO supported UMIs | KO / control | Reading |
|---|---|---|---|
| Slc7a11 | 433 / 179 | 0.391 | Lower detection, 55.7% to 24.1% after weighting |
| Nfe2l2 | 47 / 22 | 0.482 | Same direction with less support |
| Atp1a2 | 1,264 / 831 | 0.555 | Candidate ion gradient limitation |
| Slc1a2 | 4,906 / 6,446 | 1.178 | No comparable RNA loss in this gate |
| Gclc | 28 / 69 | 2.701 | Alternative induction or composition |
| Wwox | 152 / 10 | 0.064 | Major warning about cell attribution |

**Specificity.** Seven of 364 other features with control CPM within a factor of two of Slc7a11 and at least ten supported control UMIs were as low or lower. Under stronger lineage selection 3 of 333 and after state matching 5 of 411 were as low. This descriptive comparison is selected on baseline and subject to regression toward the mean. It is not a significance test. Neither Nfe2l2 nor Slc7a11 RNA establishes NRF2 protein activity.

**Rival states.** Slc7a11 remained lower in GFAP-detected and undetected profiles (0.360 and 0.366), after excluding additional lineage markers (0.416), and with a disjoint astrocyte gate (0.234). With the main gate, pooling weighted UMIs gave 0.420 and capping each count at two gave 0.399. The ratio of the Slc7a11 and Slc1a2 folds ranged from 0.208 to 0.537 and Atp1a2 relative to Slc1a2 from 0.409 to 0.538 across 15 correlated specifications. When the mature-state score excluded Slc1a2, these two relative contrasts were 0.395 and 0.409. Some specifications condition on the denominator, some have very little overlap. Gfap rose 2.117, Gja1 was 0.605 and Kcnj10 1.030 in the main comparison. A uniform reduction of all glial transcripts fits poorly.

**Attribution warning.** The same study reports preserved WWOX protein staining in CC1-positive oligodendrocytes of the neuronal deletion model (Results citing Supplementary Fig. 1D), and no comparable overt syndrome with glial deletions (Fig. 1J–O). Yet the independent seven-class exclusion in this reanalysis found 113 versus zero Wwox UMIs in 232 versus 59 oligodendrocyte-enriched profiles. In astrocyte-enriched profiles lacking all eight neuronal markers it found 23 versus four Wwox UMIs and 129 versus 32 Slc7a11 UMIs (73 versus 50 nuclei). The former RNA difference survives this sensitivity check. Marker absence cannot exclude ambient RNA. The nuclear and CC1 populations differ, as do RNA and protein. Capture, stage, changed transcription and genuine loss remain unresolved. Do not recast the authors' genotype, infer off-target recombination or claim proof of purely neuron-to-glia signalling. Resolve local genotype, WWOX protein and spatial RNA in the same identified cells.

**Tissue challenge.** Same study family. In [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) neuronal deletion hippocampus (3 vs 2), median-centred coding Slc7a11 was 0.845 with omission range 0.649–1.101. Whole-null hippocampus gave 1.020. [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) neuronal deletion cortex (3 vs 4) gave 0.839 (0.798–0.880). For the two neuronal deletion tissues Slc1a2 was 0.824 and 0.773, and Atp1a2 was 0.747 and 0.763. Atp1a2 relative to Slc1a2 was therefore 0.907 and 0.988, far closer to parity than the nucleus comparison. Human organoid [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) bulk ATP1A2 went the other way at 2.164 CPM fold. There is no replicated shared glial pump deficit.

**Glial context.** In another full-loss model hippocampal GFAP area rose 30%, with stronger CA1 and CA3 than dentate changes ([PMID 30290271](https://pmc.ncbi.nlm.nih.gov/articles/PMC7104842/), Fig. 4). After neuronal WWOX restoration in null mice, the authors reported less CA3 glial activation at P19 ([PMID 34747138](https://pmc.ncbi.nlm.nih.gov/articles/PMC8649866/), Fig. 3E–G, three per genotype). Neither measures xCT. Human WWOX-deficient organoids also showed stronger glial signals ([PMID 34268881](https://pmc.ncbi.nlm.nih.gov/articles/PMC8350905/), Fig. 3). Stained area and cell numbers are distinct, and RNA library matching to individual sections is unavailable.

## Test the cost of restoring exchange

**Gradient challenge.** In a separate Atp1a2 mutant mouse model, the tenth glutamate transporter current decayed more slowly after a 50 Hz train (7.56 to 9.82 ms), as did potassium-related current (2.36 to 2.87 s). Ceftriaxone increased GLT-1a in WT membranes but did not measurably increase the mutant perisynaptic astrocytic membrane density. The spreading depression threshold still rose modestly ([PMID 27354390](https://pmc.ncbi.nlm.nih.gov/articles/PMC4967947/), Figs. 2B, 5, 7–8). A current is a proxy. The genotype and outcome differ from WOREE.

**Conditional comparator.** Ceftriaxone shortened periplaque glutamate signal decay from 0.64 to 0.10 s in a different mouse model ([PMID 27834383](https://pmc.ncbi.nlm.nih.gov/articles/PMC5114608/), Fig. 6i). Healthy cortex showed smaller peaks without faster decay ([PMID 33841104](https://pmc.ncbi.nlm.nih.gov/articles/PMC8032948/), Fig. 2F–I). NAC and ceftriaxone separately attenuated excess glutamate during rat ischaemia. A combined increment was not tested ([PMID 29045497](https://pmc.ncbi.nlm.nih.gov/articles/PMC5646803/), Figs. 1F–G and 2F–G). Keep this [antibiotic](https://www.dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=42ba7a9d-7d2b-4eac-af59-897151a8c924&type=display) as a laboratory comparator only. Reopen the pair only if surface uptake capacity is low despite recovered gradients and NAC leaves a glutamate cost.

**Discriminating prediction.** If the pump limits uptake, clearance of an equal external glutamate input should slow after an activity train alongside delayed potassium and astrocytic sodium recovery, even when surface EAAT2 is preserved. If the external pulse clears normally and only ambient glutamate changes with cystine exchange, focus on export. If both remain normal, test downstream cysteine use and glutathione synthesis. Compare changes at equivalent actual firing with initial and next response measured separately. No voltage or metabolite outcome can be assigned from the RNA alone.

## Reproduction

Targeted primary passages and GEO reanalysis. Use the [prior cache](pgd.md) and its original input checksums. From the replay directory, with D pointing here, OUT empty and CACHE available for the two verified barcode files, run

```sh
python3 -B "$D/astrostate.py" "$OUT"
python3 -B "$D/astrostate_control.py" "$CACHE" "$OUT"
python3 -B "$D/astrostate_recheck.py" "$OUT/astrostate_mouse.tsv"
```

[Gate and weighting sensitivity](astrostate_mouse.tsv) · [Background](astrostate_background.tsv) · [Seven-class comparison](astrostate_lineage.tsv) · [Tissue controls](astrostate_tissue.tsv). Matching flags and disjoint marker panels are listed in the scripts. The second reader reconstructs the six main ratios directly from coordinate triplets. All sensitivities within a common pool share that limitation.
