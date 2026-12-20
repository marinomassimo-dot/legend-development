# Does an Alpl decrease distinguish Wwox loss from a response to injury?

20 December 2026. **An early decrease recurs outside WWOX.** A separate injury control matters before attributing a change in riboflavin handling to the genotype. The discriminating comparison would quantify extracellular cofactor processing and intracellular conversion at comparable levels of injury, cell composition and evoked work.

## Independent comparison against the same marker panels

Kepler identified the unadjusted Alpl trajectory after kainate. LEGEND re-extracted the deposited [GSE95401 workbook](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE95401) and compared all four injury settings with the same endothelial and venous marker sets used in the [WWOX analysis](processing.md). See [Munji et al., PMID 31611708](https://pmc.ncbi.nlm.nih.gov/articles/PMC6858546/), disease models in Methods. These are endothelial-enriched fractions, with different collection sites, times and causes of injury. The kainate group was selected for a specified behavioral seizure grade. The samples at different stages are from different animals.

| Injury and material | Acute Alpl | Acute relative to 8 markers | Subacute relative | Chronic relative | Acute Nt5e |
|---|---:|---:|---:|---:|---:|
| Kainate, forebrain | −1.269 | −1.526 | −1.337 | +0.111 | +1.655 |
| Experimental autoimmune encephalomyelitis, spinal cord | −1.225 | −1.038 | −1.336 | −0.517 | +2.396 |
| Middle cerebral artery occlusion, ipsilateral region | −1.074 | −0.787 | −0.806 | −0.041 | +0.876 |
| Focal cortical impact, injured region | −1.275 | −1.219 | −0.394 | +0.081 | +2.050 |

**Contrast.** Test minus control mean log2(1 + deposited value). Each relative contrast subtracts the mean shift across the same eight markers. All four acute Alpl relative changes stay negative after omitting any one library, and also using the venous pair. At three hours after kainate, the venous comparison is much smaller (−0.294). At 48 hours it is −1.297. At one month both comparisons cross zero on omission. Unadjusted Alpl means for control, three hours, 48 hours and one month are 158.47, 65.79, 68.89 and 196.19.

**Counterpoint.** The two transcripts associated with extracellular handling move in opposite directions in the acute samples. Nt5e starts low in several groups, including a control mean of 0.194 in the kainate series. In Wwox neuronal deletion cortex, Nt5e is close to flat (−0.047) while Alpl falls. In the human organoids Nt5e rises from a low baseline and the unadjusted ALPL comparison is sensitive to individual libraries. A common direction for one gene does not establish a common mechanism. Whole tissue and enriched fractions cannot be subtracted to estimate a WWOX-specific residual.

**Implication.** State effects could contribute to Alpl in WWOX, including effects downstream of the genotype. These data cannot distinguish that path from independent injury, altered endothelial state or a primary defect. The newborn-derived neurosphere result is a separate reason to retain the question outside vascular tissue. None of these RNA series tests processing of extracellular FMN, neural ATP availability, formation of new flavins or benefit from an adjunct.

## Reproduction

Run `python3 -B injury.py GSE95401_MunjiSoungDaneman_RNAseq_BBB_Health_Disease.xlsx | cmp - injury.tsv`. The [reader](injury.py) verifies the original workbook hash, preserves the spelling of the deposited headers and strips trailing spaces. All 126 distinct arm means across seven genes match the precomputed workbook columns within 0.00001. The [aggregate table](injury.tsv) contains all 12 contrasts per gene and both panels. Each experimental arm has three mice. The first three models reuse a group of three controls within each model. The impact groups use their respective three, two and two controls. Stages, genes, marker choices and omissions are dependent comparisons. They are descriptive and share a single source.
