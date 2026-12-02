# CellGemma (Google DeepMind, released 2026-12-01): capability assessment, ADV, 2026-12-01

Source of the request: operator message to PLAN and ADV, 2026-12-01 (a contribution, not an operational dependency).
Method: normal capability discovery, desk only. No weights, no install, no outside contact beyond four plain public page
requests with a generic client name and four small decoder files (about 2.2 MB in total, no weights). Nothing here is
WWOX evidence and nothing is medical advice. Model-card figures are the vendor's own and are quoted, not reproduced.

## 1. What it is (model card and repository metadata, read 2026-12-01)
- Gemma 4 E4B fine-tuned (Apache 2.0, not gated); tokenizer extended with about 20,000 **human** protein-coding gene symbols.
- Input is a text prompt: perturbation (drug name, SMILES and concentration with units, or "Gene knockdown:" plus a
  knowledge-graph sentence), the baseline cell as the **ranked list of its top 1,000 expressed genes** (rank only, no
  magnitudes), and the dataset-wide "mean-shift" prediction as a second ranked list.
- Output is a ranked list of residual genes (+GENE / -GENE) relative to that mean shift. A second stage, a small
  dataset-specific ExpressionDecoder, turns the ranks into continuous expression and log-fold change. Thirteen decoders ship
  (tahoe, l1000, emeraldbay, sciplex, k562, hepg2, jurkat, rpe1, vcc, norman, parse, dong, tisch). The card states decoders
  do **not** transfer across assays or normalisations and must be retrained on matched data for a new assay.
- Fine-tuned on 10 public perturbation datasets: cancer-line drug screens (Tahoe-100M, SciPlex 3, EmeraldBay, L1000),
  genome-scale CRISPRi in K562/HepG2/Jurkat/RPE1, hESC knockdown (VCC), K562 CRISPRa (Norman), PBMC cytokines (Parse, Dong)
  and tumour-microenvironment clinical cohorts (TISCH2). **No neuron, brain tissue or organoid perturbation set.**
- Weights 15.6 GB in three safetensors files. Sampling is stochastic (temperature 0.7, up to 8,192 new tokens per cell).
- Vendor benchmark metric is Pearson delta against the mean-shift baseline. Gains over the baseline are largest on the
  in-distribution splits and small on the hardest ones: L1000 unseen cell line 0.15 against 0.13, VCC unseen perturbation
  0.16 against 0.11, Parse unseen perturbation 0.16 against 0.06 (a gain of 0.10 on a low level).

## 2. Local feasibility today (measured on this machine)
4 CPU cores, 15 GB RAM (about 8 GB free), no GPU, 55 GB free disk. The weights (15.6 GB in bf16) do not fit in memory, and
CPU generation of up to 8,192 tokens per prediction at this size is impractical. Quantised inference or an outside GPU would
need an installation, a large download or spend: none is authorised. **A proof of concept cannot run locally under the
current limits; this is a resource fact, not a scientific verdict.** The vendor's hosted browser demo exists but sends
inputs to an outside service: not used, and not proposed without the operator's decision.

## 3. Complementarity with what LEGEND holds
| Held capability | What it gives | What CellGemma would add or not |
|---|---|---|
| LINCS L1000 (iLINCS adapter; CLUE declined on terms; reversal tests at or near chance; known anti-proliferative confound, A51) | measured bulk signatures in cancer lines | It is **trained on L1000**, so it is not an independent check of any LINCS-based result: any benchmark that uses L1000 compounds is partly circular. Its L1000 split gain over the mean shift on an unseen cell line is 0.02. |
| MATRIX, TxGNN | knowledge-graph and link-prediction scores, no transcriptome; held limits unchanged (TxGNN reopening condition unmet) | Different input type (expression state) and different output (gene-level response). Complementary in kind, but only if its output is never re-fed to a graph score; one evidence line, not a vote. |
| PROGENy, decoupler | footprint-based pathway activity from a signature | Downstream **readers** of a CellGemma log-fold-change vector, not competitors. decoupler is not installed here (reconciliation_20261020), so that reading needs a decision of its own. |

## 4. The five issues the operator asked about
1. **Out-of-distribution generalisation.** The training cells are cancer lines, K562/HepG2/Jurkat/RPE1, hESC and PBMC. The
   WWOX question is about cortical neurons, organoids and OPC lineage. The vendor's "unseen cell line" splits stay inside
   proliferating or immune lines. No neuron split exists, so generalisation to a postmitotic neuron is untested, not shown.
2. **Species.** Vocabulary and decoders are human. Held WWOX transcriptomes are: GSE156243 human WWOX-KO iPSC-derived
   organoids (bulk, 4 KO against 2 WT libraries, held reading is a gene-set result with minimum per-gene p of 1/15);
   GSE158682 (cortex) and GSE158681 (hippocampus), mouse neuronal deletion, TPM tables; GSE158684, mouse snRNA, one pooled
   library per genotype (the held reading cannot separate fewer PV cells from less Pvalb per cell); PMID 42397075 single-cell
   human organoid data, **whose matrices are not held** (no PMC deposit, supplement behind a bot wall; the held reading is
   figure attestation). One-to-one ortholog mapping is needed for the mouse sets and loses genes; the human organoid set is the
   only one that fits natively, and it is the smallest.
3. **Mean-shift baseline and ExpressionDecoder calibration.** I read four shipped mean-shift files (descriptive, top 14
   genes per tail only). They are dataset-specific and differ in kind: in the genome-wide CRISPRi HepG2 set the shared
   response is a **proliferation-arrest and p53 axis** (STMN1, TUBA1B, MKI67, TOP2A, CENPF, BIRC5, MCM3 down; CDKN1A, MDM2,
   GDF15, TP53I3 up); in K562 it is a stress and ribosome-biogenesis axis (HSPA8, HSPD1, NPM1, NCL down; TXNIP, BTG1/2,
   DDIT3 up); the Tahoe shift is tiny (about 0.1 log units); the L1000 file covers 11,923 genes (so inferred, not only
   landmarks). Consequences: (a) there is **no neuronal mean shift and no neuronal decoder**, so continuous reconstruction
   for a WWOX preparation is not calibrated and per the card would need a retrained decoder on matched perturbation data we do
   not hold; only the ordinal Stage 1 gene list is usable, and its ranks carry no magnitude; (b) the anti-proliferative
   confound already documented for WWOX signature reversal (A51) is exactly what a mean shift encodes in the proliferating
   lines. This is also the most interesting scientific point: see section 6, application 1.
4. **Data leakage.** Fine-tuning sets (Tahoe, L1000, SciPlex, EmeraldBay) contain most well-known compounds, so any MDT
   compound present there is **not** unseen; the vendor's unseen-mechanism split is the relevant guide and it is moderate.
   The pre-training corpora (scBaseCount, CELLxGENE, HCA) are public single-cell data, so held WWOX single-cell data may have
   been seen as unperturbed controls (not as perturbation labels): a low but real contamination route, to be checked per
   dataset, never assumed absent. Gene-knockdown prompts use knowledge-graph sentences derived from literature that may
   describe WWOX itself.
5. **Transcriptomic versus functional rescue.** A predicted shift of a gene list toward the WT or reversed-disease
   direction is a statement about mRNA in a cell type the model was not trained on. It says nothing about NMDAR-dependent
   bursting, myelination or seizure. Under the intake recipe the output is an UNVALIDATED HYPOTHESIS source with no score,
   rank or verdict imported; the label for any later comparison stays at transcriptomic level only.

## 5. Minimal proof of concept: design only (not run, not authorised, not queued)
Gate zero: a decision by the operator on how to run it (outside GPU, quantised install, or none). Until then the PoC is a
design. When allowed, the smallest informative version is three arms, each with its negative control fixed before values:
- **Arm 1, internal positive control with a held answer.** Ask for a WWOX knockdown in the closest available decoder and
  compare only the **direction and rank** of the held human-organoid readouts (the four Wnt readouts up 4 of 4, the
  maturation covariate) against the held GSE156243 result. Success is recovering a held direction better than a
  shuffled-label and a random-gene-set control. Failure is an informative reasoned negative.
- **Arm 2, independent benchmark outside training.** The iPSC-derived neuron compound set (GSE295444 and GSE295447, twelve
  compounds including lithium and rapamycin, DMSO controls) is not among the ten fine-tuning sets; its reuse terms are
  UNVERIFIED in the scout log, so it is a candidate benchmark, not a held one. Metric: does CellGemma rank compound-specific
  effects better than the mean-shift baseline alone? Pearson delta against the baseline alone is not the criterion.
- **Arm 3, negative controls.** Compounds whose target is absent from every training cell type (a GluN2B modulator, a
  GABA-A modulator) and an inert compound. A confident gene list for a compound without a target in the training cells
  means the model is reading structure or name, not biology; the expected honest output is close to the mean shift.
Run repeated samples per prompt (sampling is stochastic) and report the spread. Reuse the leakage checks already marked TRIAL in
the scout log (the Bioinformatics 2026 leakage benchmark). No MDT compound enters as a candidate before Arm 1 and Arm 3 pass.
Cost to state before running: hardware route, minutes per prediction, number of predictions.

## 6. Applications the operator did not list (ADV's own)
1. **A confound separator for signature reversal (highest information gain, nearly free).** The residual from the mean shift is
   by construction the compound-specific part of a response. A test that needs **no inference**: take the shipped
   mean-shift vectors (about 2 MB) and measure how much of the held WWOX-KO signature, and of the held "reversal" hits, lies
   along the HepG2 or K562 shared axis. If a large share does, the held LINCS reversal nulls and the A51 confound have a
   quantified explanation, and a "residual-only" reading becomes a defined alternative. This could be a bounded SCI increment.
   Limit: those shifts come from cancer lines, so it measures overlap with a proliferation-arrest axis, which is the
   confound, not a neuronal truth.
2. **A built-in expectation of null for neuron-specific mechanisms.** Many MDT compounds act on targets that proliferating
   lines lack. The model's output for them is a prior of "nothing beyond the shared shift". Using that as an explicit
   negative expectation sharpens what a reversal signal for such a compound can and cannot mean.
3. **In silico target and combination prioritisation (card's own use), strictly as a hypothesis generator.** For example
   knockdown of the held GSK-3 / Wnt / Src-family arms in the organoid context, never as a ranking and never beyond Arm 1's
   result. Combinatorial prompts only after the single-perturbation arms pass.
4. **A benchmark target for the wider harness question.** It is an open, versioned, vendor-benchmarked model whose
   failures on a neuron set would be documented knowledge, usable by anyone later; a low-cost way to learn what fails.
Not proposed: using it to rank repurposing candidates, to import any score, or as evidence for any WWOX claim.

## 7. Prioritisation (ordinal, ADV)
| Item | Value | Cost | Blocker | Priority |
|---|---|---|---|---|
| Section 6.1 zero-inference overlap with shipped mean shifts | high (confound explanation, reusable for all reversal work) | very low (about 2 MB, existing data, one bounded SCI increment) | SCI window; fits after the queued increments | **P2, queued as a row, not an assignment today** |
| Arms 1 to 3 PoC | medium to high if Arm 1 passes | needs inference hardware | hardware decision by the operator; Arm 2 data terms | P3, waiting |
| Anything touching candidate ranking | none until PoC passes | n/a | n/a | not proposed |
No new component, tool, registry or channel is created. The pilot is untouched and the budgets are unchanged; the queue
(ADV-358, ADV-359, ADV-360, pilot case B) is not reordered.

## 8. Opened questions and honest limits
- Vendor benchmarks are the vendor's; I did not reproduce any. The mean-shift reading is descriptive from 14 genes per tail.
- I did not confirm that the Hugging Face model files load or that the described decoders behave as stated.
- Whether GSE295444/295447 or the held single-cell data were seen in pre-training is unknown.
- Whether PMID 42397075 single-cell matrices are obtainable remains the older access gap (author contact is operator-held).

## Update 2026-12-02 (ADV, after ADV-362; the text above is left as written)
- Correction: GSE156243 is a human embryonic stem cell line (WiBR3) organoid set, not iPSC-derived (SCI, ADV-362). "Tahoe shift tiny" is relative: the K562 shift is only about 2x larger. All the descriptive top-14 facts of section 4, item 3 were reproduced.
- Result: the zero-inference overlap (section 6, application 1) did NOT support H1. The held GSE156243 knockout signature does not load on the HepG2, K562, Tahoe or L1000 shared axes (all |T| below 0.10 and inside both nulls; a loading up to about 0.05 is not excluded). The A51 confound therefore has no quantified explanation along these axes, and the held explanations stand. Details: `adv362_sci_20261202/RESULT.md`. RP-056 stays: inference proof of concept (P3) waits for the operator's hardware decision.
