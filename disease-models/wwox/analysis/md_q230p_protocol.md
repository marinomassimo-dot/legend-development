# MD protocol — WT vs Q230P — **pre-registered**

> **Public edition — method asset.** A **pre-registered** molecular-dynamics protocol: the observable, the acceptance criterion and the falsification are fixed *before* the run. It is published because the interesting part is the **self-correction** — the originally proposed production protocol aimed at the wrong observable and would have produced an expensive second `INCONCLUSIVE`. Nothing here is medical advice.

---


> Correction of the production protocol proposed after the pilot of 2026-07-12 (`md_q230p_pilot.py`).
> **The pilot is valid and must be kept: it shows that the pipeline runs.** But the proposed production protocol **aims at the wrong observable** and would produce another `INCONCLUSIVE`, only more expensive.

---

## 🔴 The error to avoid: measuring the slow consequence instead of the fast cause

The chain of the model ([[discovery_ledger_current#DL-MECH-052 — **WEAKENED:** ipotesi di packing elica/degron, non catena meccanicistica Q230P|DL-MECH-052]]):

```
Q230P → perturba il segmento 227-249? → cambia il packing dei candidati degron? → route HSC70/endolisosomiale?
        [screen EXPLO]              [non assegnato]                         [non assegnata]
```

The proposed protocol measured **SASA of 187-191** — **the last link, the slowest.** Exposing a buried motif requires **local unfolding**: hundreds of ns → μs. With 414 residues in a 12 nm box (~140k atoms) on M5/OpenCL one gets ~5-20 ns/day → **months**, only to discover that nothing happened.

> **Measure the FAST step that the model asserts, not the slow consequence that the model predicts.**

The screen measures only a conformational response of the computational model. A negative does not exclude synthesis/turnover or the route; a positive does not demonstrate degron exposure, HSC70 or CMA.

---

## Primary observable

**Occupancy of the backbone H-bonds `O(i)···N(i+4)` along helix 226-251**, per residue, WT vs Q230P.

⚠️ **Do not count `O226···N230`.** Proline **has no amide hydrogen**: that bond is lost **by topological construction**, not by dynamics. **It is not evidence.**
**The evidence is the PROPAGATION**: are `227→231`, `228→232`, `229→233`, `231→235`… also destabilized? Does the helix fray or bend?

## Secondary observables
- **Per-residue RMSF** of residues 226-251 (expected: a local increase in Q230P).
- **Contacts** Q230/P230 ↔ L187/V190 (persistence).
- **Angle/kink** of the helix (axis broken around 230).
- Tail **402-409** (I405, R408, L409 are co-occluders of the motif: does it detach?).
- **SASA 187-191** — it is recorded, but **it is not the criterion**: on this scale it is expected not to move.

---

## 🎯 Pre-registered criterion (written BEFORE looking at the results)

| Outcome | Condition |
|---|---|
| **`SUPPORT_EXPLORATORY`** | In **≥2 replicates out of 3**, Q230P shows a concordant variation of the segment, excluding the topological loss toward Pro230. It authorizes only a better dynamic test, not the biological chain. |
| **`WEAKEN_EXPLORATORY`** | With adequate sampling/equilibration Q230P remains indistinguishable from WT on the pre-registered metrics. It weakens the specific simulated response, it does not decide biology or route. |
| **`INCONCLUSIVE`** | Discordant replicates, unseparated controls, insufficient power/sampling or absence of difference without demonstrated assay sensitivity. → more sampling, a different method or a wet test. |

The outcomes remain `EXPLO`: they are not translated into a biological KEEP/DISCARD.

## Mandatory mechanistic controls

| System | Role | Pre-registered expectation |
|---|---|---|
| WT | baseline | helix 226-251 stable |
| **Q230P** | tests the reference genotype | propagated loss of H-bond/kink, not only the topologically impossible bond toward Pro230 |
| **P252A** | biological comparator | Zhang shows lysosomal/HSC70 turnover; it does not prove breaking of the segment or CMA |
| **P282A** | biological comparator | stable and HSC70-negative protein in the Zhang system; it does not calibrate segment 227-249 |

P252A/P282A contextualize the screen but do not calibrate its biological assay sensitivity. Any outcome remains `EXPLO` until it is linked to wet measurements on the exact variant.

---

## System — corrections to the pilot

| # | Problem of the pilot | Correction |
|---|---|---|
| 1 | Simulates **all 414 residues** | **Only the SDR domain (~137-414).** The WW domains (1-91) + flexible linker flail around, dominate RMSD/RMSF and **add noise to an observable that does not concern them**. Smaller box → **~3× more sampling for the same time**. |
| 2 | Cubic **12 nm** box | With SDR-only **~8,5 nm** suffices (verify a minimum padding of 1,2 nm from the solute). |
| 3 | Timestep **2 fs** | **HMR (hydrogen mass repartitioning) + 4 fs** → **~2× speedup**. |
| 4 | No declared equilibration | **NVT (100 ps, restrained positions) → NPT (1 ns, restrained) → free NPT.** Verify **density and RMSD plateau** before starting production. |
| 5 | Comparison of **total potential energy** WT vs Q230P | ❌ **Meaningless** (different number of waters). *The pilot already caught it — corrected.* **Compare only structural observables.** |
| 6 | 1 seed | **≥3 independent replicates** per variant, different seeds. |
| 7 | The mutant starts from the WT helix backbone | ⚠️ **Intrinsic limit**: PDBFixer inserts the Pro **keeping the perfect WT helix backbone**. The simulation must *find* the distortion. It must be **declared**, and it is one more reason to use replicates and **not** to interpret the first ns. |

## Duration
- **Exploratory phase 1:** WT/P252A/P282A, as comparators; their separation does not calibrate a biological route.
- **Phase 2 Q230P:** only if the calibration holds, **100 ns × ≥3 replicates** for WT and Q230P. Time estimates are to be measured with a local benchmark; do not assume throughput before the SDR-only benchmark.
- **Alternative quick screen (days, not weeks):** replicates at **high T (400-450 K), 20 ns** — it accelerates exactly the event of interest (local unfolding) and gives the **relative stability** of the WT vs Q230P helix. ⚠️ It is a **proxy**: force fields at 450 K are less reliable. To be used as a **screen**, not as proof.

---

## ⚠️ The strategic point that matters more than all the rest

**MD is neither the cheapest nor the most discriminating test.** The first wet test must separate synthesis, insolubility and turnover on the exact variant.

> **C299R is withdrawn as a killer control:** the earlier 3,44 Å toward K297 was backbone-backbone; SG(C299)-NZ(K297) = 10,706 Å and C299 contacts H233 at 3,435 Å.

C299R may remain as an exploratory comparator, not as an off-route control. Wet priority: exact Q230P with nascent synthesis, soluble/insoluble fractionation, half-life, orthogonal probes of turnover and function; then separate epistasis of the `LRSVQ` and `ERLIQ` candidates and dependence on LAMP2A. MD is complementary, not a substitute.

---

*None of this is medical opinion. In-silico predictions are `IPOTESI`, not validation.*
