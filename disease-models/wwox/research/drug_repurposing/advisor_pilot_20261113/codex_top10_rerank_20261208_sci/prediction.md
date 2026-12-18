# ADV-599 — prediction fixed before the scorecard was filled (2026-12-08)

Research use only. Not medical advice. No dose, regimen, weight-based amount, concentration or exposure figure of any drug appears in this folder.

**Question the prediction is about.** Why does the SCI_CODEX queue (continuous_compounds/README.md) start with creatine, brivaracetam, taurine, N-acetylcysteine, clemastine, thiamine, acetazolamide, levocarnitine, triheptanoin, lacosamide, and does that order carry any information about distance to the foundation bar?

| | Explanation | Predicted observable in the finished scorecard | What would count against it |
|---|---|---|---|
| E1 | The order is the order of ANALYSIS: which mechanism had a discriminating public-data test ready first (the README says "one named compound owns the active analysis at a time"). It encodes tractability of a measurement design, not promise. | WWOX-specific support tier (axis A) of the first ten is NOT higher than that of the compounds ranked 11 to 225; safety (axis C) is not used as an ordering variable. | A systematic step: first-ten median tier above the rest by at least one tier. |
| E2 | The order is an implicit ranking of promise (strongest mechanistic case first). | First ten carry a higher axis-A tier than the rest and a lower share of hard-to-manage safety flags. | First ten indistinguishable from the rest, or lower. |

**Counterexample that would break E1:** any of the first ten with an intervention arm in a WWOX-deficient system (tier A3 or A4 below).

**Tier definitions (axis A, ordinal, WWOX-specific support).** A4 = intervention arm with a genotype comparison in a WWOX-deficient in-vivo system. A3 = intervention arm in a WWOX-deficient system without genotype specificity, ex vivo only, tool compound only, or a single clone. A2 = human WWOX case or cohort where the compound was given, or a WWOX-tissue measurement of the drug's target with a stated direction, but no per-drug outcome. A1 = transcript-level only: RNA of the target in the held WWOX deposits. A0 = none, or the dossier's own prespecified WWOX test failed.

**Independence rule.** The three bulk deposits GSE158681, GSE158682 and the nuclei deposit GSE158684 are neuronal-deletion work of one laboratory (repo record: discovery_ledger_current.md, "contributor names and summary match the Aqeilan-laboratory neuronal-deletion work"); the organoid deposit GSE156243 is from the same group. They count as ONE origin for axis A unless a dossier names a second laboratory.

**Prediction on the headline (written before filling any tier):** no compound reaches the bar; the closest candidate is one of the few with an arm in a WWOX-deficient system (ethosuximide and the NMDA-block class are the ones I expect), not any of the first ten; and the old order hid that because the first ten were chosen for measurement tractability.
