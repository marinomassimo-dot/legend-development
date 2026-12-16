# Prediction and decision rule — fixed 2026-12-16 (before reading the primary Winkel text, the receipt bindings or any GEO file)

Window: SCI, ATLAS-REVIEW-20261216 item. Public sources only. No dose or regimen in any file.

## Item 1 — Winkel PMID 26459563, "two out of 105" (N02 wording)
What I expect from the repository's own earlier reading (verify/audit.md and verdicts W20): the paper counts
105 PROBE SETS regulated in wild type but "two GENES" in the knock-out; the two are stated as not regulated in wild type.
Prediction P1: the two knock-out genes are NOT a subset of the 105 (disjoint sets, different statistical contrast
and different unit), so "2 of 105" as a ratio or "survivors" is a misreading; at most "2 versus 105".
Decision rule: P1 holds if the primary text (a) gives the units as probe sets for 105 and genes for 2, AND
(b) says the two were not regulated in wild type, or lists them outside the Fig. 6 Venn. If the text instead says the
two are among the 105, P1 is falsified and N02 stands. If the text is silent on both, the verdict is
"unverifiable from main text" (supplement S1-S4 unread), not either of the above.

## Item 2 — four archive receipt bindings
Binding = (register row id -> PMID -> ledger event id). Verdict per binding:
 correct  = the event named is a complete_fulltext_read of that PMID and the register cites that event or an earlier complete one;
 wrong    = the PMID, event or depth differs from what the register states;
 unverifiable = event or register row cannot be found.
A partial event cited where an earlier complete event exists is reported as "partial cited; earlier complete exists", not relinked.
Expectation (unseen): at least one of the four cites a partial event while a complete one exists.

## Item 3 — Slc7a11 specificity (only if capacity)
Rival explanation R: the Slc7a11 change is a nonspecific consequence of cell state / composition / timing
(oxidative or integrated-stress state, or different cell mix) rather than a Wwox-loss-specific effect.
Decision rule: Slc7a11 counts as Wwox-specific only if the direction agrees in all independent origins
(GSE158684 nuclear pools counted ONCE; GSE112627 F1; GSE306031), after excluding ambiguous P24 129 labels, AND is not
explained by a stress/state marker set moving in the same sample. Any origin with opposite sign or absent measurement
=> "not shown specific". The single distinguishing observation will be named in the result.

---
## Addendum 2026-12-17 ~00:15Z — fixed before any value of the deposited array GSE71695 was opened (item 1 executable check)
Observed so far (text only): Winkel Results "Selectivity" says the two KO genes (Zfp192, Pank1) "were not regulated in wild-type macrophages"; Fig. 6 Venn has only siKeap1-1, siKeap1-2 and RA839 (wild type). The authors' own text therefore already says "disjoint". The deposit GSE71695 (series matrix, 16 + 12 arrays; 4 replicates per group) lets the claim be tested instead of read.
Pipeline (frozen): series-matrix values as deposited (check scale; log2 if not), per-probe Welch t on 4 versus 4, threshold |log2 FC| > 1 and p < 0.01 as the paper states; no multiple-testing correction (to match the paper); probe-to-gene from the platform annotation in the file.
Predictions:
 P-a WT RA839 versus WT DMSO passes between 70 and 140 probe sets (the paper's 105 reproduced within about 30 percent). Outside that range: the pipeline differs and every later number is labelled "not the paper's pipeline".
 P-b KO RA839 versus KO DMSO passes fewer than 10 probe sets, and Zfp192 and Pank1 are among them.
 P-c The overlap between the two lists is 0 to 3 probe sets. Verdict "disjoint" if overlap = 0 for Zfp192 and Pank1 with the WT list; "2 of 105" is then a misreading, whatever the overlap of other probe sets.
 P-d Residual response: among the WT-passing probe sets, the count with the same sign and |log2 FC| > 0.585 (1.5-fold) in KO but not passing. Decision rule: if at least 10 percent of the 105 (about 11) show that residual, then "only two genes in KO" overstates the loss of the response, because absence of significance in 4 arrays is not absence of effect; the genotype-by-treatment interaction would be the right test.
 P-e KO adequacy from the deposit (the check the paper does not print): in DMSO arms, KO versus WT, at least one Nfe2l2 probe and at least two of {Nqo1, Gclm, Hmox1, Gclc} lower in KO by >= 1.5-fold. If this fails the deposit does not support adequacy either; if no Nfe2l2 probe is present on the platform, say so.
Nothing here corrects any upstream record; verdicts go to ADV.
