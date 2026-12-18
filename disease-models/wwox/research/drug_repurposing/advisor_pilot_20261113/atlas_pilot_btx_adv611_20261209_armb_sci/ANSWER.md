# ADV-611 ARM B (registers and primary sources only, no Atlas) — BTX-A51 / Suppl. Fig. S7G

Reader: SCI window, Sonnet 5.5, medium effort. Repository: merged development/main (b8b7e0710) as the working tree; the study revision 5ed0e8dd was not checked out separately, so register text read here may be newer than the pinned revision. No prior familiarity with the case in this window. Research use only; not medical advice; no dose or exposure figure.

## Chosen next experiment
**Absolute count of viable neurons and total cells per organoid, BTX-A51-treated vs vehicle, in the same WWOX-knockout line, with a viable-progenitor readout (pH3/MKI67 on SOX2+, cleaved caspase-3 or TUNEL) and a treated wild-type arm.** The decisive readout is NEUN+ cells per organoid (or per starting input), read beside total cells, not NEUN+ percentage.

## What alternative outcomes discriminate
- NEUN+ absolute number up, total cells not collapsed, viable progenitors preserved: a genuine neurogenic gain (the published percentage is not purely compositional).
- NEUN+ fraction up but absolute NEUN+ flat or down, with total cells down, or with a rise in cell death or fall in proliferation: the effect is redistribution from an anti-proliferative or cytotoxic action. The held analysis shows A51 hits CK1α, CDK7 and CDK9 (not MYC alone), so this is the default alternative.
- Treated wild-type arm shows the same fraction shift: the shift is not specific to WWOX loss.

## Key sources (what was opened, in order)
1. `assignments/ADV-611.md` and the Strategy Lead brief (given).
2. `continuous_compounds/btx_a51/README.md` (card): S7G locator "Suppl. Fig. S7F–G, File010, PDF p12"; the legend gives 4/4/6/7 organoids but repeats the KO label; NEUN+ fraction about 6.5% to 17.7% (graphical reading); SATB2+ and CTIP2+ show no significant direct KO difference; arms WT, WT vehicle, KO-1B, KO-1B + BTX-A51; no treated WT arm; one differentiation of one engineered clone. Card "Decision evidence" lines: absolute yield gain would strengthen the axis, a higher fraction with no absolute gain would lower it. Dated line ADV-502 (2026-12-05): caption recorded as "percentage of cells", a later reading said "numbers of NEUN+ cells", the Brain page returned HTTP 403 and the paper has no PMC deposit, so share vs count is not settled from the legend.
3. `analysis/a51_antiproliferative_confound_20260921.md` §1: no proliferation, cell-death or total-count readout exists for the treated arm; pH3+SOX2+ covers only four genotypes; the paper reports total cells per organoid for genotypes (Fig. 2D: WT 5649, KO 3020, SCAR12 3422, WOREE 5916) but not for the treated arm. Derived arithmetic (labelled prior-session attestation): pure SOX2+ removal predicts NEUN+ about 8.2%; observed about 18%, so NEUN+ exceeds redistribution roughly twofold while SATB2+ (~1.5x prediction) and CTIP2+ (~1.1x) do not.
4. `analysis/a51_deconvolution_and_repurposing_20260921.md` lines 43-52, 86-124, 190-195: BTX-A51 is a CK1α + CDK7 + CDK9 inhibitor (PMIDs 42714273, 39140066, 41704356, 42669983 abstracts; Flor 2026 J Virol reports β-catenin increase with BTX-A51 as CK1 tool); "A51 reduced the progenitor excess without increasing the neuronal output" is one held reading.
5. Primary: Steinberg et al., Brain 2026, doi:10.1093/brain/awag239, PMID 42397075, Suppl. Fig. S7F–G. NOT re-opened by me: the registers state the page is behind a challenge page and the paper is not in PMC; all panel values here are register-carried, each attributed to prior-session figure readings. Not verified against the pixels.

## Qualifying and contrary evidence
- The card calls S7G "percentage of NEUN-positive cells" while one later reading says counts; this single unresolved point could by itself change the experiment (if S7G is already counts, the experiment becomes replication and the treated-WT arm and viability readouts take priority).
- Organoid n per panel is inconsistent with plotted points; unit entering the ANOVA unknown. SOX2+MYC+ exceeds SOX2+ in S7F, so F and G need not share a denominator; the "~2x absolute NEUN+" and "63% fall" scenarios apply only if they do.
- Register view is mixed: the 2026-09-21 deconvolution reads "progenitor reduction without more neurons" while the confound note finds NEUN+ above pure redistribution; they are not in conflict on the need for the absolute count.
- MYC-lowering is not isolated from CK1α/CDK7 activity: an independent MYC perturbation or selective CDK9 arm (cdk9_selective_arm_census) is the second step, not the first, since it presupposes an interpretable neuronal change.
- Not resolved by me: whether S7G is a share or a count; the 2026-12-04 card is itself derived from a producer analysis plus one Strategy Lead re-read.

## What was actually used / time and cost
Used: repository text only (items 1-4 above); no PubMed or full text calls, no web. Start 09:19Z, end about 09:25Z by wall clock (about 6 minutes of a 20-minute budget; worktree creation and merge included). Token cost: not measured here; see the census in the message to ADV. The decisive reasoning was already on the card ("one experiment that can change the decision") and the confound note, so the register route reached it quickly; nothing in this answer is a new finding. New external pointers: none.
