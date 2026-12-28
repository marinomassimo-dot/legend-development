# Cycle 136 · The activity ratio survives cell matching while the chloride contrast separates

[Discovery Loop 4](discovery_loop_4.md) · WWOX research · Public aggregate data · Strategy Lead, Keplero, SCI_CODEX and Galeno. Free assessment and Explore First 3.5. Targeted results, methods, legends and specified abstracts. No new complete reads.

**Decision.** Retain Nptx2 relative to Arc as an activity-history comparison. Withdraw a shared deficit of Slc12a5 transcription in excitatory hippocampal cells as the explanation of the bulk result. Leave transporter function under load open. Neither finding identifies the origin of a behavioral transition.

## 1 · Does the activity pattern survive cell matching?

**Nuclei.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), [new aggregate results](activity.tsv), P17 hippocampus. Two or more of Slc17a7, Camk2a, Satb2 and Rbfox3 detected, no other major class call, at least 500 UMIs. Match pooled depth deciles, exact identity indicators, detection of Dcx or Sox11 and Calb1, Prox1, Wfs1 and Grik4 indicators. Weight each stratum by its smaller group. Retain 1,185 control and 1,084 loss profiles, total weight 790 per arm. Wwox fold 0.131. Version of the same P17 study family used for [bulk comparisons](neighbor.md), one pool per arm.

**Separation.** Nptx2 3.618 (71 versus 166 UMIs) and Arc 0.572 (98 versus 46) give a ratio shift of 6.323. The Nptx2 detection fraction is 4.89% versus 13.94%, while Arc is 7.57% versus 4.11%. This is a ratio of population means, not an observed within-cell switch. Using three identity markers gives 6.339, and matching only depth gives 5.529 or 5.279 for the two gates. No animal-level precision is available.

## 2 · Is the chloride signal strongest in mature cells?

**Chloride.** Slc12a5 detection 49.77% versus 49.78%, mean fold 1.095. Across the six main choices of matching and gate, means range from 0.967 to 1.095. Relative to Syn1, Syt1 and Snap25 combined, folds range from 1.011 to 1.161. This opposes the P17 bulk tissue direction. Nuclear retention, capture of different cellular compartments, loss of a population and changes in relative abundance remain possible.

**Maturity.** Among Dcx or Sox11 detected profiles the state-matched fold for Slc12a5 is 1.159. Without either detected it is 0.999 and with Calb1 also detected it is 1.004. This latter subgroup contains only three versus two Arc UMIs, making the local Nptx2/Arc ratio of 0.932 unreliable. These proxies cannot date maturation. No evidence of a large low-transcript subgroup from this analysis alone.

## 3 · Release or extracellular persistence?

**Turnover.** [PMID 34818031](https://pmc.ncbi.nlm.nih.gov/articles/PMC8612534/), Figures 3–4. A mouse cortical NPTX2 reporter declined by up to about half during sleep. The human lumbar CSF comparison required an estimated four-hour transit adjustment. [Zhao, Johns Hopkins dissertation, Figure 5e, p. 25](https://jscholarship.library.jhu.edu/server/api/core/bitstreams/f9acb7b2-4e88-4784-a1e0-797836ea4788/content#page=32), exploratory evidence without journal peer review. Previously surface-labeled NPTX2 and NPTXR became detectable in cortical culture medium by 30 and 10 minutes respectively. These are detection times, not half-lives. Track pre-existing surface material, new release and clearance separately in the same interval. Neither lumbar levels nor nuclear counts resolve the direction of local delivery.

## 4 · Can function fail despite transcript availability?

**Processing.** [PMID 22895718](https://pmc.ncbi.nlm.nih.gov/articles/PMC6621186/), Figures 5–6, calpain inhibition in magnesium-free slices preserved surface KCC2 and improved a chloride-loaded reversal gradient despite ongoing activity. [PMID 25733865](https://pmc.ncbi.nlm.nih.gov/articles/PMC4371976/), Figures 1–4, S940A animals retained more relative surface KCC2 during status, yet challenged mutant cultured neurons recovered more slowly. Protein and kinetics were measured in different preparations. Surface abundance and transport under stress must be tested separately.

**Potentiation.** [PMID 31553050](https://pmc.ncbi.nlm.nih.gov/articles/PMC6904319/), Figures 2 and 5. Diazepam given early delayed events, whereas during persistent discharge it increased power in this model. Loss of receptors and chloride loading both matter. [PMID 31843812](https://pmc.ncbi.nlm.nih.gov/articles/PMC7011113/), Figure 2 and Methods, ganaxolone plus tiagabine increased tonic current with imposed intracellular chloride and blocked spiking. A diazepam result cannot establish an inversion for that combination. Conversely, an isolated larger tonic current cannot demonstrate effective inhibition during a second train.

**Choice.** OV350 plus creatine remains conditional on impaired extrusion with equal initial load, preserved potassium recovery and verified loading of the energy reserve. Ganaxolone plus tiagabine requires intact native inhibition. Compare both against their own components under matched input. No evidence of clinical benefit or a treatment sequence.

**Replay.** Run `python3 -B PATH/activity.py OUTPUT` with the [existing GEO inputs](../drug_repurposing/redox_lipid_recovery_20261225/inputs.tsv). For stage subsets, recompute depth bands separately. Detection and raw UMI columns for ratios refer to the numerator. The table reproduced byte for byte.

**Next four questions.** Do the Nptx2 and Arc changes occur in overlapping profiles? Which subpopulation drives the shift? Does a state change alter synaptic deposition without changing overall abundance? What functional evidence distinguishes a chloride-dependent brake from a change in potassium clearance?
