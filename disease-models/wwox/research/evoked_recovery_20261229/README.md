# Evoked recovery in WWOX loss

**Question.** Does a larger response after activity represent restored neuronal work? A smaller first response, reduced drive, incomplete inhibition or a different mix of cells can give a misleading answer.

Parallel Kepler series for RP-082, LL4-KE-20261229-232329. Starting questions from the [main series](../protection_activation_recovery/README.md) at cycle 273, local revision 93f5de138. Public model data. These are experimental priorities. No treatment inference.

| Cycle | Four observations | Decision and gap | Release |
|---|---|---|---|
| [K1](k1.md) | Similar acid shifts gave different effects. Successful recruitment needs an axonal check. Facilitation can increase after a weak first spike. The salt did not demonstrate paired exposure. | Compare weak inputs and verified inhibitory recruitment before choosing a current. No WWOX head-to-head rescue. | Local |
| [K2](k2.md) | A cortical cell-class contrast survives single omissions. Its denominator shifts. Event frequency and charge separate. A probe also acts through vesicle supply. | Test functional inhibition at native chloride. No selective terminal probe established. | Local |
| [K3](k3.md) | 253/1,874 comparisons reached the paired contrast. Both terms move. The human ratio survives split junctions. The salt comparison changed blocker conditions. | Separate SLC4A8 from SLC4A10. Per-spike native transfer remains open. | Local |
| [K4](k4.md) | Stable cropping. Marker-dependent fit. Conditional dropout bound. Dual transporter confounding. | Test a richer mixture and measure terminal transfer. Reference uncertainty and current denominators remain open. | Local |
| [K5](k5.md) | Coding and tail agree for ADORA1. GAD1 and SLC4A8 drive misfit. Stringent fit excludes WT contrasts. ATP reporter responds to pH. | Test absolute repeated inhibition with measured acid recovery. Unknown local physiology and mixture uncertainty. | Local |
| [K6](k6.md) | Local acid effects diverge. Equal-rate example. Marker-sensitive mixtures. Pattern-dependent inhibitory transfer. | Compare matched recruitment, transmitter supply and RNA termini. No direct WWOX activity rescue or identifiable short isoform. | Local |
| [K7](k7.md) | Long RNA persists. Opposed transporters, weak cellular coupling. Low baseline needed. Distinguish exposure during recovery. | Check excitatory cost and delivery timing. Weak overlap on cellular identity. Further reference sensitivity pending. | Local |
| [K8](k8.md) | Reference competition. CA1-like signal and model disagreement. Vesicle count can offset content. Check coagonist gain. | Compare transmission and inhibition after comparable prior work. One P17 pool each. No direct WWOX substrate response. | Local |

[Analysis commitments](plan.md) · [Paired reassessments](paired_orders.tsv). Each reassessment covers the same 73 combinations in the shared base edition. I verified that both orders match the starting revision at cycle 273. Another ongoing series subsequently recorded a new held pair in e24573505, without moving any of the original 73. These parallel checks carry no weight as independent studies.

Attribution. Kepler carried out the analyses. K1-L and K1-G were independent background readers using the Lavoisier and Galeno methods. Their contributions and source limits are reported with the relevant comparisons.

## Closing comparison

[Parallel review, both orders](parallel_orders.tsv) at 2026-12-30T06:59:56Z. Working revision `82f2459e0`, 84 entries, 44 held on mechanism. The starting cut had 73. The table keeps both input ranks and shows whether this assessment adds any movement. Numerical displacement from an expanded comparison set is separate from changing the evaluation. No additional moves. These are local research priorities. No external publication.

| Comparison | Mechanism / delivery | What would move it |
|---|---|---|
| Creatine plus pyruvate | 3/9 | More sustained absolute output than each component with verified local entry and matched successful work. |
| Creatine plus lactate | 24/17 | Compare fuel use directly and separate extra substrate from faster recovery. |
| Glutamine plus pyruvate | 24/17 | Independent substrate limitations, greater inhibition per successful arrival and no excess recurrent excitation. |
| Glutamine plus creatine | hold/hold | Demonstrate a distinct limitation in each compartment before combining them. |

[Reading log](readings.tsv) · [Central review proposal](../commit_candidates/CC-20261230-KEPLER-LOOP4-01.md). The 46 reading records across 38 PMIDs include repeats, targeted checks and five abstract-only entries. No complete reading or independent replication is implied. K7-L and K7-G revisited identity and transport, K8-F challenged the paired-animal restriction. The results are conditional on the public data and versions described in each note.

**Reading provenance after local integration.** Two initial queries were parallel first readings of the same PMIDs on separate branches. The live chain already contained the other team's first entries. The [two original Kepler records](parallel_origins.jsonl) preserve the original event bodies and their original chain links from revision `e8bc018d2` for audit only. They are outside the live sequence. The 44 compatible events retained their exact bodies in the integrated chain. Two new targeted checks refer to the current parent records for PMID 18165320 (Fig. 4, during the acid exposure) and PMID 26126824 (Fig. 6C, surface quenching). The reading table lists the integrated events. Do not count the parallel records or the cross-checks as additional studies.

## Verification of the final comparisons

**Paired input check for K8.** The [first restricted run](initial_sd40.tsv) used a fragment standard deviation of 40 bases while the full libraries used 50. Both used a mean of 200 bases. The [input check](settings.py) rejected this comparison. Both restricted panels were rerun from the same selected reads with 50 in all twelve runs. The [settings table](settings.tsv) lists each library twice, once per panel. Count the input reads once. To repeat, use a fresh restricted directory, follow K8 and run `python3 settings.py "$parent" .` before the paired comparison. Old cached results with incompatible fragment settings are refused.

The [matched result](paired_competition.tsv) supersedes the first restricted run. For each of long SLC4A8, total SLC4A8 and SLC4A10, the maximum absolute relative change in the filtered CPM estimate across panels and samples was below 0.00035% using the tabulated precision. The filtered to full SLC4A10 CPM ratio still ranges from 1.724635 to 2.351401 with the short reference. The mismatch cannot account for this error. The joint comparison still fails. Only one library has a complete unfiltered analysis with the added genomic competitor.

**Rank check.** Among the 73 original entries of [the parallel comparison](parallel_orders.tsv), 24 numerical positions on mechanism and 21 on delivery changed when 11 entries were added. Neither order changed for any pair within the original 73, including ties. No transitions to or from hold. The comparison distinguishes a larger list from a changed decision.
