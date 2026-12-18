# HCN isoform candidate: stopped at step 1, held (IT56, 2026-12-07)

Hypothesis level. Transcripts only, not function, not medical advice. No new value was computed: every number below is a row already held in `advisor_pilot_20261113/brainstorm_20261116/adv099_neuron_discovery_sci_20261120/out/` (`nuclei_effects_excitatory.tsv`, `nuclei_effects_inhibitory.tsv`) and in `gse156243/derived/list_padj_le_0.05.tsv`.

## Question and decision

Does the larger Wwox-knockout sag (open-questions row IT45-Q04, INV-18 Ih arm) have a held-transcript direction that an HCN1-carried reading predicts (Hcn2 down, Hcn1 up in excitatory cells, replicated across held sets)? Decision it would inform: whether the Ih tool arm may name an isoform (HCN1 versus HCN2) or only Ih in general.

Refuting observation, fixed before any new value: the reading fails if Hcn1 is not higher in the knockout in a second held per-animal Wwox set, or if Hcn1 falls in two of three held sets.

## Why it stopped (step 1)

The second set named in the design, GSE334405 (neocortex, 3 against 3, per-animal pseudobulk), is a PV-Cre Scn1a F/+ against +/+ contrast at 6 months. Its own genotype control failed and it "carries no Wwox information" (`advisor_pilot_20261113/brainstorm_20261116/deepening_sci_20261116/RESULT_5_UNREAD_GENES_SCI.md`, first line and limits). No other held per-animal Wwox contrast resolves cell class, so the refuting test cannot be run.

## What the held rows already show (counts and direction only)

| Held set | Hcn2 | Hcn1 |
|---|---|---|
| S-line nuclei, excitatory (one pool per arm) | down, -0.30 log2cpm, stable in 20 of 20 splits | up, +1.10, stable in 20 of 20 splits |
| S-line nuclei, inhibitory (one pool per arm) | down, -0.57, stable in 17 of 20 | down, -0.43, stable in 8 of 20 (unstable) |
| GSE156243 organoid (bulk) | down, log2FC -0.42, padj 0.033 | not analysed (below the CPM >= 1 filter) |

Reading at counts-and-direction level: Hcn2 is down in all three held sets; Hcn1 is inconsistent (up in excitatory, down and unstable in inhibitory, absent in the organoid). This neither supports nor refutes an HCN1-carried sag. At most it is "Ih in general only"; the isoform question is not carried.

## Limits

- S-line (GSE158684) is hippocampus at P17, one animal or pool per arm, nucleus-level intervals are pseudo-replicated, no significance claimed.
- The only held per-animal Wwox contrasts are bulk neuronal-deletion sets (GSE158682 cortex 3 against 4, GSE158681 hippocampus 3 against 2): bulk tissue cannot give Hcn1 by cell class, and the hippocampal set is the same line as the S-line nuclei, so not independent. Smallest attainable permutation p is about 0.03 and 0.1.
- The organoid is one parental line with Hcn1 under the filter.
- A transcript is not current or sag.

## Status and revival

Held, owner IT. No further search this round (ADV, 2026-12-07). Revival trigger: a held per-animal Wwox contrast at cell-class resolution (neuronal snRNA with at least three animals per arm and animal identifiers), or a measured sag or Ih with isoform-selective pharmacology in a Wwox system. Then run the pre-stated test: per-animal sign of Hcn1 and Hcn2 with a labelled permutation null.
