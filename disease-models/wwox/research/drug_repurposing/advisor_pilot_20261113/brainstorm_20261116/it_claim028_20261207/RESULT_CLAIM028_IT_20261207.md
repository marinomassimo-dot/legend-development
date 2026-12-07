# RESULT: CLAIM 028 has identified support without its placeholders (IT, 2026-12-07)

Row approved by ADV on 2026-12-07. Hypothesis level; not medical advice. Rule and decision were committed first: `PREREG_CLAIM028_IT_20261207.md` (commit 1d2647442). The reader's table: `delegate_blind/TABLE_D1_CLAIM028.md`.

## Result

**Five independent groups pass cleanly and a sixth only partly (second reader); the threshold was three.** `CLAIM 028`'s "multi-paper convergence" can be re-founded on identified, read records. The placeholders `P207`, `P214` and `P218` were not identified and are not needed. This does not recover what those placeholders said: it shows that the statement stands on other sources.

| Group (R4) | Source (paper record, PMID) | R3 | Contrast shown inside the source | Neural |
|---|---|---|---|---|
| Bednarek / Baryla | PAPER 023, 35328751 | CONTEXT | WWOX knockout in human fibroblasts: glucose uptake up in normoxia-normoglycaemia, down in hypoxia-hyperglycaemia (sign reversal across conditions) | no |
| Aqeilan / Carlen | PAPER 031, 34634460; PAPER 061, 30755385 (same senior author, counted once) | CONTEXT (region; tissue) | neuron-specific knockout: cortical bursts in 36/42 slices vs 0/11; hippocampal slices "indistinguishable from controls" (tested non-effect). Muscle knockout changes glucose handling; liver and fat knockouts do not | yes |
| Lu / Yang | PAPER 056, 22193544 | PARTNER | neurite outgrowth rises with WWOX and is lost with the GSK3β-binding-deficient L404A, with GSK3β siRNA, or with Tau siRNA | yes |
| Machado / Singla (PARTIAL) | PAPER 102, 28283473 (PAPER 113, 114 same group, not counted again) | PARTNER, partial | cytokine and chemotaxis rise with WWOX knockdown (confirmed, Fig. 3); c-Jun silencing and a JNK inhibitor lower the rise but it stays above control: a reduction, not a loss | no |
| Kim | PAPER 383, 38203337 | CONTEXT (stimulus) | WWOX knockdown lowers PKC activity with poly(I:C) and leaves it unchanged without | no |
| Croce | CORPUS P206, 15070730 | PARTNER (mutant) | wild-type WWOX suppresses p73 transactivation, the Y33R mutant enhances it (sign reversal) | no |

Neural cells or tissue: 2 of the 6 groups (Aqeilan / Carlen, Lu / Yang).

**Not counted, borderline:** Chang group (PAPER 357, 361, 362: Y33R and dominant-negative WOX1 lose binding or activity; the cell-type and dose contrasts belong to Zfra and to the MEK inhibitor, not to WWOX); Richards (PAPER 071: Idh and Sod are genetic interactors, not binding partners); PAPER 113 (zyxin is downstream, not an established binding partner). **Fail R3 (NONE):** PAPER 054 (only one glucose level described), 115, and the human organoid paper 34268881 (different readouts per arm). **Fail R2:** the review (PAPER 002) and the case series (PAPER 017, partial text only).

**Opposite signs across sources, not needed for the threshold.** After WWOX knockdown, cytokine production rises in lung and endothelial cells under stretch (PAPER 113; PAPER 102 reads the same way but its Fig. 3 was not seen) and falls in keratinocytes with poly(I:C) (PAPER 383). Stimulus and cell type both differ, so the pair shows a sign that depends on setting, not a controlled reversal. Glucose uptake after WWOX loss rises in fibroblasts (PAPER 023) and falls in muscle in vivo (PAPER 061): different systems.

## Second reader (2026-12-07, sonnet, medium, independent; `second_reader/SECOND_READER_TABLE_CLAIM028.md`)

Given the sources and the rule, not the conclusions. It viewed the Figure 3 to 5 images of PAPER 102; for PAPER 023 the public PMC page returned a challenge page and Europe PMC a 403, both recorded and not retried, so its glucose-uptake answers are text only.

- **PAPER 102:** cytokines and chemotaxis are higher with silencing in every panel (neutrophils about 28 to 150 per field, IL-6 about 10 to 108, IL-8 about 3 to 12.5). The text says c-Jun silencing "abrogated" the effect; Figure 4B-E shows a partial reduction with no control bar, and only the NF-kB panel returns to baseline; the JNK inhibitor effect is also partial. The text cites wrong panel letters for the cytokines (figure D to F). **Corrected:** reduction, not loss; the group is partial, not clean.
- **PAPER 023:** without insulin, knockout raises glucose uptake in normoxia-normoglycaemia and lowers it in hypoxia-hyperglycaemia; the other two conditions are not stated in the text; with insulin only the first is significant; overexpression data sit in a supplement not held. HIF1A and reporter readouts are up with knockout, cytoplasmic HIF1α protein is down (not reconciled by the paper). Supported, text only.
- **PAPER 031, 061:** supported. Note: 4 of 23 heterozygous slices also burst.
- **PAPER 056:** partly. L404A abolishes the effect; Tau siRNA also abolishes outgrowth by itself, and GSK3β siRNA is non-additive (outgrowth stays about 25% up), not a loss. Cited for the L404A result only.
- **PAPER 383:** supported, text only; the no-poly(I:C) "unchanged" arm is stated in the Discussion only.
- **CORPUS P206:** supported (p73β in SAOS-2 cells; Y33R also loses p73 binding).
- **Chang rows:** PAPER 357 partly to yes (Y33R loses the effect and Zfra binding; Zfra and the dose contrasts belong to Zfra); PAPER 361 partly (the sign reversal belongs to the MEK inhibitor and the cell line); PAPER 362 partly (one arm pair). Still not counted.

Not done by the second reader: figure images for PAPER 023 and for all papers other than 102; PAPER 113 and 114 (not in its brief), so the Machado / Singla group stands on PAPER 102 alone, as partial.

## Checks and limits

- Verified by me against the extracted texts: the decisive sentences for PAPER 031 (hippocampus), 056 (L404A, GSK3β siRNA), 383 (PKC activity) and CORPUS P206 (Y33R enhances p73). Not verified: the PAPER 102 cytokine direction, the PAPER 023 glucose-uptake figures, the Chang rows.
- One reader, one model family (sonnet, medium, read back from its report), Results and figure legends only; no figure image was read. `34268881` and `36537114` have only legacy or partial coverage in some receipts; neither is counted.
- The pool is registry-linked, 18 sources, not a literature search. The result speaks about the held, linked set: five clean groups and one partial, not "WWOX is context-dependent everywhere".
- R4 was assigned from the reader's author column; CORPUS P206 (Croce) shares a first author with the Aqeilan group but not a senior author, so it counts apart (rule as written).
- The pair-wise sentence "expression level alone is insufficient to infer uniform benefit" rests on the sign reversals (PAPER 023, CORPUS P206) and the tested non-effects (PAPER 031, 061, 383), not on the partner-abolition rows alone.

## Consumer

`CLAIM 028` `Genotype/model relevance` and `Source` lines (the sentence "inferenza da convergenza multi-paper (papers 207, 218, 206, 214)") and its wikilinks. Proposed edit: name the six sources above in place of the four corpus numbers, keep the 2026-11-28 pointer as history, and leave the status `flagged for review` for ADV to lift. No other claim sentence, ranking or view changes. `RP-050` row text (the `CLAIM 025` half is already re-sourced on PAPER 262 and PAPER 091; the `CLAIM 028` half is now answered by identified sources) is ADV's to update.

Commit candidate: `CC-20261207-ORCHESTRATOR-IT53-CLAIM028-01.md` (not applied; no `BATCH_COMMIT` while the translation branch is unlanded).
