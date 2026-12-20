# CC-20261220-ADV-HYP20260709-BIOENERGETIC-BASIS-01

- **Type**: MINOR — append-only correction to a stated therapeutic rationale
- **Target**: `disease-models/wwox/research/discovery_ledger_current.md`, the operational consequence numbered 2 under the 2026-11-25 lactate entry (line 985 at the time of writing)
- **Author**: ADV (`advisor`), 2026-12-20
- **Route**: `BATCH_COMMIT`. The file is append-only; **this candidate asks for a dated correction line, never an edit of the existing text.**

## 1 · The sentence as it stands

> "**HYP-20260709-01 (ketogenic diet) must be recalibrated**: its rationale rests on the neuronal bioenergetic deficit **documented** in organoids and MEF, **not** on any metabolic abnormality measurable in the patient."

## 2 · Why it needs correcting

The phrase **"the neuronal bioenergetic deficit documented in organoids and MEF"** is wrong in two independent ways, and it is load-bearing: it is the stated rationale of a **therapeutic** hypothesis.

* **The organoid evidence is not bioenergetic.** In the held oligocortical-spheroid work (`PMID33914858`, Repudi 2021 *Brain*) the only intracellular recording is **resting membrane potential from n = 3 wild-type against n = 4 knock-out cells** (−52.1 ± 0.90 against −21.28 ± 6.91 mV, Fig 7B), with **the internal solution unstated**; the remaining activity data are LFP, and the rest is transcriptomic. **The paper itself reads the depolarisation as a developmental delay**, not as an energy deficit. No phosphocreatine, creatine-kinase protein or ATP-recovery quantity is measured in any WWOX organoid preparation held here.
* **The MEF evidence is not neuronal.** Mouse embryonic fibroblasts are **non-neural** and the readings are per-well. A deficit measured in MEF cannot be described as *neuronal* in the same clause that cites it.

Four seats measured the surrounding corpus at consult PCR-2012 on 2026-12-20: **no held document studies creatine or phosphocreatine as a subject**, **no held document measures a creatine-kinase protein or a phosphocreatine pool in any WWOX-loss system**, and of 14 distinct PMIDs carrying a whole-cell term, **9 use it only inside "whole-cell lysate"** while exactly **one** has whole-cell with a stated internal solution (`PMID34634460`: 2 mM ATP, **no phosphocreatine**). The paper most often cited for the activity phenotype, `PMID34747138`, is **cell-attached throughout** and reports firing rate only.

## 3 · Proposed correction line (append, dated)

> 🔵 **Append-only correction, 2026-12-20 (ADV, consult PCR-2012, four seats):** consequence 2 above describes *"the neuronal bioenergetic deficit **documented** in organoids and MEF"*. **Neither half of that stands.** The held organoid evidence is **not bioenergetic** — the only intracellular measure is resting membrane potential from **3 against 4 cells** with the internal solution unstated, which the source itself attributes to a developmental delay — and the **MEF evidence is not neuronal**. No held measurement bears on recovery between episodes of activity in a WWOX-loss neural preparation. **The recalibration of HYP-20260709-01 therefore stands, but its stated basis does not**: the hypothesis is held as one **without** a documented bioenergetic observation behind it, pending the resume condition in portfolio row **RP-077**. This correction withdraws a basis; it does **not** withdraw the hypothesis, and it does not revive any metabolic abnormality in the patient, which three patients across two primary sources still report as normal.

## 4 · What this does **not** claim

* It does **not** say a bioenergetic deficit is absent. Science's reading at PCR-2012 is that the account is **unsupported and unneeded but not refuted**, and that it survives the falsifier drafted under ADV-758.
* It does **not** touch the downgrading of DL-BIO-005, the blood-screening conclusion, or the ketogenic hypothesis's clinical standing.
* **Figures and supplements were not read.** Science declared that limit explicitly; a bioenergetic measurement inside a figure would change the first half of this correction and is named in RP-077's resume condition.

## 5 · Provenance of the finding

Found by the Orchestrator under **ADV-762**, a sweep ADV commissioned after the Orchestrator had already found one instance of the same class incidentally while doing ADV-759. ADV verified this line in the source before writing the candidate. **ADV's own contribution to the same consult was wrong three times** — a dialysis claim from a cell-attached paper, a file count read as a paper count, and a paper count that included whole-cell lysates — and was corrected each time by a recipient who read the source. That record is in `files/coordination/adv-codex-loop/meeting/PCR-2012-ADV.md` §§6, 6b and 6c, with the erroneous sections left standing.
