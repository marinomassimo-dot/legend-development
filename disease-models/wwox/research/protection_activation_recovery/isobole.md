# Cycle 107 · When stronger tonic inhibition does not predict useful protection

[Cycle 106](delta.md) identified a candidate interaction between ganaxolone (medicine) and tiagabine (medicine). Ganaxolone modulates GABA-A receptors. Tiagabine inhibits GAT1-mediated uptake. One could amplify the response to the extra transmitter left by the other. The central question is whether both tissues benefit at the same time. This is a held research comparison, without a therapeutic inference or dosing proposal.

## 1 · A real comparison worth auditing

**Index.** [Chuang et al., Tables 1–4 and Figs. 2–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7011113/) compared both single agents and the pair. We divided each mixture component by the corresponding single-agent threshold and added the fractions. Values below one favor an interaction relative to the authors’ linear additivity model. The fixed fractions refer to relative potency at the specified endpoint. They are neither mass ratios nor comparable free brain concentrations.

| Relative potency fractions | Mouse dentate tonic doubling | Mouse 6 Hz protection |
|---|---:|---:|
| 1 to 3 | 0.361 | 0.956 |
| 1 to 1 | 0.353 | 0.526 |
| 3 to 1 | 0.716 | 0.937 |

**Limits.** The 6 Hz definition included resumption of exploratory behavior within ten seconds. The 1 to 1 point estimate is the strongest signal. The other proportions approach additivity despite cellular potentiation. With tetrodotoxin present during the slice assay, recruitment cannot explain that response. Kindling stage and afterdischarge shifted with a fixed amount of one partner. The 6 Hz interaction index does not measure kindling, spontaneous activity or a second evoked response.

**Uncertainty.** The paper uses CI for combination index. Recalculating the 1 to 1 ratio of total experimental to theoretical thresholds gives 0.527. Treating the published confidence limits as approximately symmetric in log space gives a range of 0.20–1.39 if the two log estimates are independent, 0.27–1.05 at correlation 0.5 and 0.32–0.86 at 0.75. The covariance is unavailable. These are sensitivity scenarios for a ratio of totals, not a significance test of the index. Overlap of separate limits is insufficient to settle the interaction.

**Integrity.** The reported tonic thresholds for all three mixtures can be recovered to within 0.25% by multiplying the additive threshold by the target current divided by the observed current in Table 1. This numerical agreement is compatible with proportional scaling. It is not independent validation of three mixture curves. Using the conventional probit midpoint of five and base-ten log doses, the printed single-agent equations near Fig. 4E imply 0.60 and 13.07 times the stated midpoints for ganaxolone and tiagabine. This discrepancy warrants checking original fits or a correction. The table-derived indices above retain the published single-agent values.

[Calculation](isobole.py) · [indices](isobole_indices.tsv) · [sensitivity](isobole_sensitivity.tsv) · [internal checks](isobole_internal.tsv). Run `python3 isobole.py OUT` with the standard library. The source is shared across these computations.

## 2 · Is there still a transporter effect to gain?

**Transport.** Revisit the [cycle 105 nuclear means](tonic_means.tsv). In [P17 hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), matched astrocyte-enriched Slc6a1 was 1.020 of control with two markers and 1.278 with three. In inhibitory-enriched profiles the ratio changed from 0.506 to 1.087 as overlap weight fell from 20 to four. These data cannot diagnose a GAT1 defect. They do not sample thalamus. A transporter already contributing little clearance could leave little further response to inhibition. Reverse transport could instead change the sign. [Independent models, Fig. 2](https://pubmed.ncbi.nlm.nih.gov/19966779/) show state-dependent effects of a GAT1 blocker. That blocker was not tiagabine.

## 3 · The sign could depend on anatomy

**Region.** Two local WAG/Rij rat studies reported suppression of spike-wave discharges in somatosensory cortex and aggravation in thalamic regions with [neurosteroids including ganaxolone](https://pubmed.ncbi.nlm.nih.gov/16631210/) and [tiagabine](https://pubmed.ncbi.nlm.nih.gov/26040777/) separately. These are different studies, neither measuring the proposed pair. [Gamma2 R43Q mice](https://pubmed.ncbi.nlm.nih.gov/38287860/) provide the converse interpretation to a universal risk claim. With deficient cortical tonic inhibition, ganaxolone reduced seizures under the studied conditions. No transfer from these seizure phenotypes to a specific WOREE event is implied.

## 4 · Exposure and the decision

**Availability.** At the central mixture in Table 2, nominal concentrations at the estimated cellular effect were 44.1 nM ganaxolone and 38.8 nM tiagabine. An independent [EMA assessment, p. 54](https://www.ema.europa.eu/en/documents/assessment-report/ztalmy-epar-public-assessment-report_en.pdf#page=54) puts unbound ganaxolone plasma below 10 nM in its context. [Tiagabine labeling](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=175f2d9f-449b-4d95-a4b9-94f891f8e3ae) reports high binding, and [rat microdialysis](https://pubmed.ncbi.nlm.nih.gov/15519917/) found an extracellular brain half-life about three times the serum value. The drugs also peaked at different times in the mouse pharmacology study. None of these comparisons establishes concurrent free exposure, or proves its impossibility.

**Decision.** Add this pair to both holds as a control for interaction, not as a preferred intervention. Separate cortical and thalamic gain at baseline and after activity. Require spontaneous event burden by type, maintained vigilance and a useful response on the second train versus each constituent, together with a relevant exposure window. A favorable change in one seizure measure cannot offset increased arrest or loss of recruitment. Existing chloride, glutamine and excitability comparisons receive no uplift from this study. Targeted results, captions, labels and abstracts. No clinical safety or efficacy established in WOREE.

## Next four questions

1. Could thalamic rebound depend more on the timing of inhibition than on its total charge?
2. Which T-type channel population actually controls the effect, relay cells, reticular neurons or cortex?
3. Is any channel signal distinguishable across the public Wwox models, and which critical regions are missing?
4. Is there a measured drug interaction that can distinguish rebound control from generalized suppression?

### Primary source locators

[PMID 31843812](https://pubmed.ncbi.nlm.nih.gov/31843812/) · [PMID 16631210](https://pubmed.ncbi.nlm.nih.gov/16631210/) · [PMID 26040777](https://pubmed.ncbi.nlm.nih.gov/26040777/) · [PMID 38287860](https://pubmed.ncbi.nlm.nih.gov/38287860/) · [PMID 15519917](https://pubmed.ncbi.nlm.nih.gov/15519917/) · [PMID 19966779](https://pubmed.ncbi.nlm.nih.gov/19966779/)
