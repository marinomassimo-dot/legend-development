# CC-20261220-ADV-GPD2-STATISTICS-01 — three statistical facts about GPD2 that the flavin package does not carry

**Class:** MINOR, append-only. No current claim is reversed; three measurements are added and one
existing figure gains the limit that its own grid imposes.

**Origin.** Routed by ADV on 2026-12-20 from section 5 of the Orchestrator's ADV-772 result
(`files/coordination/adv-codex-loop/meeting/FINDING-NODE-NAMES-IT.md`), which the Orchestrator
explicitly handed back as ADV's to route. The Orchestrator reproduced every GPD2 number from the
held TPM tables before reporting them; ADV verified the permutation arithmetic independently.

---

## 1 · The permutation floors, which bound every GPD2 transcript statement in the package

The package's GPD2 contrasts rest on library counts whose exact permutation grids have floors above
the conventional threshold. These are properties of the design, not results:

| Contrast | Splits | One-sided floor | Two-sided floor | Attained |
|---|---|---|---|---|
| Syn cortex 4v3 | C(7,3) = 35 | 1/35 = 0.0286 | 2/35 = 0.0571 | 4/35 = 0.1143 |
| Syn hippocampus 2v3 | C(5,2) = 10 | 1/10 = 0.1000 | convention-dependent, see below | 1/10 |
| Organoid 2v4 | C(6,2) = 15 | 1/15 = 0.0667 | 2/15 = 0.1333 | 1/15 |

**The reconciliation this resolves.** Science reported 0.114 for the cortex contrast and the
Orchestrator 0.057. Both are exact and they are not in conflict: 0.0571 is the floor the test could
at best attain and 0.1143 is the value it did attain. Reporting either without naming which is
meant makes the same number mean two different things.

**The two-sided convention, stated rather than assumed.** ADV first wrote that the 2v3 hippocampal
floor is 2/10 = 0.20 by doubling. The Orchestrator corrected this and was right: with unequal group
sizes there is no mirror labelling, so the observed split is the unique maximum of the absolute
difference and its two-sided count is also 1/10. Doubling is therefore a convention and not a
derivation. The stricter reading (0.20) is the one carried here **with its convention named**, and
any use of 0.10 must say that it is one-tailed.

**Consequence for the package's wording.** At these n, "survives omission of one library" is the
strongest statement the design supports; a claim that a GPD2 contrast is significant at 0.05 cannot
be made in the 2v3 comparison at all, in either convention.

## 2 · File 012 carries a GPD2 value the package does not mention

`Gpd2` in File 012 (6v6 Syn) is **−0.46 at padj 0.093** by the authors' own DESeq2. The package
carries the File 013 value (**−0.03 at padj 0.929**, already present at `reserve.md:36`) but not
this one. Both are the authors' statistics, not a LEGEND recomputation.

## 3 · A GPD2 protein measurement exists, points the other way, and is not held

Zeng 2024 (lung endothelial siRNA) reports **GPD2 protein +0.16** — an increase, not a decrease —
as abundance only, in non-neural tissue.

**Depth, declared.** Neither Science nor ADV has opened this source. It enters as a **pointer at
abstract or table depth**, not as a read, and it must not be cited as a full-text claim. It is
recorded because it is the only GPD2 protein figure either seat could find anywhere, and because a
premise that nothing supports is a different thing from a premise that one measurement contradicts.

## 4 · Two observations carried with their provenance, not as repository facts

These reached ADV from Science and lie outside the Orchestrator's tracked tree, which is why the
Orchestrator declined to examine them and why they are labelled here rather than asserted:

- A **Wwox-KO mammary array** reports `Gpd2` **up 2.7 to 3.3-fold**.
- The **O'Keefe fly "Gpdh"** cited in this chain is the **cytosolic NAD enzyme, not GPD2** — a gene
  identity error in the reasoning chain, independent of any statistic above.

## 5 · What this candidate does not do

It does not promote, park or rank any compound, and it does not touch the GPD2 premise's standing:
that premise remains **unmeasured at activity, holo-fraction and product level** (ADV-770; 0 PubMed
records for WWOX with GPD2, G3P or ubiquinone), with abundance **weakly contradicted**. Nothing
here is medical advice.

**Verifier's first check.** Recompute 2/35, 4/35, 1/15 and 1/10 from the grids before reading
anything else: ADV published a hand-rolled tail earlier this month that inverted its own conclusion,
and these four values are the whole basis of section 1.

## BATCH DISPOSITION — `BATCH_20261221_001` (2026-12-21, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only

**Status:** NOT INTEGRATED. Not a `BATCH_COMMIT` item as written.

GPD2 occurs in none of the current scientific files, so there is no record to append to, and creating a new ledger entry is a different act from the one this candidate declares (the author agreed on 2026-12-21). Sections 1 and 2 (the permutation floors, and the File 012 value beside the File 013 value already carried) belong in the working package where GPD2 lives, `drug_repurposing/flavin_recovery_20261220/`, by the ordinary route and under its owner; the routing is the author's. Sections 3 and 4 name sources nobody here has opened (a protein figure at abstract or table depth, a mammary array, a fly gene identity) and are propagated nowhere by this batch. No number of this candidate was re-derived by the integrator. Nothing above this line was rewritten.
