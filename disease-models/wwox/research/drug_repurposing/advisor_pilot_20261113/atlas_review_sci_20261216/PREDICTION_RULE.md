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

---
## Addendum 2 — 2026-12-17 (wall clock ~00:10Z) — item 3 (Slc7a11 specificity), frozen before any Slc7a11 value of GSE112627, GSE306031 or GSE158684 was opened
Seen before freezing (metadata only, no expression values): GSE112627 sample labels (F1: P24 Scn1a+/- 3 with seizures "KO_Sz", 2 without "KO", 3 wild type; P14 F1 3 v 3; 129 strain P14 3 v 2, P24 3 v 3), GSE306031 readme (pilocarpine status epilepticus versus control, dorsal hippocampus snRNA at 3 and 6 weeks, 4 animals per group per time with one sample missing at 3 weeks; cell metadata has no cell-type column), GSE158684 file names (ctrl and ko filtered matrices, one pair of nuclear pools). The claim under challenge is the ADV-552 S1a statement that SLC7A11 (with SLC1A1, SLC1A2) is lower in three untreated WWOX bulk datasets (GSE158682, GSE158681, GSE156243).
**Rival R.** The Slc7a11 decline is a consequence of seizure state, timing or a change in cell composition, not of the loss of Wwox.
**Exclusions (frozen).** P24 129 columns (samples 9 to 14) are excluded wholly: their label "no seizures" in a strain with a documented susceptibility phenotype and the ADV-116 note that 129 shifts occur without phenotype make the label unusable as state. GSE158684: the ctrl and ko matrices are ONE pair of pools = ONE origin, never counted twice, and no p value across animals is claimed (n = 1 v 1); within-pool cell-level numbers are descriptive.
**Quantities.** Bulk (GSE112627, normalised counts as deposited, log2(x+1), D = mean(KO) − mean(WT)): contrasts P14 F1 (3 v 3), P24 F1 all KO (5 v 3), P24 F1 KO_Sz (3 v 3), P24 F1 KO without seizures (2 v 3). A decline = D ≤ −0.15 and Welch p < 0.05; also the percentile of D among genes in the same expression decile.
snRNA (GSE306031 and GSE158684): nuclei assigned by a frozen marker panel to excitatory neuron (Slc17a7, Camk2a, Neurod6), inhibitory neuron (Gad1, Gad2, Slc32a1), astrocyte (Aqp4, Gfap, Slc1a2, Slc1a3, Aldh1l1), microglia (Csf1r, Cx3cr1, P2ry12, Tmem119, Hexb), oligodendrocyte (Mbp, Plp1, Mog, Mobp), OPC (Pdgfra, Cspg4), vascular (Cldn5, Pecam1, Vtn): class = largest marker UMI sum per nucleus, at least 3 marker UMIs else unassigned. GSE306031: per-animal pseudobulk by class, CPM of nCount_RNA, epilepsy v control within time (3 and 6 weeks), Welch on log2(CPM+1), n = 4 v 4 (3 v 4 at 3 weeks if the sample is missing); also the class proportions per animal.
**Predictions.**
 Q1 (timing and state, bulk): Slc7a11 does NOT decline at P14 F1 and does NOT decline in P24 F1 KO_Sz (D > −0.15). If it declines in KO_Sz but not in non-seizing KO, the rival "seizure state" is supported; if it declines in both P24 groups, the rival "Scn1a-model or age" is supported.
 Q2 (state, other model snRNA): in the pilocarpine model Slc7a11 is flat or up in its main expressing class (my expectation: up in microglia or astrocytes); a decline of ≥ 0.2 log2 with p < 0.05 in the same class that carries Slc7a11 in GSE158684 reproduces the Wwox pattern in a non-Wwox seizure model and counts against specificity.
 Q3 (composition, GSE158684): the main Slc7a11-expressing class is identified from the control pool. Composition-only expectation of the bulk change = log2( Σ_c f_c(ko)·m_c(ctrl) / Σ_c f_c(ctrl)·m_c(ctrl) ) with f = class fraction and m = class mean CPM. If this is at least half of the observed bulk D of GSE158682 (cortex) and GSE158681 (hippocampus), composition is NOT excluded; if less than half, the decline is within-class and composition is excluded as the main source.
**Verdict rule.** "Wwox-specific supported" needs Q1 not reproduced, Q2 not reproduced and Q3 composition < half. Anything else: "not shown specific", naming the failing leg. Bulk datasets from the same paper (GSE158681, GSE158682, GSE158684) are one publication; GSE158684 is one pool pair.
**Distinguishing observation (written before data):** Slc7a11 in a Wwox-null preparation that has no seizures and an unchanged cell composition (human organoid GSE156243 is the existing candidate; a pre-onset postnatal bulk or sorted time point in the null mouse would be the direct one). If Slc7a11 is lower there, the seizure and composition rivals are weakened; if not, they are not.
