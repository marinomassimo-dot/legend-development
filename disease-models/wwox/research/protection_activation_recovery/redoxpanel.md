# Cycle 147 · Antioxidant supply, recycling and demand can move apart

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Separate three questions before interpreting a larger glutathione pool. Is new synthesis slow, is recycling limited by electron supply, or does greater activity change consumption? Compare the same achieved spike count and initial oxidation, measure absolute inhibitory output on repetition and retain a probe of stimulus specificity.

## 1 · Public mosaic comparison

**Synthesis.** [Mouse guide preprint](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), PMID 42039528. [Reanalysis](redoxpanel.py) of [UCSC](https://cells.ucsc.edu/?ds=whole-brain-perturb) with the [guide crosswalk](gverify.py), [extra rows](redoxpanel.sha256) and [output](redoxpanel.tsv). Run python redoxpanel.py CACHE AUTHOR_METADATA OUT with the previously documented position and guide caches. Replay matched byte for byte. Average depth-normalized UMIs within shared strata weighted by the smallest arm, control reference the average of non-target and safe arms. Ratios compare arm-specific ratios. Refit after omitting each guide identity. Among 96 matched cortical PV guide profiles with state indicators, Wwox 0.781, Gclc 0.809, Gclm 0.760 and Gss 0.740. The corresponding Wwox ratios in broad cortical, hippocampal and thalamic excitatory profiles are 1.011, 0.683 and 0.870. Functional perturbation remains uncertain.

**Divergence.** PV Gsr 1.219 versus Gpx1 0.529 (23 guide UMIs), Gsr/Gss 1.645 (1.540–1.780 across guide omissions). Hippocampal excitatory Gpx1 1.574, Gss 0.709. Thalamic excitatory Gss 1.207. Mpc1 0.973–0.992 across these four groups. Opposing directions warrant a conditional noise check. Selection, target engagement and sparse counts limit interpretation. These contrasts share samples with previous screens.

## 2 · Adaptation or limited recycling

**Activity.** [PMID 25854456](https://www.nature.com/articles/ncomms7761), Figs 2c and 3d,m–n. After disinhibition in cortical cultures both Gsr RNA and lysate reductase capacity increased. Supplying NADPH to lysates leaves native cofactor availability open. Activity history could account for increased capacity.

## 3 · Redox cost and energy

**Cost.** [PMID 11124972](https://pmc.ncbi.nlm.nih.gov/articles/PMC6773008/), Fig 4. Inhibiting reductase removed much of the peroxide-associated NAD(P)H signal loss at lower challenge levels. Fluorescence combines pools. [PMID 31186069](https://doi.org/10.1186/s40478-019-0740-4), Figs 2–4. In wild-type peripheral axons mitochondrial ATP could rise after repeated stimulation despite higher peroxide in parallel recordings. Test competition directly before inferring an energetic penalty.

## 4 · Exposure

**Exposure.** [PMID 40069789](https://pmc.ncbi.nlm.nih.gov/articles/PMC11895359/), Fig 1E–H. Only 6/19 adults receiving nicotinamide showed a measurable CSF increase at sampling. [PMID 28686657](https://pmc.ncbi.nlm.nih.gov/articles/PMC5501440/), Fig 3A. Total NAC in pediatric traumatic brain injury with probenecid represented 1.51–2.52% of serum at 24–72 h. This cannot identify reduced NAC at terminals or establish coexposure to sulforaphane. Neither study measured an active pair in WOREE.

**Next four questions.** Do matched permutations reproduce the divergence? Does Gpx1 survive litter omissions? Can mitochondrial NADPH buffer a cytosolic demand? Does a delivery comparator change the partner decision?
