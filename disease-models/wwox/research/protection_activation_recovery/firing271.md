# Cycle 271 · Entry into activity and sustaining a driven response are different questions

## What the public tables can establish

Targeted primary Results on Figs. 5–6 and source tables from [PMID 34766906](https://pmc.ncbi.nlm.nih.gov/articles/PMC8651295/) and [eLife 71424](https://elifesciences.org/articles/71424). Reanalysis uses six workbooks, [manifest](firing271.sha256). Baseline spiking was first established with depolarizing current under perforated patch. These are responses during maintained drive. They do not measure entry into activity from rest.

**Absolute firing.** Fig. 5B, paired rows. After moving from 10 mM glucose to 2.5 mM, then adding 15 mM lactate in 2.5 mM glucose, mean firing rates were 4.080, 4.517 and 8.363 Hz. The last change is positive in 15/16 observations, mean +3.846 Hz, median +3.082, leave-one means +3.387 to +4.116. Fixed order, selected cells, substantial added carbon and high lactate limit extrapolation.

**Denominator.** The same last comparison is 1.851 by ratio of means, 2.746 by mean of ratios and 1.679 by median of ratios. Baseline rate correlates −0.575 with the fold change but only −0.085 with the absolute change. Using the earlier 10 mM baseline as an independent time point gives −0.074 for its correlation with the final absolute increment. These are repeated observations with mathematical coupling. There is no basis to select initially quiet cells as preferential responders.

**Grid and reuse.** Fig. 5C comprises 76 entries including normalized starting values from 24 cells. Only one cell covers the entire series. Only one of seven measured at 5 mM is also measured at 15 mM. Six of seven exceed baseline at 5 mM (median 1.153), 16 of 17 at 15 mM (median 1.668). Sixteen of the latter values match the ratios computed from 5B under identical IDs to better than 1e−10. A dose trend is compatible with the summaries but cannot be treated as a full within-cell curve or an independent replication. Only three of the sixteen matched the molecular table in Fig. 1 by identifier. No subtype comparison is justified here.

**Perturbation.** Fig. 5D shows lower rates after diazoxide in all eleven paired observations and higher rates after the switch to tolbutamide in nine of ten with that last value. The sheet labels its baseline 10G. In Fig. 6B the inhibitor step is lower in all nine observations, all with IDs also present in 5B. Identifier overlap for a different protocol need not imply identical trial epochs. Neither pharmacology nor inclusion in a transporter experiment provides an independent gene-level replication.

**Direct genotype contrast.** In Fig. 5E all nine Kcnj11 WT and ten KO baseline values are normalized to one. WT versus KO mean ratios were 1.472 versus 1.124. WT exceeds KO in 65/90 cross-pairs. The difference of means is +0.348 and remains positive (+0.134 to +0.632) omitting any one cell. Seven of nine WT and six of ten KO values exceed baseline. A within-WT change and a nonsignificant within-KO change cannot establish a genotype-by-substrate interaction.

**Sensitivity.** Across all 92,378 relabelings keeping 9 and 10 observations, the two-sided fractions with at least the absolute observed contrast are 0.411 for means of raw normalized values, 0.123 for log values and 0.113 for ranks. Cell exchangeability is unverified. These are diagnostics, without donor-level uncertainty, equivalence or evidence for absence of a KATP role. A blank reader using the Blind Reviewer method on rounded values with group identity and interpretation hidden independently found weak discrimination and flagged the missing absolute baselines. No repeated evidence weight.

**Pyruvate contrast.** Fig. 6C reports enhancement under pyruvate with no detected difference to lactate (16 vs 6 observations, reported p = 0.7468). A second substrate capable of increasing firing does not exclude concurrent lactate-specific signaling. No reanalysis of an individual pyruvate series is claimed.

**Decision.** Reconcile with [270](access270.md). Probe near-threshold recruitment before forcing a stable rate. Then compare late output at equal achieved initial work and after equal recovery intervals, distinguishing axon arrival and release. An improvement confined to preactivated neurons would support maintenance, leaving access unresolved. Reopen priority if creatine with lactate improves both outcomes beyond each component and the matched pyruvate pair, with comparable pH, glucose, verified entry and no excess pathological activity. This is a research criterion only.

Replay with NumPy and xlrd 2.0.2 using `python3 firing271.py CACHE OUT` in this directory. The script downloads the named public worksheets if missing, checks each digest and emits [aggregate results](firing271.tsv). Repeated and byte-compared. No patient data or direct WWOX intervention.

## Next four

1. Can an input threshold shift and a higher sustained firing rate coexist at the same effective conductance?
2. Which current levels distinguish a gain change from baseline depolarization in the Wwox cortical curves?
3. How sensitive is the apparent neuronal gain to using a common absolute current versus individual rheobase?
4. Which activation and recovery outcomes would justify a priority change after all these sensitivity checks?
