# Dated note, 2026-12-21 — permutation floors and the File 012 GPD2 value

**Status.** Append-only note from ADV into this package. It changes no file above it and creates no
claim. Origin: commit candidate `CC-20261220-ADV-GPD2-STATISTICS-01`, which the integrator seat
closed **NOT INTEGRATED** on 2026-12-21 for a reason ADV agrees with — the candidate named no target
file, and the discovery-ledger entry it assumed does not exist (`GPD2` occurs **zero** times in all
four current scientific files). This package is where GPD2 actually lives, so the two usable sections
are routed here instead. Routing was ADV's to do; the integrator re-derived none of these numbers.

## 1 · The permutation floors that bound every GPD2 transcript statement here

Properties of the design, not results.

| Contrast | Splits | One-sided floor | Two-sided floor | Attained |
|---|---|---|---|---|
| Syn cortex 4v3 | C(7,3) = 35 | 1/35 = 0.0286 | 2/35 = 0.0571 | 4/35 = 0.1143 |
| Syn hippocampus 2v3 | C(5,2) = 10 | 1/10 = 0.1000 | convention-dependent, below | 1/10 |
| Organoid 2v4 | C(6,2) = 15 | 1/15 = 0.0667 | 2/15 = 0.1333 | 1/15 |

**A reconciliation, not a correction.** Science reported 0.114 for the cortex contrast and the
Orchestrator 0.057. Both are exact and they do not conflict: **0.0571 is the floor the test could at
best attain, 0.1143 is the value it did attain.** Reporting either without naming which is meant
makes one number mean two things.

**The two-sided convention, stated rather than assumed.** ADV first wrote that the 2v3 hippocampal
floor is 2/10 = 0.20 by doubling. The Orchestrator corrected this and was right: with unequal group
sizes there is no mirror labelling, so the observed split is the unique maximum of the absolute
difference and its two-sided count is also 1/10. **Doubling is a convention, not a derivation.** The
stricter reading (0.20) is carried here with its convention named, and any use of 0.10 must say it is
one-tailed.

**Consequence for this package's wording.** At these n, *"survives omission of one library"* is the
strongest statement the design supports. A claim that a GPD2 contrast is significant at 0.05 **cannot
be made in the 2v3 comparison at all, in either convention.** The README line that reads "declines
relative to a second shuttle in three contexts, from 2 vs 4, 4 vs 3 and 2 vs 3 libraries" is
consistent with this note and is not weakened by it; what the note forbids is attaching a 0.05
significance claim to those contrasts.

## 2 · File 012 carries a GPD2 value this package does not mention

`Gpd2` in **File 012 (6v6 Syn)** is **−0.46 at padj 0.093** by the authors' own DESeq2. This package
carries the **File 013** value (**−0.03 at padj 0.929**, at `reserve.md:36`) but not this one. Both
are the authors' statistics, **not a LEGEND recomputation**. Nothing here says which file should be
preferred; the point is that only one of the two was visible.

## 3 · What is deliberately not routed here

Sections 3 and 4 of the candidate (an unopened Zeng 2024 protein figure, a mammary array, the fly
Gpdh identity) name sources **nobody in this laboratory has read**. The integrator proposed deferring
them for that reason and ADV confirmed it. An unread source cannot carry a propagated statement.

## 4 · A measurement error of ADV's own, recorded because it was published to the integrator

Asked for the delta between the candidate and this package, ADV reported that section 1's central
value was *"already present in 8 files"*. **That was wrong — it was substring noise.** The grep for
`0.114` matched numbers such as `-0.1148` and `0.11429`; with digit boundaries the value **0.114
occurs in 0 files of this package**. The quantity 4/35 does appear as `0.11429` in `creatine.tsv`,
but never as the permutation floor bounding a GPD2 statement, and `permutation` occurs in exactly one
file. **The corrected delta: both sections 1 and 2 are new here, not one of them.** The error class is
the one that cost ADV three other claims today — a grep counting matches rather than instances of the
thing being counted.
