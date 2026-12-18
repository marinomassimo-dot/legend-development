# ADV-663 — classifier definition, fixed before any value is computed

**Written 2026-12-18 by the IT Orchestrator, before the held structure was run through the held script, and committed on its own before the six-row table exists.** It implements `PREREG_burial_discriminator_20261218.md` and changes nothing in it. Public, held inputs only; nothing here is medical advice; no individual-level datum.

## Disclosure of what I had seen before writing this
- Earlier today (ADV-661) I read the held residue-level file `WWOX_residue_rescuability.csv`, which carries a distance to the catalytic site per residue, and I saw that Gln230 is 6.8 and Pro47 about 48 in that column. I had **not** computed relative accessibility for any residue. I know from the held Q230P context note that its relative accessibility is 0.00.
- I have not looked at the accessibility of any other of the seven residues below. Thresholds below are fixed from the held script and a round number, not from the six values.

## The classifier (a position classifier, by the pre-registration's own claim)
Inputs, all held: the AlphaFold model `analysis/data/WWOX_Q9NZC7_AlphaFold.pdb`; the held script `analysis/scripts/residue_context.py` (NumPy only, no network), run with its default catalytic triad (residues 281, 293, 297) and its default sampling.
For each residue: relative accessibility (`relSASA`) and the minimum distance to the triad (`min_dist_catalytic_triad_A`).
Class, evaluated in this order, **thresholds fixed here**:
1. **ACTIVE_NEAR** if `min_dist_catalytic_triad_A` is at most 10.0 Å;
2. otherwise **BURIED** if `relSASA` is below 0.10 (the held script's own `buried_core` cut);
3. otherwise **PARTIAL** if `relSASA` is below 0.30 (the held `partially_exposed` cut);
4. otherwise **EXPOSED_FAR**.
The prediction under test is the pre-registration's: a position in ACTIVE_NEAR or BURIED is associated with loss of abundance or function; a position in EXPOSED_FAR is not; PARTIAL is not predicted either way.

## The test, in the order fixed by the pre-registration
Step 1: the table of the six WWOX missense variants that carry any protein-level measurement (the census, section 6.1: P47T, A141T, P282A, G372R, Q230P, P252A), **plus P47R as the pre-registration's named comparator**. P47R is **not** one of the six (the census lists it as never tested at protein level); it enters only as the phenotype-based comparator that the first falsifier names. It is shown in its own row and labelled so.
Step 2 (family counts) happens **only if** neither falsifier trips. If either trips, I report the table and stop.
Excluded before any number is seen, as in the pre-registration: B16, B18, B09; alleles not mappable to the structure; in-frame deletions; set C; the reference class's own allele.

## One thing I state before computing, because it concerns the design and not the result
A classifier built only on the position's burial and its distance to the active site gives **the same class to two substitutions at the same residue**, by construction. The first falsifier (P47T and P47R in the same class) can therefore not be passed by this classifier: P47T and P47R are the same residue. This is a property of the test as written, not of the data. I run the table anyway because the second falsifier (P47T against Q230P) is informative and because the pre-registration asks for the order; I report the first falsifier as **tripped by construction** and do not claim it as evidence about burial. A substitution-aware version (burial together with the type of change) would be a different classifier and its pre-registration is ADV's to write.
