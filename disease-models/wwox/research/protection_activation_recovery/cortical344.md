# Cycle 344 · A low activity signature after acetylcysteine depends on the control

**Decision.** Carry the Nptx2 question forward. Withhold an adverse functional attribution to acetylcysteine. The magnitude of the apparent activity shift is sensitive to the comparison. Neither glutathione status nor spike output was measured here.

**Channels.** Independent of the public LINCS metadata in [343](reference343.md), [GSE110256](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110256) contains one [acetylcysteine library](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM2983370) among 218 single perturbations and nine vehicle libraries. Mouse cortical culture, DIV21, eight hours. Kcnq2, Kcnq3 and Kcnq5 counts per million (CPM) are 0.976, 0.916 and 0.928 times the nine-vehicle median. All three are inside the observed vehicle range. Three of 34 detectable Kv genes fall below it, none above. None of nine readable inhibitory genes lies outside. No direct information on assembled currents, gating or interneuron recruitment.

**Defense and activity.** Gpx1 and Hmox1 ratios are 1.366 and 1.363. None of 13 readable defense genes exceeds the range in either direction. Arc, Egr1 and Nptx2 ratios are 0.327, 0.541 and 0.220. Only Nptx2 is below the vehicle minimum (18.51 versus 20.63 CPM). A low transcript can reflect culture state or less firing. A reduction in pathological firing and a failure of useful input are both possible in a disease context. Neither can be read off these values.

**Extracellular support.** Has2, Has3 and Acan ratios are 0.176, 1.109 and 0.393. Has2 sits near the detection boundary (treated 0.18 CPM). Has2 and Tnr are below the range. These are measurements after acetylcysteine alone. There is no co-treatment or net staining. Test the simpler explanation that glial and activity markers change together.

**Reference.** Omitting one vehicle at a time leaves the Nptx2 ratio between 0.188 and 0.267. Using just [vehicle 4](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM2983500), which shares the HI.3145.001 prefix, shifts Arc, Egr1 and Nptx2 to 1.125, 1.035 and 0.897. It shifts Gpx1, Hmox1 and Acan to 1.050, 0.940 and 1.105. Prefix is a sensitivity check, no assurance of a biological match. Alternative library scaling preserves the broad pooled pattern. The [existing Gene Compass summary](../drug_repurposing/gene_compass_screen_20261215/all_218.md) is another interpretation of the same experiment. Do not count it twice.

## Public replay

[Code](cortical344.py) · [SHA256](cortical344.sha256) · [all 93 symbols](cortical344.tsv). Run python3 cortical344.py CACHE OUT with the series matrix and the two public gene tables. Only the 227 matched sample columns enter the analysis. CPM uses all count rows. Median-ratio scaling uses genes positive across all libraries. The archived RPKM uses the same material. Calculations compare each expression scale to its own vehicle median with no pseudocount. A 1 CPM median threshold flags low signal, with every requested gene retained. No reproduction of the depositor's TMM, voom or latent component correction. No single-agent replication. No test of a Wwox interaction.

## Next four

1. Does a value outside the vehicle range occur more than expected across the matched cortical profiles?
2. Which activity and defense differences survive a comparator chosen without those genes or the channel panel?
3. Is there direct evidence linking an extracellular matrix to the location of NPTX2 and thus a candidate route to PV recruitment?
4. Is the direction coherent outside one reference, including related perturbations or other controls from the same series?
