# Galeno · Protecting a neuron while preserving useful activity

31 December 2026 · [LL4-GA-20261231-073636](../../../../../ledger/tasks/scientist-galeno/LL4-GA-20261231-073636.json) · [RP-082](../research_portfolio.tsv) · [Initial criteria](design.md). Pharmacological research only, no individual data or therapeutic recommendation.

**Decision.** Give creatine monohydrate alone priority for the functional comparison, SFN alone for protection and their combination for an incremental comparison. A pair benefit must exceed both single agents on a prespecified useful endpoint while preserving weak recruitment, sustained output and the next response without extra discharges. Keep native reduced γ-L-glutamyl-L-cysteine (γ-GC) as a mechanistic probe. Its strongest direct challenge is loss of the extracellular peptide response during GCL inhibition in neuron-rich cultures. Distinguish prior cleavage and support from glia before crediting direct entry. This judgment does not change the paired rankings.

| Cycle | Four observations | Priority and gap |
|---|---|---|
| [G1](G1.md) | No neural pair experiment among 13 title/abstract hits. SFN parent quantifiable in 5/95 adult CSF samples. A pediatric muscle response did not establish brain PCr gain. Two adult γ-GC protocols list brain GSH without posted results. | Demand overlapping biological states. Oral coexposure remains unverified. |
| [G2](G2.md) | Five of 37 responses disappear at 150 pA. Four return on wash. All five respond at 300 pA but with fewer spikes. Lower work could change apparent demand. | Retain absolute weak response and counts, with summary conflicts visible. Acute pyramidal data only. |
| [G3](G3.md) | The 53% is lymphocyte GSH. Direct GPX1 use is plausible. Full GSH-mediated recycling would consume the apparent savings. Neuronal and glial BSO comparisons differ. | Challenge the independent reserve with CysGly and cysteine. Intracellular parent, location and return flux unknown. |
| [G4](G4.md) | Flow contrast changes sign. Acute toxicity and repeated SFN have different seizure results. Human creatine loading can increase excitability. Pediatric adjunct reports disagree on counts. | Do not use vascular return, alertness or an unverified responder denominator as proof of restored function. |
| [G5](G5.md) | Competition lacks CKB groups. Timing matters for GSH. Vascular channels can dissociate sulfide and flow. KEAP1 calibration succeeds with incomplete GCLC coverage. | No direct incompatibility established. Measure active kinase separately. |
| [G6](G6.md) | Fetal exposure improved some EEG outcomes. Infant NAC gives a regional comparison. No seizure and normal background overlap in 4–5 vs 0–1 of seven. Current rankings stay unchanged. | First functional contrast is creatine alone. The direction is no longer guaranteed when early cycling is added. |
| [G7](G7.md) | No relevant coexposure retrieved in GEO. Compare both singles. A net score can improve as correct responses fall. The reference itself could move. | Retain absolute responses and a matched no-command comparison. Synthetic stress tests only. |
| [G8](G8.md) | Fig. S2D has six participants. Water provided the reference. Omission bounds preserve direction under assumptions. No proof of a paired effect. | Audit spectral references and preserve the [next four](G8.md#4-decision-and-next-four). |

**Provenance.** Galeno, Scientist, Galeno 2.0 and Explore First 3.5 Experimental. A question-driven reassessment with prior familiarity. GA-FRESH-1 proposed the acute versus retained comparison. GA-FRESH-2 identified unstressed controls and GCL dependence. GA-FRESH-3 prioritized creatine alone and developmental comparators. They were independent of the lead's verdict and received different briefs. Their sources overlap. No independent reproduction of our new computations by a second investigator is claimed. [Checks and limitations](review.md). Publication status belongs to the task contract. No full-text reading claim. Source coverage includes selected passages, images, datasets, abstracts and previous analyses.

## Replay

Use Python 3.11 or later with openpyxl, Pillow and Poppler pdftotext. Inputs are public, remain outside Git and are identified in the linked reports. The [replay script](replay.py) takes an input directory and a new output directory. It verifies regenerated tables byte for byte. Retrieve files with the following local names. No network calls are made by the replay.

| Source | Local file names |
|---|---|
| [G2](G2.md) | Main workbook elife-89317-fig7-data1.xlsx and supplement 3 workbook figsupp3.xlsx |
| [G3](G3.md) | Repository input ../ggc_reserve/thiols.tsv |
| [G4](G4.md) | f8.jpg and IMM-6-357.pdf |
| [G5](G5.md) | Supplement PDF cc1.pdf, worksheets cc2.xlsx and cc3.xlsx, [public deposit](https://ftp.pride.ebi.ac.uk/pride/data/archive/2017/05/PXD006279/) JACB139.zip, JACB143.zip and PXD006279_community_annotated.sdrf.tsv |
| [G6](G6.md), [G7](G7.md), [G8](G8.md) | Printed aggregate values or explicitly synthetic inputs in code |

For the searches use separate empty directories. Network results can change. Pass the same fresh directory first to census.py and then to trials.py. Extract fields 1–4 of records.tsv to screen_ids.tsv and write NA for blank final DOIs. The pair.tsv labels are manual. Run records.py and then triage.py with the same fresh directory to reconstruct the G7 reconnaissance. These time-varying screens, unlike the stored numerical analyses, are not part of the byte replay.
