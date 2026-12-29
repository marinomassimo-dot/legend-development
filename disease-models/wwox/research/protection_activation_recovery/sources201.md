# Which cells account for substrate transfer signals?

Cycle 201 · Public research. [Question recorded in advance](plan201.md). The open issue from [cycle 200](glial200.md) is whether failure of the local fuel route could be missed by comparing transporter RNA in a whole structure. A simpler explanation is that different cells supplied the counts. Measurements are alternative views of a small number of samples.

## 1 · Count the source before assigning an increase

**Nuclear source.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), P17 hippocampus, 3,182 control and 2,920 S-KO nuclei, one pool each. Slc2a1 counts rise 387 to 738. Of the 351 extra counts, 323 arise in the mixed class under rule A2. Slc16a1 rises 328 to 611, with 254 extra in mixed profiles. In endothelium called without a second label there are 34 nuclei per pool and 150 to 126 and 46 to 56 counts respectively. After matching on depth quintiles and vascular marker presence, common weight 26, the ratios of mean nuclear counts per million (CPM) are 0.983 and 1.179. Mixed means markers of two or more classes, which does not diagnose a doublet. Extra counts in such profiles can reflect high RNA content, composition or technical capture. Raw accounting above is not a normalized effect.

**Age and access.** [PMID 25186741, cell isolation](https://pmc.ncbi.nlm.nih.gov/articles/PMC4152602/), [GSE52564](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE52564), two columns per sorted class. Endothelial mean FPKM 938.5 for Slc2a1 and 1,003.0 for Slc16a1, compared with 31.7 and 12.0 in myelinating oligodendrocytes. This is a P7 vascular versus P17 oligodendroglial reference. A class contrast confounds age. [Mouse MCT1 RNA](https://pubmed.ncbi.nlm.nih.gov/9520480/) peaks around P15 in endothelium, and [rat immunogold](https://pubmed.ncbi.nlm.nih.gov/10064873/) shows 25-fold higher endothelial membrane labelling at P17 versus adult. Neither result assigns the signal in a mutant.

## 2 · Ask whether similar RNA moves together

**Profile comparison.** [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682). S-KO/control geometric coding TPM fold, then divided by the median fold on the log scale of 50 genes nearest in Hellinger distance on the normalized seven-class reference and within a factor of two of pooled geometric abundance. No pseudo-counts. Values in brackets omit each library once with the neighbour list fixed.

| Transcript | Hippocampus 3 vs 2 | Cortex 3 vs 4 |
|---|---|---|
| Kcnj10 | 1.14 → 1.77 [1.61,1.95] | 0.61 → 0.78 [0.72,0.88] |
| Slc2a1 | 0.63 → 0.74 [0.59,0.95] | 0.79 → 1.03 [0.78,1.33] |
| Slc16a1 | 0.84 → 1.09 [0.95,1.22] | 1.11 → 1.43 [1.21,2.01] |
| Gja1 | 0.52 → 0.68 [0.53,0.85] | 0.86 → 1.19 [1.12,1.41] |
| Gjc2 | 0.16 → 0.36 [0.30,0.51] | 0.30 → 0.46 [0.43,0.52] |

Gja1 in hippocampus has a farthest neighbour at 0.57. Four of ten unadjusted absolute label allocations are at least as extreme. Gjc2 stays low across all 128 reference choices at this neighbourhood size (0.354–0.372 and 0.462–0.511). Neighbour comparisons assume similar class profiles transfer between samples. A shared response or a lost developmental state can violate that assumption. These are sensitivity analyses, not adjusted tests or inferred cell fractions.

**Glial state.** With A2, quintiles and state matching, Kcnj10 in astrocytes is near parity (1.031), versus 0.507 in the oligodendroglial gate. Astrocyte Gja1 is 0.528 (control/loss 288/130 UMIs on support). Mean CPM ratios span 0.505–0.813 across all six rules and changes of depth or state adjustment. For Gjc2 in oligodendroglia the A2 result is 0.155 (28/2 counts), B2 gives 2.005 (17/3), and dividing weighted sums in B2 gives 0.764. Tissue loss of Gjc2 is not evidence that each remaining oligodendrocyte expresses less. Nuclei and tissue belong to the same study.

## 3 · Follow the molecule beyond the membrane

**Separate functions.** [PMID 23637189, Figs. 6–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC6618970/) reports 94% lower Cx47 protein with Cx43 deletion despite unchanged RNA, with stabilization retained by a channel-defective Cx43 model. [PMID 33472059, abstract](https://pubmed.ncbi.nlm.nih.gov/33472059/) reports that loading an astrocyte with glucose loses its protective effect on thalamic field responses under deprivation when oligodendroglial coupling is absent. Neither structural support nor channel permeability alone represents both studies.

**Transfer prediction.** At similar blood-side availability, distinguish surface area of the glial contacts, junctional protein localization, actual glucose or lactate reaching the recipient and recovery of the next conducted signal at similar work. Preserved junctional protein with poor transfer keeps conductance open. Normal transfer per contact with reduced total area redirects toward tissue development. Normal absolute transfer with failure of late activity redirects downstream. Detecting these distinctions in Wwox would change the next comparison.

## 4 · Avoid crediting the wrong substrate

**Ketone contrast.** [PMID 36197967, Fig. 6L versus Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC10276203/) describes a 2.5 mM glucose baseline in the legend and 20 mM in the results text. Both describe 2.5 mM glucose with 2.5 mM β-hydroxybutyrate after the switch. Different responses of spontaneous inhibitory events in thalamus are intriguing, but the subtraction is disputed. [PMID 9486983, abstract](https://pubmed.ncbi.nlm.nih.gov/9486983/) shows age dependence even in hippocampal slices without an intact vascular barrier. No extrapolation to paediatric exposure follows.

**Ranking decision.** [PMID 33472059](https://pubmed.ncbi.nlm.nih.gov/33472059/) is useful for attributing the route. Keep creatine with lactate at its qualified priority, and maintain β-hydroxybutyrate with creatine or with the C7 comparator. Glial transfer after uptake is a separate condition for interpreting a failed substrate comparison. The ketone study neither identifies a partner nor demonstrates evoked recovery.

## Audit and next cycle

[glial201.py](glial201.py) produces [origin](origin201.tsv), [support](support201.tsv) and [stage](stage201.tsv) with the pinned reader of cycle 176. A2 and B2 each require two of four detected identity markers in one class only. AB pools both panels. States use at least one early and/or late marker, a vascular marker or a reactive marker in the indicated populations. Each matched stratum has weight equal to its smaller cell count. [profile201.py](profile201.py) uses the pinned reader from cycles 177 and 200 to generate [reference](reference201.tsv), [peer contrasts](peers201.tsv), [neighbours](nearest201.tsv) and [replicate sensitivity](variance201.tsv). No animal-level inference from pooled nuclei. Targeted results, captions and abstracts only.

1. Can the thalamic workbook resolve the glucose ambiguity and identify independent units?
2. Do effects depend on the baseline and whether they reflect frequency, amplitude or total charge?
3. Is the apparent ketone response specific to loss of GLUT1 or compatible with ordinary drift?
4. Which finding would strengthen the combination beyond an active fuel alone?
